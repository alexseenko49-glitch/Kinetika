package com.kinetika.machine;

import com.kinetika.fluid.FluidHolder;
import com.kinetika.fluid.MachineTank;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.CropBlock;
import net.minecraft.block.FarmlandBlock;
import net.minecraft.entity.LivingEntity;
import net.minecraft.fluid.Fluids;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

import java.util.List;

/** Spends water to soak farmland, speed up plants and put out fires within four blocks. */
public class SprinklerEntity extends KineticBlockEntity implements FluidHolder {
	private static final int RADIUS = 4;
	private static final long WATER_PER_TICK = FluidConstants.BUCKET / 1000;
	private final MachineTank tank = new MachineTank(4, this::sync, v -> v.isOf(Fluids.WATER));

	public SprinklerEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.SPRINKLER, pos, state);
	}

	@Override
	public MachineTank tank() {
		return tank;
	}

	public boolean isSpraying() {
		return isTurning() && tank.amount >= WATER_PER_TICK;
	}

	@Override
	protected void clientTick() {
		if (isSpraying()) {
			var random = world.getRandom();
			for (int i = 0; i < 4; i++) {
				double angle = random.nextDouble() * Math.PI * 2;
				world.addParticleClient(ParticleTypes.SPLASH, pos.getX() + 0.5 + Math.cos(angle) * 0.4, pos.getY() + 0.9, pos.getZ() + 0.5 + Math.sin(angle) * 0.4,
					Math.cos(angle) * 0.4, 0.15, Math.sin(angle) * 0.4);
			}
		}
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isSpraying()) {
			return;
		}
		tank.drainInternal(WATER_PER_TICK);
		int tries = Math.max(1, Math.round(workRate() * 2));
		for (int i = 0; i < tries; i++) {
			BlockPos target = pos.add(world.getRandom().nextBetween(-RADIUS, RADIUS), world.getRandom().nextBetween(-2, 1), world.getRandom().nextBetween(-RADIUS, RADIUS));
			BlockState state = world.getBlockState(target);
			if (state.isIn(BlockTags.FIRE)) {
				world.removeBlock(target, false);
			} else if (state.isOf(Blocks.FARMLAND)) {
				if (state.get(FarmlandBlock.MOISTURE) < FarmlandBlock.MAX_MOISTURE) {
					world.setBlockState(target, state.with(FarmlandBlock.MOISTURE, FarmlandBlock.MAX_MOISTURE));
				}
			} else {
				grow(world, target, state);
			}
		}
		if (world.getTime() % 20 == 0) {
			for (LivingEntity entity : world.getEntitiesByClass(LivingEntity.class, new Box(pos).expand(RADIUS), LivingEntity::isOnFire)) {
				entity.extinguish();
			}
		}
	}

	/** One extra random tick for a plant; anything else is left alone. */
	static void grow(ServerWorld world, BlockPos target, BlockState state) {
		if (state.hasRandomTicks() && (state.getBlock() instanceof CropBlock || state.isIn(BlockTags.SAPLINGS)
			|| state.isOf(Blocks.SUGAR_CANE) || state.isOf(Blocks.MELON_STEM) || state.isOf(Blocks.PUMPKIN_STEM) || state.isOf(Blocks.SWEET_BERRY_BUSH))) {
			state.randomTick(world, target, world.getRandom());
			world.spawnParticles(ParticleTypes.HAPPY_VILLAGER, target.getX() + 0.5, target.getY() + 0.4, target.getZ() + 0.5, 1, 0.2, 0.2, 0.2, 0);
		}
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		tank.read(view);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		tank.write(view);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(tank.describe());
	}
}
