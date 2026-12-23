package com.kinetika.generator;

import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Battery for rotation: winds itself up from the shaft, and turns the shaft while it gets a redstone signal. */
public class SpringAccumulatorEntity extends GeneratorEntity {
	private static final float SPEED = 64;
	/** Three minutes at full output, in load units times ticks. */
	private static final int MAX = 64 * 24 * 20 * 180;
	private int energy;
	private boolean charging = true;

	public SpringAccumulatorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.SPRING_ACCUMULATOR, pos, state);
	}

	@Override
	public float getStressImpact() {
		return charging ? super.getStressImpact() : 0;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		boolean release = world.isReceivingRedstonePower(pos);
		boolean nowCharging = !release && energy < MAX;
		if (nowCharging != charging) {
			charging = nowCharging;
			markNetworkDirty();
		}
		int before = energy;
		if (release) {
			energy = Math.max(0, energy - (int) (SPEED * getCapacityPerRpm()));
		} else if (isTurning()) {
			energy = Math.min(MAX, energy + (int) (Math.abs(getSpeed()) * super.getStressImpact()));
		}
		if (before != energy && (world.getTime() % 20 == 0 || energy == 0)) {
			sync();
		}
		setLit(release && energy > 0);
		generate(release && energy > 0 ? SPEED : 0);
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		energy = view.getInt("Energy", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putInt("Energy", energy);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(Text.translatable("hud.kinetika.reserve", (int) (energy * 100L / MAX)).formatted(Formatting.GOLD));
	}
}
