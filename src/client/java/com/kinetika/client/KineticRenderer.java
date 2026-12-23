package com.kinetika.client;

import com.kinetika.block.CurvedShaftBlock;
import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.kinetic.CogType;
import com.kinetika.kinetic.KineticBlock;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.logistics.EjectorEntity;
import com.kinetika.machine.StrokeEntity;
import com.kinetika.machine.WinderEntity;
import com.kinetika.registry.KBlocks;
import net.fabricmc.fabric.api.client.model.loading.v1.ExtraModelKey;
import net.minecraft.block.Block;
import net.minecraft.block.BlockRenderType;
import net.minecraft.block.BlockState;
import net.minecraft.client.item.ItemModelManager;
import net.minecraft.client.render.OverlayTexture;
import net.minecraft.client.render.TexturedRenderLayers;
import net.minecraft.client.render.block.entity.BlockEntityRenderer;
import net.minecraft.client.render.block.entity.BlockEntityRendererFactory;
import net.minecraft.client.render.block.entity.state.BlockEntityRenderState;
import net.minecraft.client.render.command.ModelCommandRenderer;
import net.minecraft.client.render.command.OrderedRenderCommandQueue;
import net.minecraft.client.render.item.ItemRenderState;
import net.minecraft.client.render.model.BlockStateModel;
import net.minecraft.client.render.state.CameraRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.item.ItemDisplayContext;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.util.math.Direction.AxisDirection;
import net.minecraft.util.math.MathHelper;
import net.minecraft.util.math.RotationAxis;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.World;
import org.joml.Matrix4f;

import java.util.ArrayList;
import java.util.List;

/** Draws the moving parts of every kinetic block: shaft ends for all of them plus whatever each machine moves. */
public class KineticRenderer<T extends KineticBlockEntity> implements BlockEntityRenderer<T, KineticRenderer.State> {
	private static final float DEG = MathHelper.RADIANS_PER_DEGREE;

	private record Part(BlockStateModel model, Matrix4f transform) {
	}

	public static class State extends BlockEntityRenderState {
		private final List<Part> parts = new ArrayList<>();
		private final ItemRenderState item = new ItemRenderState();

		private void add(ExtraModelKey<BlockStateModel> key, Matrix4f transform) {
			BlockStateModel model = PartModels.get(key);
			if (model != null) {
				parts.add(new Part(model, transform));
			}
		}
	}

	private final ItemModelManager itemModels;
	private final boolean large;

	public KineticRenderer(BlockEntityRendererFactory.Context context, boolean large) {
		this.itemModels = context.itemModelManager();
		this.large = large;
	}

	@Override
	public State createRenderState() {
		return new State();
	}

	@Override
	public boolean rendersOutsideBoundingBox() {
		return large;
	}

	@Override
	public int getRenderDistance() {
		return large ? 192 : 96;
	}

	@Override
	public void updateRenderState(T be, State state, float tickProgress, Vec3d camera, ModelCommandRenderer.CrumblingOverlayCommand crumbling) {
		BlockEntityRenderer.super.updateRenderState(be, state, tickProgress, camera, crumbling);
		state.parts.clear();
		state.item.clear();
		World world = be.getWorld();
		if (world == null || !(be.getCachedState().getBlock() instanceof KineticBlock block)) {
			return;
		}
		BlockState blockState = be.getCachedState();
		double degrees = (world.getTime() + tickProgress) * be.getSpeed() * 0.3; // RPM to degrees
		addShafts(be, block, blockState, degrees, state);
		addMachineParts(be, block, blockState, degrees, tickProgress, state);
		if (be instanceof WinderEntity winder) {
			var stack = winder.getStack(0).isEmpty() ? winder.getStack(1) : winder.getStack(0);
			itemModels.clearAndUpdate(state.item, stack, ItemDisplayContext.FIXED, world, null, 0);
		}
	}

