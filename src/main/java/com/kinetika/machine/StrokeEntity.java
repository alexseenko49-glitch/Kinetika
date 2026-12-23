package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;

/** Machine that reaches down to a depot or basin two blocks below and works in strokes. */
public abstract class StrokeEntity extends KineticBlockEntity {
	private boolean running;
	private float progress;

	protected StrokeEntity(BlockEntityType<?> type, BlockPos pos, BlockState state) {
		super(type, pos, state);
	}

	protected BlockPos target() {
		return pos.down(2);
	}

	/** Length of one stroke in ticks at 64 RPM, or 0 when there is nothing to do. */
	protected abstract int findWork(ServerWorld world);

	protected abstract void finishStroke(ServerWorld world);

	protected void duringStroke(ServerWorld world, float before, float now) {
	}

	private int duration;

	@Override
	protected void serverTick(ServerWorld world) {
		if (!running) {
			if (isTurning() && world.getTime() % 4 == 0) {
				int work = findWork(world);
				if (work > 0) {
					running = true;
					duration = work;
					progress = 0;
					sync();
				}
			}
			return;
		}
		if (!isTurning()) {
			return;
		}
		float before = progress / duration;
		progress += workRate();
		duringStroke(world, before, Math.min(1, progress / duration));
		if (progress >= duration) {
			finishStroke(world);
			running = false;
			progress = 0;
			sync();
		}
	}

	@Override
	protected void clientTick() {
		if (running && isTurning() && progress < duration) {
			progress += workRate();
		}
	}

	/** 0..1 while working, 0 at rest. */
	public float getStroke(float tickProgress) {
		return running && duration > 0 ? Math.min(1, (progress + (isTurning() ? workRate() * tickProgress : 0)) / duration) : 0;
	}

	public boolean isRunning() {
		return running;
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		running = view.getBoolean("Running", false);
		progress = view.getFloat("Progress", 0);
		duration = view.getInt("Duration", 1);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putBoolean("Running", running);
		view.putFloat("Progress", progress);
		view.putInt("Duration", Math.max(1, duration));
	}
}
