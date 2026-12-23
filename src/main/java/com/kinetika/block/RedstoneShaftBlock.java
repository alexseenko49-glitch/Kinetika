package com.kinetika.block;

import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemPlacementContext;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.BooleanProperty;
import net.minecraft.state.property.Properties;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.World;
import net.minecraft.world.block.WireOrientation;

/** Clutch (a signal disconnects it) or reverser (a signal flips one end). */
public class RedstoneShaftBlock extends AxisBlock {
	public static final BooleanProperty POWERED = Properties.POWERED;
	private final boolean reverser;
	/** The shaft is joined while the signal has this value. */
	private boolean joinedWhenPowered;

	public RedstoneShaftBlock(Settings settings, EntityFactory entityFactory, boolean reverser) {
		super(settings, entityFactory);
		this.reverser = reverser;
		setDefaultState(getDefaultState().with(POWERED, false));
	}

	/** A clutch that needs a signal to pass rotation on. */
	public RedstoneShaftBlock inverted() {
		joinedWhenPowered = true;
		return this;
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		super.appendProperties(builder);
		builder.add(POWERED);
	}

	@Override
	public BlockState getPlacementState(ItemPlacementContext ctx) {
		return super.getPlacementState(ctx).with(POWERED, ctx.getWorld().isReceivingRedstonePower(ctx.getBlockPos()));
	}

	@Override
	protected void neighborUpdate(BlockState state, World world, BlockPos pos, Block source, WireOrientation orientation, boolean notify) {
		boolean powered = world.isReceivingRedstonePower(pos);
		if (!world.isClient() && powered != state.get(POWERED)) {
			world.setBlockState(pos, state.with(POWERED, powered));
		}
	}

	@Override
	public boolean hasShaft(BlockState state, Direction face) {
		return super.hasShaft(state, face) && (reverser || state.get(POWERED) == joinedWhenPowered);
	}

	@Override
	public float faceFactor(BlockState state, Direction face) {
		return reverser && state.get(POWERED) && face.getDirection() == Direction.AxisDirection.NEGATIVE ? -1 : 1;
	}
}
