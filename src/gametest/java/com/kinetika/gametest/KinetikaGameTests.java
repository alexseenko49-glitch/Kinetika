package com.kinetika.gametest;

import com.kinetika.Kinetika;
import com.kinetika.block.AxisBlock;
import com.kinetika.block.CurvedShaftBlock;
import com.kinetika.block.CurvedShaftBlock.Bend;
import com.kinetika.block.FacingBlockBase;
import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.fluid.MachineTank;
import com.kinetika.fluid.RefinerEntity;
import com.kinetika.fluid.TankEntity;
import com.kinetika.generator.CreativeMotorEntity;
import com.kinetika.generator.DieselGeneratorEntity;
import com.kinetika.generator.SolarPanelEntity;
import com.kinetika.generator.SteamEngineEntity;
import com.kinetika.item.BlueprintGuideItem;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.kinetic.NetworkStatus;
import com.kinetika.logistics.BasinEntity;
import com.kinetika.logistics.FacingEntityBlock;
import com.kinetika.machine.FluidMixerEntity;
import com.kinetika.recipe.MachineRecipe;
import com.kinetika.recipe.MachineType;
import com.kinetika.registry.KBlocks;
import com.kinetika.registry.KFluids;
import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.gametest.v1.GameTest;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.CropBlock;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.component.type.PotionContentsComponent;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.fluid.Fluid;
import net.minecraft.fluid.Fluids;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.potion.Potions;
import net.minecraft.recipe.Recipe;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.test.TestContext;
import net.minecraft.util.Hand;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.GameMode;

/** Each test builds a small contraption and checks what comes out of it. */
public class KinetikaGameTests {
	// ---- helpers

	static BlockPos at(int x, int y, int z) {
		return new BlockPos(x, y, z);
	}

	static void motor(TestContext t, BlockPos pos, Direction facing, int rpm) {
		t.setBlockState(pos, KBlocks.CREATIVE_MOTOR.getDefaultState().with(FacingBlockBase.FACING, facing));
		t.getBlockEntity(pos, CreativeMotorEntity.class).setSpeedSetting(rpm);
	}

	static BlockState axis(Block block, Axis axis) {
		return block.getDefaultState().with(AxisBlock.AXIS, axis);
	}

	static BlockState horizontal(Block block, Direction facing) {
		return block.getDefaultState().with(HorizontalBlockBase.FACING, facing);
	}

	static BlockState facing(Block block, Direction facing) {
		return block.getDefaultState().with(FacingBlockBase.FACING, facing);
	}

	static KineticBlockEntity kinetic(TestContext t, BlockPos pos) {
		return t.getBlockEntity(pos, KineticBlockEntity.class);
	}

	static void speed(TestContext t, BlockPos pos, float expected) {
		float speed = kinetic(t, pos).getSpeed();
		t.assertTrue(Math.abs(speed - expected) < 0.01f, "speed at " + pos + " should be " + expected + " but is " + speed);
	}

	static int count(TestContext t, BlockPos pos, Item item) {
		int n = 0;
		BlockEntity be = t.getBlockEntity(pos, BlockEntity.class);
		for (ItemStack stack : (Inventory) be) {
			n += stack.isOf(item) ? stack.getCount() : 0;
		}
		return n;
	}

	static void has(TestContext t, BlockPos pos, Item item, int min) {
		int n = count(t, pos, item);
		t.assertTrue(n >= min, "expected at least " + min + " " + item + " at " + pos + ", found " + n);
	}

	static void put(TestContext t, BlockPos pos, int slot, Item item, int count) {
		((Inventory) t.getBlockEntity(pos, BlockEntity.class)).setStack(slot, new ItemStack(item, count));
	}

	// ---- network

	@GameTest
	public void registryCounts(TestContext t) {
		t.assertTrue(KBlocks.ALL.size() == 416, "416 blocks, got " + KBlocks.ALL.size());
		t.assertTrue(KItems.ALL.size() == 292, "292 items with tools, got " + KItems.ALL.size());
		long recipes = t.getWorld().getRecipeManager().values().stream().filter(e -> e.id().getValue().getNamespace().equals("kinetika")).count();
		t.assertTrue(recipes == 1151, "all recipes load, got " + recipes);
		for (MachineType type : MachineType.values()) {
			t.assertTrue(t.getWorld().getRecipeManager().values().stream().map(e -> (Recipe<?>) e.value())
				.anyMatch(r -> r instanceof MachineRecipe m && m.machine() == type), "recipes for " + type);
		}
		t.complete();
	}

	@GameTest
	public void gearRatios(TestContext t) {
		motor(t, at(1, 1, 3), Direction.EAST, 32);
		t.setBlockState(at(2, 1, 3), axis(KBlocks.LARGE_COGWHEEL, Axis.X));
		t.setBlockState(at(2, 2, 4), axis(KBlocks.COGWHEEL, Axis.X));
		t.setBlockState(at(2, 2, 5), axis(KBlocks.COGWHEEL, Axis.X));
		t.setBlockState(at(3, 2, 5), axis(KBlocks.SHAFT, Axis.X));
		t.waitAndRun(5, () -> {
			speed(t, at(2, 1, 3), 32);
			speed(t, at(2, 2, 4), -64);
			speed(t, at(3, 2, 5), 64);
			t.setBlockState(at(2, 2, 4), Blocks.AIR);
			t.waitAndRun(3, () -> {
				speed(t, at(3, 2, 5), 0);
				t.complete();
			});
		});
	}

