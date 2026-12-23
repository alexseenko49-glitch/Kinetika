package com.kinetika.client;

import com.kinetika.Kinetika;
import net.fabricmc.fabric.api.client.model.loading.v1.ExtraModelKey;
import net.fabricmc.fabric.api.client.model.loading.v1.ModelLoadingPlugin;
import net.fabricmc.fabric.api.client.model.loading.v1.SimpleUnbakedExtraModel;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.model.BlockStateModel;

import java.util.LinkedHashMap;
import java.util.Map;

/** Moving parts, loaded from {@code models/part}. They are authored pointing up around the middle of the block. */
public final class PartModels {
	private static final Map<String, ExtraModelKey<BlockStateModel>> KEYS = new LinkedHashMap<>();

	public static final ExtraModelKey<BlockStateModel> SHAFT = part("shaft");
	public static final ExtraModelKey<BlockStateModel> SHAFT_STUB = part("shaft_stub");
	public static final ExtraModelKey<BlockStateModel> COGWHEEL = part("cogwheel");
	public static final ExtraModelKey<BlockStateModel> LARGE_COGWHEEL = part("large_cogwheel");
	public static final ExtraModelKey<BlockStateModel> STEEL_COGWHEEL = part("steel_cogwheel");
	public static final ExtraModelKey<BlockStateModel> LARGE_STEEL_COGWHEEL = part("large_steel_cogwheel");
	public static final ExtraModelKey<BlockStateModel> BLENDER = part("blender_head");
	public static final ExtraModelKey<BlockStateModel> BRONZE_COGWHEEL = part("bronze_cogwheel");
	public static final ExtraModelKey<BlockStateModel> LARGE_BRONZE_COGWHEEL = part("large_bronze_cogwheel");
	public static final ExtraModelKey<BlockStateModel> STEEL_FLYWHEEL = part("steel_flywheel");
	public static final ExtraModelKey<BlockStateModel> BORER_HEAD = part("borer_head");
	public static final ExtraModelKey<BlockStateModel> FLYWHEEL = part("flywheel");
	public static final ExtraModelKey<BlockStateModel> NEEDLE = part("gauge_needle");
	public static final ExtraModelKey<BlockStateModel> CRANK = part("hand_crank");
	public static final ExtraModelKey<BlockStateModel> WATER_WHEEL = part("water_wheel");
	public static final ExtraModelKey<BlockStateModel> WINDMILL = part("windmill");
	public static final ExtraModelKey<BlockStateModel> PISTON = part("engine_piston");
	public static final ExtraModelKey<BlockStateModel> MILLSTONE = part("millstone");
	public static final ExtraModelKey<BlockStateModel> CRUSHER_ROLLER = part("crusher_roller");
	public static final ExtraModelKey<BlockStateModel> PRESS_HEAD = part("press_head");
	public static final ExtraModelKey<BlockStateModel> WHISK = part("mixer_whisk");
	public static final ExtraModelKey<BlockStateModel> SAW_BLADE = part("saw_blade");
	public static final ExtraModelKey<BlockStateModel> DRILL_BIT = part("drill_bit");
	public static final ExtraModelKey<BlockStateModel> FAN_BLADES = part("fan_blades");
	public static final ExtraModelKey<BlockStateModel> HARVESTER_BLADE = part("harvester_blade");
	public static final ExtraModelKey<BlockStateModel> ROTOR = part("blade_rotor");
	public static final ExtraModelKey<BlockStateModel> DRUM = part("centrifuge_drum");
	public static final ExtraModelKey<BlockStateModel> MILL_ROLLER = part("mill_roller");
	public static final ExtraModelKey<BlockStateModel> SPRINKLER_HEAD = part("sprinkler_head");
	public static final ExtraModelKey<BlockStateModel> PUMP_GEAR = part("pump_gear");
	public static final ExtraModelKey<BlockStateModel> EJECTOR_PLATE = part("ejector_plate");

	private PartModels() {
	}

	private static ExtraModelKey<BlockStateModel> part(String name) {
		ExtraModelKey<BlockStateModel> key = ExtraModelKey.create(() -> "kinetika:part/" + name);
		KEYS.put(name, key);
		return key;
	}

	public static void init() {
		ModelLoadingPlugin.register(context ->
			KEYS.forEach((name, key) -> context.addModel(key, SimpleUnbakedExtraModel.blockStateModel(Kinetika.id("part/" + name)))));
	}

	public static BlockStateModel get(ExtraModelKey<BlockStateModel> key) {
		return MinecraftClient.getInstance().getBakedModelManager().getModel(key);
	}
}
