package com.kinetika.util;

import com.kinetika.logistics.ConveyorBlock;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.HopperBlockEntity;
import net.minecraft.entity.ItemEntity;
import net.minecraft.inventory.Inventory;
import net.minecraft.inventory.SidedInventory;
import net.minecraft.item.ItemStack;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.World;

import java.util.function.Predicate;
import java.util.stream.IntStream;

public final class ItemTransfer {
	private ItemTransfer() {
	}

	/** Inserts into the inventory at {@code pos} through its {@code side}; returns what didn't fit. */
	public static ItemStack insert(World world, BlockPos pos, Direction side, ItemStack stack) {
		Inventory inventory = HopperBlockEntity.getInventoryAt(world, pos);
		return inventory == null ? stack : HopperBlockEntity.transfer(null, inventory, stack.copy(), side);
	}

	public static ItemStack extract(Inventory inventory, Direction side, Predicate<ItemStack> filter, int max) {
		int[] slots = inventory instanceof SidedInventory sided ? sided.getAvailableSlots(side) : IntStream.range(0, inventory.size()).toArray();
		for (int slot : slots) {
			ItemStack stack = inventory.getStack(slot);
			if (!stack.isEmpty() && filter.test(stack) && (!(inventory instanceof SidedInventory sided) || sided.canExtract(slot, stack, side))) {
				ItemStack taken = inventory.removeStack(slot, max);
				inventory.markDirty();
				return taken;
			}
		}
		return ItemStack.EMPTY;
	}

	/**
	 * Sends a stack out of the block at {@code pos} towards {@code dir}: into an inventory, onto a conveyor or into
	 * the open air. Returns the part that found no place.
	 */
	public static ItemStack eject(World world, BlockPos pos, Direction dir, ItemStack stack) {
		BlockPos target = pos.offset(dir);
		if (HopperBlockEntity.getInventoryAt(world, target) != null) {
			return insert(world, target, dir.getOpposite(), stack);
		}
		BlockState state = world.getBlockState(target);
		boolean conveyor = state.getBlock() instanceof ConveyorBlock;
		if (!conveyor && state.isSolidBlock(world, target)) {
			return stack;
		}
		if (world.getEntitiesByClass(ItemEntity.class, new Box(target), e -> true).size() >= 6) {
			return stack;
		}
		// just inside the target so that conveyors carry items over their whole length
		double y = target.getY() + (conveyor ? 0.8 : dir == Direction.DOWN ? 0.7 : 0.3);
		Vec3d at = Vec3d.ofCenter(target).add(dir.getOffsetX() * -0.3, 0, dir.getOffsetZ() * -0.3);
		ItemEntity entity = new ItemEntity(world, at.x, y, at.z, stack.copy(), dir.getOffsetX() * 0.05, 0, dir.getOffsetZ() * 0.05);
		entity.setToDefaultPickupDelay();
		world.spawnEntity(entity);
		return ItemStack.EMPTY;
	}

	/** Puts a harvested stack into a neighbouring container if there is one, otherwise drops it at {@code dropPos}. */
	public static void collect(World world, BlockPos machine, Direction front, BlockPos dropPos, ItemStack stack) {
		for (Direction dir : Direction.values()) {
			if (stack.isEmpty()) {
				return;
			}
			if (dir != front) {
				stack = insert(world, machine.offset(dir), dir.getOpposite(), stack);
			}
		}
		if (!stack.isEmpty()) {
			ItemEntity entity = new ItemEntity(world, dropPos.getX() + 0.5, dropPos.getY() + 0.4, dropPos.getZ() + 0.5, stack.copy(), 0, 0.05, 0);
			entity.setToDefaultPickupDelay();
			world.spawnEntity(entity);
		}
	}
}
