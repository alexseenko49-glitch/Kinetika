package com.kinetika.machine;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KItems;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Winds springs into mainsprings and recharges the clockwork drill. */
public class WinderEntity extends InventoryMachineEntity {
	private static final int SPRING_TIME = 200;
	private float progress;

	public WinderEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.WINDER, pos, state, 1, 1);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return stack.isOf(KItems.SPRING) || stack.getItem() instanceof com.kinetika.item.ClockworkDrillItem;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		ItemStack input = getStack(0);
		boolean drill = input.getItem() instanceof com.kinetika.item.ClockworkDrillItem;
		if (input.isEmpty() || !isTurning()) {
			return;
		}
		ItemStack result = drill ? input : new ItemStack(KItems.MAINSPRING);
		if (!outputsFit(List.of(result))) {
			return;
		}
		progress += workRate();
		if (world.getTime() % 10 == 0) {
			world.playSound(null, pos, SoundEvents.BLOCK_CHAIN_STEP, SoundCategory.BLOCKS, 0.3f, 1.6f);
		}
		if (drill) {
			int restored = (int) (progress * 2);
			if (restored > 0) {
				progress -= restored / 2f;
				input.setDamage(Math.max(0, input.getDamage() - restored));
				if (input.getDamage() == 0) {
					addOutputs(List.of(input));
					setStack(0, ItemStack.EMPTY);
					progress = 0;
				}
				markDirty();
			}
		} else if (progress >= SPRING_TIME) {
			progress = 0;
			input.decrement(1);
			addOutputs(List.of(result));
		}
	}
}
