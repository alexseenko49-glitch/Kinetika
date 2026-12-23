package com.kinetika.block;

import com.kinetika.kinetic.CogType;
import com.kinetika.kinetic.KineticBlock;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.ShapeContext;
import net.minecraft.item.ItemPlacementContext;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.EnumProperty;
import net.minecraft.state.property.Properties;
import net.minecraft.util.BlockRotation;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.world.BlockView;

/** Transmission part on a shaft that runs straight through the block. */
public class AxisBlock extends KineticBlock {
	public static final EnumProperty<Axis> AXIS = Properties.AXIS;
	private CogType cog = CogType.NONE;
	private VoxelShape[] axisShapes;

	public AxisBlock(Settings settings, EntityFactory entityFactory) {
		super(settings, entityFactory);
		setDefaultState(getDefaultState().with(AXIS, Axis.Y));
	}

	public AxisBlock cog(CogType type) {
		cog = type;
		return this;
	}

	/** Round-ish part: {@code radius} around the axis, {@code half} thickness along it. */
	public AxisBlock disc(double radius, double half) {
		double a = 8 - radius, b = 8 + radius, c = 8 - half, d = 8 + half;
		axisShapes = new VoxelShape[]{
			Block.createCuboidShape(c, a, a, d, b, b), Block.createCuboidShape(a, c, a, b, d, b), Block.createCuboidShape(a, a, c, b, b, d)};
		return this;
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		builder.add(AXIS);
	}

	@Override
	public BlockState getPlacementState(ItemPlacementContext ctx) {
		// line up with a cog of the clicked block, so gear trains can be built without turning around
		BlockState clicked = ctx.getWorld().getBlockState(ctx.getBlockPos().offset(ctx.getSide().getOpposite()));
		if (cog != CogType.NONE && !ctx.shouldCancelInteraction() && clicked.getBlock() instanceof AxisBlock other
			&& other.cog != CogType.NONE && clicked.get(AXIS) != ctx.getSide().getAxis()) {
			return getDefaultState().with(AXIS, clicked.get(AXIS));
		}
		return getDefaultState().with(AXIS, ctx.getSide().getAxis());
	}

	@Override
	protected BlockState rotate(BlockState state, BlockRotation rotation) {
		Direction turned = rotation.rotate(Direction.from(state.get(AXIS), Direction.AxisDirection.POSITIVE));
		return state.with(AXIS, turned.getAxis());
	}

	@Override
	public Axis getAxis(BlockState state) {
		return state.get(AXIS);
	}

	@Override
	public CogType getCog(BlockState state) {
		return cog;
	}

	@Override
	public boolean hasShaft(BlockState state, Direction face) {
		return face.getAxis() == state.get(AXIS);
	}

	@Override
	protected VoxelShape getOutlineShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		return axisShapes != null ? axisShapes[state.get(AXIS).ordinal()] : super.getOutlineShape(state, world, pos, context);
	}
}
