package com.kinetika.fluid;

import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.FluidBlock;
import net.minecraft.entity.Entity;
import net.minecraft.entity.EntityCollisionHandler;
import net.minecraft.fluid.FlowableFluid;
import net.minecraft.fluid.Fluid;
import net.minecraft.fluid.FluidState;
import net.minecraft.item.Item;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundEvent;
import net.minecraft.sound.SoundEvents;
import net.minecraft.state.StateManager;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.BlockView;
import net.minecraft.world.World;
import net.minecraft.world.WorldAccess;
import net.minecraft.world.WorldView;

import java.util.Optional;

/** Crude oil, refined oil and diesel: finite liquids that flow slower the thicker they are. */
public abstract class OilFluid extends FlowableFluid {
	/** Everything that belongs to one liquid. The members are filled in while the registries load. */
	public static final class Kind {
		public final String name;
		private final int tickRate;
		public OilFluid still;
		public OilFluid flowing;
		public FluidBlock block;
		public Item bucket;

		public Kind(String name, int tickRate) {
			this.name = name;
			this.tickRate = tickRate;
		}
	}

	protected final Kind kind;

	protected OilFluid(Kind kind) {
		this.kind = kind;
	}

	@Override
	public Fluid getFlowing() {
		return kind.flowing;
	}

	@Override
	public Fluid getStill() {
		return kind.still;
	}

	@Override
	public Item getBucketItem() {
		return kind.bucket;
	}

	@Override
	protected boolean isInfinite(ServerWorld world) {
		return false;
	}

	@Override
	protected void beforeBreakingBlock(WorldAccess world, BlockPos pos, BlockState state) {
		Block.dropStacks(state, world, pos, state.hasBlockEntity() ? world.getBlockEntity(pos) : null);
	}

	/** Thick enough to wade through; it slowly lifts whatever is in it, and the shore can be climbed. */
	@Override
	protected void onEntityCollision(World world, BlockPos pos, Entity entity, EntityCollisionHandler handler) {
		Vec3d v = entity.getVelocity();
		double y = entity.horizontalCollision ? 0.3 : v.y < 0.1 ? v.y * 0.7 + 0.09 : v.y;
		entity.setVelocity(v.x * 0.75, y, v.z * 0.75);
		entity.onLanding();
	}

	@Override
	public int getMaxFlowDistance(WorldView world) {
		return 3;
	}

	@Override
	public int getLevelDecreasePerBlock(WorldView world) {
		return 2;
	}

	@Override
	public int getTickRate(WorldView world) {
		return kind.tickRate;
	}

	@Override
	public BlockState toBlockState(FluidState state) {
		return kind.block.getDefaultState().with(FluidBlock.LEVEL, getBlockStateLevel(state));
	}

	@Override
	public boolean matchesType(Fluid fluid) {
		return fluid == kind.still || fluid == kind.flowing;
	}

	@Override
	public boolean canBeReplacedWith(FluidState state, BlockView world, BlockPos pos, Fluid fluid, Direction direction) {
		return false;
	}

	@Override
	protected float getBlastResistance() {
		return 100;
	}

	@Override
	public Optional<SoundEvent> getBucketFillSound() {
		return Optional.of(SoundEvents.ITEM_BUCKET_FILL);
	}

	public static class Flowing extends OilFluid {
		public Flowing(Kind kind) {
			super(kind);
		}

		@Override
		protected void appendProperties(StateManager.Builder<Fluid, FluidState> builder) {
			super.appendProperties(builder);
			builder.add(LEVEL);
		}

		@Override
		public int getLevel(FluidState state) {
			return state.get(LEVEL);
		}

		@Override
		public boolean isStill(FluidState state) {
			return false;
		}
	}

	public static class Still extends OilFluid {
		public Still(Kind kind) {
			super(kind);
		}

		@Override
		public int getLevel(FluidState state) {
			return 8;
		}

		@Override
		public boolean isStill(FluidState state) {
			return true;
		}
	}
}
