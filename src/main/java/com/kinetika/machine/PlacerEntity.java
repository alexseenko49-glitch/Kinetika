package com.kinetika.machine;

import com.kinetika.block.FacingBlockBase;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.item.AutomaticItemPlacementContext;
import net.minecraft.item.BlockItem;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

/** Holds blocks and places them in front of itself. */
public class PlacerEntity extends InventoryMachineEntity {
	private static final int INTERVAL = 40;
	private float progress;

	public PlacerEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.PLACER, pos, state, 9, 0);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return stack.getItem() instanceof BlockItem;
	}

	@Override
	public boolean canExtract(int slot, ItemStack stack, Direction side) {
		return false;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning() || (progress += workRate()) < INTERVAL) {
			return;
		}
		progress = 0;
		Direction facing = getCachedState().get(FacingBlockBase.FACING);
		BlockPos front = pos.offset(facing);
		if (!world.getBlockState(front).isReplaceable()) {
			return;
		}
		for (ItemStack stack : stacks()) {
			if (stack.getItem() instanceof BlockItem item) {
				Direction side = world.isAir(front.down()) ? facing : Direction.UP;
				if (item.place(new AutomaticItemPlacementContext(world, front, facing, stack, side)).isAccepted()) {
					inventoryChanged();
					return;
				}
			}
		}
	}
}
