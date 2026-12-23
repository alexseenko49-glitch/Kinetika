package com.kinetika.machine;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

import java.util.List;

/** Endless cobblestone from built-in lava and water. Pushes it into whatever stands below. */
public class CobbleGeneratorEntity extends InventoryMachineEntity {
	private static final int TIME = 60;
	private float progress;

	public CobbleGeneratorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.COBBLE_GENERATOR, pos, state, 0, 2);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return false;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		List<ItemStack> stone = List.of(new ItemStack(Items.COBBLESTONE));
		boolean working = isTurning() && outputsFit(stone);
		setLit(working);
		if (working && (progress += workRate()) >= TIME) {
			progress -= TIME;
			addOutputs(stone);
			world.playSound(null, pos, SoundEvents.BLOCK_LAVA_EXTINGUISH, SoundCategory.BLOCKS, 0.15f, 1.4f);
		}
		if (world.getTime() % 8 == 0 && !getStack(0).isEmpty()) {
			ItemStack rest = ItemTransfer.insert(world, pos.down(), Direction.UP, getStack(0));
			if (rest.getCount() != getStack(0).getCount()) {
				setStack(0, rest);
			}
		}
	}
}
