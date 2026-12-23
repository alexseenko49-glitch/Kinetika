package com.kinetika.logistics;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KBlocks;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.LootableContainerBlockEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.entity.player.PlayerInventory;
import net.minecraft.inventory.Inventories;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.ItemStack;
import net.minecraft.screen.GenericContainerScreenHandler;
import net.minecraft.screen.ScreenHandler;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.collection.DefaultedList;
import net.minecraft.util.math.BlockPos;

public class VaultEntity extends LootableContainerBlockEntity {
	private DefaultedList<ItemStack> stacks = DefaultedList.ofSize(size(), ItemStack.EMPTY);

	public VaultEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.VAULT, pos, state);
	}

	@Override
	public int size() {
		return getCachedState().isOf(KBlocks.STEEL_VAULT) ? 108 : getCachedState().isOf(KBlocks.WOODEN_CRATE) ? 27 : 54;
	}

	@Override
	protected Text getContainerName() {
		return getCachedState().getBlock().getName();
	}

	@Override
	protected DefaultedList<ItemStack> getHeldStacks() {
		return stacks;
	}

	@Override
	protected void setHeldStacks(DefaultedList<ItemStack> inventory) {
		stacks = inventory;
	}

	@Override
	protected ScreenHandler createScreenHandler(int syncId, PlayerInventory playerInventory) {
		if (size() == 27) {
			return GenericContainerScreenHandler.createGeneric9x3(syncId, playerInventory, this);
		}
		// a screen shows 54 slots; sneaking opens the second half of the steel vault
		boolean second = size() > 54 && playerInventory.player.isSneaking();
		return GenericContainerScreenHandler.createGeneric9x6(syncId, playerInventory, size() > 54 ? new Half(this, second ? 54 : 0) : this);
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		stacks = DefaultedList.ofSize(size(), ItemStack.EMPTY);
		if (!readLootTable(view)) {
			Inventories.readData(view, stacks);
		}
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		if (!writeLootTable(view)) {
			Inventories.writeData(view, stacks);
		}
	}

	/** 54 slots of a bigger inventory. */
	private record Half(VaultEntity vault, int first) implements Inventory {
		@Override
		public int size() {
			return 54;
		}

		@Override
		public boolean isEmpty() {
			return vault.isEmpty();
		}

		@Override
		public ItemStack getStack(int slot) {
			return vault.getStack(first + slot);
		}

		@Override
		public ItemStack removeStack(int slot, int amount) {
			return vault.removeStack(first + slot, amount);
		}

		@Override
		public ItemStack removeStack(int slot) {
			return vault.removeStack(first + slot);
		}

		@Override
		public void setStack(int slot, ItemStack stack) {
			vault.setStack(first + slot, stack);
		}

		@Override
		public void markDirty() {
			vault.markDirty();
		}

		@Override
		public boolean canPlayerUse(PlayerEntity player) {
			return vault.canPlayerUse(player);
		}

		@Override
		public void clear() {
			vault.clear();
		}
	}
}
