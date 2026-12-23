package com.kinetika.logistics;

import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import net.minecraft.block.BlockState;
import net.minecraft.entity.Entity;
import net.minecraft.entity.ItemEntity;
import net.minecraft.entity.MovementType;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Vec3d;

public class ConveyorEntity extends KineticBlockEntity {
	public ConveyorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.CONVEYOR, pos, state);
	}

	private Direction facing() {
		return getCachedState().get(HorizontalBlockBase.FACING);
	}

	/** Blocks per tick. */
	private double beltSpeed() {
		float factor = getCachedState().getBlock() instanceof ConveyorBlock belt ? belt.speedFactor : 1;
		return Math.min(0.45, Math.abs(getSpeed()) / 640 * factor);
	}

	private Box surface() {
		return new Box(pos.getX(), pos.getY() + 0.7, pos.getZ(), pos.getX() + 1, pos.getY() + 1.1, pos.getZ() + 1);
	}

	private void carry(Entity entity, boolean item) {
		Direction facing = facing();
		double v = beltSpeed();
		Vec3d center = Vec3d.ofCenter(pos);
		// pull towards the middle of the belt so nothing falls off sideways
		double side = facing.getAxis() == Direction.Axis.X ? center.z - entity.getZ() : center.x - entity.getX();
		double correction = item ? Math.clamp(side * 0.2, -v, v) : 0;
		double x = facing.getAxis() == Direction.Axis.X ? facing.getOffsetX() * v : correction;
		double z = facing.getAxis() == Direction.Axis.X ? correction : facing.getOffsetZ() * v;
		if (item) {
			entity.setVelocity(x, entity.getVelocity().y, z);
		} else {
			entity.move(MovementType.SHULKER, new Vec3d(x, 0, z));
		}
	}

	@Override
	protected void clientTick() {
		if (!isTurning()) {
			return;
		}
		for (Entity entity : world.getOtherEntities(null, surface(), Entity::isOnGround)) {
			if (entity instanceof ItemEntity) {
				carry(entity, true);
			} else if (entity instanceof PlayerEntity player && player.isMainPlayer() && !player.isSneaking() && isUnder(player)) {
				carry(entity, false);
			}
		}
	}

	/** Entities standing across two belts are moved only by the one below their centre. */
	private boolean isUnder(Entity entity) {
		return entity.getBlockX() == pos.getX() && entity.getBlockZ() == pos.getZ();
	}

	@Override
	protected void serverTick(ServerWorld world) {
		setLit(isTurning());
		if (!isTurning()) {
			return;
		}
		Direction facing = facing();
		for (Entity entity : world.getOtherEntities(null, surface(), e -> !(e instanceof PlayerEntity) && isUnder(e))) {
			if (entity instanceof ItemEntity item) {
				if (item.isOnGround()) {
					carry(item, true);
				}
				double along = (item.getEntityPos().subtract(Vec3d.ofCenter(pos))).dotProduct(Vec3d.of(facing.getVector()));
				if (along > 0.2 && !(world.getBlockState(pos.offset(facing)).getBlock() instanceof ConveyorBlock)) {
					ItemStack rest = ItemTransfer.insert(world, pos.offset(facing), facing.getOpposite(), item.getStack());
					if (rest.isEmpty()) {
						item.discard();
					} else if (rest.getCount() != item.getStack().getCount()) {
						item.setStack(rest);
					}
				}
			} else if (entity.isOnGround()) {
				carry(entity, false);
			}
		}
	}
}
