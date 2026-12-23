package com.kinetika.registry;

import com.kinetika.recipe.MachineType;

public final class KRecipes {
	private KRecipes() {
	}

	public static void init() {
		MachineType.register();
	}
}
