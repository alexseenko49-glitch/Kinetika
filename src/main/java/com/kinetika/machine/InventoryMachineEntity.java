package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.util.MachineInventory;
import com.kinetika.util.SyncedBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.inventory.Inventories;
import net.minecraft.item.ItemStack;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.collection.DefaultedList;
import net.minecraft.util.math.BlockPos;

import java.util.List;

public abstract class InventoryMachineEntity extends KineticBlockEntity implements MachineInventory {
	private final DefaultedList<ItemStack> stacks;
	private final int inputSlots;

	protected InventoryMachineEntity(BlockEntityType<?> type, BlockPos pos, BlockState state, int inputs, int outputs) {
		super(type, pos, state);
		stacks = DefaultedList.ofSize(inputs + outputs, ItemStack.EMPTY);
		inputSlots = inputs;
	}

	@Override
	public DefaultedList<ItemStack> stacks() {
		return stacks;
	}

	@Override
	public int inputSlots() {
		return inputSlots;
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

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		addStacks(lines, stacks);
	}

	public static void addStacks(List<Text> lines, List<ItemStack> stacks) {
		for (ItemStack stack : stacks) {
			if (!stack.isEmpty()) {
				lines.add(Text.literal("• " + stack.getCount() + "× ").append(stack.getName()).formatted(Formatting.WHITE));
			}
		}
	}
}
