package com.kinetika.logistics;

import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.entity.ItemEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

/** Destroys everything that is put in or falls on top. Hands can still save the last stack. */
public class IncineratorEntity extends DepotEntity {
	public IncineratorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.INCINERATOR, pos, state, 1, 0);
	}

	@Override
	public void tick() {
		if (world instanceof ServerWorld serverWorld && world.getTime() % 20 == 0) {
			boolean burned = !stacks().getFirst().isEmpty();
			for (ItemEntity entity : world.getEntitiesByClass(ItemEntity.class, new Box(pos).expand(0, 0.3, 0), e -> true)) {
				entity.discard();
				burned = true;
			}
			if (burned) {
				setStack(0, ItemStack.EMPTY);
				serverWorld.spawnParticles(ParticleTypes.FLAME, pos.getX() + 0.5, pos.getY() + 1.05, pos.getZ() + 0.5, 6, 0.2, 0.05, 0.2, 0.02);
				world.playSound(null, pos, SoundEvents.ENTITY_GENERIC_BURN, SoundCategory.BLOCKS, 0.3f, 1);
			}
		}
		super.tick();
	}
}
