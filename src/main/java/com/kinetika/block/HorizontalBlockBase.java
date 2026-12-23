package com.kinetika.block;

import com.kinetika.kinetic.KineticBlock;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemPlacementContext;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.BooleanProperty;
import net.minecraft.state.property.EnumProperty;
import net.minecraft.state.property.Properties;
import net.minecraft.util.BlockMirror;
import net.minecraft.util.BlockRotation;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;

/** Machine with a horizontal front and a shaft that passes from its left to its right side. */
public class HorizontalBlockBase extends KineticBlock {
	public static final EnumProperty<Direction> FACING = Properties.HORIZONTAL_FACING;
	public static final BooleanProperty LIT = Properties.LIT;
	private boolean away;

	public HorizontalBlockBase(Settings settings, EntityFactory entityFactory) {
		super(settings, entityFactory);
		setDefaultState(getDefaultState().with(FACING, Direction.NORTH).with(LIT, false));
	}

	/** Place it pointing away from the player. */
	public HorizontalBlockBase away() {
		away = true;
		return this;
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		builder.add(FACING, LIT);
	}

	@Override
	public BlockState getPlacementState(ItemPlacementContext ctx) {
		Direction look = ctx.getHorizontalPlayerFacing();
		return getDefaultState().with(FACING, away != ctx.shouldCancelInteraction() ? look : look.getOpposite());
	}

	@Override
	protected BlockState rotate(BlockState state, BlockRotation rotation) {
		return state.with(FACING, rotation.rotate(state.get(FACING)));
	}

	@Override
	protected BlockState mirror(BlockState state, BlockMirror mirror) {
		return state.rotate(mirror.getRotation(state.get(FACING)));
	}

	@Override
	public Axis getAxis(BlockState state) {
		return state.get(FACING).rotateYClockwise().getAxis();
	}

	@Override
	public boolean hasShaft(BlockState state, Direction face) {
		return face.getAxis() == getAxis(state);
	}
}
