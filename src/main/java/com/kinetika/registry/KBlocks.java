package com.kinetika.registry;

import com.kinetika.chemistry.NuclearGeneratorEntity;
import com.kinetika.chemistry.PeriodicTableBlock;
import com.kinetika.Kinetika;
import com.kinetika.block.*;
import com.kinetika.block.FacingBlockBase.Placement;
import com.kinetika.block.FacingBlockBase.Shafts;
import com.kinetika.fluid.PipeBlock;
import com.kinetika.fluid.PumpBlock;
import com.kinetika.fluid.RainCollectorEntity;
import com.kinetika.fluid.RefinerEntity;
import com.kinetika.fluid.TankEntity;
import com.kinetika.generator.*;
import com.kinetika.kinetic.CogType;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.logistics.*;
import com.kinetika.logistics.VaultBlock;
import com.kinetika.machine.*;
import com.kinetika.recipe.MachineType;
import net.minecraft.block.*;
import net.minecraft.block.AbstractBlock.Settings;
import net.minecraft.block.enums.NoteBlockInstrument;
import net.minecraft.item.BlockItem;
import net.minecraft.item.Item;
import net.minecraft.item.TallBlockItem;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.sound.BlockSoundGroup;
import net.minecraft.state.property.Properties;
import net.minecraft.util.DyeColor;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.intprovider.ConstantIntProvider;
import net.minecraft.util.shape.VoxelShapes;

import java.util.ArrayList;
import java.util.EnumMap;
import java.util.List;
import java.util.Map;
import java.util.function.BiFunction;
import java.util.function.Function;

public final class KBlocks {
	/** In creative tab order. */
	public static final List<Block> ALL = new ArrayList<>();

	// ---- materials
	public static final Block TIN_ORE = register("tin_ore", s -> new ExperienceDroppingBlock(ConstantIntProvider.create(0), s), stone(3, 3));
	public static final Block DEEPSLATE_TIN_ORE = register("deepslate_tin_ore", s -> new ExperienceDroppingBlock(ConstantIntProvider.create(0), s),
		stone(4.5f, 3).sounds(BlockSoundGroup.DEEPSLATE));
	public static final Block RAW_TIN_BLOCK = register("raw_tin_block", Block::new, stone(5, 6));
	public static final Block TIN_BLOCK = register("tin_block", Block::new, metal(4));
	public static final Block BRONZE_BLOCK = register("bronze_block", Block::new, metal(5));
	public static final Block STEEL_BLOCK = register("steel_block", Block::new, metal(6));
	public static final Block TUFF_ALLOY_BLOCK = register("tuff_alloy_block", Block::new, metal(4));
	public static final Block TUFF_CASING = register("tuff_casing", Block::new, machine());
	public static final Block COPPER_CASING = register("copper_casing", Block::new, machine().sounds(BlockSoundGroup.COPPER));
	public static final Block BRONZE_CASING = register("bronze_casing", Block::new, machine().sounds(BlockSoundGroup.COPPER));
	public static final Block STEEL_CASING = register("steel_casing", Block::new, machine());

	// ---- transmission
	public static final Block SHAFT = register("shaft", s -> new AxisBlock(s, KineticBlockEntity::new).disc(3, 8).invisible(), part());
	public static final Block COGWHEEL = register("cogwheel", s -> new AxisBlock(s, KineticBlockEntity::new).cog(CogType.SMALL).disc(8, 3).invisible(), part());
	public static final Block LARGE_COGWHEEL = register("large_cogwheel", s -> new AxisBlock(s, KineticBlockEntity::new).cog(CogType.LARGE).disc(8, 3).invisible(), part());
	public static final Block STEEL_COGWHEEL = register("steel_cogwheel", s -> new AxisBlock(s, KineticBlockEntity::new).cog(CogType.SMALL).disc(8, 3).invisible(), part());
	public static final Block LARGE_STEEL_COGWHEEL = register("large_steel_cogwheel", s -> new AxisBlock(s, KineticBlockEntity::new).cog(CogType.LARGE).disc(8, 3).invisible(), part());
	public static final Block CURVED_SHAFT = register("curved_shaft", CurvedShaftBlock::new, part());
	public static final Block BRONZE_CURVED_SHAFT = register("bronze_curved_shaft", CurvedShaftBlock::new, part());
	public static final Block GEARBOX = register("gearbox", s -> new GearboxBlock(s, KineticBlockEntity::new), machine());
	public static final Block CLUTCH = register("clutch", s -> new RedstoneShaftBlock(s, KineticBlockEntity::new, false), machine());
	public static final Block REVERSER = register("reverser", s -> new RedstoneShaftBlock(s, KineticBlockEntity::new, true), machine());
	public static final Block ENCASED_SHAFT = register("encased_shaft", s -> new AxisBlock(s, KineticBlockEntity::new), machine());
	public static final Block BRONZE_ENCASED_SHAFT = register("bronze_encased_shaft", s -> new AxisBlock(s, KineticBlockEntity::new), machine());
	public static final Block COPPER_ENCASED_SHAFT = register("copper_encased_shaft", s -> new AxisBlock(s, KineticBlockEntity::new), machine());
	public static final Block STEEL_ENCASED_SHAFT = register("steel_encased_shaft", s -> new AxisBlock(s, KineticBlockEntity::new), machine());
	public static final Block OVERDRIVE = register("overdrive",
		s -> new FacingBlockBase(s, KineticBlockEntity::new, Shafts.THROUGH, Placement.AWAY).frontFactor(2), machine());
	public static final Block REDUCER = register("reducer",
		s -> new FacingBlockBase(s, KineticBlockEntity::new, Shafts.THROUGH, Placement.AWAY).frontFactor(0.5f), machine());
	public static final Block CHAIN_DRIVE = register("chain_drive", s -> new ChainDriveBlock(s, KineticBlockEntity::new), machine());
	public static final Block FLYWHEEL = register("flywheel", s -> new AxisBlock(s, FlywheelEntity::new).disc(8, 4).invisible(), part());
	public static final Block SPEED_GAUGE = register("speed_gauge", s -> new HorizontalBlockBase(s, KineticBlockEntity::new), machine());
	public static final Block STRESS_GAUGE = register("stress_gauge", s -> new HorizontalBlockBase(s, KineticBlockEntity::new), machine());
	public static final Block KINETIC_SENSOR = register("kinetic_sensor", s -> new KineticSensorBlock(s, KineticSensorEntity::new), machine());

