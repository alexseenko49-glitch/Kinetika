package com.kinetika.machine;

import com.kinetika.block.FacingBlockBase;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

/** Cuts a tunnel three blocks wide and high, up to {@link #REACH} blocks deep. Drops land in containers beside it. */
public class TunnelBorerEntity extends com.kinetika.kinetic.KineticBlockEntity {
	public static final int REACH = 8;
	private final BlockBreaker breaker;
	private BlockPos target;

	public TunnelBorerEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.TUNNEL_BORER, pos, state);
		breaker = new BlockBreaker(pos);
	}

	private static boolean minable(ServerWorld world, BlockPos at) {
		BlockState state = world.getBlockState(at);
		return !state.isAir() && !state.isLiquid() && state.getHardness(world, at) >= 0 && !state.isIn(BlockTags.NEEDS_DIAMOND_TOOL) && !state.hasBlockEntity();
	}

	private BlockPos search(ServerWorld world, Direction facing) {
		for (int depth = 1; depth <= REACH; depth++) {
			BlockPos middle = pos.offset(facing, depth);
			for (BlockPos at : BlockPos.iterate(middle.add(-1, -1, -1), middle.add(1, 1, 1))) {
				if (at.getComponentAlongAxis(facing.getAxis()) == middle.getComponentAlongAxis(facing.getAxis()) && minable(world, at)) {
					return at.toImmutable();
				}
			}
		}
		return null;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		boolean active = isTurning() && !world.isReceivingRedstonePower(pos);
		if (target != null && (!active || !minable(world, target))) {
			breaker.reset(world, target);
			target = null;
		}
		if (!active) {
			return;
		}
		Direction facing = getCachedState().get(FacingBlockBase.FACING);
		if (target == null && (target = world.getTime() % 5 == 0 ? search(world, facing) : null) == null) {
			return;
		}
		if (breaker.advance(world, target, world.getBlockState(target), workRate() * 3)) {
			BlockBreaker.harvest(world, pos, facing, target, new ItemStack(Items.IRON_PICKAXE));
			target = search(world, facing);
		}
	}
}
