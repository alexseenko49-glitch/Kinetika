package com.kinetika.generator;

import com.kinetika.block.FacingBlockBase;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;

import java.util.List;

/** Needs a free 5x5 area in front and open sky; turns faster high up and in storms. */
public class WindmillEntity extends GeneratorEntity {
	private static final int RADIUS = 2;

	public WindmillEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.WINDMILL, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (world.getTime() % 40 != 0) {
			return;
		}
		Direction facing = getCachedState().get(FacingBlockBase.FACING);
		if (facing.getAxis().isVertical() || !world.isSkyVisible(pos.offset(facing)) || !hasRoom(world, facing)) {
			generate(0);
			return;
		}
		float speed = Math.clamp(8 + 4 * ((pos.getY() - 64) / 24), 8, 32);
		if (world.isThundering()) {
			speed *= 2;
		} else if (world.isRaining()) {
			speed *= 1.5f;
		}
		generate(speed);
	}

	private boolean hasRoom(ServerWorld world, Direction facing) {
		BlockPos center = pos.offset(facing);
		Direction side = facing.rotateYClockwise();
		for (int a = -RADIUS; a <= RADIUS; a++) {
			for (int b = -RADIUS; b <= RADIUS; b++) {
				BlockPos p = center.offset(side, a).up(b);
				if (!world.getBlockState(p).getCollisionShape(world, p).isEmpty()) {
					return false;
				}
			}
		}
		return true;
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		if (getGeneratedSpeed() == 0) {
			lines.add(Text.translatable("hud.kinetika.needs_wind").formatted(Formatting.RED));
		}
	}
}
