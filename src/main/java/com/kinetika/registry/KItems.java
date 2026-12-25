package com.kinetika.registry;

import com.kinetika.Kinetika;
import com.kinetika.chemistry.*;
import com.kinetika.item.BlueprintGuideItem;
import com.kinetika.item.ClockworkDrillItem;
import com.kinetika.item.ClockworkChainsawItem;
import com.kinetika.item.ItemFilterItem;
import com.kinetika.item.ItemMagnetItem;
import com.kinetika.item.WrenchItem;
import net.fabricmc.fabric.api.registry.FuelRegistryEvents;
import net.minecraft.block.Block;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.component.type.ConsumableComponents;
import net.minecraft.component.type.FoodComponent;
import net.minecraft.component.type.ToolComponent;
import net.minecraft.entity.effect.StatusEffect;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.item.AxeItem;
import net.minecraft.item.BucketItem;
import net.minecraft.item.HoeItem;
import net.minecraft.item.ShovelItem;
import net.minecraft.item.ToolMaterial;
import net.minecraft.item.equipment.ArmorMaterial;
import net.minecraft.item.equipment.EquipmentAssetKeys;
import net.minecraft.item.equipment.EquipmentType;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.sound.SoundEvent;
import net.minecraft.sound.SoundEvents;
import net.minecraft.item.Item;
import net.minecraft.item.Items;
import net.minecraft.item.consume.ApplyEffectsConsumeEffect;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.registry.entry.RegistryEntry;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.registry.tag.TagKey;
import net.minecraft.util.Identifier;
import net.minecraft.util.Rarity;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.function.Consumer;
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

	// ---- oil
	public static final Item CRUDE_OIL_BUCKET = register("crude_oil_bucket", s -> new BucketItem(KFluids.CRUDE_OIL.still, s), bucket());
	public static final Item REFINED_OIL_BUCKET = register("refined_oil_bucket", s -> new BucketItem(KFluids.REFINED_OIL.still, s), bucket());
	public static final Item DIESEL_BUCKET = register("diesel_bucket", s -> new BucketItem(KFluids.DIESEL.still, s), bucket());
	public static final Item CANISTER = register("canister", Item::new, new Item.Settings().maxCount(16));
	public static final Item DIESEL_CANISTER = register("diesel_canister", Item::new, new Item.Settings().maxCount(16));

	// ---- guide and parts
	public static final Item BLUEPRINT_GUIDE = register("blueprint_guide", BlueprintGuideItem::new, new Item.Settings().maxCount(1));
	public static final Item SILICON = register("silicon");
	public static final Item SOLAR_CELL = register("solar_cell");
	public static final Item CIRCUIT_BOARD = register("circuit_board");
	public static final Item COPPER_COIL = register("copper_coil");
	public static final Item FUEL_INJECTOR = register("fuel_injector");
	public static final Item RUBBER = register("rubber");
	public static final Item PLASTIC = register("plastic");

	// ---- drinks; the glass comes back
	public static final Item CARBONATED_WATER = drink("carbonated_water", 0, 0);
	public static final Item SWEET_SODA = drink("sweet_soda", 4, 0.3f, effect(StatusEffects.SPEED, 60, 0));
	public static final Item APPLE_JUICE = drink("apple_juice", 5, 0.4f);
	public static final Item BERRY_JUICE = drink("berry_juice", 4, 0.4f);
	public static final Item MELON_JUICE = drink("melon_juice", 4, 0.4f);
	public static final Item CARROT_JUICE = drink("carrot_juice", 4, 0.6f, effect(StatusEffects.NIGHT_VISION, 30, 0));
	public static final Item BERRY_SODA = drink("berry_soda", 4, 0.3f, effect(StatusEffects.JUMP_BOOST, 60, 0));
	public static final Item HONEY_SODA = drink("honey_soda", 5, 0.3f, effect(StatusEffects.REGENERATION, 6, 0));
	public static final Item ENERGY_DRINK = register("energy_drink", Item::new, drinkable(2, 0.1f, effect(StatusEffects.SPEED, 90, 1), effect(StatusEffects.HASTE, 90, 0)));
	public static final Item COCOA = drink("cocoa", 6, 0.6f, effect(StatusEffects.RESISTANCE, 30, 0));
	public static final Item MILKSHAKE = drink("milkshake", 6, 0.6f);

	// ---- sweets and dishes
	public static final Item GELATIN = register("gelatin");
	public static final Item JELLY = food("jelly", 3, 0.4f);
	public static final Item CARAMEL = food("caramel", 2, 0.3f);
	public static final Item COCOA_POWDER = register("cocoa_powder");
	public static final Item CHOCOLATE_BAR = food("chocolate_bar", 5, 0.6f);
	public static final Item MARSHMALLOW = food("marshmallow", 2, 0.3f);
	public static final Item LOLLIPOP = food("lollipop", 3, 0.2f);
	public static final Item ICE_CREAM = food("ice_cream", 5, 0.4f);
	public static final Item CHOCOLATE_ICE_CREAM = food("chocolate_ice_cream", 7, 0.5f);
	public static final Item BERRY_ICE_CREAM = food("berry_ice_cream", 7, 0.4f);
	public static final Item CHEESE = food("cheese", 4, 0.8f);
	public static final Item DONUT = food("donut", 6, 0.5f);
	public static final Item CROISSANT = food("croissant", 6, 0.7f);
	public static final Item WAFFLE = food("waffle", 6, 0.6f);
	public static final Item PANCAKES = food("pancakes", 8, 0.6f);
	public static final Item BURGER_BUN = food("burger_bun", 4, 0.6f);
	public static final Item BURGER = food("burger", 14, 0.9f);
	public static final Item FRENCH_FRIES = food("french_fries", 6, 0.6f);
	public static final Item PIZZA = food("pizza", 9, 0.8f);

	// ================================================================ version 1.2
	private static final TagKey<Item> TUNGSTEN_REPAIR = TagKey.of(RegistryKeys.ITEM, Kinetika.id("tungsten_tool_materials"));
	private static final ToolMaterial TUNGSTEN_TOOLS = new ToolMaterial(BlockTags.INCORRECT_FOR_DIAMOND_TOOL, 2400, 8.5f, 3.5f, 12, TUNGSTEN_REPAIR);
	private static final ArmorMaterial TUNGSTEN_ARMOR = new ArmorMaterial(38, Map.of(EquipmentType.BOOTS, 3, EquipmentType.LEGGINGS, 6, EquipmentType.CHESTPLATE, 8, EquipmentType.HELMET, 3, EquipmentType.BODY, 11),
		12, SoundEvents.ITEM_ARMOR_EQUIP_NETHERITE, 2.5f, 0.05f, TUNGSTEN_REPAIR, RegistryKey.of(EquipmentAssetKeys.REGISTRY_KEY, Kinetika.id("tungsten")));
	public static final Item CLOCKWORK_CHAINSAW = register("clockwork_chainsaw", ClockworkChainsawItem::new, new Item.Settings().maxDamage(1024).rarity(Rarity.UNCOMMON)
		.enchantable(10).component(DataComponentTypes.TOOL, new ToolComponent(List.of(
			ToolComponent.Rule.ofAlwaysDropping(Registries.createEntryLookup(Registries.BLOCK).getOrThrow(BlockTags.AXE_MINEABLE), 9)), 1, 0, true)));
	public static final Item ITEM_MAGNET = register("item_magnet", ItemMagnetItem::new, new Item.Settings().maxCount(1).rarity(Rarity.UNCOMMON));
	public static final Item TUNGSTEN_PICKAXE = register("tungsten_pickaxe", Item::new, new Item.Settings().pickaxe(TUNGSTEN_TOOLS, 1, -2.8f));
	public static final Item TUNGSTEN_AXE = register("tungsten_axe", s -> new AxeItem(TUNGSTEN_TOOLS, 5, -3, s), new Item.Settings());
	public static final Item TUNGSTEN_SHOVEL = register("tungsten_shovel", s -> new ShovelItem(TUNGSTEN_TOOLS, 1.5f, -3, s), new Item.Settings());
	public static final Item TUNGSTEN_SWORD = register("tungsten_sword", Item::new, new Item.Settings().sword(TUNGSTEN_TOOLS, 3, -2.4f));
	public static final Item TUNGSTEN_HOE = register("tungsten_hoe", s -> new HoeItem(TUNGSTEN_TOOLS, -3, 0, s), new Item.Settings());
	public static final Item TUNGSTEN_HELMET = register("tungsten_helmet", Item::new, new Item.Settings().armor(TUNGSTEN_ARMOR, EquipmentType.HELMET));
	public static final Item TUNGSTEN_CHESTPLATE = register("tungsten_chestplate", Item::new, new Item.Settings().armor(TUNGSTEN_ARMOR, EquipmentType.CHESTPLATE));
	public static final Item TUNGSTEN_LEGGINGS = register("tungsten_leggings", Item::new, new Item.Settings().armor(TUNGSTEN_ARMOR, EquipmentType.LEGGINGS));
	public static final Item TUNGSTEN_BOOTS = register("tungsten_boots", Item::new, new Item.Settings().armor(TUNGSTEN_ARMOR, EquipmentType.BOOTS));
	public static final Item RAW_TUNGSTEN = register("raw_tungsten");
	public static final Item TUNGSTEN_INGOT = register("tungsten_ingot");
	public static final Item TUNGSTEN_NUGGET = register("tungsten_nugget");
	public static final Item TUNGSTEN_SHEET = register("tungsten_sheet");
	public static final Item TUNGSTEN_ROD = register("tungsten_rod");
	public static final Item TUNGSTEN_GEAR = register("tungsten_gear");
	public static final Item CRUSHED_TUNGSTEN = register("crushed_tungsten");
	public static final Item ALUMINA = register("alumina");
	public static final Item ALUMINIUM_INGOT = register("aluminium_ingot");
	public static final Item ALUMINIUM_NUGGET = register("aluminium_nugget");
	public static final Item ALUMINIUM_SHEET = register("aluminium_sheet");
	public static final Item ALUMINIUM_CAN = register("aluminium_can");
	public static final Item QUARTZ_DUST = register("quartz_dust");
	public static final Item STONE_DUST = register("stone_dust");
	public static final Item LENS = register("lens");
	public static final Item BEARING = register("bearing");
	public static final Item PROCESSOR_CHIP = register("processor_chip");
	public static final Item HEATING_ELEMENT = register("heating_element");
	public static final Item CERAMIC_PLATE = register("ceramic_plate");
	public static final Item CABLE = register("cable");
	public static final Item BIOMASS = register("biomass");
	public static final Item DRIVE_UNIT = register("drive_unit");
	public static final Item TEA_LEAVES = register("tea_leaves");
	public static final Item ROASTED_GRAIN = register("roasted_grain");
	public static final Item TEA = drink("tea", 3, 0.3f, effect(StatusEffects.REGENERATION, 5, 0));
	public static final Item BERRY_TEA = drink("berry_tea", 4, 0.4f, effect(StatusEffects.REGENERATION, 8, 0));
	public static final Item GRAIN_COFFEE = drink("grain_coffee", 3, 0.3f, effect(StatusEffects.HASTE, 60, 0));
	public static final Item LATTE = drink("latte", 6, 0.6f, effect(StatusEffects.HASTE, 90, 0));
	public static final Item KEFIR = drink("kefir", 5, 0.6f, effect(StatusEffects.RESISTANCE, 20, 0));
	public static final Item KVASS = drink("kvass", 5, 0.4f, effect(StatusEffects.SPEED, 45, 0));
	public static final Item YOGURT = food("yogurt", 5, 0.5f);
	public static final Item BUTTER = food("butter", 2, 0.4f);
	public static final Item KETCHUP = food("ketchup", 1, 0.2f);
	public static final Item TOAST = food("toast", 6, 0.7f);
	public static final Item BERRY_JAM = food("berry_jam", 3, 0.3f);
	public static final Item JAM_TOAST = food("jam_toast", 9, 0.7f);
	public static final Item FRIED_EGG = food("fried_egg", 5, 0.6f);
	public static final Item CHICKEN_NUGGETS = food("chicken_nuggets", 5, 0.6f);
	public static final Item POTATO_CHIPS = food("potato_chips", 4, 0.4f);
	public static final Item FISH_STICKS = food("fish_sticks", 6, 0.6f);
	public static final Item SAUSAGE = food("sausage", 6, 0.7f);
	public static final Item HOT_DOG = food("hot_dog", 12, 0.8f);
	public static final Item SANDWICH = food("sandwich", 10, 0.8f);
	public static final Item SHAWARMA = food("shawarma", 13, 0.9f);
	public static final Item SUSHI = food("sushi", 6, 0.6f);
	public static final Item DUMPLINGS = food("dumplings", 7, 0.7f);
	public static final Item BORSCHT = register("borscht", Item::new, new Item.Settings().maxCount(16).useRemainder(Items.BOWL).food(nutrition(10, 0.9f).build()));
	public static final Item SYRNIKI = food("syrniki", 7, 0.7f);
	public static final Item CUPCAKE = food("cupcake", 6, 0.5f);

	// ================================================================ version 1.3: chemistry
	public static final int BEFORE_CHEMISTRY = ALL.size();
	public static final Item ELEMENT_CAPSULE = register("element_capsule");
	public static final Item SULFURIC_ACID = register("sulfuric_acid");
	public static final Item HYDROCHLORIC_ACID = register("hydrochloric_acid");
	public static final Item NITRIC_ACID = register("nitric_acid");
	public static final Item SODIUM_HYDROXIDE = register("sodium_hydroxide");
	public static final Item AMMONIA = register("ammonia");
	public static final Item CARBON_DIOXIDE = register("carbon_dioxide");
	public static final Item METHANE = register("methane");
	public static final Item HYDROGEN_PEROXIDE = register("hydrogen_peroxide");
	public static final Item TABLE_SALT = register("table_salt");
	public static final Item BAKING_SODA = register("baking_soda");
	public static final Item TITANIUM_INGOT = register("titanium_ingot");
	public static final Item SUPERALLOY_INGOT = register("superalloy_ingot");
	public static final Item CATALYST = register("catalyst");
	public static final Item SEMICONDUCTOR = register("semiconductor");
	public static final Item NEODYMIUM_MAGNET = register("neodymium_magnet");
	public static final Item LITHIUM_BATTERY = register("lithium_battery");
	public static final Item SUPERCONDUCTOR = register("superconductor");
	public static final Item LASER_CRYSTAL = register("laser_crystal");
	public static final Item THERMOELEMENT = register("thermoelement");
	public static final Item LEAD_BOX = register("lead_box", Item::new, new Item.Settings().maxCount(1));
	public static final Item LIGHT_RARE_EARTHS = register("light_rare_earths");
	public static final Item HEAVY_RARE_EARTHS = register("heavy_rare_earths");
	public static final Item FUEL_ROD = register("fuel_rod", RadioactiveItem::new, new Item.Settings().maxCount(16));
	public static final Item DEPLETED_FUEL_ROD = register("depleted_fuel_rod", RadioactiveItem::new, new Item.Settings().maxCount(16));
	public static final Item RADIOISOTOPE_BATTERY = register("radioisotope_battery", RadioactiveItem::new, new Item.Settings().maxCount(16));
	public static final Item FERTILIZER = register("fertilizer", FertilizerItem::new, new Item.Settings());
	public static final Item SOAP = supplies("soap", SoundEvents.ENTITY_GENERIC_SPLASH, LivingEntity::clearStatusEffects);
	public static final Item MEDICINE = supplies("medicine", SoundEvents.ENTITY_PLAYER_LEVELUP, player -> {
		player.heal(10);
		for (var harm : List.of(StatusEffects.POISON, StatusEffects.WITHER, StatusEffects.WEAKNESS, StatusEffects.HUNGER, StatusEffects.NAUSEA, StatusEffects.SLOWNESS)) {
			player.removeStatusEffect(harm);
		}
	});
	public static final Item GLOW_STICK = supplies("glow_stick", SoundEvents.BLOCK_GLASS_BREAK, player -> player.addStatusEffect(effect(StatusEffects.NIGHT_VISION, 300, 0)));
	public static final Item HELIUM_BALLOON = supplies("helium_balloon", SoundEvents.ENTITY_PUFFER_FISH_BLOW_UP, player -> {
		player.addStatusEffect(effect(StatusEffects.LEVITATION, 5, 2));
		player.addStatusEffect(effect(StatusEffects.SLOW_FALLING, 60, 0));
	});
	public static final Item GEIGER_COUNTER = register("geiger_counter", GeigerCounterItem::new, new Item.Settings().maxCount(1));
	/** All 118, by atomic number. */
	public static final List<Item> ELEMENTS = Element.ALL.stream()
		.map(e -> register(e.itemName(), e.radioactive() ? RadioactiveItem::new : Item::new, new Item.Settings().rarity(e.number() > 94 ? Rarity.EPIC : e.radioactive() ? Rarity.UNCOMMON : Rarity.COMMON))).toList();

	private static Item supplies(String name, SoundEvent sound, Consumer<PlayerEntity> effect) {
		return register(name, s -> new SuppliesItem(s, sound, effect), new Item.Settings().maxCount(16));
	}

	private KItems() {
	}

	private static Item.Settings bucket() {
		return new Item.Settings().maxCount(1).recipeRemainder(Items.BUCKET);
	}

	private static StatusEffectInstance effect(RegistryEntry<StatusEffect> effect, int seconds, int amplifier) {
		return new StatusEffectInstance(effect, seconds * 20, amplifier);
	}

	private static FoodComponent.Builder nutrition(int nutrition, float saturation) {
		return new FoodComponent.Builder().nutrition(nutrition).saturationModifier(saturation);
	}

	private static Item food(String name, int nutrition, float saturation) {
		return register(name, Item::new, new Item.Settings().food(nutrition(nutrition, saturation).build()));
	}

	private static Item.Settings drinkable(int nutrition, float saturation, StatusEffectInstance... effects) {
		var consumable = ConsumableComponents.drink();
		if (effects.length > 0) {
			consumable.consumeEffect(new ApplyEffectsConsumeEffect(List.of(effects)));
		}
		return new Item.Settings().maxCount(16).food(nutrition(nutrition, saturation).alwaysEdible().build(), consumable.build());
	}

	private static Item drink(String name, int nutrition, float saturation, StatusEffectInstance... effects) {
		return register(name, Item::new, drinkable(nutrition, saturation, effects).useRemainder(Items.GLASS_BOTTLE));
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
		FuelRegistryEvents.BUILD.register((builder, context) -> {
			builder.add(COAL_DUST, 1600);
			builder.add(KBlocks.COAL_DUST_BLOCK, 16000);
			builder.add(BIOMASS, 2400);
			builder.add(METHANE, 3200);
		});
	}
}
