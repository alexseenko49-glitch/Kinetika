package com.kinetika.machine;

import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.CropBlock;
import net.minecraft.block.NetherWartBlock;
import net.minecraft.block.CocoaBlock;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.WorldEvents;

/** Reaps and replants ripe crops on a 7x7 field in front of it, one plant at a time. */
public class HarvesterEntity extends KineticBlockEntity {
	private static final int SIZE = 7;
	private int cursor;
	private float progress;

	public HarvesterEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.HARVESTER, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning()) {
			return;
		}
		progress += workRate();
		while (progress >= 2) {
			progress -= 2;
			cursor = (cursor + 1) % (SIZE * SIZE);
			Direction facing = getCachedState().get(HorizontalBlockBase.FACING);
			BlockPos column = pos.offset(facing, 1 + cursor / SIZE).offset(facing.rotateYClockwise(), cursor % SIZE - SIZE / 2);
			for (int dy = -1; dy <= 1; dy++) {
				if (reap(world, column.up(dy), facing)) {
					progress = Math.min(progress, 0) - 4;
					break;
				}
			}
		}
	}

	private boolean reap(ServerWorld world, BlockPos crop, Direction facing) {
		BlockState state = world.getBlockState(crop);
		BlockState replanted;
		if (state.getBlock() instanceof CropBlock block && block.isMature(state)) {
			replanted = block.withAge(0);
		} else if (state.isOf(Blocks.NETHER_WART) && state.get(NetherWartBlock.AGE) == NetherWartBlock.MAX_AGE) {
			replanted = state.with(NetherWartBlock.AGE, 0);
		} else if (state.isOf(Blocks.COCOA) && state.get(CocoaBlock.AGE) == CocoaBlock.MAX_AGE) {
			replanted = state.with(CocoaBlock.AGE, 0);
		} else if ((state.isOf(Blocks.SUGAR_CANE) || state.isOf(Blocks.CACTUS)) && world.getBlockState(crop.down()).isOf(state.getBlock())
			|| state.isOf(Blocks.PUMPKIN) || state.isOf(Blocks.MELON)) {
			replanted = Blocks.AIR.getDefaultState();
		} else {
			return false;
		}
		boolean seedPaid = replanted.isAir();
		ItemStack seed = replanted.isAir() ? ItemStack.EMPTY : state.getPickStack(world, crop, false);
		for (ItemStack drop : Block.getDroppedStacks(state, world, crop, null)) {
			if (!seedPaid && drop.isOf(seed.getItem())) {
				drop.decrement(1);
				seedPaid = true;
			}
			if (!drop.isEmpty()) {
				ItemTransfer.collect(world, pos, facing, crop, drop);
			}
		}
		world.syncWorldEvent(WorldEvents.BLOCK_BROKEN, crop, Block.getRawIdFromState(state));
		world.setBlockState(crop, replanted);
		return true;
	}
}
