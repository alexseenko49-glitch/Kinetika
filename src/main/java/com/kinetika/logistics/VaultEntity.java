package com.kinetika.logistics;

import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.LootableContainerBlockEntity;
import net.minecraft.entity.player.PlayerInventory;
import net.minecraft.inventory.Inventories;
import net.minecraft.item.ItemStack;
import net.minecraft.screen.GenericContainerScreenHandler;
import net.minecraft.screen.ScreenHandler;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.collection.DefaultedList;
import net.minecraft.util.math.BlockPos;

public class VaultEntity extends LootableContainerBlockEntity {
	private DefaultedList<ItemStack> stacks = DefaultedList.ofSize(54, ItemStack.EMPTY);

	public VaultEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.VAULT, pos, state);
	}

	@Override
	public int size() {
		return 54;
	}

	@Override
	protected Text getContainerName() {
		return Text.translatable("block.kinetika.item_vault");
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
		return GenericContainerScreenHandler.createGeneric9x6(syncId, playerInventory, this);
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
}
