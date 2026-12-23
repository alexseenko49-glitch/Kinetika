package com.kinetika.item;

import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.event.player.PlayerBlockBreakEvents;
import net.minecraft.item.ItemStack;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.util.math.BlockPos;

import java.util.ArrayDeque;
import java.util.HashSet;
import java.util.Set;

/** Fells a whole tree at once while wound up; sneak to cut single logs. Winds up like the clockwork drill. */
public class ClockworkChainsawItem extends ClockworkDrillItem {
	private static final int MAX_LOGS = 160;
	private static boolean felling;

	public ClockworkChainsawItem(Settings settings) {
		super(settings);
	}

	public static void registerEvents() {
		PlayerBlockBreakEvents.AFTER.register((world, player, pos, state, be) -> {
			ItemStack saw = player.getMainHandStack();
			if (felling || !(player instanceof ServerPlayerEntity serverPlayer) || !saw.isOf(KItems.CLOCKWORK_CHAINSAW)
				|| player.isSneaking() || !state.isIn(BlockTags.LOGS)) {
				return;
			}
			Set<BlockPos> seen = new HashSet<>();
			ArrayDeque<BlockPos> queue = new ArrayDeque<>();
			queue.add(pos);
			seen.add(pos);
			felling = true;
			try {
				int logs = 0;
				while (!queue.isEmpty() && logs < MAX_LOGS && isWound(saw)) {
					BlockPos at = queue.poll();
					for (BlockPos near : BlockPos.iterate(at.add(-1, 0, -1), at.add(1, 1, 1))) {
						if (seen.contains(near) || !world.getBlockState(near).isOf(state.getBlock())) {
							continue;
						}
						BlockPos log = near.toImmutable();
						seen.add(log);
						if (logs < MAX_LOGS && isWound(saw) && serverPlayer.interactionManager.tryBreakBlock(log)) {
							logs++;
							queue.add(log);
						}
					}
				}
			} finally {
				felling = false;
			}
		});
	}
}
