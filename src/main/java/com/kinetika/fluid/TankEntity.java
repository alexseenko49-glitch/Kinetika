package com.kinetika.fluid;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.SyncedBlockEntity;
import net.fabricmc.fabric.api.transfer.v1.storage.StorageUtil;
import net.minecraft.block.BlockState;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;

/** Sixteen buckets; stacked tanks drain into the lowest one. */
public class TankEntity extends SyncedBlockEntity implements FluidHolder {
	private final MachineTank tank = new MachineTank(16, this::sync, v -> true);

	public TankEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.TANK, pos, state);
	}

	@Override
	public MachineTank tank() {
		return tank;
	}

	@Override
	public void tick() {
		if (!world.isClient() && tank.amount > 0 && world.getTime() % 2 == 0 && world.getBlockEntity(pos.down()) instanceof TankEntity below) {
			StorageUtil.move(tank, below.tank, v -> true, Long.MAX_VALUE, null);
		}
		super.tick();
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		tank.read(view);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		tank.write(view);
	}
}
