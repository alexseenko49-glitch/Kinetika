package com.kinetika.generator;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.kinetic.NetworkStatus;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Stores up to 30 seconds of momentum that carries an overloaded network through peaks. */
public class FlywheelEntity extends KineticBlockEntity {
	private int energy;

	public FlywheelEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.FLYWHEEL, pos, state);
	}

	/** In ticks: half a minute, the steel wheel lasts two. */
	private int maxEnergy() {
		return getCachedState().isOf(com.kinetika.registry.KBlocks.STEEL_FLYWHEEL) ? 2400 : 600;
	}

	@Override
	public boolean hasReserveEnergy() {
		return energy > 0;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		int before = energy;
		if (getStatus() == NetworkStatus.RESERVE) {
			if (energy > 0 && --energy == 0) {
				markNetworkDirty();
			}
		} else if (getStatus() == NetworkStatus.OK && energy < maxEnergy()) {
			energy++;
		}
		if (energy != before && energy % 20 == 0) {
			sync();
		}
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
		lines.add(Text.translatable("hud.kinetika.reserve", energy * 100 / maxEnergy()).formatted(Formatting.GOLD));
	}
}
