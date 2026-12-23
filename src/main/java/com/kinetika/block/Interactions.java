package com.kinetika.block;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KItems;
import com.kinetika.util.UsableBlockEntity;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidStorage;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidStorageUtil;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Hand;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;

/** Right-click behaviour shared by every machine: oil, buckets, putting items in and taking them out. */
public final class Interactions {
	private Interactions() {
	}

	public static ActionResult useWithItem(ItemStack stack, World world, BlockPos pos, PlayerEntity player, Hand hand, BlockHitResult hit) {
		BlockEntity be = world.getBlockEntity(pos);
		if (be instanceof KineticBlockEntity kinetic && stack.isOf(KItems.MACHINE_OIL)) {
			if (world.isClient()) {
				return ActionResult.SUCCESS;
			}
			if (kinetic.applyOil()) {
				stack.decrementUnlessCreative(1, player);
				world.playSound(null, pos, SoundEvents.ITEM_HONEYCOMB_WAX_ON, SoundCategory.BLOCKS, 1, 1);
				return ActionResult.SUCCESS;
			}
			return ActionResult.CONSUME;
		}
		var fluids = FluidStorage.SIDED.find(world, pos, hit.getSide());
		if (fluids != null && FluidStorageUtil.interactWithFluidStorage(fluids, player, hand)) {
			return ActionResult.SUCCESS;
		}
		if (be instanceof UsableBlockEntity usable && !stack.isEmpty() && !stack.isOf(KItems.WRENCH) && !stack.isOf(Items.BUCKET)) {
			if (world.isClient()) {
				return usable.accepts(stack) ? ActionResult.SUCCESS : ActionResult.PASS_TO_DEFAULT_BLOCK_ACTION;
			}
			if (usable.useWith(player, stack)) {
				return ActionResult.SUCCESS;
			}
		}
		return ActionResult.PASS_TO_DEFAULT_BLOCK_ACTION;
	}

	public static ActionResult useEmpty(World world, BlockPos pos, PlayerEntity player) {
		if (world.getBlockEntity(pos) instanceof UsableBlockEntity usable && player.getMainHandStack().isEmpty()) {
			if (world.isClient()) {
				return ActionResult.SUCCESS;
			}
			return usable.takeOut(player) ? ActionResult.SUCCESS : ActionResult.PASS;
		}
		return ActionResult.PASS;
	}
}
