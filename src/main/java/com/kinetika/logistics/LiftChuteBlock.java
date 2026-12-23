package com.kinetika.logistics;

import com.kinetika.block.HorizontalBlockBase;
import net.minecraft.block.BlockState;
import net.minecraft.util.math.Direction;

/** Shaft from the left or right; chutes on top of each other pass rotation on. */
public class LiftChuteBlock extends HorizontalBlockBase {
	public LiftChuteBlock(Settings settings) {
		super(settings, LiftChuteEntity::new);
	}

	@Override
	public boolean hasShaft(BlockState state, Direction face) {
		return face.getAxis().isVertical() || super.hasShaft(state, face);
	}
}
