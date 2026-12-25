package com.kinetika.registry;

import com.kinetika.Kinetika;
import net.fabricmc.fabric.api.biome.v1.BiomeModifications;
import net.fabricmc.fabric.api.biome.v1.BiomeSelectors;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.world.gen.GenerationStep;

public final class KWorldGen {
	private KWorldGen() {
	}

	public static void init() {
		for (String ore : new String[] {"ore_tungsten", "ore_bauxite", "rock_salt", "sulfur_ore", "fluorite_ore", "sphalerite_ore", "cinnabar_ore",
			"titanium_ore", "pegmatite_ore", "monazite_ore", "platinum_ore", "uranium_ore"}) {
			BiomeModifications.addFeature(BiomeSelectors.foundInOverworld(), GenerationStep.Feature.UNDERGROUND_ORES,
				RegistryKey.of(RegistryKeys.PLACED_FEATURE, Kinetika.id(ore)));
		}
		BiomeModifications.addFeature(BiomeSelectors.foundInOverworld(), GenerationStep.Feature.UNDERGROUND_ORES,
			RegistryKey.of(RegistryKeys.PLACED_FEATURE, Kinetika.id("ore_tin")));
		BiomeModifications.addFeature(BiomeSelectors.foundInOverworld(), GenerationStep.Feature.LAKES,
			RegistryKey.of(RegistryKeys.PLACED_FEATURE, Kinetika.id("oil_lake")));
	}
}
