package com.kinetika.machine;

import com.kinetika.block.FacingBlockBase;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.LivingEntity;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;

/** Breaks whatever is in front of it. Drops go to a neighbouring container, or onto the ground. */
public class DrillEntity extends KineticBlockEntity {
	private final BlockBreaker breaker;

	public DrillEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.DRILL, pos, state);
		breaker = new BlockBreaker(pos);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		Direction facing = getCachedState().get(FacingBlockBase.FACING);
		BlockPos front = pos.offset(facing);
		if (!isTurning()) {
			breaker.reset(world, front);
			return;
		}
		if (world.getTime() % 10 == 0) {
			for (LivingEntity entity : world.getEntitiesByClass(LivingEntity.class, new Box(front).contract(0.1), e -> true)) {
				entity.damage(world, BladeRotorEntity.source(world), 2 + workRate());
			}
		}
		BlockState state = world.getBlockState(front);
		if (state.isAir() || state.isLiquid() || state.getHardness(world, front) < 0 || state.isIn(BlockTags.NEEDS_DIAMOND_TOOL)) {
			breaker.reset(world, front);
			return;
		}
		if (breaker.advance(world, front, state, workRate())) {
			BlockBreaker.harvest(world, pos, facing, front, BlockBreaker.drillTool());
		}
	}
}
