package com.kinetika.recipe;

import com.mojang.serialization.Codec;
import com.mojang.serialization.MapCodec;
import com.mojang.serialization.codecs.RecordCodecBuilder;
import net.minecraft.fluid.Fluid;
import net.minecraft.fluid.Fluids;
import net.minecraft.item.ItemStack;
import net.minecraft.recipe.Ingredient;
import net.minecraft.recipe.IngredientPlacement;
import net.minecraft.recipe.Recipe;
import net.minecraft.recipe.RecipeSerializer;
import net.minecraft.recipe.RecipeType;
import net.minecraft.recipe.book.RecipeBookCategory;
import net.minecraft.recipe.input.RecipeInput;
import net.minecraft.registry.Registries;
import net.minecraft.registry.RegistryWrapper;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.World;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

/**
 * Shapeless machine recipe with counted ingredients, an optional fluid and outputs that may have a chance.
 *
 * @param time ticks at 64 RPM
 */
public record MachineRecipe(MachineType machine, List<Input> inputs, List<Output> outputs, Fluid fluid, int fluidAmount, int time)
	implements Recipe<MachineRecipe.Contents> {

	public record Input(Ingredient ingredient, int count) {
		static final Codec<Input> CODEC = RecordCodecBuilder.create(i -> i.group(
			Ingredient.CODEC.fieldOf("ingredient").forGetter(Input::ingredient),
			Codec.intRange(1, 64).optionalFieldOf("count", 1).forGetter(Input::count)
		).apply(i, Input::new));
	}

	public record Output(ItemStack stack, float chance) {
		static final Codec<Output> CODEC = RecordCodecBuilder.create(i -> i.group(
			ItemStack.MAP_CODEC.forGetter(Output::stack),
			Codec.floatRange(0, 1).optionalFieldOf("chance", 1f).forGetter(Output::chance)
		).apply(i, Output::new));
	}

	/** What a machine currently holds. {@code fluidAmount} is in millibuckets. */
	public record Contents(List<ItemStack> stacks, Fluid fluid, int fluidAmount) implements RecipeInput {
		public Contents(List<ItemStack> stacks) {
			this(stacks, Fluids.EMPTY, 0);
		}

		@Override
		public ItemStack getStackInSlot(int slot) {
			return stacks.get(slot);
		}

		@Override
		public int size() {
			return stacks.size();
		}
	}

	static MapCodec<MachineRecipe> codec(MachineType machine) {
		return RecordCodecBuilder.mapCodec(i -> i.group(
			Input.CODEC.listOf(1, 9).fieldOf("inputs").forGetter(MachineRecipe::inputs),
			Output.CODEC.listOf(1, 8).fieldOf("outputs").forGetter(MachineRecipe::outputs),
			Registries.FLUID.getCodec().optionalFieldOf("fluid", Fluids.EMPTY).forGetter(MachineRecipe::fluid),
			Codec.INT.optionalFieldOf("fluid_amount", 0).forGetter(MachineRecipe::fluidAmount),
			Codec.intRange(1, 72000).optionalFieldOf("time", 100).forGetter(MachineRecipe::time)
		).apply(i, (in, out, fluid, amount, time) -> new MachineRecipe(machine, in, out, fluid, amount, time)));
	}

	/** Every matching recipe is a candidate; the one using most ingredients wins, so bronze beats plain dust. */
	public static Optional<MachineRecipe> find(ServerWorld world, MachineType machine, Contents contents) {
		if (contents.isEmpty()) {
			return Optional.empty();
		}
		MachineRecipe best = null;
		for (var entry : world.getRecipeManager().values()) {
			if (entry.value() instanceof MachineRecipe recipe && recipe.machine == machine && recipe.matches(contents, world)
				&& (best == null || recipe.inputs.size() > best.inputs.size())) {
				best = recipe;
			}
		}
		return Optional.ofNullable(best);
	}

	/** True when {@code stack} is an ingredient of any recipe for the machine. */
	public static boolean isIngredient(ServerWorld world, MachineType machine, ItemStack stack) {
		for (var entry : world.getRecipeManager().values()) {
			if (entry.value() instanceof MachineRecipe recipe && recipe.machine == machine
				&& recipe.inputs.stream().anyMatch(in -> in.ingredient.test(stack))) {
				return true;
			}
		}
		return false;
	}

	@Override
	public boolean matches(Contents contents, World world) {
		return fluidMatches(contents) && consume(contents.stacks.stream().map(ItemStack::copy).toList());
	}

	private boolean fluidMatches(Contents contents) {
		return fluidAmount == 0 || contents.fluid == fluid && contents.fluidAmount >= fluidAmount;
	}

	/** Removes the ingredients from {@code stacks}; false (with a partial removal) if something is missing. */
	public boolean consume(List<ItemStack> stacks) {
		for (Input input : inputs) {
			int left = input.count;
			for (ItemStack stack : stacks) {
				if (left > 0 && !stack.isEmpty() && input.ingredient.test(stack)) {
					int taken = Math.min(left, stack.getCount());
					stack.decrement(taken);
					left -= taken;
				}
			}
			if (left > 0) {
				return false;
			}
		}
		return true;
	}

	public List<ItemStack> roll(Random random) {
		List<ItemStack> results = new ArrayList<>();
		for (Output output : outputs) {
			if (output.chance >= 1 || random.nextFloat() < output.chance) {
				results.add(output.stack.copy());
			}
		}
		return results;
	}

	/** The result if every chance succeeds; used to check for free space. */
	public List<ItemStack> maxOutputs() {
		return outputs.stream().map(Output::stack).toList();
	}

	@Override
	public ItemStack craft(Contents contents, RegistryWrapper.WrapperLookup registries) {
		return outputs.getFirst().stack.copy();
	}

	@Override
	public boolean isIgnoredInRecipeBook() {
		return true;
	}

	@Override
	public RecipeSerializer<MachineRecipe> getSerializer() {
		return machine.serializer;
	}

	@Override
	public RecipeType<MachineRecipe> getType() {
		return machine.recipeType;
	}

	@Override
	public IngredientPlacement getIngredientPlacement() {
		return IngredientPlacement.NONE;
	}

	@Override
	public RecipeBookCategory getRecipeBookCategory() {
		return machine.category;
	}
}
