package com.kinetika.client;

import com.kinetika.Kinetika;
import com.kinetika.chemistry.PeriodicTableBlock;
import com.kinetika.item.BlueprintGuideItem;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KBlocks;
import com.kinetika.registry.KFluids;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.item.v1.ItemTooltipCallback;
import net.fabricmc.fabric.api.client.render.fluid.v1.FluidRenderHandlerRegistry;
import net.fabricmc.fabric.api.client.render.fluid.v1.SimpleFluidRenderHandler;
import net.fabricmc.fabric.api.client.rendering.v1.BlockRenderLayerMap;
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.BlockRenderLayer;
import net.minecraft.client.render.block.entity.BlockEntityRendererFactories;

public class KinetikaClient implements ClientModInitializer {
	@Override
	public void onInitializeClient() {
		PartModels.init();
		BlockRenderLayerMap.putBlocks(BlockRenderLayer.CUTOUT, KBlocks.STEEL_GRATE, KBlocks.STEEL_CATWALK, KBlocks.STEEL_BARS,
			KBlocks.MECHANICAL_FAN, KBlocks.CHUTE, KBlocks.FILTER_CHUTE, KBlocks.STEEL_TRUSS, KBlocks.BRONZE_GRATE, KBlocks.BRONZE_CATWALK, KBlocks.BRONZE_BARS, KBlocks.STEEL_LADDER,
			KBlocks.STEEL_DOOR, KBlocks.STEEL_TRAPDOOR, KBlocks.BRONZE_DOOR, KBlocks.BRONZE_TRAPDOOR, KBlocks.BRONZE_LANTERN, KBlocks.STEEL_RAILING,
			KBlocks.ALUMINIUM_GRATE, KBlocks.ALUMINIUM_CATWALK, KBlocks.ALUMINIUM_BARS, KBlocks.ALUMINIUM_DOOR, KBlocks.ALUMINIUM_TRAPDOOR, KBlocks.ALUMINIUM_RAILING, KBlocks.BRONZE_RAILING,
			KBlocks.BRONZE_LADDER, KBlocks.ALUMINIUM_LANTERN, KBlocks.PALLET, KBlocks.LIFT_CHUTE, KBlocks.RAIN_COLLECTOR, KBlocks.TESLA_COIL);
		BlockRenderLayerMap.putBlocks(BlockRenderLayer.TRANSLUCENT, KBlocks.FLUID_TANK, KBlocks.INDUSTRIAL_GLASS, KBlocks.FRAMED_BRONZE_GLASS, KBlocks.STEEL_FLUID_TANK,
			KBlocks.STEEL_FRAMED_GLASS, KBlocks.INDUSTRIAL_GLASS_PANE, KBlocks.FRAMED_BRONZE_GLASS_PANE, KBlocks.JELLY_BLOCK,
			KBlocks.BRONZE_FLUID_TANK, KBlocks.GLASS_FLUID_PIPE, KBlocks.GLASS_ENCASED_SHAFT, KBlocks.REINFORCED_GLASS, KBlocks.LEAD_GLASS);
		KBlocks.COLORED_GLASS.values().forEach(glass -> BlockRenderLayerMap.putBlock(glass, BlockRenderLayer.TRANSLUCENT));
		for (var kind : KFluids.ALL) {
			FluidRenderHandlerRegistry.INSTANCE.register(kind.still, kind.flowing,
				new SimpleFluidRenderHandler(Kinetika.id("block/" + kind.name + "_still"), Kinetika.id("block/" + kind.name + "_flow")));
		}

		for (var type : KBlockEntities.KINETIC_TYPES) {
			boolean large = type == KBlockEntities.WINDMILL || type == KBlockEntities.WATER_WHEEL;
			BlockEntityRendererFactories.register(type, context -> new KineticRenderer<>(context, large));
		}
		BlockEntityRendererFactories.register(KBlockEntities.DEPOT, ContentsRenderer::new);
		BlockEntityRendererFactories.register(KBlockEntities.BASIN, ContentsRenderer::new);
		BlockEntityRendererFactories.register(KBlockEntities.TANK, ContentsRenderer::new);

		BlueprintGuideItem.openScreen = () -> MinecraftClient.getInstance().setScreen(new GuideScreen());
		PeriodicTableBlock.openScreen = () -> MinecraftClient.getInstance().setScreen(new PeriodicTableScreen());
		HudElementRegistry.addLast(WrenchHud.ID, WrenchHud::render);
		ItemTooltipCallback.EVENT.register(Tooltips::append);
	}
}
