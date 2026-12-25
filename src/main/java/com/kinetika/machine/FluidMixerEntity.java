package com.kinetika.machine;

import com.kinetika.fluid.FluidHolder;
import com.kinetika.fluid.MachineTank;
import com.kinetika.recipe.MachineRecipe;
import com.kinetika.recipe.MachineType;
import com.kinetika.registry.KBlockEntities;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.minecraft.block.BlockState;
import net.minecraft.fluid.Fluids;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Makes drinks from up to six ingredients and, for some of them, water from its tank. */
public class FluidMixerEntity extends ProcessorEntity implements FluidHolder {
	private final MachineTank tank = new MachineTank(4, this::inventoryChanged, v -> v.isOf(Fluids.WATER));

	public FluidMixerEntity(BlockPos pos, BlockState state) {
		super(MachineType.BLENDING, 6, KBlockEntities.FLUID_MIXER, pos, state);
	}

	private FluidMixerEntity(ProcessorBlock block, BlockPos pos, BlockState state) {
		super(block.machine, block.inputs, block.outputs, KBlockEntities.WET_PROCESSOR, pos, state);
	}

	/** Any {@link ProcessorBlock} that works with water. */
	public static FluidMixerEntity of(BlockPos pos, BlockState state) {
		return new FluidMixerEntity((ProcessorBlock) state.getBlock(), pos, state);
	}

	@Override
	public MachineTank tank() {
		return tank;
	}

	@Override
	protected MachineRecipe.Contents contents() {
		return new MachineRecipe.Contents(inputs(), tank.variant.getFluid(), (int) (tank.amount * 1000 / FluidConstants.BUCKET));
	}

	@Override
	protected void consume(MachineRecipe recipe) {
		super.consume(recipe);
		tank.drainInternal(recipe.fluidAmount() * FluidConstants.BUCKET / 1000);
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

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(tank.describe());
	}
}
