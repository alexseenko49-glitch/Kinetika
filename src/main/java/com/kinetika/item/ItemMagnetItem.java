package com.kinetika.item;

import net.minecraft.component.DataComponentTypes;
import net.minecraft.entity.Entity;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.ItemEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Hand;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.World;

/** Pulls dropped items to its owner from anywhere in the inventory. Right click switches it; it glints while on. */
public class ItemMagnetItem extends Item {
	private static final double RADIUS = 7;

	public ItemMagnetItem(Settings settings) {
		super(settings);
	}

	public static boolean isOn(ItemStack stack) {
		return stack.getOrDefault(DataComponentTypes.ENCHANTMENT_GLINT_OVERRIDE, false);
	}

	@Override
	public ActionResult use(World world, PlayerEntity user, Hand hand) {
		if (!world.isClient()) {
			ItemStack stack = user.getStackInHand(hand);
			boolean on = !isOn(stack);
			stack.set(DataComponentTypes.ENCHANTMENT_GLINT_OVERRIDE, on);
			user.sendMessage(Text.translatable(on ? "message.kinetika.magnet_on" : "message.kinetika.magnet_off"), true);
			world.playSound(null, user.getBlockPos(), SoundEvents.BLOCK_LEVER_CLICK, SoundCategory.PLAYERS, 0.4f, on ? 1.4f : 0.9f);
		}
		return ActionResult.SUCCESS;
	}

	@Override
	public void inventoryTick(ItemStack stack, ServerWorld world, Entity entity, EquipmentSlot slot) {
		if (!isOn(stack) || !(entity instanceof PlayerEntity player) || player.isSpectator() || player.isSneaking()) {
			return;
		}
		Vec3d middle = player.getEntityPos().add(0, 0.6, 0);
		for (ItemEntity item : world.getEntitiesByClass(ItemEntity.class, player.getBoundingBox().expand(RADIUS), e -> !e.cannotPickup())) {
			Vec3d way = middle.subtract(item.getEntityPos());
			if (way.lengthSquared() > 0.5) {
				item.setVelocity(way.normalize().multiply(0.35));
				item.velocityDirty = true;
			}
		}
	}
}
