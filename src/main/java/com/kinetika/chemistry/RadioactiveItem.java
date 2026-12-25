package com.kinetika.chemistry;

import com.kinetika.registry.KItems;
import net.minecraft.entity.Entity;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;

/** Makes its carrier weak and hungry unless there is a lead box in the inventory. */
public class RadioactiveItem extends Item {
	public RadioactiveItem(Settings settings) {
		super(settings);
	}

	public static boolean harms(PlayerEntity player) {
		return !player.isCreative() && !player.isSpectator() && !player.getInventory().containsAny(s -> s.isOf(KItems.LEAD_BOX));
	}

	@Override
	public void inventoryTick(ItemStack stack, ServerWorld world, Entity entity, EquipmentSlot slot) {
		if (world.getTime() % 40 == 0 && entity instanceof PlayerEntity player && harms(player)) {
			player.addStatusEffect(new StatusEffectInstance(StatusEffects.WEAKNESS, 100));
			player.addStatusEffect(new StatusEffectInstance(StatusEffects.HUNGER, 100));
		}
	}
}
