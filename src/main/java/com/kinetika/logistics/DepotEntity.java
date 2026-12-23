package com.kinetika.logistics;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.MachineInventory;
import com.kinetika.util.SyncedBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.inventory.Inventories;
import net.minecraft.item.ItemStack;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.collection.DefaultedList;
import net.minecraft.util.math.BlockPos;

/** Holds one stack to be worked on (slot 0) and up to four stacks of results. */
public class DepotEntity extends SyncedBlockEntity implements MachineInventory {
	private final DefaultedList<ItemStack> stacks;
	private final int inputs;

	public DepotEntity(BlockPos pos, BlockState state) {
		this(KBlockEntities.DEPOT, pos, state, 1, 4);
	}

	protected DepotEntity(BlockEntityType<?> type, BlockPos pos, BlockState state, int inputs, int outputs) {
		super(type, pos, state);
		stacks = DefaultedList.ofSize(inputs + outputs, ItemStack.EMPTY);
		this.inputs = inputs;
	}

	@Override
	public DefaultedList<ItemStack> stacks() {
		return stacks;
	}

	@Override
	public int inputSlots() {
		return inputs;
	}

	@Override
	public void inventoryChanged() {
		sync();
	}

	@Override
	public SyncedBlockEntity self() {
		return this;
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		stacks.clear();
		Inventories.readData(view, stacks);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		Inventories.writeData(view, stacks);
	}
}
