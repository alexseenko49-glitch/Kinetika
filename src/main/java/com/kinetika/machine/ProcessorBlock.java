package com.kinetika.machine;

import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.recipe.MachineType;

/** Machine whose whole behaviour is its recipe type and its number of input slots. */
public class ProcessorBlock extends HorizontalBlockBase {
	public final MachineType machine;
	public final int inputs, outputs;

	public ProcessorBlock(Settings settings, MachineType machine, int inputs, boolean water) {
		this(settings, machine, inputs, 4, water);
	}

	public ProcessorBlock(Settings settings, MachineType machine, int inputs, int outputs, boolean water) {
		super(settings, water ? FluidMixerEntity::of : ProcessorEntity::of);
		this.machine = machine;
		this.inputs = inputs;
		this.outputs = outputs;
	}
}
