package com.kinetika.machine;

import com.kinetika.util.ItemTransfer;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.WorldEvents;

/** Gradual block breaking shared by the drill and the saw. */
final class BlockBreaker {
	private final BlockPos machine;
	private float damage;
	private BlockState target;
	private int shownStage = -1;

	BlockBreaker(BlockPos machine) {
		this.machine = machine;
	}

	/** Advances breaking of {@code pos}; true on the tick the block should come down. */
	boolean advance(ServerWorld world, BlockPos pos, BlockState state, float rate) {
		if (state != target) {
			reset(world, pos);
			target = state;
		}
		damage += rate / (10 + state.getHardness(world, pos) * 12);
		int stage = Math.min(9, (int) (damage * 10));
		if (stage != shownStage) {
			shownStage = stage;
			world.setBlockBreakingInfo(breakerId(), pos, stage);
			world.playSound(null, pos, state.getSoundGroup().getHitSound(), net.minecraft.sound.SoundCategory.BLOCKS, 0.25f, state.getSoundGroup().getPitch() * 0.6f);
		}
		if (damage >= 1) {
			reset(world, pos);
			return true;
		}
		return false;
	}

	void reset(ServerWorld world, BlockPos pos) {
		if (shownStage >= 0) {
			world.setBlockBreakingInfo(breakerId(), pos, -1);
		}
		damage = 0;
		shownStage = -1;
		target = null;
	}

	private int breakerId() {
		return -1 - (machine.hashCode() & 0x3fffffff);
	}

	static void harvest(ServerWorld world, BlockPos machine, Direction front, BlockPos pos, ItemStack tool) {
		BlockState state = world.getBlockState(pos);
		var drops = Block.getDroppedStacks(state, world, pos, world.getBlockEntity(pos), null, tool);
		world.syncWorldEvent(WorldEvents.BLOCK_BROKEN, pos, Block.getRawIdFromState(state));
		world.removeBlock(pos, false);
		for (ItemStack drop : drops) {
			ItemTransfer.collect(world, machine, front, pos, drop);
		}
	}

	static ItemStack drillTool() {
		return new ItemStack(Items.IRON_PICKAXE);
	}
}
