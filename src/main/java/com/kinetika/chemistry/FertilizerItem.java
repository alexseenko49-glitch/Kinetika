package com.kinetika.chemistry;

import net.minecraft.item.BoneMealItem;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.ItemUsageContext;
import net.minecraft.item.Items;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.ActionResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.WorldEvents;

/** Bone meal for a field of 5x5. */
public class FertilizerItem extends Item {
	public FertilizerItem(Settings settings) {
		super(settings);
	}

	@Override
	public ActionResult useOnBlock(ItemUsageContext context) {
		BlockPos middle = context.getBlockPos();
		if (!(context.getWorld() instanceof ServerWorld world)) {
			return ActionResult.SUCCESS;
		}
		boolean used = false;
		for (BlockPos pos : BlockPos.iterate(middle.add(-2, 0, -2), middle.add(2, 1, 2))) {
			// grass would spread flowers everywhere, so only the clicked block may be grass
			if (!world.getBlockState(pos).isOpaque() || pos.equals(middle)) {
				BlockPos target = pos.toImmutable();
				if (BoneMealItem.useOnFertilizable(new ItemStack(Items.BONE_MEAL), world, target)) {
					world.syncWorldEvent(WorldEvents.BONE_MEAL_USED, target, 8);
					used = true;
				}
			}
		}
		if (used) {
			context.getStack().decrementUnlessCreative(1, context.getPlayer());
		}
		return used ? ActionResult.SUCCESS_SERVER : ActionResult.PASS;
	}
}
