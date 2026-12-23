package com.kinetika.generator;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.UsableBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;

/** Turns while a player keeps clicking (or holding) it. Sneaking cranks backwards. */
public class HandCrankEntity extends GeneratorEntity implements UsableBlockEntity {
	private int ticksLeft;

	public HandCrankEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.HAND_CRANK, pos, state);
	}

	public void crank(PlayerEntity player) {
		if (ticksLeft == 0) {
			world.playSound(null, pos, SoundEvents.BLOCK_WOODEN_TRAPDOOR_OPEN, SoundCategory.BLOCKS, 0.3f, 1.5f);
		}
		ticksLeft = 12;
		player.addExhaustion(0.03f);
		generate(player.isSneaking() ? -32 : 32);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (ticksLeft > 0 && --ticksLeft == 0) {
			generate(0);
		}
	}

	@Override
	public boolean accepts(ItemStack stack) {
		return true;
	}

	@Override
	public boolean useWith(PlayerEntity player, ItemStack stack) {
		crank(player);
		return true;
	}

	@Override
	public boolean takeOut(PlayerEntity player) {
		crank(player);
		return true;
	}
}
