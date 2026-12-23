package com.kinetika.machine;

import com.kinetika.Kinetika;
import com.kinetika.block.FacingBlockBase;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.damage.DamageSource;
import net.minecraft.entity.damage.DamageType;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

/** Hurts everything alive in a 3x3 area in front of the rotor. */
public class BladeRotorEntity extends KineticBlockEntity {
	public static final RegistryKey<DamageType> BLADES = RegistryKey.of(RegistryKeys.DAMAGE_TYPE, Kinetika.id("blades"));

	public BladeRotorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.BLADE_ROTOR, pos, state);
	}

	public static DamageSource source(ServerWorld world) {
		return world.getDamageSources().create(BLADES);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning() || world.getTime() % 10 != 0) {
			return;
		}
		var facing = getCachedState().get(FacingBlockBase.FACING);
		Box area = new Box(pos.offset(facing));
		area = switch (facing.getAxis()) {
			case X -> area.expand(0, 1, 1);
			case Y -> area.expand(1, 0, 1);
			case Z -> area.expand(1, 1, 0);
		};
		boolean hit = false;
		for (LivingEntity entity : world.getEntitiesByClass(LivingEntity.class, area, LivingEntity::isAlive)) {
			hit |= entity.damage(world, source(world), 2 + 4 * workRate());
		}
		if (hit) {
			world.playSound(null, pos, SoundEvents.ENTITY_PLAYER_ATTACK_SWEEP, SoundCategory.BLOCKS, 0.4f, 0.9f);
		}
	}
}
