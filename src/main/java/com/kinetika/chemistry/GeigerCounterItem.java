package com.kinetika.chemistry;

import com.kinetika.registry.KBlocks;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Formatting;
import net.minecraft.util.Hand;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;

import java.util.Optional;

/** Points to the nearest uranium ore. */
public class GeigerCounterItem extends Item {
	private static final int RANGE = 24;

	public GeigerCounterItem(Settings settings) {
		super(settings);
	}

	public static Optional<BlockPos> nearest(World world, BlockPos from) {
		return BlockPos.findClosest(from, RANGE, RANGE, pos -> world.getBlockState(pos).isOf(KBlocks.URANIUM_ORE)).map(BlockPos::toImmutable);
	}

	@Override
	public ActionResult use(World world, PlayerEntity user, Hand hand) {
		if (world instanceof ServerWorld) {
			BlockPos at = user.getBlockPos();
			Optional<BlockPos> ore = nearest(world, at);
			if (ore.isPresent()) {
				BlockPos way = ore.get().subtract(at);
				user.sendMessage(Text.translatable("message.kinetika.geiger", (int) Math.round(Math.sqrt(way.getSquaredDistance(BlockPos.ORIGIN))),
					ore.get().getX(), ore.get().getY(), ore.get().getZ()).formatted(Formatting.GREEN), true);
			} else {
				user.sendMessage(Text.translatable("message.kinetika.geiger_none", RANGE).formatted(Formatting.GRAY), true);
			}
			world.playSound(null, at, ore.isPresent() ? SoundEvents.BLOCK_NOTE_BLOCK_HAT.value() : SoundEvents.BLOCK_LEVER_CLICK, SoundCategory.PLAYERS, 0.8f, 1.8f);
			user.getItemCooldownManager().set(user.getStackInHand(hand), 30);
		}
		return ActionResult.SUCCESS;
	}
}
