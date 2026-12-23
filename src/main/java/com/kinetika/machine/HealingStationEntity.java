package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.passive.PassiveEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

/** Heals players and animals within five blocks by half a heart per pulse. */
public class HealingStationEntity extends KineticBlockEntity {
	private static final int TIME = 40;
	private float progress;

	public HealingStationEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.HEALING_STATION, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		setLit(isTurning());
		if (!isTurning() || (progress += workRate()) < TIME) {
			return;
		}
		progress = 0;
		var hurt = world.getEntitiesByClass(LivingEntity.class, new Box(pos).expand(5, 3, 5),
			e -> (e instanceof PlayerEntity || e instanceof PassiveEntity) && e.isAlive() && e.getHealth() < e.getMaxHealth());
		for (LivingEntity patient : hurt) {
			patient.heal(1);
			world.spawnParticles(ParticleTypes.HEART, patient.getX(), patient.getBodyY(1), patient.getZ(), 1, 0.2, 0.1, 0.2, 0);
		}
		if (!hurt.isEmpty()) {
			world.playSound(null, pos, SoundEvents.BLOCK_BEACON_AMBIENT, SoundCategory.BLOCKS, 0.5f, 1.8f);
		}
	}
}
