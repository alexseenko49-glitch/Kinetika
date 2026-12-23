package com.kinetika.generator;

import com.kinetika.block.AxisBlock;
import com.kinetika.kinetic.KineticSolver;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.fluid.FlowableFluid;
import net.minecraft.fluid.FluidState;
import net.minecraft.registry.tag.FluidTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Vec3d;

import java.util.List;

/** Turned by flowing water touching its rim; the direction follows the current. */
public class WaterWheelEntity extends GeneratorEntity {
	public WaterWheelEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.WATER_WHEEL, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (world.getTime() % 20 != 0) {
			return;
		}
		Direction.Axis axis = getCachedState().get(AxisBlock.AXIS);
		if (axis == Direction.Axis.Y) {
			generate(0);
			return;
		}
		Vec3d axisVector = Vec3d.of(Direction.from(axis, Direction.AxisDirection.POSITIVE).getVector());
		double torque = 0;
		Direction[] plane = KineticSolver.perpendicular(axis);
		for (int i = 0; i < 4; i++) {
			torque += torqueAt(world, pos.offset(plane[i]), axisVector);
			torque += torqueAt(world, pos.offset(plane[i]).offset(plane[(i + 1) % 4]), axisVector) * 0.7;
		}
		double strength = Math.abs(torque);
		generate(strength < 0.2 ? 0 : (float) Math.signum(torque) * Math.clamp(8 * Math.round(strength), 8, 24));
	}

	private double torqueAt(ServerWorld world, BlockPos at, Vec3d axis) {
		FluidState fluid = world.getFluidState(at);
		if (!fluid.isIn(FluidTags.WATER)) {
			return 0;
		}
		boolean falling = !fluid.isStill() && fluid.contains(FlowableFluid.FALLING) && fluid.get(FlowableFluid.FALLING);
		Vec3d flow = falling ? new Vec3d(0, -1, 0) : fluid.getVelocity(world, at);
		Vec3d arm = Vec3d.of(at.subtract(pos)).normalize();
		return axis.dotProduct(arm.crossProduct(flow));
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		if (getGeneratedSpeed() == 0) {
			lines.add(Text.translatable("hud.kinetika.needs_flow").formatted(Formatting.RED));
		}
	}
}
