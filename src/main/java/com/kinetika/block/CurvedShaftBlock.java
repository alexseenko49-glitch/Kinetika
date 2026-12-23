package com.kinetika.block;

import com.kinetika.kinetic.KineticBlock;
import com.kinetika.kinetic.KineticBlockEntity;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.ShapeContext;
import net.minecraft.item.ItemPlacementContext;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.EnumProperty;
import net.minecraft.util.BlockMirror;
import net.minecraft.util.BlockRotation;
import net.minecraft.util.StringIdentifiable;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.util.math.Vec3d;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.util.shape.VoxelShapes;
import net.minecraft.world.BlockView;
import net.minecraft.world.World;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/** A flexible shaft that leads rotation around a corner between any two faces that meet at an edge. */
public class CurvedShaftBlock extends KineticBlock {
	public enum Bend implements StringIdentifiable {
		UP_NORTH, UP_EAST, UP_SOUTH, UP_WEST, DOWN_NORTH, DOWN_EAST, DOWN_SOUTH, DOWN_WEST, NORTH_EAST, SOUTH_EAST, SOUTH_WEST, NORTH_WEST;

		public final Direction a;
		public final Direction b;

		Bend() {
			String[] names = name().split("_");
			a = Direction.valueOf(names[0]);
			b = Direction.valueOf(names[1]);
		}

		/** The bend between two faces, or null when they are the same or opposite. */
		public static Bend of(Direction a, Direction b) {
			for (Bend bend : values()) {
				if (bend.a == a && bend.b == b || bend.a == b && bend.b == a) {
					return bend;
				}
			}
			return null;
		}

		@Override
		public String asString() {
			return name().toLowerCase(Locale.ROOT);
		}
	}

	public static final EnumProperty<Bend> BEND = EnumProperty.of("bend", Bend.class);
	private static final VoxelShape CORE = Block.createCuboidShape(4, 4, 4, 12, 12, 12);

	public CurvedShaftBlock(Settings settings) {
		super(settings, KineticBlockEntity::new);
		setDefaultState(getDefaultState().with(BEND, Bend.DOWN_EAST));
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		builder.add(BEND);
	}

	/**
	 * Connects shafts that already point at this place. Whatever stays open goes to the clicked block first and then to
	 * the side of the face that was clicked.
	 */
	@Override
	public BlockState getPlacementState(ItemPlacementContext ctx) {
		World world = ctx.getWorld();
		BlockPos pos = ctx.getBlockPos();
		Direction side = ctx.getSide();
		List<Direction> wanted = new ArrayList<>();
		for (Direction dir : Direction.values()) {
			BlockState neighbor = world.getBlockState(pos.offset(dir));
			if (neighbor.getBlock() instanceof KineticBlock kinetic && kinetic.hasShaft(neighbor, dir.getOpposite())) {
				wanted.add(dir == side.getOpposite() ? 0 : wanted.size(), dir);
			}
		}
		wanted.add(side.getOpposite());
		Vec3d hit = ctx.getHitPos().subtract(Vec3d.ofCenter(pos.offset(side.getOpposite())));
		Direction towards = null;
		double furthest = -1;
		for (Direction dir : Direction.values()) {
			double distance = hit.dotProduct(Vec3d.of(dir.getVector()));
			if (dir.getAxis() != side.getAxis() && distance > furthest) {
				furthest = distance;
				towards = dir;
			}
		}
		wanted.add(towards);
		for (int j = 1; j < wanted.size(); j++) {
			for (int i = 0; i < j; i++) {
				Bend bend = Bend.of(wanted.get(i), wanted.get(j));
				if (bend != null) {
					return getDefaultState().with(BEND, bend);
				}
			}
		}
		return getDefaultState();
	}

	@Override
	protected BlockState rotate(BlockState state, BlockRotation rotation) {
		Bend bend = state.get(BEND);
		return state.with(BEND, Bend.of(rotation.rotate(bend.a), rotation.rotate(bend.b)));
	}

	@Override
	protected BlockState mirror(BlockState state, BlockMirror mirror) {
		Bend bend = state.get(BEND);
		return state.with(BEND, Bend.of(mirror.apply(bend.a), mirror.apply(bend.b)));
	}

	@Override
	public Axis getAxis(BlockState state) {
		return state.get(BEND).a.getAxis();
	}

	@Override
	public boolean hasShaft(BlockState state, Direction face) {
		Bend bend = state.get(BEND);
		return face == bend.a || face == bend.b;
	}

	/** What spins clockwise going in still spins clockwise coming out, seen along the way of the shaft. */
	@Override
	public float faceFactor(BlockState state, Direction face) {
		return face.getDirection().offset() * (face == state.get(BEND).a ? 1 : -1);
	}

	@Override
	protected VoxelShape getOutlineShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		Bend bend = state.get(BEND);
		return VoxelShapes.union(CORE, arm(bend.a), arm(bend.b));
	}

	private static VoxelShape arm(Direction d) {
		return Block.createCuboidShape(d == Direction.WEST ? 0 : 4, d == Direction.DOWN ? 0 : 4, d == Direction.NORTH ? 0 : 4,
			d == Direction.EAST ? 16 : 12, d == Direction.UP ? 16 : 12, d == Direction.SOUTH ? 16 : 12);
	}
}
