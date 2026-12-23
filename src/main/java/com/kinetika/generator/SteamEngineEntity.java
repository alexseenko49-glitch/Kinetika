package com.kinetika.generator;

import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.fluid.FluidHolder;
import com.kinetika.fluid.MachineTank;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.MachineInventory;
import com.kinetika.util.SyncedBlockEntity;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.minecraft.block.BlockState;
import net.minecraft.fluid.Fluids;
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
import net.minecraft.util.math.Direction;

import java.util.List;

/** Burns furnace fuel and boils water: 64 RPM with a lot of torque. */
public class SteamEngineEntity extends GeneratorEntity implements MachineInventory, FluidHolder {
	private static final long WATER_PER_TICK = FluidConstants.BUCKET / 400;
	private final DefaultedList<ItemStack> stacks = DefaultedList.ofSize(1, ItemStack.EMPTY);
	private final MachineTank tank = new MachineTank(8, this::sync, v -> v.isOf(Fluids.WATER));
	private int burnTicks;

	public SteamEngineEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.STEAM_ENGINE, pos, state);
	}

	@Override
	public MachineTank tank() {
		return tank;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		boolean hasWater = tank.amount >= WATER_PER_TICK;
		if (burnTicks == 0 && hasWater && !stacks.getFirst().isEmpty() && !world.isReceivingRedstonePower(pos)) {
			ItemStack fuel = stacks.getFirst();
			burnTicks = world.getFuelRegistry().getFuelTicks(fuel);
			ItemStack remainder = fuel.getRecipeRemainder();
			fuel.decrement(1);
			if (fuel.isEmpty()) {
				stacks.set(0, remainder);
			}
			sync();
		}
		boolean running = burnTicks > 0 && hasWater;
		if (burnTicks > 0) {
			burnTicks--;
		}
		if (running) {
			tank.drainInternal(WATER_PER_TICK);
			if (world.getTime() % 10 == 0) {
				world.spawnParticles(ParticleTypes.CLOUD, pos.getX() + 0.5, pos.getY() + 1.2, pos.getZ() + 0.5, 2, 0.05, 0.1, 0.05, 0.02);
			}
			if (world.getTime() % 24 == 0) {
				world.playSound(null, pos, SoundEvents.BLOCK_FIRE_EXTINGUISH, SoundCategory.BLOCKS, 0.08f, 0.6f);
			}
		}
		setLit(burnTicks > 0);
		generate(running ? 64 : 0);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return world.getFuelRegistry().isFuel(stack);
	}

	@Override
	public boolean canExtract(int slot, ItemStack stack, Direction side) {
		return !canProcess(stack); // empty buckets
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
		burnTicks = view.getInt("Burn", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		Inventories.writeData(view, stacks);
		tank.write(view);
		view.putInt("Burn", burnTicks);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(tank.describe());
		ItemStack fuel = stacks.getFirst();
		lines.add(Text.translatable("hud.kinetika.fuel", fuel.isEmpty() ? "—" : fuel.getCount() + "× " + fuel.getName().getString())
			.formatted(fuel.isEmpty() && !getCachedState().get(HorizontalBlockBase.LIT) ? Formatting.RED : Formatting.GRAY));
	}
}
