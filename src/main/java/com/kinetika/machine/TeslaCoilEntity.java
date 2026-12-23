package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.mob.Monster;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Vec3d;

import java.util.Comparator;

/** Strikes the nearest monster in sight with an arc. Redstone switches it off. */
public class TeslaCoilEntity extends KineticBlockEntity {
	private static final int TIME = 40;
	private static final double RADIUS = 7;
	private float progress;

	public TeslaCoilEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.TESLA_COIL, pos, state);
	}

	@Override
	protected void clientTick() {
		var random = world.getRandom();
		if (isTurning() && random.nextInt(6) == 0) {
			world.addParticleClient(ParticleTypes.ELECTRIC_SPARK, pos.getX() + 0.5, pos.getY() + 1, pos.getZ() + 0.5,
				random.nextGaussian(), random.nextDouble(), random.nextGaussian());
		}
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning() || world.isReceivingRedstonePower(pos) || (progress += workRate()) < TIME) {
			return;
		}
		Vec3d top = Vec3d.ofCenter(pos).add(0, 0.55, 0);
		var victim = world.getEntitiesByClass(LivingEntity.class, new Box(pos).expand(RADIUS), e -> e instanceof Monster && e.isAlive()).stream()
			.min(Comparator.comparingDouble(e -> e.squaredDistanceTo(top)));
		if (victim.isEmpty()) {
			return;
		}
		progress = 0;
		LivingEntity target = victim.get();
		target.damage(world, world.getDamageSources().lightningBolt(), 5 + workRate());
		Vec3d way = target.getEyePos().subtract(top);
		int steps = (int) (way.length() * 5);
		for (int i = 0; i <= steps; i++) {
			Vec3d at = top.add(way.multiply((double) i / steps));
			world.spawnParticles(ParticleTypes.ELECTRIC_SPARK, at.x, at.y, at.z, 1, 0.08, 0.08, 0.08, 0);
		}
		world.playSound(null, pos, SoundEvents.ENTITY_LIGHTNING_BOLT_IMPACT, SoundCategory.BLOCKS, 0.25f, 1.8f);
	}
}
