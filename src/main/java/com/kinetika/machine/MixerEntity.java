package com.kinetika.machine;

import com.kinetika.logistics.BasinEntity;
import com.kinetika.recipe.MachineRecipe;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ItemStackParticleEffect;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;

/** Stirs the basin two blocks below. */
public class MixerEntity extends StrokeEntity {
	public MixerEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.MIXER, pos, state);
	}

	@Override
	protected int findWork(ServerWorld world) {
		return world.getBlockEntity(target()) instanceof BasinEntity basin ? basin.findMix(world).map(MachineRecipe::time).orElse(0) : 0;
	}

	@Override
	protected void duringStroke(ServerWorld world, float before, float now) {
		if (now > 0.2f && now < 0.85f && world.getTime() % 4 == 0 && world.getBlockEntity(target()) instanceof BasinEntity basin) {
			ItemStack shown = basin.inputs().stream().filter(s -> !s.isEmpty()).findAny().orElse(ItemStack.EMPTY);
			if (!shown.isEmpty()) {
				world.spawnParticles(new ItemStackParticleEffect(ParticleTypes.ITEM, shown), pos.getX() + 0.5, pos.getY() - 0.95, pos.getZ() + 0.5, 3, 0.2, 0.05, 0.2, 0.08);
			}
			if (world.getTime() % 16 == 0) {
				world.playSound(null, pos.down(), SoundEvents.BLOCK_SLIME_BLOCK_STEP, SoundCategory.BLOCKS, 0.3f, 0.7f);
			}
		}
	}

	@Override
	protected void finishStroke(ServerWorld world) {
		if (world.getBlockEntity(target()) instanceof BasinEntity basin) {
			basin.finishMix(world);
		}
	}
}
