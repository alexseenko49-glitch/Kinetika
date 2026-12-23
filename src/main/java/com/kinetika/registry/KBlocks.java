package com.kinetika.registry;

import com.kinetika.Kinetika;
import com.kinetika.block.*;
import com.kinetika.block.FacingBlockBase.Placement;
import com.kinetika.block.FacingBlockBase.Shafts;
import com.kinetika.fluid.PipeBlock;
import com.kinetika.fluid.PumpBlock;
import com.kinetika.fluid.TankEntity;
import com.kinetika.generator.*;
import com.kinetika.kinetic.CogType;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.logistics.*;
import com.kinetika.logistics.VaultBlock;
import com.kinetika.machine.*;
import net.minecraft.block.*;
import net.minecraft.block.AbstractBlock.Settings;
import net.minecraft.block.enums.NoteBlockInstrument;
import net.minecraft.item.BlockItem;
import net.minecraft.item.Item;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.sound.BlockSoundGroup;
import net.minecraft.state.property.Properties;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.intprovider.ConstantIntProvider;
import net.minecraft.util.shape.VoxelShapes;

import java.util.ArrayList;
import java.util.List;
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
	public static final Block GEARBOX = register("gearbox", s -> new GearboxBlock(s, KineticBlockEntity::new), machine());
	public static final Block CLUTCH = register("clutch", s -> new RedstoneShaftBlock(s, KineticBlockEntity::new, false), machine());
	public static final Block REVERSER = register("reverser", s -> new RedstoneShaftBlock(s, KineticBlockEntity::new, true), machine());
	public static final Block ENCASED_SHAFT = register("encased_shaft", s -> new AxisBlock(s, KineticBlockEntity::new), machine());
	public static final Block BRONZE_ENCASED_SHAFT = register("bronze_encased_shaft", s -> new AxisBlock(s, KineticBlockEntity::new), machine());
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

	// ---- logistics
	public static final Block CONVEYOR = register("conveyor", s -> new ConveyorBlock(s, 1).impact(0.25f), part().nonOpaque());
	public static final Block FAST_CONVEYOR = register("fast_conveyor", s -> new ConveyorBlock(s, 2).impact(0.5f), part().nonOpaque());
	public static final Block SPLITTER = register("splitter", s -> new FacingEntityBlock(s, SplitterEntity::new, true), machine());
	public static final Block CHUTE = register("chute",
		s -> new SimpleEntityBlock(s, ChuteEntity::new).shape(Block.createCuboidShape(2, 0, 2, 14, 16, 14)), machine().nonOpaque());
	public static final Block FILTER_CHUTE = register("filter_chute",
		s -> new SimpleEntityBlock(s, ChuteEntity::new).shape(Block.createCuboidShape(2, 0, 2, 14, 16, 14)), machine().nonOpaque());
	public static final Block EXTRACTOR = register("extractor",
		s -> new FacingEntityBlock(s, ExtractorEntity::new, false).shape(Block.createCuboidShape(2, 2, 2, 14, 14, 14)), machine().nonOpaque());
	public static final Block ITEM_VAULT = register("item_vault", VaultBlock::new, machine());
	public static final Block EJECTOR = register("ejector",
		s -> new HorizontalBlockBase(s, EjectorEntity::new).away().shape(0, 0, 0, 16, 14, 16).impact(2), machine().nonOpaque());

	// ---- fluids
	public static final Block FLUID_PIPE = register("fluid_pipe", PipeBlock::new, part().sounds(BlockSoundGroup.COPPER));
	public static final Block FLUID_TANK = register("fluid_tank", s -> new SimpleEntityBlock(s, TankEntity::new), machine().sounds(BlockSoundGroup.COPPER).nonOpaque());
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

	private KBlocks() {
	}

	private static Settings stone(float hardness, float resistance) {
		return Settings.create().mapColor(MapColor.STONE_GRAY).instrument(NoteBlockInstrument.BASEDRUM).requiresTool().strength(hardness, resistance);
	}

	private static Settings metal(float hardness) {
		return Settings.create().mapColor(MapColor.IRON_GRAY).requiresTool().strength(hardness, 6).sounds(BlockSoundGroup.METAL);
	}

	/** Machines come loose with bare hands too, only slower. */
	private static Settings machine() {
		return Settings.create().mapColor(MapColor.IRON_GRAY).strength(2.5f, 6).sounds(BlockSoundGroup.METAL);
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
		Identifier id = Kinetika.id(name);
		Block block = Registry.register(Registries.BLOCK, id, factory.apply(settings.registryKey(RegistryKey.of(RegistryKeys.BLOCK, id))));
		Registry.register(Registries.ITEM, id,
			new BlockItem(block, new Item.Settings().registryKey(RegistryKey.of(RegistryKeys.ITEM, id)).useBlockPrefixedTranslationKey()));
		ALL.add(block);
		return block;
	}

	public static void init() {
	}
}