	private void addShafts(T be, KineticBlock block, BlockState state, double degrees, State out) {
		if (state.getRenderType() == BlockRenderType.INVISIBLE) {
			return;
		}
		for (Direction face : Direction.values()) {
			if (block.hasShaft(state, face) && !(block == KBlocks.GLASS_ENCASED_SHAFT || block == KBlocks.LIFT_CHUTE && face.getAxis().isVertical())) {
				BlockPos neighbor = be.getPos().offset(face);
				if (!be.getWorld().getBlockState(neighbor).isOpaqueFullCube()) {
					Matrix4f at = spin(face, degrees * block.faceFactor(state, face));
					if (block instanceof CurvedShaftBlock) {
						at.translate(0, 1, 0).scale(1, 0.4f, 1).translate(0, -1, 0); // only the ends look out of the sleeve
					}
					out.add(PartModels.SHAFT_STUB, at);
				}
			}
		}
	}

	private void addMachineParts(T be, KineticBlock kinetic, BlockState state, double degrees, float tickProgress, State out) {
		Block block = state.getBlock();
		Direction dir = kinetic.getPartDirection(state);
		if (block == KBlocks.SHAFT) {
			out.add(PartModels.SHAFT, spin(dir, degrees));
		} else if (kinetic.getCog(state) != CogType.NONE && state.getRenderType() == BlockRenderType.INVISIBLE) {
			out.add(PartModels.SHAFT, spin(dir, degrees));
			var wheel = block == KBlocks.STEEL_COGWHEEL ? PartModels.STEEL_COGWHEEL : block == KBlocks.LARGE_STEEL_COGWHEEL ? PartModels.LARGE_STEEL_COGWHEEL
				: block == KBlocks.BRONZE_COGWHEEL ? PartModels.BRONZE_COGWHEEL : block == KBlocks.LARGE_BRONZE_COGWHEEL ? PartModels.LARGE_BRONZE_COGWHEEL
				: kinetic.getCog(state) == CogType.SMALL ? PartModels.COGWHEEL : PartModels.LARGE_COGWHEEL;
			out.add(wheel, spin(dir, degrees + meshOffset(be.getPos(), dir.getAxis(), kinetic.getCog(state))));
		} else if (block == KBlocks.MECHANICAL_PUMP || block == KBlocks.BRONZE_MECHANICAL_PUMP) {
			out.add(PartModels.PUMP_GEAR, spin(dir, degrees + dir.getDirection().offset() * meshOffset(be.getPos(), dir.getAxis(), CogType.SMALL)));
		} else if (block == KBlocks.FLYWHEEL) {
			out.add(PartModels.SHAFT, spin(dir, degrees));
			out.add(PartModels.FLYWHEEL, spin(dir, degrees));
		} else if (block == KBlocks.STEEL_FLYWHEEL) {
			out.add(PartModels.SHAFT, spin(dir, degrees));
			out.add(PartModels.STEEL_FLYWHEEL, spin(dir, degrees));
		} else if (block == KBlocks.GLASS_ENCASED_SHAFT) {
			out.add(PartModels.SHAFT, spin(dir, degrees));
		} else if (block == KBlocks.TUNNEL_BORER) {
			// the cutter head covers most of the 3x3 face
			out.add(PartModels.BORER_HEAD, spin(dir, degrees).translate(0.5f, 0, 0.5f).scale(2.7f, 1, 2.7f).translate(-0.5f, 0, -0.5f));
		} else if (block == KBlocks.SPEED_GAUGE) {
			out.add(PartModels.NEEDLE, needle(state, Math.abs(be.getSpeed()) / 256f));
		} else if (block == KBlocks.STRESS_GAUGE) {
			out.add(PartModels.NEEDLE, needle(state, be.getCapacity() == 0 ? 0 : be.getLoad() / be.getCapacity()));
		} else if (block == KBlocks.HAND_CRANK) {
			out.add(PartModels.CRANK, spin(dir, degrees));
		} else if (block == KBlocks.WATER_WHEEL) {
			out.add(PartModels.SHAFT, spin(dir, degrees));
			out.add(PartModels.WATER_WHEEL, spin(dir, degrees));
		} else if (block == KBlocks.WINDMILL) {
			// element coordinates end at 1.5 blocks from the middle, the sails are 2.4 long
			out.add(PartModels.WINDMILL, spin(dir, degrees).translate(0.5f, 0.5f, 0.5f).scale(1.6f, 1, 1.6f).translate(-0.5f, -0.5f, -0.5f));
			out.add(PartModels.SHAFT, spin(dir, degrees));
		} else if (block == KBlocks.STEAM_ENGINE) {
			out.add(PartModels.PISTON, new Matrix4f().translate(0, (float) Math.sin(degrees * DEG) * 0.09f, 0));
		} else if (block == KBlocks.MILLSTONE) {
			out.add(PartModels.MILLSTONE, spin(Direction.UP, degrees));
		} else if (block == KBlocks.FLUID_MIXER) {
			out.add(PartModels.BLENDER, spin(Direction.UP, degrees * 2));
		} else if (block == KBlocks.CENTRIFUGE) {
			out.add(PartModels.DRUM, spin(Direction.UP, degrees * 3));
		} else if (block == KBlocks.SPRINKLER) {
			out.add(PartModels.SPRINKLER_HEAD, spin(Direction.UP, degrees));
		} else if (block == KBlocks.CRUSHER) {
			rollers(PartModels.CRUSHER_ROLLER, dir, 0.25f, degrees, false, out);
		} else if (block == KBlocks.ROLLING_MILL) {
			rollers(PartModels.MILL_ROLLER, dir, 0.155f, degrees, true, out);
		} else if (be instanceof StrokeEntity stroke) {
			float t = stroke.getStroke(tickProgress);
			boolean press = block == KBlocks.MECHANICAL_PRESS;
			float depth = press ? pressCurve(t) * 0.92f : MathHelper.clamp(Math.min(t, 1 - t) * 6, 0, 1) * 0.95f;
			Matrix4f at = new Matrix4f().translate(0, -depth, 0);
			if (press) {
				out.add(PartModels.PRESS_HEAD, at.mul(horizontal(state)));
			} else {
				out.add(PartModels.WHISK, at.mul(spin(Direction.UP, degrees * (stroke.isRunning() ? 2 : 1))));
			}
		} else if (block == KBlocks.MECHANICAL_SAW) {
			out.add(PartModels.SAW_BLADE, sawBlade(dir, degrees * 3));
		} else if (block == KBlocks.MECHANICAL_DRILL) {
			out.add(PartModels.DRILL_BIT, spin(dir, degrees));
		} else if (block == KBlocks.MECHANICAL_FAN) {
			out.add(PartModels.FAN_BLADES, spin(dir, degrees * 2));
		} else if (block == KBlocks.BLADE_ROTOR) {
			out.add(PartModels.ROTOR, spin(dir, degrees * 2));
		} else if (block == KBlocks.MECHANICAL_HARVESTER) {
			Direction front = state.get(HorizontalBlockBase.FACING);
			Matrix4f at = new Matrix4f().translate(front.getOffsetX() * 0.44f, -0.1f, front.getOffsetZ() * 0.44f);
			out.add(PartModels.HARVESTER_BLADE, at.mul(spin(dir, degrees)));
		} else if (be instanceof EjectorEntity ejector) {
			float t = ejector.animation + tickProgress;
			float tilt = t < 2 ? t / 2 : Math.max(0, 1 - (t - 2) / 8);
			// the plate hinges on its front edge
			out.add(PartModels.EJECTOR_PLATE, horizontal(state).translate(0.5f, 0.8f, 0).rotateX(-55 * DEG * tilt).translate(-0.5f, -0.8f, 0));
		}
	}

