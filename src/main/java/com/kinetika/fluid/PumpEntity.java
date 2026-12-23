package com.kinetika.fluid;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidStorage;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.fabricmc.fabric.api.transfer.v1.storage.Storage;
import net.fabricmc.fabric.api.transfer.v1.storage.StorageUtil;
import net.fabricmc.fabric.api.transfer.v1.transaction.Transaction;
import net.minecraft.block.BlockState;
import net.minecraft.fluid.FluidState;
import net.minecraft.fluid.Fluids;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

/**
 * Finds tanks through the pipes behind and in front of it and moves fluid between them. An open pipe end behind the
 * pump that sits in water draws an endless supply; lava sources are used up bucket by bucket.
 */
public class PumpEntity extends KineticBlockEntity {
	private static final int MAX_PIPES = 512;
	private static final int INTERVAL = 5;

	public PumpEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.PUMP, pos, state);
	}

	private record Network(List<Storage<FluidVariant>> tanks, List<BlockPos> sources) {
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning() || world.getTime() % INTERVAL != 0) {
			return;
		}
		Direction facing = getCachedState().get(PumpBlock.FACING);
		Network out = explore(world, facing);
		if (out.tanks.isEmpty()) {
			return;
		}
		Network in = explore(world, facing.getOpposite());
		long budget = (long) (FluidConstants.BUCKET / 20f * INTERVAL * workRate() * (getCachedState().isOf(com.kinetika.registry.KBlocks.BRONZE_MECHANICAL_PUMP) ? 3 : 1));
		for (Storage<FluidVariant> target : out.tanks) {
			for (Storage<FluidVariant> source : in.tanks) {
				if (budget > 0 && source != target) {
					budget -= StorageUtil.move(source, target, v -> true, budget, null);
				}
			}
			for (BlockPos source : in.sources) {
				if (budget > 0) {
					budget -= drawFromWorld(world, source, target, budget);
				}
			}
		}
	}

	private static long drawFromWorld(ServerWorld world, BlockPos pos, Storage<FluidVariant> target, long budget) {
		FluidState state = world.getFluidState(pos);
		boolean water = state.isOf(Fluids.WATER);
		long amount = water ? budget : FluidConstants.BUCKET;
		try (Transaction transaction = Transaction.openOuter()) {
			long moved = target.insert(FluidVariant.of(state.getFluid()), amount, transaction);
			if (moved == 0 || !water && moved < amount) {
				return 0;
			}
			transaction.commit();
			if (!water) {
				world.removeBlock(pos, false);
			}
			return water ? moved : Long.MAX_VALUE / 2;
		}
	}

	private Network explore(ServerWorld world, Direction start) {
		Network found = new Network(new ArrayList<>(), new ArrayList<>());
		Set<BlockPos> seen = new HashSet<>();
		ArrayDeque<BlockPos> queue = new ArrayDeque<>();
		seen.add(pos);
		visit(world, pos.offset(start), start, seen, queue, found);
		while (!queue.isEmpty() && seen.size() < MAX_PIPES) {
			BlockPos pipe = queue.poll();
			for (Direction dir : Direction.values()) {
				visit(world, pipe.offset(dir), dir, seen, queue, found);
			}
		}
		return found;
	}

	private static void visit(ServerWorld world, BlockPos at, Direction from, Set<BlockPos> seen, ArrayDeque<BlockPos> queue, Network found) {
		if (!world.isPosLoaded(at) || !seen.add(at)) {
			return;
		}
		BlockState state = world.getBlockState(at);
		if (state.getBlock() instanceof PipeBlock) {
			queue.add(at);
			return;
		}
		Storage<FluidVariant> storage = FluidStorage.SIDED.find(world, at, from.getOpposite());
		if (storage != null) {
			found.tanks.add(storage);
			return;
		}
		FluidState fluid = state.getFluidState();
		if (state.getBlock() instanceof net.minecraft.block.FluidBlock && fluid.isStill()) {
			found.sources.add(at);
		}
	}
}
