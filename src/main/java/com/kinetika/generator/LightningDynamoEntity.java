package com.kinetika.generator;

import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.block.LightningRodBlock;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Catches a strike on the lightning rod above it and spends it at 256 RPM. */
public class LightningDynamoEntity extends GeneratorEntity {
	private static final int STRIKE = 20 * 120;
	private static final int MAX = STRIKE * 5;
	private int charge;
	private boolean struck;

	public LightningDynamoEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.LIGHTNING_DYNAMO, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		BlockState rod = world.getBlockState(pos.up());
		boolean strike = rod.getBlock() instanceof LightningRodBlock && rod.get(LightningRodBlock.POWERED);
		if (strike && !struck) {
			charge = Math.min(MAX, charge + STRIKE);
			world.playSound(null, pos, SoundEvents.BLOCK_BEACON_ACTIVATE, SoundCategory.BLOCKS, 1, 1.6f);
			sync();
		}
		struck = strike;
		boolean running = charge > 0 && !world.isReceivingRedstonePower(pos);
		if (running) {
			if (--charge % 20 == 0) {
				world.spawnParticles(ParticleTypes.ELECTRIC_SPARK, pos.getX() + 0.5, pos.getY() + 1, pos.getZ() + 0.5, 6, 0.4, 0.1, 0.4, 0.05);
				sync();
			}
		}
		setLit(running);
		generate(running ? 256 : 0);
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		charge = view.getInt("Charge", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putInt("Charge", charge);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(charge > 0 ? Text.translatable("hud.kinetika.time_left", charge / 1200, charge / 20 % 60).formatted(Formatting.GOLD)
			: Text.translatable("hud.kinetika.needs_lightning").formatted(Formatting.RED));
	}
}
