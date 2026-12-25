package com.kinetika.registry;

import com.kinetika.chemistry.NuclearGeneratorEntity;
import com.kinetika.Kinetika;
import com.kinetika.block.PulseGeneratorEntity;
import com.kinetika.fluid.RainCollectorEntity;
import com.kinetika.block.KineticLampEntity;
import com.kinetika.block.KineticSensorEntity;
import com.kinetika.fluid.FluidHolder;
import com.kinetika.fluid.PumpEntity;
import com.kinetika.fluid.RefinerEntity;
import com.kinetika.fluid.TankEntity;
import com.kinetika.generator.*;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.logistics.*;
import com.kinetika.machine.*;
import net.fabricmc.fabric.api.object.builder.v1.block.entity.FabricBlockEntityTypeBuilder;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidStorage;
import net.minecraft.block.Block;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;

import java.util.ArrayList;
import java.util.List;

import static com.kinetika.registry.KBlocks.*;

public final class KBlockEntities {
	/** Every type whose block turns, for the shared renderer. */
	public static final List<BlockEntityType<? extends KineticBlockEntity>> KINETIC_TYPES = new ArrayList<>();

	public static final BlockEntityType<KineticBlockEntity> KINETIC = kinetic("kinetic", KineticBlockEntity::new,
		SHAFT, COGWHEEL, LARGE_COGWHEEL, GEARBOX, CLUTCH, REVERSER, ENCASED_SHAFT, BRONZE_ENCASED_SHAFT, OVERDRIVE, REDUCER, CHAIN_DRIVE, SPEED_GAUGE, STRESS_GAUGE,
		STEEL_COGWHEEL, LARGE_STEEL_COGWHEEL, COPPER_ENCASED_SHAFT, STEEL_ENCASED_SHAFT, CURVED_SHAFT, BRONZE_CURVED_SHAFT,
		BRONZE_COGWHEEL, LARGE_BRONZE_COGWHEEL, UNIVERSAL_GEARBOX, QUAD_OVERDRIVE, QUAD_REDUCER, INVERTED_CLUTCH, GLASS_ENCASED_SHAFT, WOODEN_ENCASED_SHAFT);
	public static final BlockEntityType<FlywheelEntity> FLYWHEEL = kinetic("flywheel", FlywheelEntity::new, KBlocks.FLYWHEEL, STEEL_FLYWHEEL);
	public static final BlockEntityType<KineticSensorEntity> KINETIC_SENSOR = kinetic("kinetic_sensor", KineticSensorEntity::new, KBlocks.KINETIC_SENSOR);
	public static final BlockEntityType<KineticLampEntity> KINETIC_LAMP = kinetic("kinetic_lamp", KineticLampEntity::new, KBlocks.KINETIC_LAMP);

	public static final BlockEntityType<HandCrankEntity> HAND_CRANK = kinetic("hand_crank", HandCrankEntity::new, KBlocks.HAND_CRANK);
	public static final BlockEntityType<WaterWheelEntity> WATER_WHEEL = kinetic("water_wheel", WaterWheelEntity::new, KBlocks.WATER_WHEEL);
	public static final BlockEntityType<WindmillEntity> WINDMILL = kinetic("windmill", WindmillEntity::new, KBlocks.WINDMILL);
	public static final BlockEntityType<SteamEngineEntity> STEAM_ENGINE = kinetic("steam_engine", SteamEngineEntity::new, KBlocks.STEAM_ENGINE);
	public static final BlockEntityType<ThermalEngineEntity> THERMAL_ENGINE = kinetic("thermal_engine", ThermalEngineEntity::new, KBlocks.THERMAL_ENGINE);
	public static final BlockEntityType<SpringMotorEntity> SPRING_MOTOR = kinetic("spring_motor", SpringMotorEntity::new, KBlocks.SPRING_MOTOR);
	public static final BlockEntityType<SolarPanelEntity> SOLAR_PANEL = kinetic("solar_panel", SolarPanelEntity::new,
		KBlocks.SOLAR_PANEL, BRONZE_SOLAR_PANEL, STEEL_SOLAR_PANEL);
	public static final BlockEntityType<DieselGeneratorEntity> DIESEL_GENERATOR = kinetic("diesel_generator", DieselGeneratorEntity::new, KBlocks.DIESEL_GENERATOR);
	public static final BlockEntityType<RefinerEntity> REFINER = kinetic("refiner", RefinerEntity::new, OIL_REFINERY, DIESEL_MACHINE);
	public static final BlockEntityType<CreativeMotorEntity> CREATIVE_MOTOR = kinetic("creative_motor", CreativeMotorEntity::new, KBlocks.CREATIVE_MOTOR);

