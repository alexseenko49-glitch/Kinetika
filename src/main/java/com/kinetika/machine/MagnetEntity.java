package com.kinetika.machine;

import com.kinetika.block.FacingBlockBase;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import net.minecraft.block.BlockState;
import net.minecraft.entity.ItemEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Vec3d;

/** Pulls dropped items in and hands them to neighbouring containers. A redstone signal switches it off. */
public class MagnetEntity extends KineticBlockEntity {
	public MagnetEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.MAGNET, pos, state);
	}

	public double radius() {
		return Math.clamp(Math.abs(getSpeed()) / 16, 2, 10);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		boolean active = isTurning() && !world.isReceivingRedstonePower(pos);
		setLit(active);
		if (!active) {
			return;
		}
		Direction facing = getCachedState().get(FacingBlockBase.FACING);
		Vec3d mouth = Vec3d.ofCenter(pos).add(Vec3d.of(facing.getVector()).multiply(0.75));
		for (ItemEntity entity : world.getEntitiesByClass(ItemEntity.class, new Box(pos).expand(radius()), e -> !e.cannotPickup())) {
			Vec3d way = mouth.subtract(entity.getEntityPos());
			if (way.length() < 0.9) {
				ItemStack rest = entity.getStack();
				for (Direction dir : Direction.values()) {
					if (dir != facing && !rest.isEmpty()) {
						rest = ItemTransfer.insert(world, pos.offset(dir), dir.getOpposite(), rest);
					}
				}
				if (rest.isEmpty()) {
					entity.discard();
					continue;
				}
				entity.setStack(rest);
			}
			entity.setVelocity(entity.getVelocity().multiply(0.8).add(way.normalize().multiply(0.08)));
			entity.velocityDirty = true;
		}
	}
}
