package com.kinetika.fluid;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KBlocks;
import com.kinetika.util.SyncedBlockEntity;
import net.fabricmc.fabric.api.transfer.v1.storage.StorageUtil;
import net.minecraft.block.BlockState;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;

/** Sixteen buckets, 32 in bronze, 64 in steel, 8 in an oil drum; stacked tanks drain into the lowest one. */
public class TankEntity extends SyncedBlockEntity implements FluidHolder {
	private final MachineTank tank;

	public TankEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.TANK, pos, state);
		tank = new MachineTank(capacity(state), this::sync, v -> true);
	}

	private static int capacity(BlockState state) {
		return state.isOf(KBlocks.STEEL_FLUID_TANK) ? 64 : state.isOf(KBlocks.BRONZE_FLUID_TANK) ? 32 : state.isOf(KBlocks.OIL_DRUM) ? 8 : 16;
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
