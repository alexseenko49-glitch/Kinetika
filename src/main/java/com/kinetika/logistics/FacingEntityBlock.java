package com.kinetika.logistics;

import com.kinetika.block.SimpleEntityBlock;
import com.kinetika.kinetic.KineticBlock.EntityFactory;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemPlacementContext;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.EnumProperty;
import net.minecraft.state.property.Properties;
import net.minecraft.util.BlockMirror;
import net.minecraft.util.BlockRotation;
import net.minecraft.util.math.Direction;

/** Non-kinetic logistics block with a direction. */
public class FacingEntityBlock extends SimpleEntityBlock {
	public static final EnumProperty<Direction> FACING = Properties.FACING;
	private final boolean horizontal;

	public FacingEntityBlock(Settings settings, EntityFactory entityFactory, boolean horizontal) {
		super(settings, entityFactory);
		this.horizontal = horizontal;
		setDefaultState(getDefaultState().with(FACING, Direction.NORTH));
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		builder.add(FACING);
	}

	/** Extractors are stuck onto a container and point away from it; splitters run the way the player looks. */
	@Override
	public BlockState getPlacementState(ItemPlacementContext ctx) {
		return getDefaultState().with(FACING, horizontal ? ctx.getHorizontalPlayerFacing() : ctx.getSide());
	}

	@Override
	protected BlockState rotate(BlockState state, BlockRotation rotation) {
		return state.with(FACING, rotation.rotate(state.get(FACING)));
	}

	@Override
	protected BlockState mirror(BlockState state, BlockMirror mirror) {
		return state.rotate(mirror.getRotation(state.get(FACING)));
	}

	public boolean isHorizontalOnly() {
		return horizontal;
	}
}