	// ---- generators
	public static final Block HAND_CRANK = register("hand_crank",
		s -> new FacingBlockBase(s, HandCrankEntity::new, Shafts.BACK, Placement.CLICKED_FACE).capacity(8).invisible().shape(3, 3, 3, 13, 13, 13), part());
	public static final Block WATER_WHEEL = register("water_wheel", s -> new AxisBlock(s, WaterWheelEntity::new).disc(8, 7).capacity(24).invisible(),
		part().sounds(BlockSoundGroup.WOOD));
	public static final Block WINDMILL = register("windmill",
		s -> new FacingBlockBase(s, WindmillEntity::new, Shafts.BACK, Placement.CLICKED_FACE).capacity(48).invisible().shape(3, 3, 3, 13, 13, 13), part());
	public static final Block STEAM_ENGINE = register("steam_engine", s -> new HorizontalBlockBase(s, SteamEngineEntity::new).capacity(64), lit(machine(), 13));
	public static final Block THERMAL_ENGINE = register("thermal_engine", s -> new HorizontalBlockBase(s, ThermalEngineEntity::new).capacity(20), lit(machine(), 7));
	public static final Block SPRING_MOTOR = register("spring_motor",
		s -> new FacingBlockBase(s, SpringMotorEntity::new, Shafts.FRONT, Placement.TOWARDS).capacity(16), machine());
	public static final Block SOLAR_PANEL = register("solar_panel", s -> new SolarPanelBlock(s, 16).capacity(16), machine().nonOpaque());
	public static final Block BRONZE_SOLAR_PANEL = register("bronze_solar_panel", s -> new SolarPanelBlock(s, 32).capacity(24), machine().nonOpaque());
	public static final Block STEEL_SOLAR_PANEL = register("steel_solar_panel", s -> new SolarPanelBlock(s, 64).capacity(32), machine().nonOpaque());
	public static final Block OIL_REFINERY = register("oil_refinery", s -> new HorizontalBlockBase(s, RefinerEntity::new).impact(8), lit(machine(), 10));
	public static final Block DIESEL_MACHINE = register("diesel_machine", s -> new HorizontalBlockBase(s, RefinerEntity::new).impact(6), lit(machine(), 10));
	public static final Block DIESEL_GENERATOR = register("diesel_generator", s -> new HorizontalBlockBase(s, DieselGeneratorEntity::new).capacity(96), lit(machine(), 9));
	public static final Block CREATIVE_MOTOR = register("creative_motor",
		s -> new FacingBlockBase(s, CreativeMotorEntity::new, Shafts.FRONT, Placement.TOWARDS).capacity(16384), machine());

	// ---- machines
	public static final Block MILLSTONE = register("millstone", s -> new VerticalBlockBase(s, ProcessorEntity::millstone).impact(4), machine().nonOpaque());
	public static final Block CRUSHER = register("crusher", s -> new HorizontalBlockBase(s, ProcessorEntity::crusher).impact(8), machine().nonOpaque());
	public static final Block MECHANICAL_PRESS = register("mechanical_press", s -> new HorizontalBlockBase(s, PressEntity::new).impact(8), machine().nonOpaque());
	public static final Block MECHANICAL_MIXER = register("mechanical_mixer", s -> new HorizontalBlockBase(s, MixerEntity::new).impact(4), machine().nonOpaque());
	public static final Block BASIN = register("basin",
		s -> new SimpleEntityBlock(s, BasinEntity::new).shape(VoxelShapes.union(Block.createCuboidShape(0, 0, 0, 16, 2, 16),
			Block.createCuboidShape(0, 2, 0, 16, 14, 2), Block.createCuboidShape(0, 2, 14, 16, 14, 16),
			Block.createCuboidShape(0, 2, 2, 2, 14, 14), Block.createCuboidShape(14, 2, 2, 16, 14, 14))), machine().nonOpaque());
	public static final Block DEPOT = register("depot",
		s -> new SimpleEntityBlock(s, DepotEntity::new).shape(Block.createCuboidShape(0, 0, 0, 16, 13, 16)), machine().nonOpaque());
	public static final Block MECHANICAL_SAW = register("mechanical_saw",
		s -> new FacingBlockBase(s, SawEntity::new, Shafts.BACK, Placement.AWAY).impact(4), machine().nonOpaque());
	public static final Block MECHANICAL_DRILL = register("mechanical_drill",
		s -> new FacingBlockBase(s, DrillEntity::new, Shafts.BACK, Placement.AWAY).impact(4), machine().nonOpaque());
	public static final Block MECHANICAL_FAN = register("mechanical_fan",
		s -> new FacingBlockBase(s, FanEntity::new, Shafts.BACK, Placement.AWAY).impact(2), machine().nonOpaque());
	public static final Block MECHANICAL_PLACER = register("mechanical_placer",
		s -> new FacingBlockBase(s, PlacerEntity::new, Shafts.BACK, Placement.AWAY).impact(4), machine());
	public static final Block MECHANICAL_HARVESTER = register("mechanical_harvester",
		s -> new HorizontalBlockBase(s, HarvesterEntity::new).away().impact(4), machine().nonOpaque());
	public static final Block MECHANICAL_MAGNET = register("mechanical_magnet",
		s -> new FacingBlockBase(s, MagnetEntity::new, Shafts.BACK, Placement.AWAY).impact(2), machine().nonOpaque());
	public static final Block BLADE_ROTOR = register("blade_rotor",
		s -> new FacingBlockBase(s, BladeRotorEntity::new, Shafts.BACK, Placement.AWAY).impact(4), machine().nonOpaque());
	public static final Block ALLOY_SMELTER = register("alloy_smelter", s -> new HorizontalBlockBase(s, ProcessorEntity::alloySmelter).impact(8), lit(machine(), 13));
	public static final Block CENTRIFUGE = register("centrifuge", s -> new VerticalBlockBase(s, ProcessorEntity::centrifuge).impact(6), machine().nonOpaque());
	public static final Block ROLLING_MILL = register("rolling_mill", s -> new HorizontalBlockBase(s, ProcessorEntity::rollingMill).impact(4), machine().nonOpaque());
	public static final Block SPRINKLER = register("sprinkler", s -> new VerticalBlockBase(s, SprinklerEntity::new).impact(2), machine().nonOpaque());
	public static final Block AUTO_FISHER = register("auto_fisher", s -> new HorizontalBlockBase(s, FisherEntity::new).away().impact(2), machine());
	public static final Block WINDING_STATION = register("winding_station", s -> new VerticalBlockBase(s, WinderEntity::new).impact(4), machine().nonOpaque());

