package com.kinetika.generator;

import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.CampfireBlock;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.registry.tag.FluidTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Runs for free on whatever hot thing is underneath. */
public class ThermalEngineEntity extends GeneratorEntity {
	public ThermalEngineEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.THERMAL_ENGINE, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (world.getTime() % 20 == 0) {
			float speed = heatOf(world.getBlockState(pos.down()));
			setLit(speed > 0);
			generate(speed);
		}
	}

	private static float heatOf(BlockState below) {
		if (below.getFluidState().isIn(FluidTags.LAVA)) {
			return below.getFluidState().isStill() ? 48 : 32;
		}
		if (below.isIn(BlockTags.FIRE) || CampfireBlock.isLitCampfire(below)) {
			return 24;
		}
		return below.isOf(Blocks.MAGMA_BLOCK) ? 16 : 0;
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		if (getGeneratedSpeed() == 0) {
			lines.add(Text.translatable("hud.kinetika.needs_heat").formatted(Formatting.RED));
		}
	}
}
