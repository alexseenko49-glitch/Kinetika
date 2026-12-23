package com.kinetika.block;

import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.ShapeContext;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.world.BlockView;

/** Plain block that is not a full cube. */
public class ShapedBlock extends Block {
	private final VoxelShape shape;

	public ShapedBlock(Settings settings, double x0, double y0, double z0, double x1, double y1, double z1) {
		super(settings);
		shape = createCuboidShape(x0, y0, z0, x1, y1, z1);
	}

	@Override
	protected VoxelShape getOutlineShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		return shape;
	}
}