	// ---- kitchen
	public static final Block FLUID_MIXER = register("fluid_mixer", s -> new HorizontalBlockBase(s, FluidMixerEntity::new).impact(4), lit(machine(), 7).nonOpaque());
	public static final Block CARBONATOR = register("carbonator", s -> new HorizontalBlockBase(s, ProcessorEntity::carbonator).impact(3), lit(machine(), 7));
	public static final Block INDUSTRIAL_OVEN = register("industrial_oven", s -> new HorizontalBlockBase(s, ProcessorEntity::oven).impact(4), lit(machine(), 13));
	public static final Block CANDY_COOKER = register("candy_cooker", s -> new HorizontalBlockBase(s, ProcessorEntity::candyCooker).impact(4), lit(machine(), 10));
	public static final Block FREEZER = register("freezer", s -> new HorizontalBlockBase(s, ProcessorEntity::freezer).impact(4), lit(machine(), 7));

	// ---- logistics
	public static final Block CONVEYOR = register("conveyor", s -> new ConveyorBlock(s, 1).impact(0.25f), part().nonOpaque());
	public static final Block FAST_CONVEYOR = register("fast_conveyor", s -> new ConveyorBlock(s, 2).impact(0.5f), part().nonOpaque());
	public static final Block EXPRESS_CONVEYOR = register("express_conveyor", s -> new ConveyorBlock(s, 4).impact(1), part().nonOpaque());
	public static final Block SPLITTER = register("splitter", s -> new FacingEntityBlock(s, SplitterEntity::new, true), machine());
	public static final Block CHUTE = register("chute",
		s -> new SimpleEntityBlock(s, ChuteEntity::new).shape(Block.createCuboidShape(2, 0, 2, 14, 16, 14)), machine().nonOpaque());
	public static final Block FILTER_CHUTE = register("filter_chute",
		s -> new SimpleEntityBlock(s, ChuteEntity::new).shape(Block.createCuboidShape(2, 0, 2, 14, 16, 14)), machine().nonOpaque());
	public static final Block EXTRACTOR = register("extractor",
		s -> new FacingEntityBlock(s, ExtractorEntity::new, false).shape(Block.createCuboidShape(2, 2, 2, 14, 14, 14)), machine().nonOpaque());
	public static final Block ITEM_VAULT = register("item_vault", VaultBlock::new, machine());
	public static final Block INCINERATOR = register("incinerator", s -> new SimpleEntityBlock(s, IncineratorEntity::new), machine().luminance(s -> 5));
	public static final Block EJECTOR = register("ejector",
		s -> new HorizontalBlockBase(s, EjectorEntity::new).away().shape(0, 0, 0, 16, 14, 16).impact(2), machine().nonOpaque());

	// ---- fluids
	public static final Block FLUID_PIPE = register("fluid_pipe", PipeBlock::new, part().sounds(BlockSoundGroup.COPPER));
	public static final Block FLUID_TANK = register("fluid_tank", s -> new SimpleEntityBlock(s, TankEntity::new), machine().sounds(BlockSoundGroup.COPPER).nonOpaque());
	public static final Block STEEL_FLUID_TANK = register("steel_fluid_tank", s -> new SimpleEntityBlock(s, TankEntity::new), machine().nonOpaque());
	public static final Block MECHANICAL_PUMP = register("mechanical_pump", s -> new PumpBlock(s).impact(4), machine().sounds(BlockSoundGroup.COPPER).nonOpaque());

	// ---- decoration
	public static final Block KINETIC_LAMP = register("kinetic_lamp",
		s -> new FacingBlockBase(s, KineticLampEntity::new, Shafts.ALL, Placement.CLICKED_FACE).impact(0.5f), lit(machine(), 15).sounds(BlockSoundGroup.GLASS));
	public static final Block INDUSTRIAL_LAMP = register("industrial_lamp", Block::new, machine().luminance(s -> 15).sounds(BlockSoundGroup.GLASS));
	public static final Block STEEL_PLATING = register("steel_plating", Block::new, metal(4));
	public static final Block STEEL_PLATING_STAIRS = register("steel_plating_stairs", s -> new StairsBlock(STEEL_PLATING.getDefaultState(), s), metal(4));
	public static final Block STEEL_PLATING_SLAB = register("steel_plating_slab", SlabBlock::new, metal(4));
	public static final Block BRONZE_TILES = register("bronze_tiles", Block::new, metal(3));
	public static final Block BRONZE_TILE_STAIRS = register("bronze_tile_stairs", s -> new StairsBlock(BRONZE_TILES.getDefaultState(), s), metal(3));
	public static final Block BRONZE_TILE_SLAB = register("bronze_tile_slab", SlabBlock::new, metal(3));
	public static final Block FACTORY_BRICKS = register("factory_bricks", Block::new, stone(2, 6));
	public static final Block HAZARD_BLOCK = register("hazard_block", Block::new, metal(3));
	public static final Block GEAR_PANEL = register("gear_panel", Block::new, metal(3));
	public static final Block STEEL_GRATE = register("steel_grate", TransparentBlock::new, part());
	public static final Block STEEL_CATWALK = register("steel_catwalk", SlabBlock::new, part());
	public static final Block STEEL_BARS = register("steel_bars", PaneBlock::new, part());
	public static final Block INDUSTRIAL_GLASS = register("industrial_glass", TransparentBlock::new, glass());
	public static final Block FRAMED_BRONZE_GLASS = register("framed_bronze_glass", TransparentBlock::new, glass());

