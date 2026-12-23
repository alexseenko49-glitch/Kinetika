package com.kinetika.registry;

import com.kinetika.Kinetika;
import com.kinetika.fluid.OilFluid;
import com.kinetika.fluid.OilFluid.Kind;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidStorage;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.fabricmc.fabric.api.transfer.v1.fluid.base.EmptyItemFluidStorage;
import net.fabricmc.fabric.api.transfer.v1.fluid.base.FullItemFluidStorage;
import net.minecraft.block.AbstractBlock;
import net.minecraft.block.FluidBlock;
import net.minecraft.block.MapColor;
import net.minecraft.block.piston.PistonBehavior;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.sound.BlockSoundGroup;
import net.minecraft.util.Identifier;

import java.util.List;

public final class KFluids {
	public static final Kind CRUDE_OIL = register("crude_oil", 25, MapColor.BLACK);
	public static final Kind REFINED_OIL = register("refined_oil", 15, MapColor.BROWN);
	public static final Kind DIESEL = register("diesel", 8, MapColor.ORANGE);
	public static final List<Kind> ALL = List.of(CRUDE_OIL, REFINED_OIL, DIESEL);
	/** A canister carries two buckets. */
	public static final long CANISTER = 2 * FluidConstants.BUCKET;

	private KFluids() {
	}

	private static Kind register(String name, int tickRate, MapColor color) {
		Kind kind = new Kind(name, tickRate);
		Identifier id = Kinetika.id(name);
		kind.still = Registry.register(Registries.FLUID, id, new OilFluid.Still(kind));
		kind.flowing = Registry.register(Registries.FLUID, Kinetika.id("flowing_" + name), new OilFluid.Flowing(kind));
		kind.block = Registry.register(Registries.BLOCK, id, new FluidBlock(kind.still, AbstractBlock.Settings.create()
			.registryKey(RegistryKey.of(RegistryKeys.BLOCK, id)).mapColor(color).replaceable().noCollision().strength(100)
			.pistonBehavior(PistonBehavior.DESTROY).dropsNothing().liquid().sounds(BlockSoundGroup.INTENTIONALLY_EMPTY)));
		return kind;
	}

	public static void init() {
		CRUDE_OIL.bucket = KItems.CRUDE_OIL_BUCKET;
		REFINED_OIL.bucket = KItems.REFINED_OIL_BUCKET;
		DIESEL.bucket = KItems.DIESEL_BUCKET;
		FluidStorage.combinedItemApiProvider(KItems.CANISTER).register(context -> new EmptyItemFluidStorage(context, KItems.DIESEL_CANISTER, DIESEL.still, CANISTER));
		FluidStorage.combinedItemApiProvider(KItems.DIESEL_CANISTER).register(context ->
			new FullItemFluidStorage(context, KItems.CANISTER, FluidVariant.of(DIESEL.still), CANISTER));
	}
}
