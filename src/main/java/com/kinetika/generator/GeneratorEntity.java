package com.kinetika.generator;

import com.kinetika.kinetic.KineticBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;

public abstract class GeneratorEntity extends KineticBlockEntity {
	private float generated;

	protected GeneratorEntity(BlockEntityType<?> type, BlockPos pos, BlockState state) {
		super(type, pos, state);
	}

	@Override
	public float getGeneratedSpeed() {
		return generated;
	}

	protected final void generate(float speed) {
		if (speed != generated) {
			generated = speed;
			sync();
			markNetworkDirty();
		}
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		generated = view.getFloat("Generated", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putFloat("Generated", generated);
	}
}