	// ---- decoration, second collection
	public static final Block COPPER_PLATING = register("copper_plating", Block::new, copper());
	public static final Block COPPER_PLATING_STAIRS = register("copper_plating_stairs", s -> new StairsBlock(COPPER_PLATING.getDefaultState(), s), copper());
	public static final Block COPPER_PLATING_SLAB = register("copper_plating_slab", SlabBlock::new, copper());
	public static final Block TIN_TILES = register("tin_tiles", Block::new, metal(3));
	public static final Block TIN_TILE_STAIRS = register("tin_tile_stairs", s -> new StairsBlock(TIN_TILES.getDefaultState(), s), metal(3));
	public static final Block TIN_TILE_SLAB = register("tin_tile_slab", SlabBlock::new, metal(3));
	public static final Block HAZARD_STAIRS = register("hazard_stairs", s -> new StairsBlock(HAZARD_BLOCK.getDefaultState(), s), metal(3));
	public static final Block HAZARD_SLAB = register("hazard_slab", SlabBlock::new, metal(3));
	public static final Block FACTORY_BRICK_STAIRS = register("factory_brick_stairs", s -> new StairsBlock(FACTORY_BRICKS.getDefaultState(), s), stone(2, 6));
	public static final Block FACTORY_BRICK_SLAB = register("factory_brick_slab", SlabBlock::new, stone(2, 6));
	public static final Block FACTORY_BRICK_WALL = register("factory_brick_wall", WallBlock::new, stone(2, 6));
	public static final Block DARK_FACTORY_BRICKS = register("dark_factory_bricks", Block::new, stone(2, 6));
	public static final Block DARK_FACTORY_BRICK_STAIRS = register("dark_factory_brick_stairs", s -> new StairsBlock(DARK_FACTORY_BRICKS.getDefaultState(), s), stone(2, 6));
	public static final Block DARK_FACTORY_BRICK_SLAB = register("dark_factory_brick_slab", SlabBlock::new, stone(2, 6));
	public static final Block DARK_FACTORY_BRICK_WALL = register("dark_factory_brick_wall", WallBlock::new, stone(2, 6));
	public static final Block KITCHEN_TILES = register("kitchen_tiles", Block::new, stone(1.5f, 4));
	public static final Block KITCHEN_TILE_STAIRS = register("kitchen_tile_stairs", s -> new StairsBlock(KITCHEN_TILES.getDefaultState(), s), stone(1.5f, 4));
	public static final Block KITCHEN_TILE_SLAB = register("kitchen_tile_slab", SlabBlock::new, stone(1.5f, 4));
	public static final Block CHECKERED_TILES = register("checkered_tiles", Block::new, stone(1.5f, 4));
	public static final Block REINFORCED_CONCRETE = register("reinforced_concrete", Block::new, stone(6, 1200));
	public static final Block REINFORCED_CONCRETE_STAIRS = register("reinforced_concrete_stairs", s -> new StairsBlock(REINFORCED_CONCRETE.getDefaultState(), s), stone(6, 1200));
	public static final Block REINFORCED_CONCRETE_SLAB = register("reinforced_concrete_slab", SlabBlock::new, stone(6, 1200));
	/** Walking on asphalt is a little faster. */
	public static final Block ASPHALT = register("asphalt", Block::new, stone(1.5f, 6).velocityMultiplier(1.15f));
	public static final Block ASPHALT_SLAB = register("asphalt_slab", SlabBlock::new, stone(1.5f, 6).velocityMultiplier(1.15f));
	public static final Block STEEL_BEAM = register("steel_beam", PillarBlock::new, metal(4));
	public static final Block STEEL_TRUSS = register("steel_truss", TransparentBlock::new, part());
	public static final Block BRONZE_PILLAR = register("bronze_pillar", PillarBlock::new, metal(3));
	public static final Block VENT_BLOCK = register("vent_block", Block::new, metal(3));
	public static final Block CONTROL_PANEL = register("control_panel", DecorFacingBlock::new, metal(3).luminance(s -> 4));
	public static final Block STEEL_FRAMED_GLASS = register("steel_framed_glass", TransparentBlock::new, glass());
	public static final Block INDUSTRIAL_GLASS_PANE = register("industrial_glass_pane", PaneBlock::new, glass());
	public static final Block FRAMED_BRONZE_GLASS_PANE = register("framed_bronze_glass_pane", PaneBlock::new, glass());
	public static final Block BRONZE_GRATE = register("bronze_grate", TransparentBlock::new, part());
	public static final Block BRONZE_CATWALK = register("bronze_catwalk", SlabBlock::new, part());
	public static final Block BRONZE_BARS = register("bronze_bars", PaneBlock::new, part());
	public static final Block STEEL_LADDER = register("steel_ladder", LadderBlock::new, part().sounds(BlockSoundGroup.LADDER));
	public static final Block STEEL_RAILING = register("steel_railing", FenceBlock::new, part());
	public static final Block STEEL_DOOR = register("steel_door", s -> new DoorBlock(BlockSetType.COPPER, s), part().strength(4, 8), TallBlockItem::new);
	public static final Block STEEL_TRAPDOOR = register("steel_trapdoor", s -> new TrapdoorBlock(BlockSetType.COPPER, s), part().strength(4, 8));
	public static final Block BRONZE_DOOR = register("bronze_door", s -> new DoorBlock(BlockSetType.COPPER, s), part().strength(3, 6), TallBlockItem::new);
	public static final Block BRONZE_TRAPDOOR = register("bronze_trapdoor", s -> new TrapdoorBlock(BlockSetType.COPPER, s), part().strength(3, 6));
	public static final Block WARNING_LAMP = register("warning_lamp", Block::new, machine().luminance(s -> 12).sounds(BlockSoundGroup.GLASS));
	public static final Block COOL_LAMP = register("cool_lamp", Block::new, machine().luminance(s -> 15).sounds(BlockSoundGroup.GLASS));
	public static final Block BRONZE_LANTERN = register("bronze_lantern", LanternBlock::new, part().luminance(s -> 15).sounds(BlockSoundGroup.LANTERN));
	public static final Block JELLY_BLOCK = register("jelly_block", SlimeBlock::new, Settings.create().mapColor(MapColor.RED).slipperiness(0.8f).strength(0.2f).sounds(BlockSoundGroup.SLIME).nonOpaque());
	public static final Block SUGAR_BLOCK = register("sugar_block", Block::new, Settings.create().mapColor(MapColor.WHITE).strength(0.5f).sounds(BlockSoundGroup.SAND));
	public static final Block FLOUR_SACK = register("flour_sack", Block::new, Settings.create().mapColor(MapColor.OAK_TAN).strength(0.6f).sounds(BlockSoundGroup.WOOL));
	public static final Block SODA_CRATE = register("soda_crate", Block::new, Settings.create().mapColor(MapColor.OAK_TAN).strength(1.5f).sounds(BlockSoundGroup.WOOD).burnable());
	public static final Block COAL_DUST_BLOCK = register("coal_dust_block", Block::new, Settings.create().mapColor(MapColor.BLACK).strength(0.6f).sounds(BlockSoundGroup.SAND));
	/** One painted plate for each dye. */
	public static final Map<DyeColor, Block> PAINTED_PLATING = new EnumMap<>(DyeColor.class);

