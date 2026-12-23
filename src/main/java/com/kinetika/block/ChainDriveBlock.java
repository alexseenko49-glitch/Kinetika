package com.kinetika.block;

import net.minecraft.block.BlockState;
import net.minecraft.util.math.Direction;

/** Shares its rotation with neighbouring chain drives on parallel shafts. */
public class ChainDriveBlock extends AxisBlock {
	public ChainDriveBlock(Settings settings, EntityFactory entityFactory) {
		super(settings, entityFactory);
	}

	@Override
	public float linkRatio(BlockState self, BlockState other, Direction dir) {
		return other.getBlock() instanceof ChainDriveBlock && other.get(AXIS) == self.get(AXIS) && dir.getAxis() != self.get(AXIS) ? 1 : 0;
	}
}
