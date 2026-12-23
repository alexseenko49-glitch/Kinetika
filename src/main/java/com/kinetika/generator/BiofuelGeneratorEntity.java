package com.kinetika.generator;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KItems;
import com.kinetika.util.MachineInventory;
import com.kinetika.util.SyncedBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.block.ComposterBlock;
import net.minecraft.inventory.Inventories;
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

/** Burns everything a composter would take. Pressed biomass lasts longest. */
public class BiofuelGeneratorEntity extends GeneratorEntity implements MachineInventory {
	private final DefaultedList<ItemStack> stacks = DefaultedList.ofSize(3, ItemStack.EMPTY);
	private int burnTicks;

	public BiofuelGeneratorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.BIOFUEL_GENERATOR, pos, state);
	}

	private static int burnTime(ItemStack stack) {
		return stack.isOf(KItems.BIOMASS) ? 2400 : Math.max(0, (int) (ComposterBlock.ITEM_TO_LEVEL_INCREASE_CHANCE.getFloat(stack.getItem()) * 400));
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (burnTicks == 0 && !world.isReceivingRedstonePower(pos)) {
			for (ItemStack fuel : stacks) {
				if (!fuel.isEmpty()) {
					burnTicks = burnTime(fuel);
					fuel.decrement(1);
					sync();
					break;
				}
			}
		}
		boolean running = burnTicks > 0;
		if (running) {
			burnTicks--;
			if (world.getTime() % 12 == 0) {
				world.spawnParticles(ParticleTypes.COMPOSTER, pos.getX() + 0.5, pos.getY() + 1.1, pos.getZ() + 0.5, 2, 0.2, 0.1, 0.2, 0);
				world.spawnParticles(ParticleTypes.SMOKE, pos.getX() + 0.5, pos.getY() + 1.2, pos.getZ() + 0.5, 2, 0.05, 0.1, 0.05, 0.01);
			}
		}
		setLit(running);
		generate(running ? 48 : 0);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return burnTime(stack) > 0;
	}

	@Override
	public DefaultedList<ItemStack> stacks() {
		return stacks;
	}

	@Override
	public int inputSlots() {
		return 3;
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
		burnTicks = view.getInt("Burn", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		Inventories.writeData(view, stacks);
		view.putInt("Burn", burnTicks);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		int count = stacks.stream().mapToInt(ItemStack::getCount).sum();
		lines.add(Text.translatable("hud.kinetika.fuel", count == 0 ? "—" : count).formatted(count == 0 ? Formatting.RED : Formatting.GRAY));
	}
}
