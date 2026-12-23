package com.kinetika.logistics;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemStack;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

/** Deals incoming items out evenly to the front, left and right. */
public class SplitterEntity extends DepotEntity {
	private int next;

	public SplitterEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.SPLITTER, pos, state, 1, 0);
	}

	@Override
	public void tick() {
		if (!world.isClient() && world.getTime() % 4 == 0 && !getStack(0).isEmpty()) {
			Direction front = getCachedState().get(FacingEntityBlock.FACING);
			Direction[] outlets = {front, front.rotateYClockwise(), front.rotateYCounterclockwise()};
			for (int i = 0; i < 3; i++) {
				Direction dir = outlets[(next + i) % 3];
				if (ItemTransfer.eject(world, pos, dir, getStack(0).copyWithCount(1)).isEmpty()) {
					getStack(0).decrement(1);
					next = (next + i + 1) % 3;
					inventoryChanged();
					break;
				}
			}
		}
		super.tick();
	}

	@Override
	public boolean canExtract(int slot, ItemStack stack, Direction side) {
		return false;
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		next = Math.floorMod(view.getInt("Next", 0), 3);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putInt("Next", next);
	}
}
