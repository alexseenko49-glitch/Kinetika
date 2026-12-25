package com.kinetika.registry;

import com.kinetika.Kinetika;
import com.kinetika.fluid.PipeBlock;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.minecraft.block.Block;
import net.minecraft.block.BlockEntityProvider;
import net.minecraft.item.ItemConvertible;
import net.minecraft.item.ItemGroup;
import net.minecraft.item.ItemStack;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.text.Text;

import java.util.List;
import java.util.function.Supplier;

/** Four creative tabs: machines, building blocks, items, chemistry. */
public final class KItemGroup {
	private KItemGroup() {
	}

	/** Everything that does something, as opposed to building blocks. */
	public static boolean isMachine(Block block) {
		return block instanceof BlockEntityProvider || block instanceof PipeBlock;
	}

	public static void init() {
		register("main", "itemGroup.kinetika", () -> KBlocks.COGWHEEL, () -> KBlocks.ALL.stream().filter(KItemGroup::isMachine).toList(), true);
		register("decor", "itemGroup.kinetika.decor", () -> KBlocks.GEAR_PANEL, () -> KBlocks.ALL.stream().filter(b -> !isMachine(b)).toList(), false);
		register("items", "itemGroup.kinetika.items", () -> KItems.PRECISION_MECHANISM, () -> KItems.ALL.subList(2, KItems.BEFORE_CHEMISTRY), false);
		register("chemistry", "itemGroup.kinetika.chemistry", () -> KItems.ELEMENTS.get(91), () -> KItems.ALL.subList(KItems.BEFORE_CHEMISTRY, KItems.ALL.size()), false);
	}

	private static void register(String id, String title, Supplier<ItemConvertible> icon, Supplier<List<? extends ItemConvertible>> content, boolean tools) {
		Registry.register(Registries.ITEM_GROUP, Kinetika.id(id), FabricItemGroup.builder()
			.icon(() -> new ItemStack(icon.get()))
			.displayName(Text.translatable(title))
			.entries((context, entries) -> {
				if (tools) {
					entries.add(KItems.WRENCH);
					entries.add(KItems.CLOCKWORK_DRILL);
					entries.add(KItems.BLUEPRINT_GUIDE);
				}
				content.get().forEach(entries::add);
			})
			.build());
	}
}
