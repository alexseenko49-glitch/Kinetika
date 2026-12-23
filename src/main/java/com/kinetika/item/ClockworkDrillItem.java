package com.kinetika.item;

import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.event.player.PlayerBlockBreakEvents;
import net.minecraft.block.BlockState;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Hand;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.hit.HitResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.World;

/**
 * Digs 3x3 while wound up. Its damage value is the spent spring tension: it never breaks, it only runs down. Rewind it
 * with a mainspring (right click) or in the winding station.
 */
public class ClockworkDrillItem extends Item {
	private static boolean digging;

	public ClockworkDrillItem(Settings settings) {
		super(settings);
	}

	public static boolean isWound(ItemStack stack) {
		return stack.getDamage() < stack.getMaxDamage() - 1;
	}

	@Override
	public float getMiningSpeed(ItemStack stack, BlockState state) {
		return isWound(stack) ? super.getMiningSpeed(stack, state) : 1;
	}

	@Override
	public boolean postMine(ItemStack stack, World world, BlockState state, BlockPos pos, LivingEntity miner) {
		boolean creative = miner instanceof PlayerEntity player && player.isInCreativeMode();
		if (!world.isClient() && !creative && state.getHardness(world, pos) != 0 && isWound(stack)) {
			stack.setDamage(stack.getDamage() + 1);
		}
		return true;
	}

	@Override
	public ActionResult use(World world, PlayerEntity user, Hand hand) {
		ItemStack drill = user.getStackInHand(hand);
		if (drill.getDamage() == 0) {
			return ActionResult.PASS;
		}
		for (int i = 0; i < user.getInventory().size(); i++) {
			ItemStack spring = user.getInventory().getStack(i);
			if (spring.isOf(KItems.MAINSPRING)) {
				if (!world.isClient()) {
					spring.decrementUnlessCreative(1, user);
					user.getInventory().offerOrDrop(new ItemStack(KItems.SPRING));
					drill.setDamage(0);
					world.playSound(null, user.getBlockPos(), SoundEvents.ITEM_CROSSBOW_LOADING_END.value(), SoundCategory.PLAYERS, 0.8f, 1.2f);
				}
				return ActionResult.SUCCESS;
			}
		}
		if (!world.isClient()) {
			user.sendMessage(Text.translatable("message.kinetika.no_mainspring"), true);
		}
		return ActionResult.FAIL;
	}

	public static void registerEvents() {
		PlayerBlockBreakEvents.BEFORE.register((world, player, pos, state, be) -> {
			ItemStack stack = player.getMainHandStack();
			if (digging || !(player instanceof ServerPlayerEntity serverPlayer) || !stack.isOf(KItems.CLOCKWORK_DRILL)
				|| player.isSneaking() || !isWound(stack) || !stack.isSuitableFor(state)) {
				return true;
			}
			HitResult hit = player.raycast(player.getBlockInteractionRange() + 1, 0, false);
			Direction face = hit instanceof BlockHitResult blockHit ? blockHit.getSide() : Direction.UP;
			float hardness = state.getHardness(world, pos);
			digging = true;
			try {
				for (BlockPos p : BlockPos.iterate(pos.add(-1, -1, -1), pos.add(1, 1, 1))) {
					boolean inPlane = p.getComponentAlongAxis(face.getAxis()) == pos.getComponentAlongAxis(face.getAxis());
					if (!inPlane || p.equals(pos) || !isWound(stack)) {
						continue;
					}
					BlockState other = world.getBlockState(p);
					float h = other.getHardness(world, p);
					// neighbours may be at most a little harder, so nobody mines obsidian at the price of stone
					if (!other.isAir() && h >= 0 && h <= hardness + 1.5f && stack.isSuitableFor(other) && world.getBlockEntity(p) == null) {
						serverPlayer.interactionManager.tryBreakBlock(p.toImmutable());
					}
				}
			} finally {
				digging = false;
			}
			return true;
		});
	}
}
