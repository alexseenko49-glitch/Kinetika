package com.kinetika.generator;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KItems;
import com.kinetika.util.MachineInventory;
import com.kinetika.util.SyncedBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.inventory.Inventories;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.collection.DefaultedList;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Portable power: unwinds mainsprings (two minutes each) and returns the loose springs. */
public class SpringMotorEntity extends GeneratorEntity implements MachineInventory {
	private static final int TICKS_PER_SPRING = 20 * 120;
	private final DefaultedList<ItemStack> stacks = DefaultedList.ofSize(2, ItemStack.EMPTY);
	private int ticksLeft;

	public SpringMotorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.SPRING_MOTOR, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		boolean stopped = world.isReceivingRedstonePower(pos);
		if (!stopped) {
			ItemStack empty = new ItemStack(KItems.SPRING);
			if (ticksLeft == 0 && !stacks.getFirst().isEmpty() && outputsFit(List.of(empty))) {
				stacks.getFirst().decrement(1);
				addOutputs(List.of(empty));
				ticksLeft = TICKS_PER_SPRING;
			}
			if (ticksLeft > 0) {
				ticksLeft--;
				if (ticksLeft % 100 == 0) {
					sync();
				}
			}
		}
		boolean running = ticksLeft > 0 && !stopped;
		setLit(running);
		generate(running ? 64 : 0);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return stack.isOf(KItems.MAINSPRING);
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
		ticksLeft = view.getInt("TicksLeft", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		Inventories.writeData(view, stacks);
		view.putInt("TicksLeft", ticksLeft);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(Text.translatable("hud.kinetika.springs", stacks.getFirst().getCount(), ticksLeft / 20)
			.formatted(ticksLeft == 0 && stacks.getFirst().isEmpty() ? Formatting.RED : Formatting.GRAY));
	}
}
