package com.kinetika.machine;

import com.kinetika.logistics.DepotEntity;
import com.kinetika.recipe.MachineRecipe;
import com.kinetika.recipe.MachineType;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.ItemEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ItemStackParticleEffect;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

import java.util.List;
import java.util.Optional;

/** Presses the stack on a depot, or items passing by on a conveyor, one at a time. */
public class PressEntity extends StrokeEntity {
	public PressEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.PRESS, pos, state);
	}

	private Optional<MachineRecipe> recipeFor(ServerWorld world, ItemStack stack) {
		return MachineRecipe.find(world, MachineType.PRESSING, new MachineRecipe.Contents(List.of(stack)));
	}

	private List<ItemEntity> looseItems(ServerWorld world) {
		return world.getEntitiesByClass(ItemEntity.class, new Box(pos.down()).expand(0, 0.25, 0), e -> recipeFor(world, e.getStack()).isPresent());
	}

	@Override
	protected int findWork(ServerWorld world) {
		if (world.getBlockEntity(target()) instanceof DepotEntity depot) {
			return recipeFor(world, depot.getStack(0)).filter(r -> depot.outputsFit(r.maxOutputs())).map(MachineRecipe::time).orElse(0);
		}
		List<ItemEntity> loose = looseItems(world);
		return loose.isEmpty() ? 0 : recipeFor(world, loose.getFirst().getStack()).map(MachineRecipe::time).orElse(0);
	}

	@Override
	protected void duringStroke(ServerWorld world, float before, float now) {
		if (before < 0.5f && now >= 0.5f) {
			world.playSound(null, pos.down(), SoundEvents.BLOCK_ANVIL_LAND, SoundCategory.BLOCKS, 0.25f, 1.6f);
			world.spawnParticles(ParticleTypes.CRIT, pos.getX() + 0.5, pos.getY() - 0.9, pos.getZ() + 0.5, 6, 0.2, 0.02, 0.2, 0.1);
			strike(world);
		}
	}

	private void strike(ServerWorld world) {
		if (world.getBlockEntity(target()) instanceof DepotEntity depot) {
			ItemStack stack = depot.getStack(0);
			recipeFor(world, stack).filter(r -> depot.outputsFit(r.maxOutputs())).ifPresent(recipe -> {
				burst(world, stack);
				recipe.consume(depot.inputs());
				depot.addOutputs(recipe.roll(world.getRandom()));
			});
			return;
		}
		for (ItemEntity entity : looseItems(world)) {
			ItemStack stack = entity.getStack().copy();
			recipeFor(world, stack).ifPresent(recipe -> {
				burst(world, stack);
				recipe.consume(List.of(stack));
				for (ItemStack result : recipe.roll(world.getRandom())) {
					ItemEntity out = new ItemEntity(world, entity.getX(), entity.getY(), entity.getZ(), result, 0, 0, 0);
					out.setToDefaultPickupDelay();
					world.spawnEntity(out);
				}
				if (stack.isEmpty()) {
					entity.discard();
				} else {
					entity.setStack(stack);
				}
			});
			return;
		}
	}

	private void burst(ServerWorld world, ItemStack stack) {
		world.spawnParticles(new ItemStackParticleEffect(ParticleTypes.ITEM, stack.copy()), pos.getX() + 0.5, pos.getY() - 0.9, pos.getZ() + 0.5, 8, 0.15, 0.02, 0.15, 0.06);
	}

	@Override
	protected void finishStroke(ServerWorld world) {
	}
}
