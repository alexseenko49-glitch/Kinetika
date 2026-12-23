package com.kinetika.block;

import com.kinetika.kinetic.KineticBlock;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;

public class KineticSensorEntity extends KineticBlockEntity {
	public KineticSensorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.KINETIC_SENSOR, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		int power = KineticBlock.speedSignal(getSpeed());
		if (getCachedState().get(KineticSensorBlock.POWER) != power) {
			world.setBlockState(pos, getCachedState().with(KineticSensorBlock.POWER, power));
		}
	}
}
