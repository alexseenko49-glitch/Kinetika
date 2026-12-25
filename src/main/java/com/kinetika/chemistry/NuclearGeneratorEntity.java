package com.kinetika.chemistry;

import com.kinetika.generator.GeneratorEntity;
import com.kinetika.fluid.FluidHolder;
import com.kinetika.fluid.MachineTank;
import com.kinetika.util.MachineInventory;
import com.kinetika.util.SyncedBlockEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.fluid.Fluids;
import net.minecraft.inventory.Inventories;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.collection.DefaultedList;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Turns for a long time on a single piece of nuclear fuel. */
public abstract class NuclearGeneratorEntity extends GeneratorEntity implements MachineInventory {
	private final DefaultedList<ItemStack> stacks = DefaultedList.ofSize(2, ItemStack.EMPTY);
	private final Item fuel;
	private final int fuelTicks, speed;
	private int ticksLeft;

	protected NuclearGeneratorEntity(BlockEntityType<?> type, BlockPos pos, BlockState state, Item fuel, int fuelTicks, int speed) {
		super(type, pos, state);
		this.fuel = fuel;
		this.fuelTicks = fuelTicks;
		this.speed = speed;
	}

	/** Uses one tick of cooling; false stops the generator without wasting fuel. */
	protected abstract boolean cool();

	/** What is left of the fuel, or an empty stack. */
	protected abstract ItemStack waste();

	@Override
	protected void serverTick(ServerWorld world) {
		boolean allowed = !world.isReceivingRedstonePower(pos);
		if (allowed && ticksLeft == 0 && !stacks.getFirst().isEmpty() && (waste().isEmpty() || outputsFit(List.of(waste())))) {
			stacks.getFirst().decrement(1);
			ticksLeft = fuelTicks;
			sync();
		}
		boolean running = allowed && ticksLeft > 0 && cool();
		if (running) {
			if (--ticksLeft == 0 && !waste().isEmpty()) {
				addOutputs(List.of(waste()));
			}
			if (world.getTime() % 10 == 0) {
				world.spawnParticles(ParticleTypes.GLOW, pos.getX() + 0.5, pos.getY() + 1.1, pos.getZ() + 0.5, 1, 0.2, 0.05, 0.2, 0);
			}
		}
		if (world.getTime() % 100 == 0 && running) {
			sync();
		}
		setLit(running);
		generate(running ? speed : 0);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return stack.isOf(fuel);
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
		ticksLeft = view.getInt("Fuel", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		Inventories.writeData(view, stacks);
		view.putInt("Fuel", ticksLeft);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		int seconds = ticksLeft / 20;
		lines.add(Text.translatable("hud.kinetika.fuel", stacks.getFirst().isEmpty() ? "—" : stacks.getFirst().getCount()).formatted(Formatting.GRAY));
		lines.add(Text.translatable("hud.kinetika.time_left", seconds / 60, seconds % 60).formatted(seconds == 0 ? Formatting.RED : Formatting.GRAY));
	}

	/** 256 RPM, twenty minutes for a fuel rod; it only runs while there is water to cool it. */
	public static class Reactor extends NuclearGeneratorEntity implements FluidHolder {
		/** One bucket lasts two minutes. */
		private static final long WATER_PER_TICK = FluidConstants.BUCKET / 2400;
		private final MachineTank tank = new MachineTank(8, this::sync, v -> v.isOf(Fluids.WATER));

		public Reactor(BlockPos pos, BlockState state) {
			super(KBlockEntities.NUCLEAR_REACTOR, pos, state, KItems.FUEL_ROD, 24000, 256);
		}

		@Override
		public MachineTank tank() {
			return tank;
		}

		@Override
		protected boolean cool() {
			if (tank.amount < WATER_PER_TICK) {
				return false;
			}
			tank.drainInternal(WATER_PER_TICK);
			return true;
		}

		@Override
		protected ItemStack waste() {
			return new ItemStack(KItems.DEPLETED_FUEL_ROD);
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

	/** Weak, but one battery lasts two hours and needs nothing else. */
	public static class Radioisotope extends NuclearGeneratorEntity {
		public Radioisotope(BlockPos pos, BlockState state) {
			super(KBlockEntities.RADIOISOTOPE_GENERATOR, pos, state, KItems.RADIOISOTOPE_BATTERY, 144000, 32);
		}

		@Override
		protected boolean cool() {
			return true;
		}

		@Override
		protected ItemStack waste() {
			return ItemStack.EMPTY;
		}
	}
}
