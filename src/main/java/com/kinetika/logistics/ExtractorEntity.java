package com.kinetika.logistics;

import com.kinetika.item.ItemFilterItem;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import com.kinetika.util.SyncedBlockEntity;
import com.kinetika.util.UsableBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.HopperBlockEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.ItemStack;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

/** The fast extractor moves whole stacks four times as often. Takes items from the container behind it and sends them out of the front. Redstone stops it. */
public class ExtractorEntity extends SyncedBlockEntity implements UsableBlockEntity {
	private ItemStack filter = ItemStack.EMPTY;

	public ExtractorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.EXTRACTOR, pos, state);
	}

	@Override
	public void tick() {
		boolean fast = getCachedState().isOf(com.kinetika.registry.KBlocks.FAST_EXTRACTOR);
		if (!world.isClient() && (world.getTime() + pos.asLong()) % (fast ? 2 : 8) == 0 && !world.isReceivingRedstonePower(pos)) {
			Direction facing = getCachedState().get(FacingEntityBlock.FACING);
			Inventory source = HopperBlockEntity.getInventoryAt(world, pos.offset(facing.getOpposite()));
			if (source != null) {
				ItemStack taken = ItemTransfer.extract(source, facing, s -> ItemFilterItem.matches(filter, s), fast ? 64 : 16);
				if (!taken.isEmpty()) {
					ItemStack rest = ItemTransfer.eject(world, pos, facing, taken);
					giveBack(source, rest);
				}
			}
		}
		super.tick();
	}

	/** Undoes the part of an extraction that couldn't be delivered. */
	private static void giveBack(Inventory source, ItemStack rest) {
		for (int pass = 0; pass < 2 && !rest.isEmpty(); pass++) {
			for (int slot = 0; slot < source.size() && !rest.isEmpty(); slot++) {
				ItemStack there = source.getStack(slot);
				if (pass == 0 && !there.isEmpty() && ItemStack.areItemsAndComponentsEqual(there, rest)) {
					int moved = Math.min(rest.getCount(), there.getMaxCount() - there.getCount());
					there.increment(moved);
					rest.decrement(moved);
				} else if (pass == 1 && there.isEmpty()) {
					source.setStack(slot, rest.copy());
					rest.setCount(0);
				}
			}
		}
		source.markDirty();
	}

	@Override
	public boolean accepts(ItemStack stack) {
		return true;
	}

	@Override
	public boolean useWith(PlayerEntity player, ItemStack stack) {
		filter = stack.copyWithCount(1);
		player.sendMessage(ItemFilterItem.describe(filter), true);
		sync();
		return true;
	}

	@Override
	public boolean takeOut(PlayerEntity player) {
		filter = ItemStack.EMPTY;
		player.sendMessage(ItemFilterItem.describe(filter), true);
		sync();
		return true;
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		filter = view.read("Filter", ItemStack.OPTIONAL_CODEC).orElse(ItemStack.EMPTY);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.put("Filter", ItemStack.OPTIONAL_CODEC, filter);
	}
}
