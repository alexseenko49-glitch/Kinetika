package com.kinetika.fluid;

import net.fabricmc.fabric.api.transfer.v1.fluid.FluidStorage;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.ConnectingBlock;
import net.minecraft.block.ShapeContext;
import net.minecraft.item.ItemPlacementContext;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.BooleanProperty;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.random.Random;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.util.shape.VoxelShapes;
import net.minecraft.world.BlockView;
import net.minecraft.world.World;
import net.minecraft.world.WorldView;
import net.minecraft.world.tick.ScheduledTickView;

import java.util.Map;

/** Passive pipe. It stores nothing: pumps search through connected pipes and move fluid directly. */
public class PipeBlock extends Block {
	public static final Map<Direction, BooleanProperty> SIDES = ConnectingBlock.FACING_PROPERTIES;
	private static final VoxelShape CORE = Block.createCuboidShape(4, 4, 4, 12, 12, 12);
	private static final Map<Direction, VoxelShape> ARMS = Map.of(
		Direction.DOWN, Block.createCuboidShape(4, 0, 4, 12, 4, 12), Direction.UP, Block.createCuboidShape(4, 12, 4, 12, 16, 12),
		Direction.NORTH, Block.createCuboidShape(4, 4, 0, 12, 12, 4), Direction.SOUTH, Block.createCuboidShape(4, 4, 12, 12, 12, 16),
		Direction.WEST, Block.createCuboidShape(0, 4, 4, 4, 12, 12), Direction.EAST, Block.createCuboidShape(12, 4, 4, 16, 12, 12));

	public PipeBlock(Settings settings) {
		super(settings);
		BlockState state = getDefaultState();
		for (BooleanProperty side : SIDES.values()) {
			state = state.with(side, false);
		}
		setDefaultState(state);
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		SIDES.values().forEach(builder::add);
	}

	private static boolean connects(WorldView view, BlockPos neighborPos, BlockState neighbor, Direction towards) {
		if (neighbor.getBlock() instanceof PipeBlock) {
			return true;
		}
		if (neighbor.getBlock() instanceof PumpBlock) {
			return neighbor.get(PumpBlock.FACING).getAxis() == towards.getAxis();
		}
		return view instanceof World world && FluidStorage.SIDED.find(world, neighborPos, towards.getOpposite()) != null;
	}

	private static BlockState withConnections(BlockState state, WorldView world, BlockPos pos) {
		for (Direction dir : Direction.values()) {
			BlockPos p = pos.offset(dir);
			state = state.with(SIDES.get(dir), connects(world, p, world.getBlockState(p), dir));
		}
		return state;
	}

	@Override
	public BlockState getPlacementState(ItemPlacementContext ctx) {
		return withConnections(getDefaultState(), ctx.getWorld(), ctx.getBlockPos());
	}

	@Override
	protected BlockState getStateForNeighborUpdate(BlockState state, WorldView world, ScheduledTickView tickView, BlockPos pos, Direction direction,
		BlockPos neighborPos, BlockState neighborState, Random random) {
		return state.with(SIDES.get(direction), connects(world, neighborPos, neighborState, direction));
	}

	@Override
	protected VoxelShape getOutlineShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		VoxelShape shape = CORE;
		for (var side : SIDES.entrySet()) {
			if (state.get(side.getValue())) {
				shape = VoxelShapes.union(shape, ARMS.get(side.getKey()));
			}
		}
		return shape;
	}
}
