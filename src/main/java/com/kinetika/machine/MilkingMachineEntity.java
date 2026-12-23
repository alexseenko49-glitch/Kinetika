package com.kinetika.machine;

import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.passive.AbstractCowEntity;
import net.minecraft.entity.passive.AnimalEntity;
import net.minecraft.entity.passive.GoatEntity;
import net.minecraft.entity.passive.MooshroomEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

import java.util.List;

/** Fills buckets with milk of cows and goats in front of it, and bowls with stew of mooshrooms. */
public class MilkingMachineEntity extends InventoryMachineEntity {
	private static final int TIME = 120;
	private float progress;

	public MilkingMachineEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.MILKING_MACHINE, pos, state, 2, 6);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return stack.isOf(Items.BUCKET) || stack.isOf(Items.BOWL);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		boolean ready = isTurning() && !(getStack(0).isEmpty() && getStack(1).isEmpty());
		if (ready && (progress += workRate()) >= TIME) {
			progress = 0;
			setLit(milk(world));
		} else if (!ready) {
			setLit(false);
		}
	}

	private boolean milk(ServerWorld world) {
		BlockPos front = pos.offset(getCachedState().get(HorizontalBlockBase.FACING), 2);
		for (AnimalEntity animal : world.getEntitiesByClass(AnimalEntity.class, new Box(front).expand(1.5, 1, 1.5), a -> !a.isBaby())) {
			for (ItemStack vessel : inputs()) {
				Item made = vessel.isOf(Items.BUCKET) && (animal instanceof AbstractCowEntity || animal instanceof GoatEntity) ? Items.MILK_BUCKET
					: vessel.isOf(Items.BOWL) && animal instanceof MooshroomEntity ? Items.MUSHROOM_STEW : null;
				if (made != null && outputsFit(List.of(new ItemStack(made)))) {
					vessel.decrement(1);
					addOutputs(List.of(new ItemStack(made)));
					world.playSound(null, pos, SoundEvents.ENTITY_COW_MILK, SoundCategory.BLOCKS, 0.7f, 1);
					return true;
				}
			}
		}
		return false;
	}
}
