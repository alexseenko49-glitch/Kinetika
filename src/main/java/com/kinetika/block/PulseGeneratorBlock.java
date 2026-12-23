package com.kinetika.block;

import net.minecraft.block.BlockState;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.BlockView;

/** Gives a full redstone signal while lit. */
public class PulseGeneratorBlock extends HorizontalBlockBase {
	public PulseGeneratorBlock(Settings settings) {
		super(settings, PulseGeneratorEntity::new);
	}

	@Override
	protected boolean emitsRedstonePower(BlockState state) {
		return true;
	}

	@Override
	protected int getWeakRedstonePower(BlockState state, BlockView world, BlockPos pos, Direction direction) {
		return state.get(LIT) ? 15 : 0;
	}
}
