package com.kinetika.logistics;

import com.kinetika.machine.InventoryMachineEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import com.kinetika.util.MachineInventory;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.HopperBlockEntity;
import net.minecraft.entity.ItemEntity;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;

/** Carries items upwards: from the container or the floor below it into whatever is above. */
public class LiftChuteEntity extends InventoryMachineEntity {
	private static final int BATCH = 16;
	private float progress;

	public LiftChuteEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.LIFT_CHUTE, pos, state, 1, 0);
	}

	@Override
	public boolean canExtract(int slot, ItemStack stack, Direction side) {
		return side == Direction.UP;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning() || (progress += workRate()) < 6) {
			return;
		}
		progress = 0;
		ItemStack held = getStack(0);
		if (!held.isEmpty()) {
			ItemStack batch = held.copyWithCount(Math.min(BATCH, held.getCount()));
			int moved = batch.getCount() - ItemTransfer.eject(world, pos, Direction.UP, batch).getCount();
			if (moved > 0) {
				held.decrement(moved);
				inventoryChanged();
			}
		}
		if (!getStack(0).isEmpty()) {
			return;
		}
		Inventory below = HopperBlockEntity.getInventoryAt(world, pos.down());
		if (below instanceof LiftChuteEntity) {
			return; // it pushes by itself
		}
		if (below != null) {
			setStack(0, ItemTransfer.extract(below, Direction.UP, s -> true, BATCH));
			return;
		}
		for (ItemEntity entity : world.getEntitiesByClass(ItemEntity.class, new Box(pos.down()).stretch(0, 0.3, 0), e -> !e.cannotPickup())) {
			ItemStack rest = MachineInventory.mergeInto(stacks(), 0, 1, entity.getStack().copy());
			inventoryChanged();
			if (rest.isEmpty()) {
				entity.discard();
			} else {
				entity.setStack(rest);
			}
			return;
		}
	}
}
