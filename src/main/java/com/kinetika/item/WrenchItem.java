package com.kinetika.item;

import com.kinetika.Kinetika;
import com.kinetika.block.CurvedShaftBlock;
import com.kinetika.kinetic.KineticBlockEntity;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.ItemUsageContext;
import net.minecraft.registry.Registries;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.state.property.Properties;
import net.minecraft.util.ActionResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.World;

/** Turns Kinetika blocks around the clicked face; sneaking picks them up. Holding it shows network readings. */
public class WrenchItem extends Item {
	public WrenchItem(Settings settings) {
		super(settings);
	}

	@Override
	public ActionResult useOnBlock(ItemUsageContext context) {
		World world = context.getWorld();
		BlockPos pos = context.getBlockPos();
		BlockState state = world.getBlockState(pos);
		PlayerEntity player = context.getPlayer();
		if (player == null || !Registries.BLOCK.getId(state.getBlock()).getNamespace().equals(Kinetika.MOD_ID) || !player.canModifyBlocks()) {
			return ActionResult.PASS;
		}
		if (player.isSneaking()) {
			if (!(world.getBlockEntity(pos) instanceof KineticBlockEntity) && !world.getBlockState(pos).hasBlockEntity()
				&& !(state.getBlock() instanceof com.kinetika.fluid.PipeBlock)) {
				return ActionResult.PASS; // building blocks still need a pickaxe
			}
			if (world instanceof ServerWorld serverWorld) {
				if (!player.isInCreativeMode()) {
					for (ItemStack drop : Block.getDroppedStacks(state, serverWorld, pos, world.getBlockEntity(pos), player, context.getStack())) {
						player.getInventory().offerOrDrop(drop);
					}
				}
				world.playSound(null, pos, state.getSoundGroup().getBreakSound(), SoundCategory.BLOCKS, 0.6f, 1.2f);
				world.removeBlock(pos, false);
			}
			return ActionResult.SUCCESS;
		}
		BlockState turned = turn(state, context.getSide());
		if (turned == state) {
			return ActionResult.PASS;
		}
		if (!world.isClient()) {
			world.setBlockState(pos, Block.postProcessState(turned, world, pos));
			world.playSound(null, pos, SoundEvents.BLOCK_COPPER_BULB_TURN_ON, SoundCategory.BLOCKS, 0.6f, 1.4f);
		}
		return ActionResult.SUCCESS;
	}

	private static BlockState turn(BlockState state, Direction side) {
		if (state.contains(CurvedShaftBlock.BEND)) {
			return state.cycle(CurvedShaftBlock.BEND);
		}
		if (state.contains(Properties.HORIZONTAL_FACING)) {
			return state.with(Properties.HORIZONTAL_FACING, state.get(Properties.HORIZONTAL_FACING).rotateYClockwise());
		}
		if (state.contains(Properties.FACING)) {
			if (state.getBlock() instanceof com.kinetika.logistics.FacingEntityBlock block && block.isHorizontalOnly()) {
				return state.with(Properties.FACING, state.get(Properties.FACING).rotateYClockwise());
			}
			Direction facing = state.get(Properties.FACING);
			// clicking the front or back flips the block, any other side turns it around that side
			return state.with(Properties.FACING, facing.getAxis() == side.getAxis() ? facing.getOpposite() : facing.rotateClockwise(side.getAxis()));
		}
		if (state.contains(Properties.AXIS)) {
			Direction.Axis axis = state.get(Properties.AXIS);
			Direction.Axis next = axis == side.getAxis()
				? Direction.Axis.values()[(axis.ordinal() + 1) % 3]
				: Direction.Axis.values()[3 - axis.ordinal() - side.getAxis().ordinal()];
			return state.with(Properties.AXIS, next);
		}
		return state;
	}
}
