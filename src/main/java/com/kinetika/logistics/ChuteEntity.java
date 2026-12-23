package com.kinetika.logistics;

import com.kinetika.item.ItemFilterItem;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KBlocks;
import com.kinetika.util.ItemTransfer;
import net.minecraft.block.BlockState;
import net.minecraft.entity.ItemEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;

/** Catches items from above and passes them down. The filter chute lets through only what its filter allows. */
public class ChuteEntity extends DepotEntity {
	private static final int INTERVAL = 4;
	private static final int BATCH = 16;
	private ItemStack filter = ItemStack.EMPTY;

	public ChuteEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.CHUTE, pos, state, 1, 0);
	}

	private boolean filtering() {
		return getCachedState().isOf(KBlocks.FILTER_CHUTE);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return !filtering() || ItemFilterItem.matches(filter, stack);
	}

	@Override
	public boolean canExtract(int slot, ItemStack stack, Direction side) {
		return true;
	}

	@Override
	public boolean useWith(PlayerEntity player, ItemStack stack) {
		if (filtering()) {
			filter = stack.copyWithCount(1);
			player.sendMessage(ItemFilterItem.describe(filter), true);
			sync();
			return true;
		}
		return super.useWith(player, stack);
	}

	@Override
	public boolean takeOut(PlayerEntity player) {
		if (filtering() && player.isSneaking()) {
			filter = ItemStack.EMPTY;
			player.sendMessage(ItemFilterItem.describe(filter), true);
			sync();
			return true;
		}
		return super.takeOut(player);
	}

	@Override
	public void tick() {
		if (!world.isClient() && (world.getTime() + pos.getY()) % INTERVAL == 0) {
			pushDown();
			pullIn();
		}
		super.tick();
	}

	private void pushDown() {
		ItemStack held = getStack(0);
		if (held.isEmpty()) {
			return;
		}
		ItemStack batch = held.copyWithCount(Math.min(BATCH, held.getCount()));
		int moved = batch.getCount() - ItemTransfer.eject(world, pos, Direction.DOWN, batch).getCount();
		if (moved > 0) {
			held.decrement(moved);
			inventoryChanged();
		}
	}

	private void pullIn() {
		Box mouth = new Box(pos.getX(), pos.getY() + 0.5, pos.getZ(), pos.getX() + 1, pos.getY() + 1.5, pos.getZ() + 1);
		for (ItemEntity entity : world.getEntitiesByClass(ItemEntity.class, mouth, e -> canProcess(e.getStack()))) {
			ItemStack rest = com.kinetika.util.MachineInventory.mergeInto(stacks(), 0, 1, entity.getStack().copy());
			if (rest.getCount() != entity.getStack().getCount()) {
				inventoryChanged();
				if (rest.isEmpty()) {
					entity.discard();
				} else {
					entity.setStack(rest);
				}
			}
		}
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
