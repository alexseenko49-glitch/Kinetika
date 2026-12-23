package com.kinetika.client;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.registry.KBlocks;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.item.v1.ItemTooltipCallback;
import net.fabricmc.fabric.api.client.rendering.v1.BlockRenderLayerMap;
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.minecraft.client.render.BlockRenderLayer;
import net.minecraft.client.render.block.entity.BlockEntityRendererFactories;

public class KinetikaClient implements ClientModInitializer {
	@Override
	public void onInitializeClient() {
		PartModels.init();
		BlockRenderLayerMap.putBlocks(BlockRenderLayer.CUTOUT, KBlocks.STEEL_GRATE, KBlocks.STEEL_CATWALK, KBlocks.STEEL_BARS,
			KBlocks.MECHANICAL_FAN, KBlocks.CHUTE, KBlocks.FILTER_CHUTE);
		BlockRenderLayerMap.putBlocks(BlockRenderLayer.TRANSLUCENT, KBlocks.FLUID_TANK, KBlocks.INDUSTRIAL_GLASS, KBlocks.FRAMED_BRONZE_GLASS);

		for (var type : KBlockEntities.KINETIC_TYPES) {
			boolean large = type == KBlockEntities.WINDMILL || type == KBlockEntities.WATER_WHEEL;
			BlockEntityRendererFactories.register(type, context -> new KineticRenderer<>(context, large));
		}
		BlockEntityRendererFactories.register(KBlockEntities.DEPOT, ContentsRenderer::new);
		BlockEntityRendererFactories.register(KBlockEntities.BASIN, ContentsRenderer::new);
		BlockEntityRendererFactories.register(KBlockEntities.TANK, ContentsRenderer::new);

		HudElementRegistry.addLast(WrenchHud.ID, WrenchHud::render);
		ItemTooltipCallback.EVENT.register(Tooltips::append);
	}
}