	static {
		for (DyeColor color : DyeColor.values()) {
			PAINTED_PLATING.put(color, register("painted_plating_" + color.asString(), Block::new, metal(4).mapColor(color)));
		}
	}

	// ================================================================ version 1.2
	// ---- energy and transmission
	public static final Block TREADMILL = register("treadmill", s -> new HorizontalBlockBase(s, TreadmillEntity::new).capacity(12), machine().velocityMultiplier(0.1f));
	public static final Block LIGHTNING_DYNAMO = register("lightning_dynamo", s -> new HorizontalBlockBase(s, LightningDynamoEntity::new).capacity(64), lit(machine(), 12));
	public static final Block BIOFUEL_GENERATOR = register("biofuel_generator", s -> new HorizontalBlockBase(s, BiofuelGeneratorEntity::new).capacity(32), lit(machine(), 11));
	public static final Block SPRING_ACCUMULATOR = register("spring_accumulator", s -> new HorizontalBlockBase(s, SpringAccumulatorEntity::new).capacity(24).impact(8), lit(machine(), 5));
	public static final Block STEEL_FLYWHEEL = register("steel_flywheel", s -> new AxisBlock(s, FlywheelEntity::new).disc(8, 4).invisible(), part());
	public static final Block BRONZE_COGWHEEL = register("bronze_cogwheel", s -> new AxisBlock(s, KineticBlockEntity::new).cog(CogType.SMALL).disc(8, 3).invisible(), part());
	public static final Block LARGE_BRONZE_COGWHEEL = register("large_bronze_cogwheel", s -> new AxisBlock(s, KineticBlockEntity::new).cog(CogType.LARGE).disc(8, 3).invisible(), part());
	/** All six shafts turn the same way. */
	public static final Block UNIVERSAL_GEARBOX = register("universal_gearbox", s -> new FacingBlockBase(s, KineticBlockEntity::new, Shafts.ALL, Placement.CLICKED_FACE), machine());
	public static final Block QUAD_OVERDRIVE = register("quad_overdrive", s -> new FacingBlockBase(s, KineticBlockEntity::new, Shafts.THROUGH, Placement.AWAY).frontFactor(4), machine());
	public static final Block QUAD_REDUCER = register("quad_reducer", s -> new FacingBlockBase(s, KineticBlockEntity::new, Shafts.THROUGH, Placement.AWAY).frontFactor(0.25f), machine());
	public static final Block INVERTED_CLUTCH = register("inverted_clutch", s -> new RedstoneShaftBlock(s, KineticBlockEntity::new, false).inverted(), machine());
	public static final Block GLASS_ENCASED_SHAFT = register("glass_encased_shaft", s -> new AxisBlock(s, KineticBlockEntity::new), glass());
	public static final Block WOODEN_ENCASED_SHAFT = register("wooden_encased_shaft", s -> new AxisBlock(s, KineticBlockEntity::new), machine().sounds(BlockSoundGroup.WOOD));

	// ---- machines
	public static final Block LATHE = register("lathe", s -> new ProcessorBlock(s, MachineType.TURNING, 1, false).impact(6), lit(machine(), 3));
	public static final Block POLISHER = register("polisher", s -> new ProcessorBlock(s, MachineType.POLISHING, 1, false).impact(3), lit(machine(), 3));
	public static final Block COMPACTOR = register("compactor", s -> new ProcessorBlock(s, MachineType.COMPACTING, 1, false).impact(8), lit(machine(), 3));
	public static final Block SIFTER = register("sifter", s -> new ProcessorBlock(s, MachineType.SIFTING, 1, false).impact(3), lit(machine(), 3));
	public static final Block CRYSTALLIZER = register("crystallizer", s -> new ProcessorBlock(s, MachineType.CRYSTALLIZING, 3, true).impact(6), lit(machine(), 10));
	public static final Block MOLDING_PRESS = register("molding_press", s -> new ProcessorBlock(s, MachineType.MOLDING, 3, false).impact(6), lit(machine(), 3));
	public static final Block MECHANICAL_LOOM = register("mechanical_loom", s -> new ProcessorBlock(s, MachineType.WEAVING, 2, false).impact(3), lit(machine(), 3));
	public static final Block PAINTING_MACHINE = register("painting_machine", s -> new ProcessorBlock(s, MachineType.PAINTING, 2, false).impact(3), lit(machine(), 3));
	public static final Block ASSEMBLER = register("assembler", s -> new ProcessorBlock(s, MachineType.ASSEMBLING, 9, false).impact(8), lit(machine(), 5));
	public static final Block FERMENTER = register("fermenter", s -> new ProcessorBlock(s, MachineType.FERMENTING, 4, true).impact(2), lit(machine(), 3));
	public static final Block BREWING_MACHINE = register("brewing_machine", s -> new ProcessorBlock(s, MachineType.BREWING, 4, true).impact(3), lit(machine(), 6));
	public static final Block DEEP_FRYER = register("deep_fryer", s -> new ProcessorBlock(s, MachineType.FRYING, 4, false).impact(4), lit(machine(), 8));
	public static final Block COBBLE_GENERATOR = register("cobble_generator", s -> new HorizontalBlockBase(s, CobbleGeneratorEntity::new).impact(4), lit(machine(), 10));
	public static final Block TUNNEL_BORER = register("tunnel_borer", s -> new FacingBlockBase(s, TunnelBorerEntity::new, Shafts.BACK, Placement.AWAY).impact(16), machine().nonOpaque());
	public static final Block MILKING_MACHINE = register("milking_machine", s -> new HorizontalBlockBase(s, MilkingMachineEntity::new).impact(3), lit(machine(), 3));
	public static final Block SHEARING_MACHINE = register("shearing_machine", s -> new HorizontalBlockBase(s, ShearingMachineEntity::new).impact(3), lit(machine(), 3));
	public static final Block ANIMAL_FEEDER = register("animal_feeder", s -> new HorizontalBlockBase(s, AnimalFeederEntity::new).impact(2), lit(machine(), 3));
	public static final Block GROWTH_LAMP = register("growth_lamp", s -> new FacingBlockBase(s, GrowthLampEntity::new, Shafts.ALL, Placement.CLICKED_FACE).impact(3), lit(machine(), 14).sounds(BlockSoundGroup.GLASS));
	public static final Block XP_COLLECTOR = register("xp_collector", s -> new HorizontalBlockBase(s, XpCollectorEntity::new).impact(3), lit(machine(), 9));
	public static final Block HEALING_STATION = register("healing_station", s -> new HorizontalBlockBase(s, HealingStationEntity::new).impact(8), lit(machine(), 9));
	public static final Block TESLA_COIL = register("tesla_coil", s -> new VerticalBlockBase(s, TeslaCoilEntity::new).impact(6), machine().luminance(s -> 7).nonOpaque());
	public static final Block MUSIC_BOX = register("music_box", s -> new HorizontalBlockBase(s, MusicBoxEntity::new).impact(1), lit(machine(), 5));
	public static final Block ELEVATOR = register("elevator", s -> new HorizontalBlockBase(s, ElevatorEntity::new).impact(4), lit(machine(), 0));
	public static final Block LAUNCH_PAD = register("launch_pad", s -> new HorizontalBlockBase(s, LaunchPadEntity::new).shape(0, 0, 0, 16, 8, 16).impact(3), machine().nonOpaque());
	public static final Block SIREN = register("siren", s -> new HorizontalBlockBase(s, SirenEntity::new).shape(2, 0, 2, 14, 14, 14).impact(1), lit(machine(), 15).nonOpaque());

