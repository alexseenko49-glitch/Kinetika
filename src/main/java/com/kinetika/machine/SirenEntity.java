package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.mob.Monster;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

/** Howls and flashes when a monster comes close or a redstone signal arrives. */
public class SirenEntity extends KineticBlockEntity {
	private static final int RADIUS = 12;
	private boolean alarm;

	public SirenEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.SIREN, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (world.getTime() % 10 != 0) {
			return;
		}
		if (world.getTime() % 20 == 0) {
			alarm = isTurning() && (world.isReceivingRedstonePower(pos)
				|| !world.getEntitiesByClass(LivingEntity.class, new Box(pos).expand(RADIUS, 5, RADIUS), e -> e instanceof Monster && e.isAlive()).isEmpty());
		}
		boolean high = world.getTime() % 20 == 0;
		setLit(alarm && high);
		if (alarm) {
			world.playSound(null, pos, SoundEvents.BLOCK_NOTE_BLOCK_BIT.value(), SoundCategory.BLOCKS, 2, high ? 1.4f : 1.05f);
		}
	}
}
