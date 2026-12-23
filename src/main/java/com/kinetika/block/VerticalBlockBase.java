package com.kinetika.block;

import com.kinetika.kinetic.KineticBlock;
import net.minecraft.block.BlockState;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;

/** Machine driven by a vertical shaft from below. */
public class VerticalBlockBase extends KineticBlock {
	public VerticalBlockBase(Settings settings, EntityFactory entityFactory) {
		super(settings, entityFactory);
	}

	@Override
	public Axis getAxis(BlockState state) {
		return Axis.Y;
	}

	@Override
	public boolean hasShaft(BlockState state, Direction face) {
		return face == Direction.DOWN;
	}
}