	public static final BlockEntityType<ProcessorEntity> MILLSTONE = kinetic("millstone", ProcessorEntity::millstone, KBlocks.MILLSTONE);
	public static final BlockEntityType<ProcessorEntity> CRUSHER = kinetic("crusher", ProcessorEntity::crusher, KBlocks.CRUSHER);
	public static final BlockEntityType<ProcessorEntity> CENTRIFUGE = kinetic("centrifuge", ProcessorEntity::centrifuge, KBlocks.CENTRIFUGE);
	public static final BlockEntityType<ProcessorEntity> ROLLING_MILL = kinetic("rolling_mill", ProcessorEntity::rollingMill, KBlocks.ROLLING_MILL);
	public static final BlockEntityType<ProcessorEntity> ALLOY_SMELTER = kinetic("alloy_smelter", ProcessorEntity::alloySmelter, KBlocks.ALLOY_SMELTER);
	public static final BlockEntityType<FluidMixerEntity> FLUID_MIXER = kinetic("fluid_mixer", FluidMixerEntity::new, KBlocks.FLUID_MIXER);
	public static final BlockEntityType<ProcessorEntity> CARBONATOR = kinetic("carbonator", ProcessorEntity::carbonator, KBlocks.CARBONATOR);
	public static final BlockEntityType<ProcessorEntity> INDUSTRIAL_OVEN = kinetic("industrial_oven", ProcessorEntity::oven, KBlocks.INDUSTRIAL_OVEN);
	public static final BlockEntityType<ProcessorEntity> CANDY_COOKER = kinetic("candy_cooker", ProcessorEntity::candyCooker, KBlocks.CANDY_COOKER);
	public static final BlockEntityType<ProcessorEntity> FREEZER = kinetic("freezer", ProcessorEntity::freezer, KBlocks.FREEZER);
	public static final BlockEntityType<PressEntity> PRESS = kinetic("mechanical_press", PressEntity::new, MECHANICAL_PRESS);
	public static final BlockEntityType<MixerEntity> MIXER = kinetic("mechanical_mixer", MixerEntity::new, MECHANICAL_MIXER);
	public static final BlockEntityType<SawEntity> SAW = kinetic("mechanical_saw", SawEntity::new, MECHANICAL_SAW);
	public static final BlockEntityType<DrillEntity> DRILL = kinetic("mechanical_drill", DrillEntity::new, MECHANICAL_DRILL);
	public static final BlockEntityType<FanEntity> FAN = kinetic("mechanical_fan", FanEntity::new, MECHANICAL_FAN);
	public static final BlockEntityType<PlacerEntity> PLACER = kinetic("mechanical_placer", PlacerEntity::new, MECHANICAL_PLACER);
	public static final BlockEntityType<HarvesterEntity> HARVESTER = kinetic("mechanical_harvester", HarvesterEntity::new, MECHANICAL_HARVESTER);
	public static final BlockEntityType<MagnetEntity> MAGNET = kinetic("mechanical_magnet", MagnetEntity::new, MECHANICAL_MAGNET);
	public static final BlockEntityType<BladeRotorEntity> BLADE_ROTOR = kinetic("blade_rotor", BladeRotorEntity::new, KBlocks.BLADE_ROTOR);
	public static final BlockEntityType<SprinklerEntity> SPRINKLER = kinetic("sprinkler", SprinklerEntity::new, KBlocks.SPRINKLER);
	public static final BlockEntityType<FisherEntity> FISHER = kinetic("auto_fisher", FisherEntity::new, AUTO_FISHER);
	public static final BlockEntityType<WinderEntity> WINDER = kinetic("winding_station", WinderEntity::new, WINDING_STATION);
	public static final BlockEntityType<ConveyorEntity> CONVEYOR = kinetic("conveyor", ConveyorEntity::new, KBlocks.CONVEYOR, FAST_CONVEYOR, EXPRESS_CONVEYOR);
	public static final BlockEntityType<EjectorEntity> EJECTOR = kinetic("ejector", EjectorEntity::new, KBlocks.EJECTOR);
	public static final BlockEntityType<PumpEntity> PUMP = kinetic("mechanical_pump", PumpEntity::new, MECHANICAL_PUMP, BRONZE_MECHANICAL_PUMP);

