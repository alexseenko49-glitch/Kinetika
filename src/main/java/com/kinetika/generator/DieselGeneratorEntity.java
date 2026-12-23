package com.kinetika.generator;

import com.kinetika.fluid.FluidHolder;
import com.kinetika.fluid.MachineTank;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KFluids;
import com.kinetika.registry.KItems;
import com.kinetika.util.MachineInventory;
import com.kinetika.util.SyncedBlockEntity;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.minecraft.block.BlockState;
import net.minecraft.inventory.Inventories;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.collection.DefaultedList;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** The strongest engine: 128 RPM on diesel. Filled by canister, bucket, pipe, or by hoppers feeding canisters. */
public class DieselGeneratorEntity extends GeneratorEntity implements MachineInventory, FluidHolder {
	/** One bucket lasts five minutes. */
	private static final long DIESEL_PER_TICK = FluidConstants.BUCKET / 6000;
	private final DefaultedList<ItemStack> stacks = DefaultedList.ofSize(2, ItemStack.EMPTY);
	private final MachineTank tank = new MachineTank(8, this::sync, v -> v.isOf(KFluids.DIESEL.still));

	public DieselGeneratorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.DIESEL_GENERATOR, pos, state);
	}

	@Override
	public MachineTank tank() {
		return tank;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		ItemStack empty = new ItemStack(KItems.CANISTER);
		if (!stacks.getFirst().isEmpty() && tank.getCapacity() - tank.amount >= KFluids.CANISTER && outputsFit(List.of(empty))) {
			stacks.getFirst().decrement(1);
			tank.fillInternal(FluidVariant.of(KFluids.DIESEL.still), KFluids.CANISTER);
			addOutputs(List.of(empty));
		}
		boolean running = tank.amount >= DIESEL_PER_TICK && !world.isReceivingRedstonePower(pos);
		if (running) {
			tank.drainInternal(DIESEL_PER_TICK);
			if (world.getTime() % 6 == 0) {
				world.spawnParticles(ParticleTypes.LARGE_SMOKE, pos.getX() + 0.5, pos.getY() + 1.15, pos.getZ() + 0.5, 1, 0.05, 0.05, 0.05, 0.01);
			}
			if (world.getTime() % 12 == 0) {
				world.playSound(null, pos, SoundEvents.ENTITY_IRON_GOLEM_STEP, SoundCategory.BLOCKS, 0.15f, 0.5f);
			}
		}
		setLit(running);
		generate(running ? 128 : 0);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return stack.isOf(KItems.DIESEL_CANISTER);
	}

	@Override
	public DefaultedList<ItemStack> stacks() {
		return stacks;
	}

	@Override
	public int inputSlots() {
		return 1;
	}

	@Override
	public void inventoryChanged() {
		sync();
	}

	@Override
	public SyncedBlockEntity self() {
		return this;
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		stacks.clear();
		Inventories.readData(view, stacks);
		tank.read(view);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		Inventories.writeData(view, stacks);
		tank.write(view);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(tank.describe());
		long seconds = tank.amount / DIESEL_PER_TICK / 20;
		lines.add(Text.translatable("hud.kinetika.time_left", seconds / 60, seconds % 60).formatted(seconds == 0 ? Formatting.RED : Formatting.GRAY));
	}
}
