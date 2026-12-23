package com.kinetika.fluid;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.SyncedBlockEntity;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidStorage;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.fabricmc.fabric.api.transfer.v1.storage.StorageUtil;
import net.minecraft.block.BlockState;
import net.minecraft.fluid.Fluids;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

/** Gathers a bucket of water every ten seconds of rain and lets it run into a tank or machine below. */
public class RainCollectorEntity extends SyncedBlockEntity implements FluidHolder {
	private final MachineTank tank = new MachineTank(8, this::sync, v -> v.isOf(Fluids.WATER));

	public RainCollectorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.RAIN_COLLECTOR, pos, state);
	}

	@Override
	public MachineTank tank() {
		return tank;
	}

	@Override
	public void tick() {
		if (!world.isClient() && world.getTime() % 10 == 0) {
			if (world.hasRain(pos.up())) {
				tank.fillInternal(FluidVariant.of(Fluids.WATER), FluidConstants.BUCKET / (world.isThundering() ? 10 : 20));
			}
			var below = tank.amount == 0 ? null : FluidStorage.SIDED.find(world, pos.down(), Direction.UP);
			if (below != null) {
				StorageUtil.move(tank, below, v -> true, FluidConstants.BUCKET / 2, null);
			}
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
