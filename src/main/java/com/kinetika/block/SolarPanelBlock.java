package com.kinetika.block;

import com.kinetika.generator.SolarPanelEntity;
import net.minecraft.block.BlockState;
import net.minecraft.util.math.Direction;

/** Shaft from below. Panels side by side turn together, so a whole field needs a single shaft. */
public class SolarPanelBlock extends VerticalBlockBase {
	public final float rpm;

	public SolarPanelBlock(Settings settings, float rpm) {
		super(settings, SolarPanelEntity::new);
		this.rpm = rpm;
		shape(0, 0, 0, 16, 12, 16);
	}

	@Override
	public float linkRatio(BlockState self, BlockState other, Direction dir) {
		return dir.getAxis().isHorizontal() && other.getBlock() instanceof SolarPanelBlock ? 1 : 0;
	}
}
