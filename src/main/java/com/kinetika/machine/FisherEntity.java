package com.kinetika.machine;

import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.ItemTransfer;
import net.minecraft.block.BlockState;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.loot.LootTables;
import net.minecraft.loot.context.LootContextParameters;
import net.minecraft.loot.context.LootContextTypes;
import net.minecraft.loot.context.LootWorldContext;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.registry.tag.FluidTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Vec3d;

import java.util.List;

/** Fishes in open water in front of and below it. Needs a 3x3 pool. */
public class FisherEntity extends KineticBlockEntity {
	private static final int CATCH_TIME = 500;
	private float progress;

	public FisherEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.FISHER, pos, state);
	}

	/** Middle of the pool, or null when there isn't enough water. */
	private BlockPos pool() {
		BlockPos center = pos.offset(getCachedState().get(HorizontalBlockBase.FACING), 2).down();
		for (BlockPos p : BlockPos.iterate(center.add(-1, 0, -1), center.add(1, 0, 1))) {
			if (!world.getFluidState(p).isIn(FluidTags.WATER)) {
				return null;
			}
		}
		return center;
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (!isTurning()) {
			return;
		}
		progress += workRate();
		if (world.getTime() % 10 != 0) {
			return;
		}
		BlockPos pool = pool();
		setLit(pool != null);
		if (pool == null) {
			progress = 0;
			return;
		}
		world.spawnParticles(ParticleTypes.FISHING, pool.getX() + 0.5, pool.getY() + 1, pool.getZ() + 0.5, 2, 0.3, 0, 0.3, 0.02);
		if (progress < CATCH_TIME) {
			return;
		}
		progress = 0;
		Direction facing = getCachedState().get(HorizontalBlockBase.FACING);
		LootWorldContext context = new LootWorldContext.Builder(world)
			.add(LootContextParameters.ORIGIN, Vec3d.ofCenter(pool))
			.add(LootContextParameters.TOOL, new ItemStack(Items.FISHING_ROD))
			.build(LootContextTypes.FISHING);
		var table = world.getServer().getReloadableRegistries().getLootTable(LootTables.FISHING_GAMEPLAY);
		for (ItemStack stack : table.generateLoot(context)) {
			ItemTransfer.collect(world, pos, facing, pos.up(), stack);
		}
		world.playSound(null, pool, SoundEvents.ENTITY_FISHING_BOBBER_SPLASH, SoundCategory.BLOCKS, 0.4f, 1);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		if (pool() == null) {
			lines.add(Text.translatable("hud.kinetika.needs_pool").formatted(Formatting.RED));
		}
	}
}
