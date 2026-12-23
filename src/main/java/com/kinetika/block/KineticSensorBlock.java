package com.kinetika.block;

import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.IntProperty;
import net.minecraft.state.property.Properties;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.BlockView;

/** Emits a redstone signal proportional to the speed of the shaft. */
public class KineticSensorBlock extends AxisBlock {
	public static final IntProperty POWER = Properties.POWER;

	public KineticSensorBlock(Settings settings, EntityFactory entityFactory) {
		super(settings, entityFactory);
		setDefaultState(getDefaultState().with(POWER, 0));
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		super.appendProperties(builder);
		builder.add(POWER);
	}

	@Override
	protected boolean emitsRedstonePower(BlockState state) {
		return true;
	}

	@Override
	protected int getWeakRedstonePower(BlockState state, BlockView world, BlockPos pos, Direction direction) {
		return state.get(POWER);
	}
}
