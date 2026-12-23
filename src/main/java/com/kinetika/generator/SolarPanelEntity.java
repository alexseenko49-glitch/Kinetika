package com.kinetika.generator;

import com.kinetika.block.SolarPanelBlock;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/**
 * Turns while the sun shines and saves a quarter of the day's work. At night it makes nothing new, but the savings keep
 * the shaft going at a quarter of the speed.
 */
public class SolarPanelEntity extends GeneratorEntity {
	/** Ticks of night the panel can bridge; as long as the day that fills it. */
	private static final int FULL_CHARGE = 12000;
	private static final int INTERVAL = 20;
	private int charge;

	public SolarPanelEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.SOLAR_PANEL, pos, state);
	}

	public int getCharge() {
		return charge;
	}

	private boolean hasSky(ServerWorld world) {
		return world.getDimension().hasSkyLight() && world.isSkyVisible(pos.up());
	}

	@Override
	protected void serverTick(ServerWorld world) {
		// neighbours of a field do not all wake up in the same tick
		if ((world.getTime() + pos.hashCode()) % INTERVAL != 0) {
			return;
		}
		float full = ((SolarPanelBlock) getCachedState().getBlock()).rpm;
		int before = charge;
		if (world.isDay() && hasSky(world)) {
			charge = Math.min(FULL_CHARGE, charge + INTERVAL);
			generate(world.isRaining() ? full / 2 : full);
		} else {
			generate(charge > 0 ? full / 4 : 0);
			charge = Math.max(0, charge - INTERVAL);
		}
		if (before / 600 != charge / 600) {
			sync();
		} else if (before != charge) {
			markDirty();
		}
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
		lines.add(Text.translatable("hud.kinetika.solar_charge", charge * 100 / FULL_CHARGE).formatted(charge > 0 ? Formatting.GRAY : Formatting.RED));
		if (getGeneratedSpeed() == 0) {
			lines.add(Text.translatable("hud.kinetika.needs_sun").formatted(Formatting.RED));
		}
	}
}