	// ---- logistics
	public static final Block LIFT_CHUTE = register("lift_chute", s -> new LiftChuteBlock(s).impact(1), machine().nonOpaque());
	public static final Block STEEL_VAULT = register("steel_vault", VaultBlock::new, machine().strength(5, 1200));
	public static final Block WOODEN_CRATE = register("wooden_crate", VaultBlock::new, wood());
	public static final Block FAST_EXTRACTOR = register("fast_extractor", s -> new FacingEntityBlock(s, ExtractorEntity::new, false).shape(Block.createCuboidShape(2, 2, 2, 14, 14, 14)), machine().nonOpaque());
	public static final Block BRONZE_FLUID_TANK = register("bronze_fluid_tank", s -> new SimpleEntityBlock(s, TankEntity::new), machine().sounds(BlockSoundGroup.COPPER).nonOpaque());
	public static final Block OIL_DRUM = register("oil_drum", s -> new SimpleEntityBlock(s, TankEntity::new).shape(Block.createCuboidShape(1, 0, 1, 15, 16, 15)), machine().nonOpaque());
	public static final Block GLASS_FLUID_PIPE = register("glass_fluid_pipe", PipeBlock::new, part().sounds(BlockSoundGroup.GLASS));
	public static final Block BRONZE_MECHANICAL_PUMP = register("bronze_mechanical_pump", s -> new PumpBlock(s).impact(8), machine().sounds(BlockSoundGroup.COPPER).nonOpaque());
	public static final Block RAIN_COLLECTOR = register("rain_collector", s -> new SimpleEntityBlock(s, RainCollectorEntity::new), machine().sounds(BlockSoundGroup.COPPER).nonOpaque());
	public static final Block PULSE_GENERATOR = register("pulse_generator", s -> new PulseGeneratorBlock(s).impact(1), lit(machine(), 4));

	// ---- tungsten and aluminium
	public static final Block TUNGSTEN_ORE = register("tungsten_ore", s -> new ExperienceDroppingBlock(ConstantIntProvider.create(0), s), stone(4, 4));
	public static final Block DEEPSLATE_TUNGSTEN_ORE = register("deepslate_tungsten_ore", s -> new ExperienceDroppingBlock(ConstantIntProvider.create(0), s), stone(5.5f, 4).sounds(BlockSoundGroup.DEEPSLATE));
	public static final Block RAW_TUNGSTEN_BLOCK = register("raw_tungsten_block", Block::new, stone(6, 8));
	public static final Block TUNGSTEN_BLOCK = register("tungsten_block", Block::new, metal(9));
	public static final Block ALUMINIUM_BLOCK = register("aluminium_block", Block::new, metal(3));
	public static final Block BAUXITE = register("bauxite", Block::new, stone(1.5f, 6).mapColor(MapColor.TERRACOTTA_ORANGE));
	public static final Block POLISHED_BAUXITE = register("polished_bauxite", Block::new, stone(1.5f, 6).mapColor(MapColor.TERRACOTTA_ORANGE));
	public static final Block BAUXITE_BRICKS = register("bauxite_bricks", Block::new, stone(1.5f, 6).mapColor(MapColor.TERRACOTTA_ORANGE));
	public static final Block BAUXITE_BRICK_STAIRS = register("bauxite_brick_stairs", s -> new StairsBlock(BAUXITE_BRICKS.getDefaultState(), s), stone(1.5f, 6).mapColor(MapColor.TERRACOTTA_ORANGE));
	public static final Block BAUXITE_BRICK_SLAB = register("bauxite_brick_slab", SlabBlock::new, stone(1.5f, 6).mapColor(MapColor.TERRACOTTA_ORANGE));
	public static final Block BAUXITE_BRICK_WALL = register("bauxite_brick_wall", WallBlock::new, stone(1.5f, 6).mapColor(MapColor.TERRACOTTA_ORANGE));
	public static final Block ALUMINIUM_PLATING = register("aluminium_plating", Block::new, metal(3));
	public static final Block ALUMINIUM_PLATING_STAIRS = register("aluminium_plating_stairs", s -> new StairsBlock(ALUMINIUM_PLATING.getDefaultState(), s), metal(3));
	public static final Block ALUMINIUM_PLATING_SLAB = register("aluminium_plating_slab", SlabBlock::new, metal(3));
	public static final Block TUNGSTEN_PLATING = register("tungsten_plating", Block::new, metal(7));
	public static final Block TUNGSTEN_PLATING_STAIRS = register("tungsten_plating_stairs", s -> new StairsBlock(TUNGSTEN_PLATING.getDefaultState(), s), metal(7));
	public static final Block TUNGSTEN_PLATING_SLAB = register("tungsten_plating_slab", SlabBlock::new, metal(7));
	public static final Block ALUMINIUM_CASING = register("aluminium_casing", Block::new, machine());
	public static final Block TUNGSTEN_CASING = register("tungsten_casing", Block::new, machine());
	public static final Block ALUMINIUM_DOOR = register("aluminium_door", s -> new DoorBlock(BlockSetType.COPPER, s), part().strength(3, 6), TallBlockItem::new);
	public static final Block ALUMINIUM_TRAPDOOR = register("aluminium_trapdoor", s -> new TrapdoorBlock(BlockSetType.COPPER, s), part().strength(3, 6));
	public static final Block ALUMINIUM_GRATE = register("aluminium_grate", TransparentBlock::new, part());
	public static final Block ALUMINIUM_CATWALK = register("aluminium_catwalk", SlabBlock::new, part());
	public static final Block ALUMINIUM_BARS = register("aluminium_bars", PaneBlock::new, part());
	public static final Block BRONZE_RAILING = register("bronze_railing", FenceBlock::new, part());
	public static final Block ALUMINIUM_RAILING = register("aluminium_railing", FenceBlock::new, part());
	public static final Block BRONZE_LADDER = register("bronze_ladder", LadderBlock::new, part().sounds(BlockSoundGroup.LADDER));

