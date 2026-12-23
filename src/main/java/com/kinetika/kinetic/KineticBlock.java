package com.kinetika.kinetic;

import com.kinetika.block.Interactions;
import com.kinetika.util.SyncedBlockEntity;
import com.mojang.serialization.MapCodec;
import net.minecraft.block.Block;
import net.minecraft.block.BlockRenderType;
import net.minecraft.block.BlockState;
import net.minecraft.block.BlockWithEntity;
import net.minecraft.block.ShapeContext;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.block.entity.BlockEntityTicker;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.screen.ScreenHandler;
import net.minecraft.inventory.Inventory;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Hand;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.world.BlockView;
import net.minecraft.world.World;

/** Any block that takes part in a rotational network. */
public abstract class KineticBlock extends BlockWithEntity {
	@FunctionalInterface
	public interface EntityFactory {
		BlockEntity create(BlockPos pos, BlockState state);
	}

	private final EntityFactory entityFactory;
	/** Stress units consumed per RPM. */
	public float stressImpact;
	/** Stress units provided per RPM, for generators. */
	public float capacityPerRpm;
	private boolean invisible;
	private VoxelShape shape;

	protected KineticBlock(Settings settings, EntityFactory entityFactory) {
		super(settings);
		this.entityFactory = entityFactory;
	}

	@SuppressWarnings("unchecked")
	public <T extends KineticBlock> T impact(float perRpm) {
		stressImpact = perRpm;
		return (T) this;
	}

	@SuppressWarnings("unchecked")
	public <T extends KineticBlock> T capacity(float perRpm) {
		capacityPerRpm = perRpm;
		return (T) this;
	}

	/** The whole block is drawn by its block entity renderer. */
	@SuppressWarnings("unchecked")
	public <T extends KineticBlock> T invisible() {
		invisible = true;
		return (T) this;
	}

	@SuppressWarnings("unchecked")
	public <T extends KineticBlock> T shape(double x0, double y0, double z0, double x1, double y1, double z1) {
		shape = Block.createCuboidShape(x0, y0, z0, x1, y1, z1);
		return (T) this;
	}

	// ---- network contract ----

	public abstract boolean hasShaft(BlockState state, Direction face);

	/** Speed of the shaft at {@code face} relative to the speed of the block. */
	public float faceFactor(BlockState state, Direction face) {
		return 1;
	}

	public abstract Axis getAxis(BlockState state);

	public CogType getCog(BlockState state) {
		return CogType.NONE;
	}

	/** Extra link to the neighbour in {@code dir} (belts, chains); 0 when there is none. */
	public float linkRatio(BlockState self, BlockState other, Direction dir) {
		return 0;
	}

	/** Where moving parts of this block point; part models are authored pointing up. */
	public Direction getPartDirection(BlockState state) {
		return Direction.from(getAxis(state), Direction.AxisDirection.POSITIVE);
	}

	// ---- vanilla plumbing ----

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
	protected BlockRenderType getRenderType(BlockState state) {
		return invisible ? BlockRenderType.INVISIBLE : BlockRenderType.MODEL;
	}

	@Override
	protected VoxelShape getOutlineShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		return shape != null ? shape : super.getOutlineShape(state, world, pos, context);
	}

	@Override
	protected void onBlockAdded(BlockState state, World world, BlockPos pos, BlockState oldState, boolean notify) {
		super.onBlockAdded(state, world, pos, oldState, notify);
		KineticSolver.markAreaDirty(world, pos);
	}

	@Override
	protected void onStateReplaced(BlockState state, ServerWorld world, BlockPos pos, boolean moved) {
		super.onStateReplaced(state, world, pos, moved);
		KineticSolver.markAreaDirty(world, pos);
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

	/** Machines with an inventory report how full it is, everything else how fast it turns. */
	@Override
	protected int getComparatorOutput(BlockState state, World world, BlockPos pos, Direction direction) {
		BlockEntity be = world.getBlockEntity(pos);
		if (be instanceof Inventory inventory) {
			return ScreenHandler.calculateComparatorOutput(inventory);
		}
		return be instanceof KineticBlockEntity kinetic ? speedSignal(kinetic.getSpeed()) : 0;
	}

	public static int speedSignal(float speed) {
		return speed == 0 ? 0 : Math.clamp(Math.round(Math.abs(speed) / 256f * 15f), 1, 15);
	}
}