	public static final BlockEntityType<DepotEntity> DEPOT = register("depot", DepotEntity::new, KBlocks.DEPOT);
	public static final BlockEntityType<BasinEntity> BASIN = register("basin", BasinEntity::new, KBlocks.BASIN);
	public static final BlockEntityType<ChuteEntity> CHUTE = register("chute", ChuteEntity::new, KBlocks.CHUTE, FILTER_CHUTE);
	public static final BlockEntityType<ExtractorEntity> EXTRACTOR = register("extractor", ExtractorEntity::new, KBlocks.EXTRACTOR, FAST_EXTRACTOR);
	public static final BlockEntityType<SplitterEntity> SPLITTER = register("splitter", SplitterEntity::new, KBlocks.SPLITTER);
	public static final BlockEntityType<VaultEntity> VAULT = register("item_vault", VaultEntity::new, ITEM_VAULT, STEEL_VAULT, WOODEN_CRATE);
	public static final BlockEntityType<TankEntity> TANK = register("fluid_tank", TankEntity::new, FLUID_TANK, STEEL_FLUID_TANK, BRONZE_FLUID_TANK, OIL_DRUM);
	public static final BlockEntityType<IncineratorEntity> INCINERATOR = register("incinerator", IncineratorEntity::new, KBlocks.INCINERATOR);