	private static void rollers(ExtraModelKey<BlockStateModel> model, Direction axis, float spread, double degrees, boolean stacked, State out) {
		Direction side = axis.getAxis() == Axis.X ? Direction.SOUTH : Direction.EAST;
		for (int i = -1; i <= 1; i += 2) {
			Matrix4f at = stacked
				? new Matrix4f().translate(0, 0.19f + i * spread, 0)
				: new Matrix4f().translate(side.getOffsetX() * spread * i, 0.25f, side.getOffsetZ() * spread * i);
			out.add(model, at.mul(spin(axis, degrees * i + (i > 0 ? 22.5 : 0))));
		}
	}

	/** Fast down, short stop at the bottom, slow up. */
	private static float pressCurve(float t) {
		if (t < 0.35f) {
			return 0;
		}
		if (t < 0.5f) {
			float x = (t - 0.35f) / 0.15f;
			return x * x;
		}
		return t < 0.6f ? 1 : 1 - (t - 0.6f) / 0.4f;
	}

	/** Turns gears by half a tooth on every other position so that neighbours interlock. */
	private static double meshOffset(BlockPos pos, Axis axis, CogType type) {
		int parity = Math.floorMod(pos.getX() + pos.getY() + pos.getZ() - pos.getComponentAlongAxis(axis), 2);
		return type == CogType.LARGE ? (1 - parity) * 11.25 : parity * 22.5;
	}

