package com.kinetika.logistics;

import com.kinetika.block.HorizontalBlockBase;
import net.minecraft.block.BlockState;
import net.minecraft.util.math.Direction;

/** One tile of belt. Rows of belts drive each other; the belt always runs the way it faces. */
public class ConveyorBlock extends HorizontalBlockBase {
	public final float speedFactor;

	public ConveyorBlock(Settings settings, float speedFactor) {
		super(settings, ConveyorEntity::new);
		this.speedFactor = speedFactor;
		shape(0, 0, 0, 16, 12, 16);
		away();
	}

	@Override
	public float linkRatio(BlockState self, BlockState other, Direction dir) {
		Direction facing = self.get(FACING);
		return dir.getAxis() == facing.getAxis() && other.getBlock() instanceof ConveyorBlock && other.get(FACING) == facing ? 1 : 0;
	}
}
