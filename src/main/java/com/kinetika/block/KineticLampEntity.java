package com.kinetika.block;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;

public class KineticLampEntity extends KineticBlockEntity {
	public KineticLampEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.KINETIC_LAMP, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		setLit(isTurning());
	}
}
