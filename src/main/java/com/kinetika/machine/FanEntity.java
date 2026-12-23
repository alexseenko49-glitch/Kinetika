package com.kinetika.machine;

import com.kinetika.block.FacingBlockBase;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.logistics.DepotEntity;
import com.kinetika.recipe.MachineRecipe;
import com.kinetika.recipe.MachineType;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.block.CampfireBlock;
import net.minecraft.entity.Entity;
import net.minecraft.entity.ItemEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleEffect;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.recipe.RecipeType;
import net.minecraft.recipe.input.SingleStackRecipeInput;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.registry.tag.FluidTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Vec3d;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * Blows entities away. If the air first passes water, lava or fire, it also washes, blasts or smokes the items it
 * hits: loose ones and those on depots.
 */
public class FanEntity extends KineticBlockEntity {
	private enum Air {PLAIN, WASHING, BLASTING, SMOKING}

	private static final int PROCESS_TIME = 120;
	private final Map<UUID, Float> progress = new HashMap<>();
	private final Map<BlockPos, Float> depotProgress = new HashMap<>();

	public FanEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.FAN, pos, state);
	}

	private Direction facing() {
		return getCachedState().get(FacingBlockBase.FACING);
	}

	private int range() {
		int max = isTurning() ? Math.clamp((int) (Math.abs(getSpeed()) / 12), 2, 12) : 0;
		for (int i = 1; i <= max; i++) {
			BlockPos p = pos.offset(facing(), i);
			if (world.getBlockState(p).isSolidBlock(world, p)) {
				return i - 1;
			}
		}
		return max;
	}

	private Air airKind() {
		BlockState state = world.getBlockState(pos.offset(facing()));
		if (state.getFluidState().isIn(FluidTags.WATER)) {
			return Air.WASHING;
		}
		if (state.getFluidState().isIn(FluidTags.LAVA)) {
			return Air.BLASTING;
		}
		return state.isIn(BlockTags.FIRE) || CampfireBlock.isLitCampfire(state) ? Air.SMOKING : Air.PLAIN;
	}

	private void push(List<? extends Entity> entities) {
		Vec3d dir = Vec3d.of(facing().getVector());
		for (Entity entity : entities) {
			double strength = Math.min(0.12, 0.03 + Math.abs(getSpeed()) / 2500) * (entity.isSneaking() ? 0.2 : 1);
			double current = entity.getVelocity().dotProduct(dir);
			if (current < Math.abs(getSpeed()) / 128.0 + 0.1) {
				entity.setVelocity(entity.getVelocity().add(dir.multiply(strength)));
				entity.fallDistance = 0;
			}
		}
	}

	private Box stream(int range) {
		Vec3d reach = Vec3d.of(facing().getVector()).multiply(range - 1);
		return new Box(pos.offset(facing())).stretch(reach);
	}

	@Override
	protected void clientTick() {
		int range = range();
		if (range == 0) {
			return;
		}
		push(world.getEntitiesByClass(PlayerEntity.class, stream(range), p -> p.isMainPlayer() && !p.getAbilities().flying && !p.isSpectator()));
		if (world.getRandom().nextInt(3) == 0) {
			ParticleEffect particle = switch (airKind()) {
				case PLAIN -> ParticleTypes.WHITE_SMOKE;
				case WASHING -> ParticleTypes.SPLASH;
				case BLASTING -> ParticleTypes.FLAME;
				case SMOKING -> ParticleTypes.SMOKE;
			};
			Direction f = facing();
			var random = world.getRandom();
			double v = 0.15;
			world.addParticleClient(particle,
				pos.getX() + 0.5 + f.getOffsetX() * 0.6 + (random.nextDouble() - 0.5) * 0.7 * (1 - Math.abs(f.getOffsetX())),
				pos.getY() + 0.5 + f.getOffsetY() * 0.6 + (random.nextDouble() - 0.5) * 0.7 * (1 - Math.abs(f.getOffsetY())),
				pos.getZ() + 0.5 + f.getOffsetZ() * 0.6 + (random.nextDouble() - 0.5) * 0.7 * (1 - Math.abs(f.getOffsetZ())),
				f.getOffsetX() * v, f.getOffsetY() * v, f.getOffsetZ() * v);
		}
	}

	@Override
	protected void serverTick(ServerWorld world) {
		int range = range();
		if (range == 0) {
			return;
		}
		Box stream = stream(range);
		push(world.getEntitiesByClass(Entity.class, stream, e -> !(e instanceof PlayerEntity)));
		Air air = airKind();
		if (air == Air.PLAIN) {
			progress.clear();
			depotProgress.clear();
			return;
		}
		Map<UUID, Float> seen = new HashMap<>();
		for (ItemEntity entity : world.getEntitiesByClass(ItemEntity.class, stream, e -> true)) {
			float done = progress.getOrDefault(entity.getUuid(), 0f) + workRate();
			if (done >= PROCESS_TIME) {
				done = 0;
				processEntity(world, entity, air);
			}
			seen.put(entity.getUuid(), done);
		}
		progress.clear();
		progress.putAll(seen);
		for (int i = 1; i <= range; i++) {
			BlockPos p = pos.offset(facing(), i);
			// depots stand in the stream or directly under it
			for (BlockPos at : new BlockPos[]{p, p.down()}) {
				if (world.getBlockEntity(at) instanceof DepotEntity depot && !depot.getStack(0).isEmpty()) {
					float done = depotProgress.getOrDefault(at, 0f) + workRate();
					if (done >= PROCESS_TIME) {
						done = 0;
						processDepot(world, depot, air);
					}
					depotProgress.put(at, done);
				} else {
					depotProgress.remove(at);
				}
			}
		}
	}

	/** Results for a single item, or an empty list when the air does nothing to it. */
	private List<ItemStack> results(ServerWorld world, ItemStack stack, Air air) {
		if (air == Air.WASHING) {
			return MachineRecipe.find(world, MachineType.WASHING, new MachineRecipe.Contents(List.of(stack)))
				.map(r -> r.roll(world.getRandom())).orElse(List.of());
		}
		var input = new SingleStackRecipeInput(stack);
		var manager = world.getRecipeManager();
		var registries = world.getRegistryManager();
		if (air == Air.SMOKING) {
			return manager.getFirstMatch(RecipeType.SMOKING, input, world).map(r -> List.of(r.value().craft(input, registries))).orElse(List.of());
		}
		return manager.getFirstMatch(RecipeType.BLASTING, input, world).map(r -> List.of(r.value().craft(input, registries)))
			.or(() -> manager.getFirstMatch(RecipeType.SMELTING, input, world).map(r -> List.of(r.value().craft(input, registries)))).orElse(List.of());
	}

	private void processEntity(ServerWorld world, ItemEntity entity, Air air) {
		int count = entity.getStack().getCount();
		boolean changed = false;
		for (int i = 0; i < count; i++) {
			List<ItemStack> results = results(world, entity.getStack().copyWithCount(1), air);
			if (results.isEmpty()) {
				break;
			}
			changed = true;
			for (ItemStack result : results) {
				mergeNearby(world, entity, result);
			}
		}
		if (changed) {
			entity.discard();
		}
	}

	private void mergeNearby(ServerWorld world, ItemEntity source, ItemStack result) {
		for (ItemEntity near : world.getEntitiesByClass(ItemEntity.class, source.getBoundingBox().expand(0.5), e -> e != source)) {
			ItemStack stack = near.getStack();
			if (ItemStack.areItemsAndComponentsEqual(stack, result) && stack.getCount() + result.getCount() <= stack.getMaxCount()) {
				near.setStack(stack.copyWithCount(stack.getCount() + result.getCount()));
				return;
			}
		}
		ItemEntity out = new ItemEntity(world, source.getX(), source.getY(), source.getZ(), result, 0, 0, 0);
		out.setToDefaultPickupDelay();
		world.spawnEntity(out);
	}

	private void processDepot(ServerWorld world, DepotEntity depot, Air air) {
		int batch = Math.min(16, depot.getStack(0).getCount());
		for (int i = 0; i < batch; i++) {
			List<ItemStack> results = results(world, depot.getStack(0).copyWithCount(1), air);
			if (results.isEmpty() || !depot.outputsFit(results)) {
				return;
			}
			depot.getStack(0).decrement(1);
			depot.addOutputs(results);
		}
	}
}
