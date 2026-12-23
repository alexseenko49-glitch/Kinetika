package com.kinetika.block;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** One pulse per revolution: 60 RPM give one pulse a second. */
public class PulseGeneratorEntity extends KineticBlockEntity {
	private int clock;

	public PulseGeneratorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.PULSE_GENERATOR, pos, state);
	}

	private int period() {
		return Math.max(4, Math.round(1200 / Math.abs(getSpeed())));
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning()) {
			clock = 0;
			setLit(false);
			return;
		}
		clock = (clock + 1) % period();
		setLit(clock < Math.min(10, period() / 2));
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		if (isTurning()) {
			lines.add(Text.translatable("hud.kinetika.pulse", number(period() / 20f)).formatted(Formatting.RED));
		}
	}
}