	// ---- decoration, third collection
	public static final Block PALLET = register("pallet", s -> new ShapedBlock(s, 0, 0, 0, 16, 5, 16), wood().nonOpaque());
	public static final Block STEEL_BARREL = register("steel_barrel", PillarBlock::new, metal(3));
	public static final Block CABLE_SPOOL = register("cable_spool", PillarBlock::new, wood());
	public static final Block RADIATOR = register("radiator", DecorFacingBlock::new, metal(3));
	public static final Block EXHAUST_VENT = register("exhaust_vent", Block::new, metal(3));
	public static final Block SERVER_RACK = register("server_rack", DecorFacingBlock::new, metal(3).luminance(s -> 5));
	public static final Block MONITOR_WALL = register("monitor_wall", DecorFacingBlock::new, metal(3).luminance(s -> 9));
	public static final Block SWITCHBOARD = register("switchboard", DecorFacingBlock::new, metal(3));
	public static final Block TOOL_SHELF = register("tool_shelf", DecorFacingBlock::new, wood());
	public static final Block PIPE_BUNDLE = register("pipe_bundle", PillarBlock::new, metal(3));
	public static final Block COPPER_PIPE_BUNDLE = register("copper_pipe_bundle", PillarBlock::new, copper());
	public static final Block CHIMNEY_BRICKS = register("chimney_bricks", Block::new, stone(2, 6));
	public static final Block ALUMINIUM_LANTERN = register("aluminium_lantern", LanternBlock::new, part().luminance(s -> 15).sounds(BlockSoundGroup.LANTERN));
	public static final Block TUNGSTEN_LAMP = register("tungsten_lamp", Block::new, machine().luminance(s -> 15).sounds(BlockSoundGroup.GLASS));
	public static final Block RED_HAZARD_BLOCK = register("red_hazard_block", Block::new, metal(3));
	public static final Block REINFORCED_GLASS = register("reinforced_glass", TransparentBlock::new, glass().strength(4, 1200));
	/** Bounces like slime. */
	public static final Block RUBBER_BLOCK = register("rubber_block", SlimeBlock::new, Settings.create().mapColor(MapColor.BLACK).strength(0.8f).sounds(BlockSoundGroup.WOOL));
	public static final Block PLASTIC_BLOCK = register("plastic_block", Block::new, Settings.create().mapColor(MapColor.WHITE).strength(0.8f).sounds(BlockSoundGroup.BONE));
	public static final Block SILICON_BLOCK = register("silicon_block", Block::new, stone(2, 4));
	public static final Block METRO_TILES = register("metro_tiles", Block::new, stone(1.5f, 4));
	public static final Block CHOCOLATE_BLOCK = register("chocolate_block", Block::new, Settings.create().mapColor(MapColor.BROWN).strength(0.5f).sounds(BlockSoundGroup.WART_BLOCK));
	public static final Map<DyeColor, Block> COLORED_BRICKS = new EnumMap<>(DyeColor.class);
	public static final Map<DyeColor, Block> NEON_LAMPS = new EnumMap<>(DyeColor.class);
	public static final Map<DyeColor, Block> COLORED_GLASS = new EnumMap<>(DyeColor.class);
	public static final Map<DyeColor, Block> CORRUGATED_METAL = new EnumMap<>(DyeColor.class);

	static {
		for (DyeColor color : DyeColor.values()) {
			String dye = color.asString();
			Block bricks = register("colored_bricks_" + dye, Block::new, stone(2, 6).mapColor(color));
			COLORED_BRICKS.put(color, bricks);
			register("colored_bricks_" + dye + "_stairs", s -> new StairsBlock(bricks.getDefaultState(), s), stone(2, 6).mapColor(color));
			register("colored_bricks_" + dye + "_slab", SlabBlock::new, stone(2, 6).mapColor(color));
		}
		for (DyeColor color : DyeColor.values()) {
			Block plating = PAINTED_PLATING.get(color);
			register("painted_plating_" + color.asString() + "_stairs", s -> new StairsBlock(plating.getDefaultState(), s), metal(4).mapColor(color));
			register("painted_plating_" + color.asString() + "_slab", SlabBlock::new, metal(4).mapColor(color));
		}
		for (DyeColor color : DyeColor.values()) {
			CORRUGATED_METAL.put(color, register("corrugated_metal_" + color.asString(), Block::new, metal(3).mapColor(color)));
		}
		for (DyeColor color : DyeColor.values()) {
			NEON_LAMPS.put(color, register("neon_lamp_" + color.asString(), Block::new, machine().luminance(s -> 15).sounds(BlockSoundGroup.GLASS).mapColor(color)));
		}
		for (DyeColor color : DyeColor.values()) {
			COLORED_GLASS.put(color, register("industrial_glass_" + color.asString(), TransparentBlock::new, glass().mapColor(color)));
		}
	}

