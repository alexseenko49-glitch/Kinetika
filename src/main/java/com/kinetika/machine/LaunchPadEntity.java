package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.Entity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

/** Throws everyone who steps on it straight up; landing after a launch does not hurt players. */
public class LaunchPadEntity extends KineticBlockEntity {
	private static final int LAUNCH_EVENT = 1;
	private int cooldown;

	public LaunchPadEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.LAUNCH_PAD, pos, state);
	}

	private Box plate() {
		return new Box(pos.getX(), pos.getY() + 0.4, pos.getZ(), pos.getX() + 1, pos.getY() + 1, pos.getZ() + 1);
	}

	private void launch(Entity entity) {
		entity.setVelocity(entity.getVelocity().x, 0.7 + Math.min(256, Math.abs(getSpeed())) / 128, entity.getVelocity().z);
		entity.velocityDirty = true;
		entity.fallDistance = 0;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (cooldown > 0) {
			cooldown--;
		}
		if (!isTurning() || cooldown > 0 || world.isReceivingRedstonePower(pos)) {
			return;
		}
		var riders = world.getOtherEntities(null, plate(), e -> e.isOnGround() && !e.isSneaking());
		if (riders.isEmpty()) {
			return;
		}
		cooldown = 10;
		for (Entity rider : riders) {
			if (rider instanceof PlayerEntity player) {
				player.currentExplosionImpactPos = player.getEntityPos().add(0, 0.5, 0);
				player.setIgnoreFallDamageFromCurrentExplosion(true);
			} else {
				launch(rider);
			}
		}
		world.addSyncedBlockEvent(pos, getCachedState().getBlock(), LAUNCH_EVENT, 0);
		world.playSound(null, pos, SoundEvents.ENTITY_BREEZE_JUMP, SoundCategory.BLOCKS, 0.5f, 1.2f);
	}

	/** Players simulate their own movement, so they are launched on their client. */
	@Override
	public boolean onSyncedBlockEvent(int type, int data) {
		if (type != LAUNCH_EVENT) {
			return false;
		}
		if (world.isClient()) {
			world.getOtherEntities(null, plate().expand(0.1), e -> e instanceof PlayerEntity p && p.isMainPlayer() && !p.isSneaking()).forEach(this::launch);
		}
		return true;
	}
}
