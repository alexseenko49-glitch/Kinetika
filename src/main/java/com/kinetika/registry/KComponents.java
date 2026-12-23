package com.kinetika.registry;

import com.kinetika.Kinetika;
import com.kinetika.item.ItemFilterItem;
import net.minecraft.component.ComponentType;
import net.minecraft.item.Item;
import net.minecraft.network.codec.PacketCodecs;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKeys;

import java.util.List;

public final class KComponents {
	public static final ComponentType<List<Item>> FILTER_ITEMS = Registry.register(Registries.DATA_COMPONENT_TYPE, Kinetika.id("filter_items"),
		ComponentType.<List<Item>>builder()
			.codec(Registries.ITEM.getCodec().sizeLimitedListOf(ItemFilterItem.MAX_ENTRIES))
			.packetCodec(PacketCodecs.registryValue(RegistryKeys.ITEM).collect(PacketCodecs.toList(ItemFilterItem.MAX_ENTRIES)))
			.build());

	private KComponents() {
	}

	public static void init() {
	}
}