	// ================================================================ version 1.3: chemistry
	public static final Block CHEMICAL_REACTOR = register("chemical_reactor", s -> new ProcessorBlock(s, MachineType.REACTING, 5, true).impact(4), lit(machine(), 7));
	public static final Block ELECTROLYZER = register("electrolyzer", s -> new ProcessorBlock(s, MachineType.ELECTROLYZING, 2, true).impact(6), lit(machine(), 9));
	public static final Block ELEMENT_SEPARATOR = register("element_separator", s -> new ProcessorBlock(s, MachineType.SEPARATING, 1, 8, false).impact(6), lit(machine(), 6));
	public static final Block AIR_SEPARATOR = register("air_separator", s -> new ProcessorBlock(s, MachineType.DISTILLING, 1, 8, false).impact(4), lit(machine(), 4));
	public static final Block PARTICLE_ACCELERATOR = register("particle_accelerator", s -> new ProcessorBlock(s, MachineType.FUSING, 2, false).impact(32), lit(machine(), 12));
	public static final Block NUCLEAR_REACTOR = register("nuclear_reactor", s -> new HorizontalBlockBase(s, NuclearGeneratorEntity.Reactor::new).capacity(128), lit(machine(), 13));
	public static final Block RADIOISOTOPE_GENERATOR = register("radioisotope_generator", s -> new HorizontalBlockBase(s, NuclearGeneratorEntity.Radioisotope::new).capacity(32), lit(machine(), 7));
	public static final Block PERIODIC_TABLE = register("periodic_table", PeriodicTableBlock::new, wood().luminance(s -> 4).nonOpaque());
	public static final Block ROCK_SALT = register("rock_salt", Block::new, stone(1.5f, 3).mapColor(MapColor.PINK));
	public static final Block SULFUR_ORE = register("sulfur_ore", Block::new, stone(3, 3));
	public static final Block FLUORITE_ORE = register("fluorite_ore", Block::new, stone(3, 3));
	public static final Block SPHALERITE_ORE = register("sphalerite_ore", Block::new, stone(3, 3));
	public static final Block CINNABAR_ORE = register("cinnabar_ore", Block::new, stone(3, 3));
	public static final Block TITANIUM_ORE = register("titanium_ore", Block::new, stone(4, 4));
	public static final Block PEGMATITE_ORE = register("pegmatite_ore", Block::new, stone(3, 3));
	public static final Block MONAZITE_ORE = register("monazite_ore", Block::new, stone(4, 4));
	public static final Block PLATINUM_ORE = register("platinum_ore", Block::new, stone(4.5f, 4));
	public static final Block URANIUM_ORE = register("uranium_ore", Block::new, stone(4.5f, 4).luminance(s -> 3));
	public static final Block HELIUM_LAMP = gasLamp("helium_lamp");
	public static final Block NEON_GAS_LAMP = gasLamp("neon_gas_lamp");
	public static final Block ARGON_LAMP = gasLamp("argon_lamp");
	public static final Block KRYPTON_LAMP = gasLamp("krypton_lamp");
	public static final Block XENON_LAMP = gasLamp("xenon_lamp");
	public static final Block TITANIUM_BLOCK = register("titanium_block", Block::new, metal(7));
	public static final Block TITANIUM_PLATING = register("titanium_plating", Block::new, metal(5));
	public static final Block LEAD_BRICKS = register("lead_bricks", Block::new, metal(4).resistance(1200));
	public static final Block LEAD_GLASS = register("lead_glass", TransparentBlock::new, glass().strength(2, 1200));
	public static final Block LAB_TILES = register("lab_tiles", Block::new, stone(2, 6).mapColor(MapColor.WHITE));

	private static Block gasLamp(String name) {
		return register(name, Block::new, machine().luminance(s -> 15).sounds(BlockSoundGroup.GLASS));
	}

	private KBlocks() {
	}

	private static Settings stone(float hardness, float resistance) {
		return Settings.create().mapColor(MapColor.STONE_GRAY).instrument(NoteBlockInstrument.BASEDRUM).requiresTool().strength(hardness, resistance);
	}

	private static Settings copper() {
		return metal(3).mapColor(MapColor.ORANGE).sounds(BlockSoundGroup.COPPER);
	}

	private static Settings metal(float hardness) {
		return Settings.create().mapColor(MapColor.IRON_GRAY).requiresTool().strength(hardness, 6).sounds(BlockSoundGroup.METAL);
	}

	/** Machines come loose with bare hands too, only slower. */
	private static Settings machine() {
		return Settings.create().mapColor(MapColor.IRON_GRAY).strength(2.5f, 6).sounds(BlockSoundGroup.METAL);
	}

	private static Settings wood() {
		return Settings.create().mapColor(MapColor.OAK_TAN).strength(2).sounds(BlockSoundGroup.WOOD).burnable();
	}

	private static Settings part() {
		return Settings.create().mapColor(MapColor.IRON_GRAY).strength(1.5f, 4).sounds(BlockSoundGroup.METAL).nonOpaque();
	}

	private static Settings glass() {
		return Settings.create().instrument(NoteBlockInstrument.HAT).strength(0.6f, 3).sounds(BlockSoundGroup.GLASS).nonOpaque()
			.allowsSpawning(Blocks::never).solidBlock(Blocks::never).suffocates(Blocks::never).blockVision(Blocks::never);
	}

	private static Settings lit(Settings settings, int light) {
		return settings.luminance(state -> state.get(Properties.LIT) ? light : 0);
	}

	private static Block register(String name, Function<Settings, Block> factory, Settings settings) {
		return register(name, factory, settings, BlockItem::new);
	}

	private static Block register(String name, Function<Settings, Block> factory, Settings settings, BiFunction<Block, Item.Settings, Item> item) {
		Identifier id = Kinetika.id(name);
		Block block = Registry.register(Registries.BLOCK, id, factory.apply(settings.registryKey(RegistryKey.of(RegistryKeys.BLOCK, id))));
		Registry.register(Registries.ITEM, id,
			item.apply(block, new Item.Settings().registryKey(RegistryKey.of(RegistryKeys.ITEM, id)).useBlockPrefixedTranslationKey()));
		ALL.add(block);
		return block;
	}

	public static void init() {
	}
}
