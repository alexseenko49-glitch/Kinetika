package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;

/** Purple light that makes plants grow in a 9x9 field up to six blocks below. Needs no water. */
public class GrowthLampEntity extends KineticBlockEntity {
	public GrowthLampEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.GROWTH_LAMP, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		setLit(isTurning());
		if (!isTurning()) {
			return;
		}
		int tries = Math.max(1, Math.round(workRate() * 2));
		for (int i = 0; i < tries; i++) {
			BlockPos column = pos.add(world.getRandom().nextBetween(-4, 4), 0, world.getRandom().nextBetween(-4, 4));
			for (int down = 0; down <= 6; down++) {
				BlockState state = world.getBlockState(column.down(down));
				if (!state.isAir()) {
					SprinklerEntity.grow(world, column.down(down), state);
					if (down > 0) {
						break;
					}
				}
			}
		}
	}
}
