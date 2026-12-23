package com.kinetika.block;

import com.kinetika.kinetic.CogType;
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

/** Block with a front in any of six directions. */
public class FacingBlockBase extends KineticBlock {
	public enum Shafts {
		/** One shaft at the back; the front is the working end. */
		BACK,
		/** Generator: the shaft comes out of the front. */
		FRONT,
		/** Shaft runs through from back to front. */
		THROUGH,
		/** Driven by a gear ring around the block. */
		COG,
		ALL
	}

	public enum Placement {
		/** Points away from the player (tools). */
		AWAY,
		/** Points at the player. */
		TOWARDS,
		/** Sticks out of the clicked face. */
		CLICKED_FACE
	}

	public static final EnumProperty<Direction> FACING = Properties.FACING;
	public static final BooleanProperty LIT = Properties.LIT;
	private final Shafts shafts;
	private final Placement placement;
	/** Speed of the front shaft relative to the back shaft. */
	private float frontFactor = 1;

	public FacingBlockBase(Settings settings, EntityFactory entityFactory, Shafts shafts, Placement placement) {
		super(settings, entityFactory);
		this.shafts = shafts;
		this.placement = placement;
		setDefaultState(getDefaultState().with(FACING, Direction.NORTH).with(LIT, false));
	}

	public FacingBlockBase frontFactor(float factor) {
		frontFactor = factor;
		return this;
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		builder.add(FACING, LIT);
	}

	@Override
	public BlockState getPlacementState(ItemPlacementContext ctx) {
		Direction look = ctx.getPlayerLookDirection();
		Direction facing = switch (placement) {
			case AWAY -> look;
			case TOWARDS -> look.getOpposite();
			case CLICKED_FACE -> ctx.getSide();
		};
		if (placement != Placement.CLICKED_FACE && ctx.shouldCancelInteraction()) {
			facing = facing.getOpposite();
		}
		return getDefaultState().with(FACING, facing);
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
		return state.get(FACING).getAxis();
	}

	@Override
	public Direction getPartDirection(BlockState state) {
		return state.get(FACING);
	}

	@Override
	public CogType getCog(BlockState state) {
		return shafts == Shafts.COG ? CogType.SMALL : CogType.NONE;
	}

	@Override
	public boolean hasShaft(BlockState state, Direction face) {
		Direction facing = state.get(FACING);
		return switch (shafts) {
			case BACK -> face == facing.getOpposite();
			case FRONT -> face == facing;
			case THROUGH -> face.getAxis() == facing.getAxis();
			case COG -> false;
			case ALL -> true;
		};
	}

	@Override
	public float faceFactor(BlockState state, Direction face) {
		return face == state.get(FACING) ? frontFactor : 1;
	}
}