	/** Points an upright part at {@code dir} and turns it {@code degrees} around the positive axis. */
	private static Matrix4f spin(Direction dir, double degrees) {
		float angle = (float) (degrees * (dir.getDirection() == AxisDirection.POSITIVE ? 1 : -1) % 360) * DEG;
		return new Matrix4f().translate(0.5f, 0.5f, 0.5f).rotate(dir.getRotationQuaternion()).rotateY(angle).translate(-0.5f, -0.5f, -0.5f);
	}

	/** Rotation for parts authored for a block facing north. */
	private static Matrix4f horizontal(BlockState state) {
		float yaw = state.get(HorizontalBlockBase.FACING).getPositiveHorizontalDegrees();
		return new Matrix4f().translate(0.5f, 0.5f, 0.5f).rotateY((180 - yaw) * DEG).translate(-0.5f, -0.5f, -0.5f);
	}

	private static Matrix4f needle(BlockState state, float value) {
		float angle = (-120 + 240 * MathHelper.clamp(value, 0, 1.08f)) * DEG;
		return horizontal(state).translate(0.5f, 0.5f, 0).rotateZ(angle).translate(-0.5f, -0.5f, 0);
	}

	/** The blade stands in the plane of the facing and turns around a cross axis at the front of the block. */
	private static Matrix4f sawBlade(Direction dir, double degrees) {
		return new Matrix4f().translate(0.5f, 0.5f, 0.5f).rotate(dir.getRotationQuaternion()).translate(0, 0.42f, 0)
			.rotateX((float) (degrees % 360) * DEG).translate(-0.5f, -0.5f, -0.5f);
	}

	@Override
	public void render(State state, MatrixStack matrices, OrderedRenderCommandQueue queue, CameraRenderState camera) {
		for (Part part : state.parts) {
			matrices.push();
			matrices.multiplyPositionMatrix(part.transform);
			queue.submitBlockStateModel(matrices, TexturedRenderLayers.getEntityCutout(), part.model, 1, 1, 1, state.lightmapCoordinates, OverlayTexture.DEFAULT_UV, 0);
			matrices.pop();
		}
		if (!state.item.isEmpty()) {
			matrices.push();
			matrices.translate(0.5f, 0.86f, 0.5f);
			matrices.multiply(RotationAxis.POSITIVE_X.rotationDegrees(90));
			matrices.scale(0.5f, 0.5f, 0.5f);
			state.item.render(matrices, queue, state.lightmapCoordinates, OverlayTexture.DEFAULT_UV, 0);
			matrices.pop();
		}
	}
}
