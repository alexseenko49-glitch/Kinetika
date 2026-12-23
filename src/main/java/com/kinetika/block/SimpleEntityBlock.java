package com.kinetika.block;

import com.kinetika.kinetic.KineticBlock.EntityFactory;
import com.kinetika.util.SyncedBlockEntity;
import com.mojang.serialization.MapCodec;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.BlockWithEntity;
import net.minecraft.block.ShapeContext;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.block.entity.BlockEntityTicker;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.ItemStack;
import net.minecraft.screen.ScreenHandler;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Hand;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.util.shape.VoxelShapes;
import net.minecraft.world.BlockView;
import net.minecraft.world.World;

/** Non-kinetic block with a ticking {@link SyncedBlockEntity}. */
public class SimpleEntityBlock extends BlockWithEntity {
	private final EntityFactory entityFactory;
	private VoxelShape shape = VoxelShapes.fullCube();

	public SimpleEntityBlock(Settings settings, EntityFactory entityFactory) {
		super(settings);
		this.entityFactory = entityFactory;
	}

	public SimpleEntityBlock shape(VoxelShape shape) {
		this.shape = shape;
		return this;
	}

	@Override
	protected MapCodec<? extends BlockWithEntity> getCodec() {
		return MapCodec.unit(this);
	}

	@Override
	public BlockEntity createBlockEntity(BlockPos pos, BlockState state) {
		return entityFactory.create(pos, state);
	}

	@Override
	public <T extends BlockEntity> BlockEntityTicker<T> getTicker(World world, BlockState state, BlockEntityType<T> type) {
		return (w, p, s, be) -> ((SyncedBlockEntity) be).tick();
	}

	@Override
	protected VoxelShape getOutlineShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		return shape;
	}

	@Override
	protected ActionResult onUseWithItem(ItemStack stack, BlockState state, World world, BlockPos pos, PlayerEntity player, Hand hand, BlockHitResult hit) {
		return Interactions.useWithItem(stack, world, pos, player, hand, hit);
	}

	@Override
	protected ActionResult onUse(BlockState state, World world, BlockPos pos, PlayerEntity player, BlockHitResult hit) {
		return Interactions.useEmpty(world, pos, player);
	}

	@Override
	protected boolean hasComparatorOutput(BlockState state) {
		return true;
	}

	@Override
	protected int getComparatorOutput(BlockState state, World world, BlockPos pos, Direction direction) {
		return world.getBlockEntity(pos) instanceof Inventory inventory ? ScreenHandler.calculateComparatorOutput(inventory) : 0;
	}
}
