package com.kinetika.machine;

import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import net.minecraft.block.BlockState;
import net.minecraft.entity.ItemEntity;
import net.minecraft.entity.passive.SheepEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;

/** Shears sheep within three blocks and puts the wool into containers beside it. */
public class ShearingMachineEntity extends KineticBlockEntity {
	private static final int TIME = 60;
	private float progress;

	public ShearingMachineEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.SHEARING_MACHINE, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning() || (progress += workRate()) < TIME) {
			if (!isTurning()) {
				setLit(false);
			}
			return;
		}
		progress = 0;
		Direction facing = getCachedState().get(HorizontalBlockBase.FACING);
		var sheep = world.getEntitiesByClass(SheepEntity.class, new Box(pos).expand(3, 1, 3), SheepEntity::isShearable);
		setLit(!sheep.isEmpty());
		if (sheep.isEmpty()) {
			return;
		}
		SheepEntity one = sheep.getFirst();
		one.sheared(world, SoundCategory.BLOCKS, new ItemStack(Items.SHEARS));
		for (ItemEntity wool : world.getEntitiesByClass(ItemEntity.class, one.getBoundingBox().expand(1), e -> e.age == 0)) {
			ItemTransfer.collect(world, pos, facing, one.getBlockPos(), wool.getStack().copy());
			wool.discard();
		}
	}
}
