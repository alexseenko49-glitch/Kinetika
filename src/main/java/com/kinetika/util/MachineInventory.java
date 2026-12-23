package com.kinetika.util;

import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.inventory.Inventories;
import net.minecraft.inventory.SidedInventory;
import net.minecraft.item.ItemStack;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.collection.DefaultedList;
import net.minecraft.util.math.Direction;

import java.util.List;
import java.util.stream.IntStream;

/** Inventory split into input slots (first) and output slots (rest). Hoppers and hands both respect the split. */
public interface MachineInventory extends SidedInventory, UsableBlockEntity {
	DefaultedList<ItemStack> stacks();

	int inputSlots();

	/** Called after any change. */
	void inventoryChanged();

	SyncedBlockEntity self();

	default boolean canProcess(ItemStack stack) {
		return true;
	}

	default List<ItemStack> inputs() {
		return stacks().subList(0, inputSlots());
	}

	/** True when all stacks fit into the output slots together. */
	default boolean outputsFit(List<ItemStack> results) {
		DefaultedList<ItemStack> copy = DefaultedList.of();
		for (int i = inputSlots(); i < size(); i++) {
			copy.add(getStack(i).copy());
		}
		return results.stream().allMatch(stack -> mergeInto(copy, 0, copy.size(), stack.copy()).isEmpty());
	}

	default void addOutputs(List<ItemStack> results) {
		results.forEach(stack -> mergeInto(stacks(), inputSlots(), size(), stack.copy()));
		inventoryChanged();
	}

	static ItemStack mergeInto(List<ItemStack> slots, int from, int to, ItemStack stack) {
		for (int pass = 0; pass < 2 && !stack.isEmpty(); pass++) {
			for (int i = from; i < to && !stack.isEmpty(); i++) {
				ItemStack slot = slots.get(i);
				if (pass == 0 && !slot.isEmpty() && ItemStack.areItemsAndComponentsEqual(slot, stack)) {
					int moved = Math.min(stack.getCount(), slot.getMaxCount() - slot.getCount());
					slot.increment(moved);
					stack.decrement(moved);
				} else if (pass == 1 && slot.isEmpty()) {
					slots.set(i, stack.split(stack.getMaxCount()));
				}
			}
		}
		return stack;
	}

	// ---- Inventory ----

	@Override
	default int size() {
		return stacks().size();
	}

	@Override
	default boolean isEmpty() {
		return stacks().stream().allMatch(ItemStack::isEmpty);
	}

	@Override
	default ItemStack getStack(int slot) {
		return stacks().get(slot);
	}

	@Override
	default ItemStack removeStack(int slot, int amount) {
		ItemStack taken = Inventories.splitStack(stacks(), slot, amount);
		if (!taken.isEmpty()) {
			inventoryChanged();
		}
		return taken;
	}

	@Override
	default ItemStack removeStack(int slot) {
		ItemStack taken = Inventories.removeStack(stacks(), slot);
		inventoryChanged();
		return taken;
	}

	@Override
	default void setStack(int slot, ItemStack stack) {
		stacks().set(slot, stack);
		inventoryChanged();
	}

	@Override
	default boolean canPlayerUse(PlayerEntity player) {
		return true;
	}

	@Override
	default void clear() {
		stacks().clear();
	}

	@Override
	default int[] getAvailableSlots(Direction side) {
		return IntStream.range(0, size()).toArray();
	}

	@Override
	default boolean isValid(int slot, ItemStack stack) {
		return slot < inputSlots() && canProcess(stack);
	}

	@Override
	default boolean canInsert(int slot, ItemStack stack, Direction side) {
		return isValid(slot, stack);
	}

	@Override
	default boolean canExtract(int slot, ItemStack stack, Direction side) {
		return slot >= inputSlots();
	}

	// ---- hands ----

	@Override
	default boolean accepts(ItemStack stack) {
		return true;
	}

	@Override
	default boolean useWith(PlayerEntity player, ItemStack stack) {
		if (!canProcess(stack)) {
			return false;
		}
		int before = stack.getCount();
		ItemStack rest = mergeInto(stacks(), 0, inputSlots(), stack.copy());
		if (rest.getCount() == before) {
			return false;
		}
		stack.setCount(rest.getCount());
		inventoryChanged();
		playSound(player, 0.8f);
		return true;
	}

	/** Finished products first; inputs only when there is nothing else to take. */
	@Override
	default boolean takeOut(PlayerEntity player) {
		boolean took = giveRange(player, inputSlots(), size()) || giveRange(player, 0, inputSlots());
		if (took) {
			inventoryChanged();
			playSound(player, 1.2f);
		}
		return took;
	}

	private boolean giveRange(PlayerEntity player, int from, int to) {
		boolean took = false;
		for (int i = from; i < to; i++) {
			ItemStack stack = stacks().get(i);
			if (!stack.isEmpty()) {
				stacks().set(i, ItemStack.EMPTY);
				player.getInventory().offerOrDrop(stack);
				took = true;
			}
		}
		return took;
	}

	private void playSound(PlayerEntity player, float pitch) {
		player.getEntityWorld().playSound(null, self().getPos(), SoundEvents.ENTITY_ITEM_PICKUP, SoundCategory.BLOCKS, 0.3f, pitch);
	}
}
