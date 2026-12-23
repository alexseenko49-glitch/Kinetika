package com.kinetika.logistics;

import com.kinetika.block.HorizontalBlockBase;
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
import net.minecraft.util.math.Direction;

/** Spring plate that throws whatever stands on it forwards; more speed throws further. */
public class EjectorEntity extends KineticBlockEntity {
	private static final int LAUNCH_EVENT = 1;
	private int cooldown;
	/** Client: ticks since the plate popped up. */
	public int animation = 100;

	public EjectorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.EJECTOR, pos, state);
	}

	private Box plate() {
		return new Box(pos.getX(), pos.getY() + 0.8, pos.getZ(), pos.getX() + 1, pos.getY() + 1.3, pos.getZ() + 1);
	}

	private void launch(Entity entity) {
		Direction facing = getCachedState().get(HorizontalBlockBase.FACING);
		double power = 0.35 + Math.min(1.2, Math.abs(getSpeed()) / 160);
		entity.setVelocity(facing.getOffsetX() * power, 0.3 + power * 0.45, facing.getOffsetZ() * power);
		entity.velocityDirty = true;
		entity.fallDistance = 0;
	}

	@Override
	protected void clientTick() {
		animation++;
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
		riders.stream().filter(e -> !(e instanceof PlayerEntity)).forEach(this::launch);
		world.addSyncedBlockEvent(pos, getCachedState().getBlock(), LAUNCH_EVENT, 0);
		world.playSound(null, pos, SoundEvents.BLOCK_PISTON_EXTEND, SoundCategory.BLOCKS, 0.4f, 1.3f);
	}

	/** Players simulate their own movement, so they are launched on their client. */
	@Override
	public boolean onSyncedBlockEvent(int type, int data) {
		if (type != LAUNCH_EVENT) {
			return false;
		}
		if (world.isClient()) {
			animation = 0;
			world.getOtherEntities(null, plate().expand(0.1), e -> e instanceof PlayerEntity p && p.isMainPlayer() && !p.isSneaking()).forEach(this::launch);
		}
		return true;
	}
}