	// ---- version 1.2
	public static final BlockEntityType<TreadmillEntity> TREADMILL = kinetic("treadmill", TreadmillEntity::new, KBlocks.TREADMILL);
	public static final BlockEntityType<LightningDynamoEntity> LIGHTNING_DYNAMO = kinetic("lightning_dynamo", LightningDynamoEntity::new, KBlocks.LIGHTNING_DYNAMO);
	public static final BlockEntityType<BiofuelGeneratorEntity> BIOFUEL_GENERATOR = kinetic("biofuel_generator", BiofuelGeneratorEntity::new, KBlocks.BIOFUEL_GENERATOR);
	public static final BlockEntityType<SpringAccumulatorEntity> SPRING_ACCUMULATOR = kinetic("spring_accumulator", SpringAccumulatorEntity::new, KBlocks.SPRING_ACCUMULATOR);
	public static final BlockEntityType<CobbleGeneratorEntity> COBBLE_GENERATOR = kinetic("cobble_generator", CobbleGeneratorEntity::new, KBlocks.COBBLE_GENERATOR);
	public static final BlockEntityType<TunnelBorerEntity> TUNNEL_BORER = kinetic("tunnel_borer", TunnelBorerEntity::new, KBlocks.TUNNEL_BORER);
	public static final BlockEntityType<MilkingMachineEntity> MILKING_MACHINE = kinetic("milking_machine", MilkingMachineEntity::new, KBlocks.MILKING_MACHINE);
	public static final BlockEntityType<ShearingMachineEntity> SHEARING_MACHINE = kinetic("shearing_machine", ShearingMachineEntity::new, KBlocks.SHEARING_MACHINE);
	public static final BlockEntityType<AnimalFeederEntity> ANIMAL_FEEDER = kinetic("animal_feeder", AnimalFeederEntity::new, KBlocks.ANIMAL_FEEDER);
	public static final BlockEntityType<GrowthLampEntity> GROWTH_LAMP = kinetic("growth_lamp", GrowthLampEntity::new, KBlocks.GROWTH_LAMP);
	public static final BlockEntityType<XpCollectorEntity> XP_COLLECTOR = kinetic("xp_collector", XpCollectorEntity::new, KBlocks.XP_COLLECTOR);
	public static final BlockEntityType<HealingStationEntity> HEALING_STATION = kinetic("healing_station", HealingStationEntity::new, KBlocks.HEALING_STATION);
	public static final BlockEntityType<TeslaCoilEntity> TESLA_COIL = kinetic("tesla_coil", TeslaCoilEntity::new, KBlocks.TESLA_COIL);
	public static final BlockEntityType<MusicBoxEntity> MUSIC_BOX = kinetic("music_box", MusicBoxEntity::new, KBlocks.MUSIC_BOX);
	public static final BlockEntityType<ElevatorEntity> ELEVATOR = kinetic("elevator", ElevatorEntity::new, KBlocks.ELEVATOR);
	public static final BlockEntityType<LaunchPadEntity> LAUNCH_PAD = kinetic("launch_pad", LaunchPadEntity::new, KBlocks.LAUNCH_PAD);
	public static final BlockEntityType<SirenEntity> SIREN = kinetic("siren", SirenEntity::new, KBlocks.SIREN);
	public static final BlockEntityType<LiftChuteEntity> LIFT_CHUTE = kinetic("lift_chute", LiftChuteEntity::new, KBlocks.LIFT_CHUTE);
	public static final BlockEntityType<PulseGeneratorEntity> PULSE_GENERATOR = kinetic("pulse_generator", PulseGeneratorEntity::new, KBlocks.PULSE_GENERATOR);
	public static final BlockEntityType<ProcessorEntity> PROCESSOR = kinetic("processor", ProcessorEntity::of, LATHE, POLISHER, COMPACTOR, SIFTER, MOLDING_PRESS, MECHANICAL_LOOM,
		PAINTING_MACHINE, ASSEMBLER, DEEP_FRYER, ELEMENT_SEPARATOR, AIR_SEPARATOR, PARTICLE_ACCELERATOR);
	public static final BlockEntityType<FluidMixerEntity> WET_PROCESSOR = kinetic("wet_processor", FluidMixerEntity::of, CRYSTALLIZER, FERMENTER, BREWING_MACHINE, CHEMICAL_REACTOR, ELECTROLYZER);
	public static final BlockEntityType<RainCollectorEntity> RAIN_COLLECTOR = register("rain_collector", RainCollectorEntity::new, KBlocks.RAIN_COLLECTOR);

	public static final BlockEntityType<NuclearGeneratorEntity.Reactor> NUCLEAR_REACTOR = kinetic("nuclear_reactor", NuclearGeneratorEntity.Reactor::new, KBlocks.NUCLEAR_REACTOR);
	public static final BlockEntityType<NuclearGeneratorEntity.Radioisotope> RADIOISOTOPE_GENERATOR = kinetic("radioisotope_generator", NuclearGeneratorEntity.Radioisotope::new, KBlocks.RADIOISOTOPE_GENERATOR);

	private KBlockEntities() {
	}

	private static <T extends BlockEntity> BlockEntityType<T> register(String name, FabricBlockEntityTypeBuilder.Factory<T> factory, Block... blocks) {
		return Registry.register(Registries.BLOCK_ENTITY_TYPE, Kinetika.id(name), FabricBlockEntityTypeBuilder.create(factory, blocks).build());
	}

	private static <T extends KineticBlockEntity> BlockEntityType<T> kinetic(String name, FabricBlockEntityTypeBuilder.Factory<T> factory, Block... blocks) {
		BlockEntityType<T> type = register(name, factory, blocks);
		KINETIC_TYPES.add(type);
		return type;
	}

	public static void init() {
		FluidStorage.SIDED.registerForBlockEntities((be, side) -> ((FluidHolder) be).tank(), TANK, BASIN, STEAM_ENGINE, SPRINKLER, DIESEL_GENERATOR, FLUID_MIXER, WET_PROCESSOR, RAIN_COLLECTOR, NUCLEAR_REACTOR);
		FluidStorage.SIDED.registerForBlockEntity((be, side) -> be.storage(), REFINER);
	}
}