	@GameTest
	public void gearboxOverdriveReducerChain(TestContext t) {
		motor(t, at(1, 1, 3), Direction.EAST, 32);
		t.setBlockState(at(2, 1, 3), axis(KBlocks.GEARBOX, Axis.Y));
		t.setBlockState(at(3, 1, 3), axis(KBlocks.SHAFT, Axis.X));
		t.setBlockState(at(2, 1, 4), facing(KBlocks.OVERDRIVE, Direction.SOUTH));
		t.setBlockState(at(2, 1, 5), axis(KBlocks.CHAIN_DRIVE, Axis.Z));
		t.setBlockState(at(3, 1, 5), axis(KBlocks.CHAIN_DRIVE, Axis.Z));
		t.setBlockState(at(3, 1, 6), facing(KBlocks.REDUCER, Direction.SOUTH));
		t.setBlockState(at(3, 1, 7), axis(KBlocks.SHAFT, Axis.Z));
		t.waitAndRun(5, () -> {
			speed(t, at(3, 1, 3), -32);
			t.assertTrue(Math.abs(kinetic(t, at(2, 1, 5)).getSpeed()) == 64, "overdrive doubles");
			speed(t, at(3, 1, 5), kinetic(t, at(2, 1, 5)).getSpeed());
			t.assertTrue(Math.abs(kinetic(t, at(3, 1, 7)).getSpeed()) == 32, "reducer halves");
			t.complete();
		});
	}

