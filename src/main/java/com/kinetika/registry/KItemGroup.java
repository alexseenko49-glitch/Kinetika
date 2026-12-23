package com.kinetika.registry;

import com.kinetika.Kinetika;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.minecraft.item.ItemGroup;
import net.minecraft.item.ItemStack;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.text.Text;

public final class KItemGroup {
	private KItemGroup() {
	}

	public static void init() {
		ItemGroup group = FabricItemGroup.builder()
			.icon(() -> new ItemStack(KBlocks.COGWHEEL))
			.displayName(Text.translatable("itemGroup.kinetika"))
			.entries((context, entries) -> {
				entries.add(KItems.WRENCH);
				entries.add(KItems.CLOCKWORK_DRILL);
				KBlocks.ALL.forEach(entries::add);
				KItems.ALL.stream().skip(2).forEach(entries::add);
			})
			.build();
		Registry.register(Registries.ITEM_GROUP, Kinetika.id("main"), group);
	}
}
