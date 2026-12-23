package com.kinetika.machine;

import com.kinetika.block.FacingBlockBase;
import com.kinetika.recipe.MachineType;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.block.LeavesBlock;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

import java.util.ArrayDeque;
import java.util.HashSet;
import java.util.Set;

/** Fells whole trees in front of the blade and saws inserted wood into planks. */
public class SawEntity extends ProcessorEntity {
	private static final int MAX_LOGS = 256;
	private final BlockBreaker breaker;

	public SawEntity(BlockPos pos, BlockState state) {
		super(MachineType.SAWING, 1, KBlockEntities.SAW, pos, state);
		breaker = new BlockBreaker(pos);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		super.serverTick(world);
		Direction facing = getCachedState().get(FacingBlockBase.FACING);
		BlockPos front = pos.offset(facing);
		BlockState state = world.getBlockState(front);
		if (!isTurning() || !(state.isIn(BlockTags.LOGS) || state.isIn(BlockTags.LEAVES))) {
			breaker.reset(world, front);
			return;
		}
		if (breaker.advance(world, front, state, workRate())) {
			if (state.isIn(BlockTags.LOGS)) {
				fell(world, facing, front);
			} else {
				BlockBreaker.harvest(world, pos, facing, front, ItemStack.EMPTY);
			}
		}
	}

	/** Cuts connected logs at or above the cut, plus the natural leaves that hang on them. */
	private void fell(ServerWorld world, Direction facing, BlockPos start) {
		ItemStack axe = new ItemStack(Items.IRON_AXE);
		Set<BlockPos> seen = new HashSet<>();
		Set<BlockPos> leaves = new HashSet<>();
		ArrayDeque<BlockPos> queue = new ArrayDeque<>();
		queue.add(start);
		seen.add(start);
		int logs = 0;
		while (!queue.isEmpty() && logs < MAX_LOGS) {
			BlockPos log = queue.poll();
			logs++;
			for (BlockPos next : BlockPos.iterate(log.add(-1, 0, -1), log.add(1, 1, 1))) {
				BlockState state = world.getBlockState(next);
				if (state.isIn(BlockTags.LOGS) && seen.add(next.toImmutable())) {
					queue.add(next.toImmutable());
				}
			}
			for (BlockPos next : BlockPos.iterate(log.add(-2, -1, -2), log.add(2, 2, 2))) {
				BlockState state = world.getBlockState(next);
				if (state.isIn(BlockTags.LEAVES) && !(state.contains(LeavesBlock.PERSISTENT) && state.get(LeavesBlock.PERSISTENT))) {
					leaves.add(next.toImmutable());
				}
			}
			BlockBreaker.harvest(world, pos, facing, log, axe);
		}
		for (BlockPos leaf : leaves) {
			BlockBreaker.harvest(world, pos, facing, leaf, ItemStack.EMPTY);
		}
	}
}
