package com.kinetika.registry;

import com.kinetika.Kinetika;
import com.kinetika.item.ClockworkDrillItem;
import com.kinetika.item.ItemFilterItem;
import com.kinetika.item.WrenchItem;
import net.fabricmc.fabric.api.registry.FuelRegistryEvents;
import net.minecraft.block.Block;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.component.type.FoodComponent;
import net.minecraft.component.type.ToolComponent;
import net.minecraft.item.Item;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.registry.tag.TagKey;
import net.minecraft.util.Identifier;
import net.minecraft.util.Rarity;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.function.Function;

public final class KItems {
	/** Non-block items in creative tab order; the two tools come first. */
	public static final List<Item> ALL = new ArrayList<>();
	public static final TagKey<Block> CLOCKWORK_DRILL_MINEABLE = TagKey.of(RegistryKeys.BLOCK, Kinetika.id("mineable/clockwork_drill"));

	// ---- tools
	public static final Item WRENCH = register("wrench", WrenchItem::new, new Item.Settings().maxCount(1));
	public static final Item CLOCKWORK_DRILL = register("clockwork_drill", ClockworkDrillItem::new, new Item.Settings().maxDamage(1024).rarity(Rarity.UNCOMMON)
		.enchantable(10).component(DataComponentTypes.TOOL, new ToolComponent(List.of(
			ToolComponent.Rule.ofNeverDropping(Registries.createEntryLookup(Registries.BLOCK).getOrThrow(BlockTags.INCORRECT_FOR_DIAMOND_TOOL)),
			ToolComponent.Rule.ofAlwaysDropping(Registries.createEntryLookup(Registries.BLOCK).getOrThrow(CLOCKWORK_DRILL_MINEABLE), 9)), 1, 0, true)));

	// ---- metals
	public static final Item RAW_TIN = register("raw_tin");
	public static final Item TIN_INGOT = register("tin_ingot");
	public static final Item TIN_NUGGET = register("tin_nugget");
	public static final Item BRONZE_INGOT = register("bronze_ingot");
	public static final Item BRONZE_NUGGET = register("bronze_nugget");
	public static final Item STEEL_INGOT = register("steel_ingot");
	public static final Item STEEL_NUGGET = register("steel_nugget");
	public static final Item TUFF_ALLOY = register("tuff_alloy");
	public static final Item CRUSHED_IRON = register("crushed_iron");
	public static final Item CRUSHED_GOLD = register("crushed_gold");
	public static final Item CRUSHED_COPPER = register("crushed_copper");
	public static final Item CRUSHED_TIN = register("crushed_tin");
	public static final Item BRONZE_BLEND = register("bronze_blend");
	public static final Item COAL_DUST = register("coal_dust");

	// ---- food
	public static final Item WHEAT_FLOUR = register("wheat_flour");
	public static final Item DOUGH = register("dough", Item::new, new Item.Settings().food(new FoodComponent.Builder().nutrition(2).saturationModifier(0.1f).build()));

	// ---- sheets and parts
	public static final Item IRON_SHEET = register("iron_sheet");
	public static final Item COPPER_SHEET = register("copper_sheet");
	public static final Item GOLD_SHEET = register("gold_sheet");
	public static final Item TIN_SHEET = register("tin_sheet");
	public static final Item BRONZE_SHEET = register("bronze_sheet");
	public static final Item STEEL_SHEET = register("steel_sheet");
	public static final Item COPPER_WIRE = register("copper_wire");
	public static final Item STEEL_ROD = register("steel_rod");
	public static final Item SMALL_GEAR = register("small_gear");
	public static final Item BRONZE_GEAR = register("bronze_gear");
	public static final Item STEEL_GEAR = register("steel_gear");
	public static final Item SPRING = register("spring");
	public static final Item MAINSPRING = register("mainspring", Item::new, new Item.Settings().maxCount(16));
	public static final Item PROPELLER = register("propeller");
	public static final Item SAW_BLADE = register("saw_blade");
	public static final Item DRILL_HEAD = register("drill_head");
	public static final Item CONVEYOR_BELT = register("conveyor_belt");
	public static final Item ENGINE_PISTON = register("engine_piston");
	public static final Item PRECISION_MECHANISM = register("precision_mechanism", Item::new, new Item.Settings().rarity(Rarity.UNCOMMON));
	public static final Item ITEM_FILTER = register("item_filter", ItemFilterItem::new, new Item.Settings().maxCount(16).component(KComponents.FILTER_ITEMS, List.of()));
	public static final Item MACHINE_OIL = register("machine_oil", Item::new, new Item.Settings().maxCount(16));

	private KItems() {
	}

	private static Item register(String name) {
		return register(name, Item::new, new Item.Settings());
	}

	private static Item register(String name, Function<Item.Settings, Item> factory, Item.Settings settings) {
		Identifier id = Kinetika.id(name);
		Item item = Registry.register(Registries.ITEM, id, factory.apply(settings.registryKey(RegistryKey.of(RegistryKeys.ITEM, id))));
		ALL.add(item);
		return item;
	}

	public static void init() {
		FuelRegistryEvents.BUILD.register((builder, context) -> builder.add(COAL_DUST, 1600));
	}
}
