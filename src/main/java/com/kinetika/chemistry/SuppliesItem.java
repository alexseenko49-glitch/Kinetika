package com.kinetika.chemistry;

import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvent;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Hand;
import net.minecraft.world.World;

import java.util.function.Consumer;

/** Used up at once with a right click. */
public class SuppliesItem extends Item {
	private final SoundEvent sound;
	private final Consumer<PlayerEntity> effect;

	public SuppliesItem(Settings settings, SoundEvent sound, Consumer<PlayerEntity> effect) {
		super(settings);
		this.sound = sound;
		this.effect = effect;
	}

	@Override
	public ActionResult use(World world, PlayerEntity user, Hand hand) {
		if (world instanceof ServerWorld) {
			ItemStack stack = user.getStackInHand(hand);
			effect.accept(user);
			world.playSound(null, user.getBlockPos(), sound, SoundCategory.PLAYERS, 0.7f, 1.1f);
			user.getItemCooldownManager().set(stack, 20);
			stack.decrementUnlessCreative(1, user);
		}
		return ActionResult.SUCCESS;
	}
}
