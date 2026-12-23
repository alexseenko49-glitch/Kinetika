package com.kinetika.kinetic;

import it.unimi.dsi.fastutil.longs.Long2FloatOpenHashMap;
import it.unimi.dsi.fastutil.longs.LongArrayFIFOQueue;
import it.unimi.dsi.fastutil.longs.LongOpenHashSet;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.ChunkSectionPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.util.math.Direction.AxisDirection;
import net.minecraft.world.World;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * Resolves rotational networks. Blocks only say "something near me changed" ({@link #markDirty}); once per tick the
 * solver walks every touched network and gives each member its speed.
 *
 * <p>Rotation is a signed RPM about the <em>positive</em> direction of the axis, so a straight shaft never changes
 * sign and every other link is a plain ratio between two neighbours.
 */
public final class KineticSolver {
	public static final float MAX_SPEED = 256;
	private static final int MAX_NODES = 8192;
	private static final Map<ServerWorld, LongOpenHashSet> DIRTY = new HashMap<>();

	private KineticSolver() {
	}

	public static void init() {
		ServerTickEvents.END_WORLD_TICK.register(KineticSolver::processDirty);
		ServerLifecycleEvents.SERVER_STOPPED.register(server -> DIRTY.clear());
	}

	public static void markDirty(World world, BlockPos pos) {
		if (world instanceof ServerWorld serverWorld) {
			DIRTY.computeIfAbsent(serverWorld, w -> new LongOpenHashSet()).add(pos.asLong());
		}
	}

	/** Marks everything that could have been connected to {@code pos}, including diagonal gear meshes. */
	public static void markAreaDirty(World world, BlockPos pos) {
		if (world.isClient()) {
			return;
		}
		for (BlockPos p : BlockPos.iterate(pos.add(-1, -1, -1), pos.add(1, 1, 1))) {
			if (isLoaded(world, p) && world.getBlockState(p).getBlock() instanceof KineticBlock) {
				markDirty(world, p);
			}
		}
	}

	private static boolean isLoaded(World world, BlockPos pos) {
		return world.isChunkLoaded(ChunkSectionPos.getSectionCoord(pos.getX()), ChunkSectionPos.getSectionCoord(pos.getZ()));
	}

	private static void processDirty(ServerWorld world) {
		LongOpenHashSet dirty = DIRTY.remove(world);
		if (dirty == null) {
			return;
		}
		LongOpenHashSet solved = new LongOpenHashSet();
		for (long start : dirty) {
			if (!solved.contains(start)) {
				solve(world, BlockPos.fromLong(start), solved);
			}
		}
	}

	private static KineticBlockEntity member(ServerWorld world, BlockPos pos) {
		return isLoaded(world, pos) && world.getBlockEntity(pos) instanceof KineticBlockEntity be ? be : null;
	}

	private static void solve(ServerWorld world, BlockPos start, LongOpenHashSet solved) {
		if (member(world, start) == null) {
			return;
		}
		Long2FloatOpenHashMap ratios = new Long2FloatOpenHashMap();
		LongArrayFIFOQueue queue = new LongArrayFIFOQueue();
		List<KineticBlockEntity> members = new ArrayList<>();
		boolean[] jammed = {false};
		ratios.put(start.asLong(), 1f);
		queue.enqueue(start.asLong());

		while (!queue.isEmpty() && members.size() < MAX_NODES) {
			BlockPos pos = BlockPos.fromLong(queue.dequeueLong());
			KineticBlockEntity be = member(world, pos);
			if (be == null) {
				continue;
			}
			members.add(be);
			solved.add(pos.asLong());
			float ratio = ratios.get(pos.asLong());
			forEachLink(world, pos, be.getCachedState(), (other, link) -> {
				if (member(world, other) == null) {
					return;
				}
				float r = ratio * link;
				long key = other.asLong();
				if (!ratios.containsKey(key)) {
					ratios.put(key, r);
					queue.enqueue(key);
				} else if (Math.abs(ratios.get(key) - r) > 1e-3f * Math.max(1, Math.abs(r))) {
					jammed[0] = true; // the gears would have to turn at two speeds at once
				}
			});
		}

		// The fastest generator sets the pace; everyone else adds capacity. Generators pulling in opposite directions jam.
		float base = 0;
		float capacity = 0;
		float maxRatio = 0;
		for (KineticBlockEntity be : members) {
			float ratio = ratios.get(be.getPos().asLong());
			maxRatio = Math.max(maxRatio, Math.abs(ratio));
			float generated = be.getGeneratedSpeed();
			if (generated != 0) {
				float normalized = generated / ratio;
				if (base != 0 && Math.signum(base) != Math.signum(normalized)) {
					jammed[0] = true;
				}
				if (Math.abs(normalized) > Math.abs(base)) {
					base = normalized;
				}
				capacity += be.getCapacityPerRpm() * Math.abs(generated);
			}
		}
		if (Math.abs(base) * maxRatio > MAX_SPEED) {
			base = Math.signum(base) * MAX_SPEED / maxRatio;
		}
		float load = 0;
		boolean reserve = false;
		for (KineticBlockEntity be : members) {
			load += be.getStressImpact() * Math.abs(base * ratios.get(be.getPos().asLong()));
			reserve |= be.hasReserveEnergy();
		}

		NetworkStatus status = NetworkStatus.OK;
		if (jammed[0]) {
			status = NetworkStatus.JAMMED;
		} else if (base == 0) {
			status = NetworkStatus.IDLE;
		} else if (load > capacity + 0.01f) {
			status = reserve ? NetworkStatus.RESERVE : NetworkStatus.OVERSTRESSED;
		}
		boolean turning = status == NetworkStatus.OK || status == NetworkStatus.RESERVE;
		for (KineticBlockEntity be : members) {
			be.applyNetwork(turning ? base * ratios.get(be.getPos().asLong()) : 0, capacity, load, status);
		}
	}

	@FunctionalInterface
	private interface LinkConsumer {
		void accept(BlockPos other, float ratio);
	}

	private static void forEachLink(ServerWorld world, BlockPos pos, BlockState state, LinkConsumer out) {
		if (!(state.getBlock() instanceof KineticBlock block)) {
			return;
		}
		for (Direction dir : Direction.values()) {
			BlockPos otherPos = pos.offset(dir);
			if (!isLoaded(world, otherPos)) {
				continue;
			}
			BlockState otherState = world.getBlockState(otherPos);
			if (!(otherState.getBlock() instanceof KineticBlock other)) {
				continue;
			}
			if (block.hasShaft(state, dir) && other.hasShaft(otherState, dir.getOpposite())) {
				out.accept(otherPos, block.faceFactor(state, dir) / other.faceFactor(otherState, dir.getOpposite()));
			}
			float link = block.linkRatio(state, otherState, dir);
			if (link != 0) {
				out.accept(otherPos, link);
			}
		}

		CogType cog = block.getCog(state);
		if (cog == CogType.NONE) {
			return;
		}
		Axis axis = block.getAxis(state);
		Direction[] plane = perpendicular(axis);
		if (cog == CogType.SMALL) {
			for (Direction dir : plane) {
				mesh(world, pos.offset(dir), CogType.SMALL, axis, -1, out);
			}
		}
		for (int i = 0; i < 4; i++) {
			BlockPos diagonal = pos.offset(plane[i]).offset(plane[(i + 1) % 4]);
			if (cog == CogType.SMALL) {
				mesh(world, diagonal, CogType.LARGE, axis, -0.5f, out);
			} else {
				mesh(world, diagonal, CogType.SMALL, axis, -2, out);
			}
		}
		if (cog == CogType.LARGE) {
			// two large wheels at a right angle
			for (Direction along : new Direction[]{Direction.from(axis, AxisDirection.POSITIVE), Direction.from(axis, AxisDirection.NEGATIVE)}) {
				for (Direction side : plane) {
					mesh(world, pos.offset(along).offset(side), CogType.LARGE, side.getAxis(),
						along.getDirection().offset() * side.getDirection().offset(), out);
				}
			}
		}
	}

	private static void mesh(ServerWorld world, BlockPos pos, CogType type, Axis axis, float ratio, LinkConsumer out) {
		if (!isLoaded(world, pos)) {
			return;
		}
		BlockState state = world.getBlockState(pos);
		if (state.getBlock() instanceof KineticBlock block && block.getCog(state) == type && block.getAxis(state) == axis) {
			out.accept(pos, ratio);
		}
	}

	/** The four directions around an axis in rotational order. */
	public static Direction[] perpendicular(Axis axis) {
		return switch (axis) {
			case X -> new Direction[]{Direction.UP, Direction.SOUTH, Direction.DOWN, Direction.NORTH};
			case Y -> new Direction[]{Direction.EAST, Direction.SOUTH, Direction.WEST, Direction.NORTH};
			case Z -> new Direction[]{Direction.UP, Direction.EAST, Direction.DOWN, Direction.WEST};
		};
	}
}
