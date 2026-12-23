package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;

/** Jump on it to get to the next elevator above, sneak to get to the one below. */
public class ElevatorEntity extends KineticBlockEntity {
	public static final int RANGE = 48;
	private int cooldown;

	public ElevatorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.ELEVATOR, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (cooldown > 0) {
			cooldown--;
			return;
		}
		if (!isTurning()) {
			return;
		}
		for (ServerPlayerEntity player : world.getEntitiesByClass(ServerPlayerEntity.class, new Box(pos.up()).stretch(0, 0.3, 0).stretch(0, -0.1, 0), p -> !p.isSpectator())) {
			var keys = player.getPlayerInput();
			if (keys.jump() != keys.sneak() && ride(world, player, keys.jump() ? Direction.UP : Direction.DOWN)) {
				return;
			}
		}
	}

	/** Takes a rider to the next elevator in the shaft; false if there is none or no room above it. */
	public boolean ride(ServerWorld world, ServerPlayerEntity player, Direction way) {
		for (int i = 1; i <= RANGE; i++) {
			BlockPos at = pos.offset(way, i);
			if (world.getBlockEntity(at) instanceof ElevatorEntity stop) {
				if (!world.isSpaceEmpty(player, player.getDimensions(player.getPose()).getBoxAt(at.up().toBottomCenterPos()))) {
					return false;
				}
				player.requestTeleport(player.getX(), at.getY() + 1, player.getZ());
				player.fallDistance = 0;
				cooldown = 10;
				stop.cooldown = 10;
				world.spawnParticles(ParticleTypes.CLOUD, player.getX(), at.getY() + 1.1, player.getZ(), 8, 0.3, 0.05, 0.3, 0.02);
				world.playSound(null, at, SoundEvents.BLOCK_PISTON_EXTEND, SoundCategory.BLOCKS, 0.5f, way == Direction.UP ? 1.5f : 0.9f);
				return true;
			}
		}
		return false;
	}
}
