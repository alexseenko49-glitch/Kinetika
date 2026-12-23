package com.kinetika.block;

import com.kinetika.kinetic.KineticSolver;
import net.minecraft.block.BlockState;
import net.minecraft.util.math.Direction;

/** Four bevel gears in one plane; {@code AXIS} is the closed axis. Opposite shafts turn in opposite directions. */
public class GearboxBlock extends AxisBlock {
	public GearboxBlock(Settings settings, EntityFactory entityFactory) {
		super(settings, entityFactory);
	}

	@Override
	public boolean hasShaft(BlockState state, Direction face) {
		return face.getAxis() != state.get(AXIS);
	}

	@Override
	public float faceFactor(BlockState state, Direction face) {
		Direction first = KineticSolver.perpendicular(state.get(AXIS))[0];
		int bevel = face.getAxis() == first.getAxis() ? 1 : -1;
		return bevel * face.getDirection().offset();
	}
}
