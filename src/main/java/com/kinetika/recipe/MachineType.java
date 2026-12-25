package com.kinetika.recipe;

import com.kinetika.Kinetika;
import com.mojang.serialization.MapCodec;
import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.PacketCodec;
import net.minecraft.network.codec.PacketCodecs;
import net.minecraft.recipe.RecipeSerializer;
import net.minecraft.recipe.RecipeType;
import net.minecraft.recipe.book.RecipeBookCategory;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;

import java.util.Locale;

/** Every kind of machine recipe. JSON recipes use {@code "type": "kinetika:<name>"}. */
public enum MachineType {
	MILLING, CRUSHING, PRESSING, MIXING, SAWING, CENTRIFUGING, WASHING, ROLLING, ALLOYING, BLENDING, CARBONATING, BAKING, COOKING, FREEZING,
	TURNING, POLISHING, COMPACTING, SIFTING, CRYSTALLIZING, MOLDING, WEAVING, PAINTING, ASSEMBLING, FERMENTING, BREWING, FRYING,
	REACTING, ELECTROLYZING, SEPARATING, DISTILLING, FUSING;

	public final RecipeType<MachineRecipe> recipeType = new RecipeType<>() {
		@Override
		public String toString() {
			return id();
		}
	};
	public final RecipeSerializer<MachineRecipe> serializer = new RecipeSerializer<>() {
		private final MapCodec<MachineRecipe> codec = MachineRecipe.codec(MachineType.this);
		private final PacketCodec<RegistryByteBuf, MachineRecipe> packetCodec = PacketCodecs.registryCodec(codec.codec());

		@Override
		public MapCodec<MachineRecipe> codec() {
			return codec;
		}

		@Override
		public PacketCodec<RegistryByteBuf, MachineRecipe> packetCodec() {
			return packetCodec;
		}
	};
	/** Recipe book category; machines have no book, but the game requires one. */
	public final RecipeBookCategory category = new RecipeBookCategory();

	public String id() {
		return name().toLowerCase(Locale.ROOT);
	}

	public static void register() {
		for (MachineType type : values()) {
			Registry.register(Registries.RECIPE_TYPE, Kinetika.id(type.id()), type.recipeType);
			Registry.register(Registries.RECIPE_SERIALIZER, Kinetika.id(type.id()), type.serializer);
			Registry.register(Registries.RECIPE_BOOK_CATEGORY, Kinetika.id(type.id()), type.category);
		}
	}
}
