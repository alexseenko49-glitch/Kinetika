package com.kinetika.fluid;

import com.kinetika.generator.DieselGeneratorEntity;
import com.kinetika.machine.InventoryMachineEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KBlocks;
import com.kinetika.registry.KFluids;
import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.fabricmc.fabric.api.transfer.v1.storage.Storage;
import net.fabricmc.fabric.api.transfer.v1.storage.StorageUtil;
import net.fabricmc.fabric.api.transfer.v1.storage.base.CombinedStorage;
import net.fabricmc.fabric.api.transfer.v1.storage.base.FilteringStorage;
import net.minecraft.block.BlockState;
import net.minecraft.fluid.Fluid;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

import java.util.List;

/**
 * Turns one liquid into another: the oil refinery makes refined oil out of crude oil, the diesel machine makes diesel
 * out of that. Finished liquid flows by itself into the next machine beside it.
 */
public class RefinerEntity extends InventoryMachineEntity implements FluidHolder {
	/** Ticks per bucket at 64 RPM. */
	private static final int TIME = 160;
	private final boolean diesel;
	private final MachineTank input;
	private final MachineTank output;
	private final Storage<FluidVariant> storage;
	private long sinceByproduct;

	public RefinerEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.REFINER, pos, state, 0, 1);
		diesel = state.isOf(KBlocks.DIESEL_MACHINE);
		input = new MachineTank(8, this::sync, v -> v.isOf(from()));
		output = new MachineTank(8, this::sync, v -> v.isOf(to()));
		storage = new CombinedStorage<>(List.of(FilteringStorage.insertOnlyOf(input), FilteringStorage.extractOnlyOf(output)));
	}

	private Fluid from() {
		return diesel ? KFluids.REFINED_OIL.still : KFluids.CRUDE_OIL.still;
	}

	private Fluid to() {
		return diesel ? KFluids.DIESEL.still : KFluids.REFINED_OIL.still;
	}

	public Storage<FluidVariant> storage() {
		return storage;
	}

	@Override
	public MachineTank tank() {
		return input;
	}

	public MachineTank output() {
		return output;
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return false;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		long step = isTurning() ? (long) (FluidConstants.BUCKET / (float) TIME * workRate()) : 0;
		step = Math.min(step, Math.min(input.amount, output.getCapacity() - output.amount));
		setLit(step > 0);
		if (step > 0) {
			input.drainInternal(step);
			output.fillInternal(FluidVariant.of(to()), step);
			sinceByproduct += step;
			if (sinceByproduct >= FluidConstants.BUCKET) {
				sinceByproduct -= FluidConstants.BUCKET;
				ItemStack soot = new ItemStack(KItems.COAL_DUST);
				if (!diesel && world.getRandom().nextInt(3) == 0 && outputsFit(List.of(soot))) {
					addOutputs(List.of(soot));
				}
			}
			if (world.getTime() % 8 == 0) {
				world.spawnParticles(ParticleTypes.SMOKE, pos.getX() + 0.5, pos.getY() + 1.1, pos.getZ() + 0.5, 2, 0.15, 0.1, 0.15, 0.01);
			}
			if (world.getTime() % 30 == 0) {
				world.playSound(null, pos, SoundEvents.BLOCK_BUBBLE_COLUMN_UPWARDS_AMBIENT, SoundCategory.BLOCKS, 0.4f, 0.6f);
			}
		}
		if (output.amount > 0 && world.getTime() % 10 == 0) {
			for (Direction dir : Direction.values()) {
				MachineTank next = switch (world.getBlockEntity(pos.offset(dir))) {
					case RefinerEntity refiner when refiner.diesel && !diesel -> refiner.input;
					case DieselGeneratorEntity generator when diesel -> generator.tank();
					case null, default -> null;
				};
				if (next != null) {
					StorageUtil.move(output, next, v -> true, FluidConstants.BUCKET / 2, null);
				}
			}
		}
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		input.read(view.getReadView("Input"));
		output.read(view.getReadView("Output"));
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		input.write(view.get("Input"));
		output.write(view.get("Output"));
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(Text.translatable("hud.kinetika.tank_in").formatted(Formatting.GRAY).append(input.describe()));
		lines.add(Text.translatable("hud.kinetika.tank_out").formatted(Formatting.GRAY).append(output.describe()));
	}
}