	@GameTest
	public void clutchAndReverser(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 64);
		t.setBlockState(at(2, 1, 1), axis(KBlocks.REVERSER, Axis.X));
		t.setBlockState(at(3, 1, 1), axis(KBlocks.CLUTCH, Axis.X));
		t.setBlockState(at(4, 1, 1), axis(KBlocks.SHAFT, Axis.X));
		t.waitAndRun(4, () -> {
			speed(t, at(4, 1, 1), 64);
			t.setBlockState(at(2, 2, 1), Blocks.REDSTONE_BLOCK);
			t.waitAndRun(4, () -> {
				speed(t, at(4, 1, 1), -64);
				t.setBlockState(at(3, 2, 1), Blocks.REDSTONE_BLOCK);
				t.waitAndRun(4, () -> {
					speed(t, at(4, 1, 1), 0);
					t.complete();
				});
			});
		});
	}

	@GameTest
	public void conflictingGearsJam(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 64);
		t.setBlockState(at(2, 1, 1), axis(KBlocks.SHAFT, Axis.X));
		motor(t, at(3, 1, 1), Direction.WEST, -64);
		t.waitAndRun(4, () -> {
			t.assertTrue(kinetic(t, at(2, 1, 1)).getStatus() == NetworkStatus.JAMMED, "opposed motors jam");
			speed(t, at(2, 1, 1), 0);
			t.complete();
		});
	}

	@GameTest(maxTicks = 200)
	public void crankOverloadAndFlywheel(TestContext t) {
		// the crank gives 8 SU per RPM, two crushers need 16
		t.setBlockState(at(1, 1, 1), facing(KBlocks.HAND_CRANK, Direction.WEST));
		t.setBlockState(at(2, 1, 1), axis(KBlocks.FLYWHEEL, Axis.X));
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		var crank = t.getBlockEntity(at(1, 1, 1), com.kinetika.generator.HandCrankEntity.class);
		for (int i = 0; i < 100; i += 5) {
			t.runAtTick(i + 1, () -> crank.crank(player));
		}
		t.runAtTick(30, () -> {
			speed(t, at(2, 1, 1), 32);
			t.setBlockState(at(3, 1, 1), horizontal(KBlocks.CRUSHER, Direction.NORTH));
			t.setBlockState(at(4, 1, 1), horizontal(KBlocks.CRUSHER, Direction.NORTH));
		});
		t.runAtTick(34, () -> t.assertTrue(kinetic(t, at(3, 1, 1)).getStatus() == NetworkStatus.RESERVE, "flywheel bridges the overload"));
		t.runAtTick(80, () -> {
			t.assertTrue(kinetic(t, at(3, 1, 1)).getStatus() == NetworkStatus.OVERSTRESSED, "then the network stalls");
			speed(t, at(3, 1, 1), 0);
		});
		t.runAtTick(130, () -> {
			t.assertTrue(kinetic(t, at(2, 1, 1)).getStatus() == NetworkStatus.IDLE, "the crank stops by itself");
			t.complete();
		});
	}

	// ---- processing

	@GameTest(maxTicks = 300)
	public void millstoneMillsWheat(TestContext t) {
		motor(t, at(1, 1, 1), Direction.UP, 256);
		t.setBlockState(at(1, 2, 1), KBlocks.MILLSTONE);
		put(t, at(1, 2, 1), 0, Items.WHEAT, 8);
		t.addInstantFinalTask(() -> has(t, at(1, 2, 1), KItems.WHEAT_FLOUR, 8));
	}

	@GameTest(maxTicks = 300)
	public void crusherAlloyRollingChain(TestContext t) {
		motor(t, at(0, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(1, 1, 1), horizontal(KBlocks.CRUSHER, Direction.NORTH));
		t.setBlockState(at(2, 1, 1), horizontal(KBlocks.ALLOY_SMELTER, Direction.NORTH));
		t.setBlockState(at(3, 1, 1), horizontal(KBlocks.ROLLING_MILL, Direction.NORTH));
		put(t, at(1, 1, 1), 0, Items.RAW_IRON, 1);
		put(t, at(2, 1, 1), 0, Items.COPPER_INGOT, 3);
		put(t, at(2, 1, 1), 1, KItems.TIN_INGOT, 1);
		put(t, at(3, 1, 1), 0, KItems.STEEL_INGOT, 1);
		t.addInstantFinalTask(() -> {
			has(t, at(1, 1, 1), KItems.CRUSHED_IRON, 2);
			has(t, at(2, 1, 1), KItems.BRONZE_INGOT, 4);
			has(t, at(3, 1, 1), KItems.STEEL_ROD, 2);
		});
	}

	@GameTest(maxTicks = 200)
	public void pressOnDepot(TestContext t) {
		motor(t, at(1, 3, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 3, 1), horizontal(KBlocks.MECHANICAL_PRESS, Direction.NORTH));
		t.setBlockState(at(2, 1, 1), KBlocks.DEPOT);
		put(t, at(2, 1, 1), 0, Items.IRON_INGOT, 3);
		t.addInstantFinalTask(() -> has(t, at(2, 1, 1), KItems.IRON_SHEET, 3));
	}

	@GameTest(maxTicks = 200)
	public void mixerMakesDoughWithWater(TestContext t) {
		motor(t, at(1, 3, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 3, 1), horizontal(KBlocks.MECHANICAL_MIXER, Direction.NORTH));
		t.setBlockState(at(2, 1, 1), KBlocks.BASIN);
		BasinEntity basin = t.getBlockEntity(at(2, 1, 1), BasinEntity.class);
		put(t, at(2, 1, 1), 0, KItems.WHEAT_FLOUR, 2);
		basin.tank().variant = FluidVariant.of(Fluids.WATER);
		basin.tank().amount = FluidConstants.BUCKET;
		t.addInstantFinalTask(() -> {
			has(t, at(2, 1, 1), KItems.DOUGH, 2);
			t.assertTrue(basin.tank().amount == FluidConstants.BUCKET * 3 / 4, "a quarter bucket is used");
		});
	}

	@GameTest(maxTicks = 300)
	public void fanWashesDepot(TestContext t) {
		motor(t, at(0, 2, 1), Direction.EAST, 256);
		t.setBlockState(at(1, 2, 1), facing(KBlocks.MECHANICAL_FAN, Direction.EAST));
		// a source boxed in by glass so that it can't flow away
		for (Direction d : new Direction[]{Direction.DOWN, Direction.NORTH, Direction.SOUTH, Direction.EAST}) {
			if (d != Direction.EAST) {
				t.setBlockState(at(2, 2, 1).offset(d), Blocks.GLASS);
			}
		}
		t.setBlockState(at(3, 2, 1), KBlocks.DEPOT);
		put(t, at(3, 2, 1), 0, KItems.CRUSHED_IRON, 1);
		t.setBlockState(at(2, 2, 1), Blocks.WATER);
		t.addInstantFinalTask(() -> has(t, at(3, 2, 1), Items.IRON_NUGGET, 10));
	}

	@GameTest(maxTicks = 300)
	public void winderAndSpringMotor(TestContext t) {
		motor(t, at(1, 1, 1), Direction.UP, 256);
		t.setBlockState(at(1, 2, 1), KBlocks.WINDING_STATION);
		put(t, at(1, 2, 1), 0, KItems.SPRING, 1);
		t.setBlockState(at(4, 1, 1), facing(KBlocks.SPRING_MOTOR, Direction.EAST));
		t.setBlockState(at(5, 1, 1), axis(KBlocks.SHAFT, Axis.X));
		put(t, at(4, 1, 1), 0, KItems.MAINSPRING, 1);
		t.addInstantFinalTask(() -> {
			has(t, at(1, 2, 1), KItems.MAINSPRING, 1);
			speed(t, at(5, 1, 1), 64);
			has(t, at(4, 1, 1), KItems.SPRING, 1);
		});
	}

	// ---- world interaction

	@GameTest(maxTicks = 200)
	public void drillFillsChest(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 1), facing(KBlocks.MECHANICAL_DRILL, Direction.EAST));
		t.setBlockState(at(2, 1, 2), Blocks.CHEST);
		t.setBlockState(at(3, 1, 1), Blocks.STONE);
		t.addInstantFinalTask(() -> {
			t.expectBlock(Blocks.AIR, at(3, 1, 1));
			has(t, at(2, 1, 2), Items.COBBLESTONE, 1);
		});
	}

	@GameTest(maxTicks = 300)
	public void sawFellsTreeAndCutsPlanks(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 1), facing(KBlocks.MECHANICAL_SAW, Direction.EAST));
		t.setBlockState(at(2, 1, 2), Blocks.CHEST);
		for (int y = 1; y < 6; y++) {
			t.setBlockState(at(3, y, 1), Blocks.OAK_LOG);
		}
		put(t, at(2, 1, 1), 0, Items.BIRCH_LOG, 2);
		t.addInstantFinalTask(() -> {
			t.expectBlock(Blocks.AIR, at(3, 5, 1));
			has(t, at(2, 1, 2), Items.OAK_LOG, 5);
			has(t, at(2, 1, 1), Items.BIRCH_PLANKS, 12);
		});
	}

	@GameTest(maxTicks = 100)
	public void placerPlaces(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 1), facing(KBlocks.MECHANICAL_PLACER, Direction.EAST));
		put(t, at(2, 1, 1), 0, Items.BRICKS, 2);
		t.addInstantFinalTask(() -> {
			t.expectBlock(Blocks.BRICKS, at(3, 1, 1));
			has(t, at(2, 1, 1), Items.BRICKS, 1);
		});
	}

	@GameTest(maxTicks = 300)
	public void harvesterReplants(TestContext t) {
		motor(t, at(2, 2, 1), Direction.EAST, 256);
		t.setBlockState(at(3, 2, 1), horizontal(KBlocks.MECHANICAL_HARVESTER, Direction.SOUTH));
		t.setBlockState(at(3, 3, 1), Blocks.CHEST);
		t.setBlockState(at(4, 1, 4), Blocks.FARMLAND);
		t.setBlockState(at(4, 2, 4), Blocks.WHEAT.getDefaultState().with(CropBlock.AGE, 7));
		t.addInstantFinalTask(() -> {
			has(t, at(3, 3, 1), Items.WHEAT, 1);
			t.assertTrue(t.getBlockState(at(4, 2, 4)).isOf(Blocks.WHEAT), "replanted");
		});
	}

	@GameTest(maxTicks = 200)
	public void bladesKill(TestContext t) {
		motor(t, at(1, 1, 3), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 3), facing(KBlocks.BLADE_ROTOR, Direction.EAST));
		var chicken = t.spawnMob(net.minecraft.entity.EntityType.CHICKEN, at(3, 1, 3));
		chicken.setAiDisabled(true);
		t.addInstantFinalTask(() -> t.assertTrue(!chicken.isAlive(), "the chicken is processed"));
	}

	// ---- logistics

	@GameTest(maxTicks = 300)
	public void extractorConveyorChest(TestContext t) {
		t.setBlockState(at(1, 2, 1), Blocks.CHEST);
		put(t, at(1, 2, 1), 0, Items.APPLE, 20);
		put(t, at(1, 2, 1), 1, Items.DIRT, 20);
		t.setBlockState(at(2, 2, 1), KBlocks.EXTRACTOR.getDefaultState().with(FacingEntityBlock.FACING, Direction.EAST));
		t.getBlockEntity(at(2, 2, 1), com.kinetika.logistics.ExtractorEntity.class)
			.useWith(t.createMockPlayer(GameMode.SURVIVAL), new ItemStack(Items.APPLE));
		for (int x = 3; x < 6; x++) {
			t.setBlockState(at(x, 2, 1), horizontal(x == 4 ? KBlocks.FAST_CONVEYOR : KBlocks.CONVEYOR, Direction.EAST));
		}
		motor(t, at(3, 2, 2), Direction.NORTH, 64);
		t.setBlockState(at(6, 2, 1), KBlocks.ITEM_VAULT);
		t.addInstantFinalTask(() -> {
			has(t, at(6, 2, 1), Items.APPLE, 20);
			t.assertTrue(count(t, at(1, 2, 1), Items.DIRT) == 20, "the filter holds dirt back");
		});
	}

	@GameTest(maxTicks = 200)
	public void chuteAndSplitter(TestContext t) {
		t.setBlockState(at(3, 3, 3), KBlocks.CHUTE);
		t.setBlockState(at(3, 2, 3), KBlocks.SPLITTER.getDefaultState().with(FacingEntityBlock.FACING, Direction.EAST));
		t.setBlockState(at(4, 2, 3), Blocks.BARREL);
		t.setBlockState(at(3, 2, 2), Blocks.BARREL);
		t.setBlockState(at(3, 2, 4), Blocks.BARREL);
		t.spawnItem(Items.COAL, 3.5f, 4.2f, 3.5f).setStack(new ItemStack(Items.COAL, 9));
		t.addInstantFinalTask(() -> {
			has(t, at(4, 2, 3), Items.COAL, 3);
			has(t, at(3, 2, 2), Items.COAL, 3);
			has(t, at(3, 2, 4), Items.COAL, 3);
		});
	}

	@GameTest(maxTicks = 200)
	public void magnetCollects(TestContext t) {
		motor(t, at(1, 1, 3), Direction.EAST, 128);
		t.setBlockState(at(2, 1, 3), facing(KBlocks.MECHANICAL_MAGNET, Direction.EAST));
		t.setBlockState(at(2, 2, 3), Blocks.BARREL);
		t.spawnItem(Items.EMERALD, 6.5f, 1.2f, 3.5f).setPickupDelay(0);
		t.addInstantFinalTask(() -> has(t, at(2, 2, 3), Items.EMERALD, 1));
	}

	// ---- fluids and steam

	@GameTest(maxTicks = 300)
	public void pumpFeedsSteamEngine(TestContext t) {
		TankEntity tank;
		t.setBlockState(at(1, 1, 1), KBlocks.FLUID_TANK);
		tank = t.getBlockEntity(at(1, 1, 1), TankEntity.class);
		tank.tank().variant = FluidVariant.of(Fluids.WATER);
		tank.tank().amount = 4 * FluidConstants.BUCKET;
		t.setBlockState(at(2, 1, 1), Block.postProcessState(KBlocks.FLUID_PIPE.getDefaultState(), t.getWorld(), t.getAbsolutePos(at(2, 1, 1))));
		t.setBlockState(at(3, 1, 1), facing(KBlocks.MECHANICAL_PUMP, Direction.EAST));
		t.setBlockState(at(4, 1, 1), KBlocks.FLUID_PIPE);
		t.setBlockState(at(5, 1, 1), horizontal(KBlocks.STEAM_ENGINE, Direction.EAST));
		motor(t, at(1, 1, 2), Direction.EAST, 64);
		t.setBlockState(at(2, 1, 2), axis(KBlocks.SHAFT, Axis.X));
		t.setBlockState(at(3, 1, 2), axis(KBlocks.COGWHEEL, Axis.X));
		t.setBlockState(at(5, 1, 0), axis(KBlocks.SHAFT, Axis.Z));
		put(t, at(5, 1, 1), 0, Items.COAL, 1);
		t.addInstantFinalTask(() -> {
			speed(t, at(5, 1, 0), 64);
			t.assertTrue(t.getBlockEntity(at(5, 1, 1), SteamEngineEntity.class).tank().amount > FluidConstants.BUCKET, "water arrives");
		});
	}

	@GameTest
	public void thermalEngine(TestContext t) {
		t.setBlockState(at(1, 1, 1), Blocks.MAGMA_BLOCK);
		t.setBlockState(at(1, 2, 1), horizontal(KBlocks.THERMAL_ENGINE, Direction.NORTH));
		t.setBlockState(at(2, 2, 1), axis(KBlocks.SHAFT, Axis.X));
		t.addInstantFinalTask(() -> speed(t, at(2, 2, 1), 16));
	}

	@GameTest(maxTicks = 200)
	public void waterWheelTurns(TestContext t) {
		for (int x = 0; x < 7; x++) {
			t.setBlockState(at(x, 1, 3), Blocks.STONE);
			t.setBlockState(at(x, 2, 2), Blocks.STONE);
			t.setBlockState(at(x, 2, 4), Blocks.STONE);
		}
		t.setBlockState(at(3, 3, 3), axis(KBlocks.WATER_WHEEL, Axis.Z));
		t.setBlockState(at(3, 3, 4), axis(KBlocks.SHAFT, Axis.Z));
		t.setBlockState(at(0, 2, 3), Blocks.WATER);
		t.addInstantFinalTask(() -> t.assertTrue(Math.abs(kinetic(t, at(3, 3, 4)).getSpeed()) >= 8, "the current turns the wheel"));
	}

	// ---- version 1.1

	private static void fill(MachineTank tank, Fluid fluid, int buckets) {
		tank.fillInternal(FluidVariant.of(fluid), buckets * FluidConstants.BUCKET);
	}

	@GameTest(maxTicks = 300)
	public void solarPanelsByDayAndNight(TestContext t) {
		t.setBlockState(at(2, 3, 2), KBlocks.SOLAR_PANEL);
		t.setBlockState(at(3, 3, 2), KBlocks.SOLAR_PANEL);
		t.setBlockState(at(5, 3, 2), KBlocks.STEEL_SOLAR_PANEL);
		t.setBlockState(at(5, 4, 2), Blocks.STONE);
		t.setBlockState(at(2, 2, 2), axis(KBlocks.SHAFT, Axis.Y));
		SolarPanelEntity panel = t.getBlockEntity(at(2, 3, 2), SolarPanelEntity.class);
		t.getWorld().setTimeOfDay(6000);
		t.waitAndRun(65, () -> {
			speed(t, at(2, 2, 2), 16);
			speed(t, at(3, 3, 2), 16);
			speed(t, at(5, 3, 2), 0);
			t.assertTrue(kinetic(t, at(2, 2, 2)).getCapacity() == 2 * 16 * 16, "two panels share the shaft, capacity " + kinetic(t, at(2, 2, 2)).getCapacity());
			int charge = panel.getCharge();
			t.assertTrue(charge >= 40, "the panel saves energy, has " + charge);
			t.getWorld().setTimeOfDay(18000);
			t.waitAndRun(30, () -> {
				speed(t, at(2, 2, 2), 4);
				t.assertTrue(panel.getCharge() < charge, "the night uses the savings up");
				t.waitAndRun(90, () -> {
					speed(t, at(2, 2, 2), 0);
					t.getWorld().setTimeOfDay(6000);
					t.complete();
				});
			});
		});
	}

	@GameTest(maxTicks = 400)
	public void crudeOilBecomesPower(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 1), horizontal(KBlocks.OIL_REFINERY, Direction.NORTH));
		t.setBlockState(at(3, 1, 1), horizontal(KBlocks.DIESEL_MACHINE, Direction.NORTH));
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		player.setStackInHand(Hand.MAIN_HAND, new ItemStack(KItems.CRUDE_OIL_BUCKET));
		t.useBlock(at(2, 1, 1), player);
		t.assertTrue(player.getMainHandStack().isOf(Items.BUCKET), "the bucket is emptied, holds " + player.getMainHandStack());
		RefinerEntity refinery = t.getBlockEntity(at(2, 1, 1), RefinerEntity.class);
		t.assertTrue(refinery.tank().amount == FluidConstants.BUCKET, "crude oil is in");
		fill(refinery.tank(), KFluids.CRUDE_OIL.still, 2);
		RefinerEntity machine = t.getBlockEntity(at(3, 1, 1), RefinerEntity.class);
		t.setBlockState(at(5, 1, 1), horizontal(KBlocks.DIESEL_GENERATOR, Direction.NORTH));
		t.setBlockState(at(6, 1, 1), axis(KBlocks.SHAFT, Axis.X));
		DieselGeneratorEntity generator = t.getBlockEntity(at(5, 1, 1), DieselGeneratorEntity.class);
		t.waitAndRun(250, () -> {
			t.assertTrue(machine.output().amount >= 2 * FluidConstants.BUCKET, "diesel is ready: " + machine.output().amount);
			player.setStackInHand(Hand.MAIN_HAND, new ItemStack(KItems.CANISTER));
			t.useBlock(at(3, 1, 1), player);
			t.assertTrue(player.getMainHandStack().isOf(KItems.DIESEL_CANISTER), "the canister is filled, holds " + player.getMainHandStack());
			t.useBlock(at(5, 1, 1), player);
			t.assertTrue(player.getMainHandStack().isOf(KItems.CANISTER), "the canister is emptied, holds " + player.getMainHandStack());
			// a hopper would put canisters into the slot
			put(t, at(5, 1, 1), 0, KItems.DIESEL_CANISTER, 1);
			t.waitAndRun(5, () -> {
				speed(t, at(6, 1, 1), 128);
				has(t, at(5, 1, 1), KItems.CANISTER, 1);
				t.assertTrue(generator.tank().amount > 3.9 * FluidConstants.BUCKET, "four buckets, has " + generator.tank().amount);
				t.setBlockState(at(5, 2, 1), Blocks.REDSTONE_BLOCK);
				t.waitAndRun(5, () -> {
					speed(t, at(6, 1, 1), 0);
					t.complete();
				});
			});
		});
	}

	@GameTest(maxTicks = 200)
	public void sodaFromWaterBottle(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 1), horizontal(KBlocks.CARBONATOR, Direction.NORTH));
		t.setBlockState(at(3, 1, 1), horizontal(KBlocks.FLUID_MIXER, Direction.NORTH));
		t.setBlockState(at(4, 1, 1), horizontal(KBlocks.FLUID_MIXER, Direction.NORTH));
		t.setBlockState(at(5, 1, 1), horizontal(KBlocks.FLUID_MIXER, Direction.NORTH));
		((Inventory) t.getBlockEntity(at(2, 1, 1), BlockEntity.class)).setStack(0, PotionContentsComponent.createStack(Items.POTION, Potions.WATER));
		put(t, at(3, 1, 1), 0, KItems.CARBONATED_WATER, 1);
		put(t, at(3, 1, 1), 1, Items.SUGAR, 1);
		put(t, at(3, 1, 1), 2, Items.BLACK_DYE, 2);
		put(t, at(3, 1, 1), 3, KItems.JELLY, 1);
		put(t, at(4, 1, 1), 0, Items.MILK_BUCKET, 1);
		put(t, at(4, 1, 1), 1, Items.COCOA_BEANS, 2);
		put(t, at(4, 1, 1), 2, Items.GLASS_BOTTLE, 3);
		put(t, at(5, 1, 1), 0, Items.CARROT, 3);
		put(t, at(5, 1, 1), 1, Items.GLASS_BOTTLE, 1);
		FluidMixerEntity juicer = t.getBlockEntity(at(5, 1, 1), FluidMixerEntity.class);
		t.waitAndRun(100, () -> {
			has(t, at(2, 1, 1), KItems.CARBONATED_WATER, 1);
			has(t, at(3, 1, 1), KItems.SWEET_SODA, 1);
			has(t, at(4, 1, 1), KItems.COCOA, 3);
			has(t, at(4, 1, 1), Items.BUCKET, 1);
			t.assertTrue(count(t, at(5, 1, 1), KItems.CARROT_JUICE) == 0, "juice needs water");
			fill(juicer.tank(), Fluids.WATER, 1);
			t.addInstantFinalTask(() -> {
				has(t, at(5, 1, 1), KItems.CARROT_JUICE, 1);
				t.assertTrue(juicer.tank().amount == FluidConstants.BUCKET * 3 / 4, "a quarter bucket is used");
			});
		});
	}

	@GameTest(maxTicks = 200)
	public void kitchenMachines(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 1), horizontal(KBlocks.INDUSTRIAL_OVEN, Direction.NORTH));
		t.setBlockState(at(3, 1, 1), horizontal(KBlocks.CANDY_COOKER, Direction.NORTH));
		t.setBlockState(at(4, 1, 1), horizontal(KBlocks.FREEZER, Direction.NORTH));
		put(t, at(2, 1, 1), 0, KItems.DOUGH, 1);
		put(t, at(2, 1, 1), 1, KItems.CHEESE, 1);
		put(t, at(2, 1, 1), 2, Items.BEETROOT, 1);
		put(t, at(3, 1, 1), 0, KItems.GELATIN, 1);
		put(t, at(3, 1, 1), 1, Items.SUGAR, 1);
		put(t, at(3, 1, 1), 2, Items.SWEET_BERRIES, 1);
		put(t, at(4, 1, 1), 0, Items.MILK_BUCKET, 1);
		put(t, at(4, 1, 1), 1, Items.SUGAR, 1);
		put(t, at(4, 1, 1), 2, Items.SNOWBALL, 2);
		t.addInstantFinalTask(() -> {
			has(t, at(2, 1, 1), KItems.PIZZA, 3);
			has(t, at(3, 1, 1), KItems.JELLY, 2);
			has(t, at(4, 1, 1), KItems.ICE_CREAM, 3);
		});
	}

	@GameTest
	public void curvedShaftTurnsCorners(TestContext t) {
		// from below to the right and to the left
		motor(t, at(1, 1, 1), Direction.UP, 32);
		t.setBlockState(at(1, 2, 1), KBlocks.CURVED_SHAFT.getDefaultState().with(CurvedShaftBlock.BEND, Bend.DOWN_EAST));
		t.setBlockState(at(2, 2, 1), axis(KBlocks.SHAFT, Axis.X));
		motor(t, at(5, 1, 1), Direction.UP, 32);
		t.setBlockState(at(5, 2, 1), KBlocks.BRONZE_CURVED_SHAFT.getDefaultState().with(CurvedShaftBlock.BEND, Bend.DOWN_WEST));
		t.setBlockState(at(4, 2, 1), axis(KBlocks.SHAFT, Axis.X));
		// placed by hand between two shafts it finds both
		motor(t, at(1, 1, 5), Direction.EAST, 32);
		t.setBlockState(at(2, 0, 5), Blocks.STONE);
		t.setBlockState(at(2, 1, 4), axis(KBlocks.SHAFT, Axis.Z));
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		ItemStack shafts = new ItemStack(KBlocks.CURVED_SHAFT);
		player.setStackInHand(Hand.MAIN_HAND, shafts);
		t.useStackOnBlock(player, shafts, at(2, 0, 5), Direction.UP);
		t.assertTrue(t.getBlockState(at(2, 1, 5)).get(CurvedShaftBlock.BEND) == Bend.NORTH_WEST, "bend " + t.getBlockState(at(2, 1, 5)));
		t.waitAndRun(5, () -> {
			speed(t, at(2, 2, 1), 32);
			speed(t, at(4, 2, 1), -32);
			speed(t, at(2, 1, 4), -32);
			t.complete();
		});
	}

	@GameTest(maxTicks = 100)
	public void incineratorDestroys(TestContext t) {
		t.setBlockState(at(2, 1, 2), KBlocks.INCINERATOR);
		put(t, at(2, 1, 2), 0, Items.COBBLESTONE, 64);
		t.spawnItem(Items.DIRT, at(2, 2, 2));
		t.addInstantFinalTask(() -> {
			t.assertTrue(count(t, at(2, 1, 2), Items.COBBLESTONE) == 0, "burned");
			t.dontExpectEntity(EntityType.ITEM);
		});
	}

	@GameTest(maxTicks = 200)
	public void oilFlowsAndDoesNotMultiply(TestContext t) {
		for (int x = 1; x < 6; x++) {
			for (int z = 1; z < 4; z++) {
				boolean edge = x == 1 || x == 5 || z == 1 || z == 3;
				t.setBlockState(at(x, 1, z), Blocks.STONE);
				t.setBlockState(at(x, 2, z), edge ? Blocks.STONE : Blocks.AIR);
			}
		}
		t.setBlockState(at(2, 2, 2), KFluids.CRUDE_OIL.block);
		t.setBlockState(at(4, 2, 2), KFluids.CRUDE_OIL.block);
		t.waitAndRun(150, () -> {
			var middle = t.getBlockState(at(3, 2, 2)).getFluidState();
			t.assertTrue(middle.isOf(KFluids.CRUDE_OIL.flowing), "it flows but makes no new source: " + middle);
			t.complete();
		});
	}

	@GameTest
	public void oilLakeGenerates(TestContext t) {
		var features = t.getWorld().getRegistryManager().getOrThrow(RegistryKeys.CONFIGURED_FEATURE);
		var lake = features.get(Kinetika.id("oil_lake"));
		// a block of stone far away from the other tests with a cave floor on top
		BlockPos base = t.getAbsolutePos(at(0, 0, 0)).add(3000, 60, 3000);
		for (BlockPos pos : BlockPos.iterate(base.add(-2, -12, -2), base.add(18, 0, 18))) {
			t.getWorld().setBlockState(pos, Blocks.STONE.getDefaultState(), Block.NOTIFY_LISTENERS);
		}
		boolean placed = false;
		for (int i = 0; i < 20 && !placed; i++) {
			placed = lake.generate(t.getWorld(), t.getWorld().getChunkManager().getChunkGenerator(), Random.create(i), base);
		}
		int oil = 0;
		for (BlockPos pos : BlockPos.iterate(base.add(-2, -12, -2), base.add(18, 0, 18))) {
			oil += t.getWorld().getBlockState(pos).isOf(KFluids.CRUDE_OIL.block) ? 1 : 0;
		}
		t.assertTrue(placed && oil > 10, "a lake with oil, " + oil + " sources");
		t.complete();
	}

	@GameTest
	public void guideIsGivenOnce(TestContext t) {
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		t.assertTrue(BlueprintGuideItem.giveOnce(player) && !BlueprintGuideItem.giveOnce(player), "only the first join counts");
		t.assertTrue(player.getInventory().count(KItems.BLUEPRINT_GUIDE) == 1, "one guide");
		t.complete();
	}

	@GameTest
	public void drinksReturnTheBottle(TestContext t) {
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		ItemStack left = new ItemStack(KItems.SWEET_SODA).finishUsing(t.getWorld(), player);
		t.assertTrue(left.isOf(Items.GLASS_BOTTLE), "the bottle stays, got " + left);
		t.assertTrue(player.hasStatusEffect(StatusEffects.SPEED), "soda makes faster");
		t.complete();
	}

	// ---- tools

	@GameTest
	public void wrenchTurnsAndPicksUp(TestContext t) {
		BlockPos pos = at(2, 1, 2);
		t.setBlockState(pos, axis(KBlocks.SHAFT, Axis.X));
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		player.setStackInHand(Hand.MAIN_HAND, new ItemStack(KItems.WRENCH));
		t.useStackOnBlock(player, player.getMainHandStack(), pos.down(), Direction.UP);
		t.assertTrue(t.getBlockState(pos).get(AxisBlock.AXIS) == Axis.Z, "turned around the clicked side");
		player.setSneaking(true);
		t.useStackOnBlock(player, player.getMainHandStack(), pos.down(), Direction.UP);
		t.expectBlock(Blocks.AIR, pos);
		t.assertTrue(player.getInventory().contains(new ItemStack(KBlocks.SHAFT)), "the shaft is in the inventory");
		t.complete();
	}

	@GameTest
	public void clockworkDrillRewinds(TestContext t) {
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		ItemStack drill = new ItemStack(KItems.CLOCKWORK_DRILL);
		t.assertTrue(drill.isSuitableFor(Blocks.STONE.getDefaultState()) && drill.isSuitableFor(Blocks.DIRT.getDefaultState()), "digs stone and dirt");
		drill.setDamage(drill.getMaxDamage() - 1);
		t.assertTrue(drill.getMiningSpeedMultiplier(Blocks.STONE.getDefaultState()) == 1, "slow when run down");
		player.setStackInHand(Hand.MAIN_HAND, drill);
		player.getInventory().insertStack(new ItemStack(KItems.MAINSPRING));
		drill.use(t.getWorld(), player, Hand.MAIN_HAND);
		t.assertTrue(drill.getDamage() == 0, "rewound");
		t.assertTrue(player.getInventory().contains(new ItemStack(KItems.SPRING)), "the loose spring is returned");
		t.complete();
	}

	/** The first contraption of the handbook. */
	@GameTest
	public void crankUnderMillstone(TestContext t) {
		t.setBlockState(at(2, 2, 2), KBlocks.MILLSTONE);
		t.setBlockState(at(2, 1, 2), facing(KBlocks.HAND_CRANK, Direction.DOWN));
		t.useBlock(at(2, 1, 2), t.createMockPlayer(GameMode.SURVIVAL));
		t.waitAndRun(3, () -> {
			t.assertTrue(kinetic(t, at(2, 2, 2)).getSpeed() != 0, "the crank drives the millstone");
			t.complete();
		});
	}

	/** Every block can be placed, ticks for a while without crashing and drops itself. */
	@GameTest
	public void everyBlockDropsItself(TestContext t) {
		BlockPos pos = at(3, 2, 3);
		for (Block block : KBlocks.ALL) {
			t.setBlockState(pos, block);
			var drops = Block.getDroppedStacks(block.getDefaultState(), t.getWorld(), t.getAbsolutePos(pos), t.getWorld().getBlockEntity(t.getAbsolutePos(pos)),
				null, new ItemStack(Items.NETHERITE_PICKAXE));
			Item expected = block == KBlocks.TIN_ORE || block == KBlocks.DEEPSLATE_TIN_ORE ? KItems.RAW_TIN
				: block == KBlocks.TUNGSTEN_ORE || block == KBlocks.DEEPSLATE_TUNGSTEN_ORE ? KItems.RAW_TUNGSTEN : block.asItem();
			t.assertTrue(drops.size() == 1 && drops.getFirst().isOf(expected), block + " drops " + drops);
		}
		t.setBlockState(pos, Blocks.AIR);
		t.complete();
	}
}
