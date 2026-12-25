package com.kinetika.machine;

import com.kinetika.recipe.MachineRecipe;
import com.kinetika.recipe.MachineType;
import com.kinetika.registry.KBlockEntities;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ItemStackParticleEffect;
import net.minecraft.particle.ParticleEffect;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvent;
import net.minecraft.sound.SoundEvents;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;
import java.util.Optional;

/** Self-contained machine: items in, recipe over time, items out. */
public class ProcessorEntity extends InventoryMachineEntity {
	private final MachineType machine;
	private MachineRecipe recipe;
	private boolean lookForRecipe = true;
	private float progress;
	/** Synced copy of the recipe length, 0 while idle. */
	private int duration;

	public ProcessorEntity(MachineType machine, int inputs, BlockEntityType<?> type, BlockPos pos, BlockState state) {
		this(machine, inputs, 4, type, pos, state);
	}

	public ProcessorEntity(MachineType machine, int inputs, int outputs, BlockEntityType<?> type, BlockPos pos, BlockState state) {
		super(type, pos, state, inputs, outputs);
		this.machine = machine;
	}

	public static ProcessorEntity millstone(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.MILLING, 1, KBlockEntities.MILLSTONE, pos, state);
	}

	public static ProcessorEntity crusher(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.CRUSHING, 1, KBlockEntities.CRUSHER, pos, state);
	}

	public static ProcessorEntity centrifuge(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.CENTRIFUGING, 1, KBlockEntities.CENTRIFUGE, pos, state);
	}

	public static ProcessorEntity rollingMill(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.ROLLING, 1, KBlockEntities.ROLLING_MILL, pos, state);
	}

	public static ProcessorEntity alloySmelter(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.ALLOYING, 3, KBlockEntities.ALLOY_SMELTER, pos, state);
	}

	public static ProcessorEntity carbonator(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.CARBONATING, 4, KBlockEntities.CARBONATOR, pos, state);
	}

	public static ProcessorEntity oven(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.BAKING, 6, KBlockEntities.INDUSTRIAL_OVEN, pos, state);
	}

	public static ProcessorEntity candyCooker(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.COOKING, 4, KBlockEntities.CANDY_COOKER, pos, state);
	}

	public static ProcessorEntity freezer(BlockPos pos, BlockState state) {
		return new ProcessorEntity(MachineType.FREEZING, 4, KBlockEntities.FREEZER, pos, state);
	}

	/** Any {@link ProcessorBlock}. */
	public static ProcessorEntity of(BlockPos pos, BlockState state) {
		ProcessorBlock block = (ProcessorBlock) state.getBlock();
		return new ProcessorEntity(block.machine, block.inputs, block.outputs, KBlockEntities.PROCESSOR, pos, state);
	}

	protected MachineRecipe.Contents contents() {
		return new MachineRecipe.Contents(inputs());
	}

	protected void consume(MachineRecipe recipe) {
		recipe.consume(inputs());
	}

	public boolean isWorking() {
		return duration > 0 && isTurning();
	}

	public float getProgress() {
		return duration == 0 ? 0 : Math.min(1, progress / duration);
	}

	@Override
	public boolean canProcess(ItemStack stack) {
		return !(world instanceof ServerWorld serverWorld) || MachineRecipe.isIngredient(serverWorld, machine, stack);
	}

	@Override
	public void inventoryChanged() {
		lookForRecipe = true;
		super.inventoryChanged();
	}

	@Override
	protected void serverTick(ServerWorld world) {
		if (lookForRecipe) {
			lookForRecipe = false;
			Optional<MachineRecipe> found = MachineRecipe.find(world, machine, contents())
				.filter(r -> outputsFit(r.maxOutputs()));
			if (found.orElse(null) != recipe) {
				recipe = found.orElse(null);
				if (duration != (recipe == null ? 0 : recipe.time())) {
					progress = recipe == null || duration != 0 ? 0 : progress;
					duration = recipe == null ? 0 : recipe.time();
				}
				sync();
			}
		}
		setLit(recipe != null && isTurning());
		if (recipe == null || !isTurning()) {
			return;
		}
		progress += workRate();
		if (world.getTime() % 5 == 0) {
			ItemStack shown = inputs().stream().filter(s -> !s.isEmpty()).findFirst().orElse(ItemStack.EMPTY);
			if (!shown.isEmpty()) {
				world.spawnParticles(new ItemStackParticleEffect(ParticleTypes.ITEM, shown), pos.getX() + 0.5, pos.getY() + 1.05, pos.getZ() + 0.5, 2, 0.15, 0.02, 0.15, 0.03);
			}
			ParticleEffect vapour = vapour();
			if (vapour != null) {
				world.spawnParticles(vapour, pos.getX() + 0.5, pos.getY() + 1.05, pos.getZ() + 0.5, 2, 0.15, 0.05, 0.15, 0.01);
			}
		}
		if (world.getTime() % 20 == 0) {
			world.playSound(null, pos, workSound(), SoundCategory.BLOCKS, 0.25f, 0.7f + workRate() * 0.1f);
		}
		while (recipe != null && progress >= recipe.time()) {
			progress -= recipe.time();
			consume(recipe);
			addOutputs(recipe.roll(world.getRandom()));
			MachineRecipe next = recipe;
			if (!next.matches(contents(), world) || !outputsFit(next.maxOutputs())) {
				break; // the search at the start of the next tick decides how to go on
			}
		}
	}

	private ParticleEffect vapour() {
		return switch (machine) {
			case ALLOYING, BAKING, FRYING -> ParticleTypes.SMOKE;
			case COOKING, BREWING -> ParticleTypes.CLOUD;
			case FREEZING, DISTILLING -> ParticleTypes.SNOWFLAKE;
			case CARBONATING, FERMENTING, REACTING -> ParticleTypes.BUBBLE_POP;
			case CRYSTALLIZING, FUSING -> ParticleTypes.END_ROD;
			case TURNING, ASSEMBLING, ELECTROLYZING -> ParticleTypes.ELECTRIC_SPARK;
			default -> null;
		};
	}

	private SoundEvent workSound() {
		return switch (machine) {
			case BLENDING, CARBONATING, COOKING, FERMENTING, BREWING, REACTING, ELECTROLYZING -> SoundEvents.BLOCK_BUBBLE_COLUMN_UPWARDS_AMBIENT;
			case CRYSTALLIZING, FUSING -> SoundEvents.BLOCK_AMETHYST_BLOCK_CHIME;
			case WEAVING -> SoundEvents.UI_LOOM_TAKE_RESULT;
			case SIFTING -> SoundEvents.BLOCK_SAND_HIT;
			case PAINTING -> SoundEvents.ITEM_DYE_USE;
			case MOLDING, COMPACTING -> SoundEvents.BLOCK_PISTON_CONTRACT;
			case FRYING -> SoundEvents.BLOCK_FIRE_EXTINGUISH;
			case BAKING -> SoundEvents.BLOCK_SMOKER_SMOKE;
			case FREEZING -> SoundEvents.BLOCK_POWDER_SNOW_STEP;
			case ALLOYING -> SoundEvents.BLOCK_BLASTFURNACE_FIRE_CRACKLE;
			case SAWING -> SoundEvents.UI_STONECUTTER_TAKE_RESULT;
			default -> SoundEvents.BLOCK_GRINDSTONE_USE;
		};
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		progress = view.getFloat("Progress", 0);
		duration = view.getInt("Duration", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putFloat("Progress", progress);
		view.putInt("Duration", duration);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		if (duration > 0) {
			lines.add(Text.translatable("hud.kinetika.working").formatted(Formatting.GREEN));
		}
	}
}
