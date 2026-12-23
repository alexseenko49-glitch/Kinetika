package com.kinetika.machine;

import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.passive.AnimalEntity;
import net.minecraft.entity.passive.PassiveEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

/** Feeds animals within four blocks: adults breed, young ones grow up sooner. Stops when it gets crowded. */
public class AnimalFeederEntity extends InventoryMachineEntity {
	private static final int TIME = 80;
	private static final int CROWD = 24;
	private float progress;

	public AnimalFeederEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.ANIMAL_FEEDER, pos, state, 6, 0);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return stack.getRecipeRemainder().isEmpty();
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning()) {
			setLit(false);
			return;
		}
		if ((progress += workRate()) >= TIME) {
			progress = 0;
			setLit(feed(world));
		}
	}

	private boolean feed(ServerWorld world) {
		var animals = world.getEntitiesByClass(AnimalEntity.class, new Box(pos).expand(4, 2, 4), a -> true);
		for (AnimalEntity animal : animals) {
			boolean baby = animal.isBaby();
			if (!baby && (animal.getBreedingAge() != 0 || !animal.canEat() || animals.size() > CROWD)) {
				continue;
			}
			for (ItemStack food : inputs()) {
				if (!food.isEmpty() && animal.isBreedingItem(food)) {
					food.decrement(1);
					inventoryChanged();
					if (baby) {
						animal.growUp(PassiveEntity.toGrowUpAge(-animal.getBreedingAge()), true);
					} else {
						animal.lovePlayer(null);
					}
					world.playSound(null, pos, SoundEvents.ENTITY_GENERIC_EAT.value(), SoundCategory.BLOCKS, 0.4f, 1);
					return true;
				}
			}
		}
		return false;
	}
}
