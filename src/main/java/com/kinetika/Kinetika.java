package com.kinetika;

import com.kinetika.item.BlueprintGuideItem;
import com.kinetika.item.ClockworkDrillItem;
import com.kinetika.kinetic.KineticSolver;
import com.kinetika.registry.*;
import net.fabricmc.api.ModInitializer;
import net.minecraft.util.Identifier;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Kinetika implements ModInitializer {
	public static final String MOD_ID = "kinetika";
	public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

	public static Identifier id(String path) {
		return Identifier.of(MOD_ID, path);
	}

	@Override
	public void onInitialize() {
		KComponents.init();
		KRecipes.init();
		KBlocks.init();
		KItems.init();
		KFluids.init();
		KBlockEntities.init();
		KItemGroup.init();
		KWorldGen.init();
		KineticSolver.init();
		ClockworkDrillItem.registerEvents();
		com.kinetika.item.ClockworkChainsawItem.registerEvents();
		BlueprintGuideItem.registerEvents();
		LOGGER.info("Kinetika: {} blocks, {} items", KBlocks.ALL.size(), KItems.ALL.size());
	}
}
