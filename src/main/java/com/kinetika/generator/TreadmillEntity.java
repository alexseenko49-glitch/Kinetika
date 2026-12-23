package com.kinetika.generator;

import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Vec3d;

/** Turns while somebody runs on it: a player who holds a walking key, or an animal, which stays on the belt. */
public class TreadmillEntity extends GeneratorEntity {
	public TreadmillEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.TREADMILL, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		float speed = 0;
		for (LivingEntity runner : world.getEntitiesByClass(LivingEntity.class, new Box(pos.up()).contract(0.05, 0, 0.05).stretch(0, -0.3, 0), LivingEntity::isOnGround)) {
			if (runner instanceof ServerPlayerEntity player) {
				var keys = player.getPlayerInput();
				if (keys.forward() || keys.backward() || keys.left() || keys.right()) {
					speed = Math.max(speed, player.isSprinting() ? 64 : 32);
					player.addExhaustion(player.isSprinting() ? 0.02f : 0.005f);
				}
			} else if (runner instanceof MobEntity mob && !mob.isLeashed()) {
				speed = Math.max(speed, 32);
				mob.getNavigation().stop();
				Vec3d back = Vec3d.ofBottomCenter(pos).subtract(mob.getEntityPos());
				mob.setVelocity(back.x * 0.3, mob.getVelocity().y, back.z * 0.3);
			}
		}
		if (speed > 0 && world.getTime() % 8 == 0) {
			world.playSound(null, pos, SoundEvents.BLOCK_WOOL_STEP, SoundCategory.BLOCKS, 0.4f, 1.2f);
		}
		setLit(speed > 0);
		generate(speed);
	}
}
