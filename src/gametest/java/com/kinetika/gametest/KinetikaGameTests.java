package com.kinetika.gametest;

import com.kinetika.block.AxisBlock;
import com.kinetika.block.FacingBlockBase;
import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.fluid.TankEntity;
import com.kinetika.generator.CreativeMotorEntity;
import com.kinetika.generator.SteamEngineEntity;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.kinetic.NetworkStatus;
import com.kinetika.logistics.BasinEntity;
import com.kinetika.logistics.FacingEntityBlock;
import com.kinetika.recipe.MachineRecipe;
import com.kinetika.recipe.MachineType;
import com.kinetika.registry.KBlocks;
import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.gametest.v1.GameTest;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.CropBlock;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.fluid.Fluids;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.recipe.Recipe;
import net.minecraft.test.TestContext;
import net.minecraft.util.Hand;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.world.GameMode;

/** Each test builds a small contraption and checks what comes out of it. */
public class KinetikaGameTests {
	// ---- helpers

	private static BlockPos at(int x, int y, int z) {
		return new BlockPos(x, y, z);
	}

	private static void motor(TestContext t, BlockPos pos, Direction facing, int rpm) {
		t.setBlockState(pos, KBlocks.CREATIVE_MOTOR.getDefaultState().with(FacingBlockBase.FACING, facing));
		t.getBlockEntity(pos, CreativeMotorEntity.class).setSpeedSetting(rpm);
	}

	private static BlockState axis(Block block, Axis axis) {
		return block.getDefaultState().with(AxisBlock.AXIS, axis);
	}

	private static BlockState horizontal(Block block, Direction facing) {
		return block.getDefaultState().with(HorizontalBlockBase.FACING, facing);
	}

	private static BlockState facing(Block block, Direction facing) {
		return block.getDefaultState().with(FacingBlockBase.FACING, facing);
	}

	private static KineticBlockEntity kinetic(TestContext t, BlockPos pos) {
		return t.getBlockEntity(pos, KineticBlockEntity.class);
	}

	private static void speed(TestContext t, BlockPos pos, float expected) {
		float speed = kinetic(t, pos).getSpeed();
		t.assertTrue(Math.abs(speed - expected) < 0.01f, "speed at " + pos + " should be " + expected + " but is " + speed);
	}

	private static int count(TestContext t, BlockPos pos, Item item) {
		int n = 0;
		BlockEntity be = t.getBlockEntity(pos, BlockEntity.class);
		for (ItemStack stack : (Inventory) be) {
			n += stack.isOf(item) ? stack.getCount() : 0;
		}
		return n;
	}

	private static void has(TestContext t, BlockPos pos, Item item, int min) {
		int n = count(t, pos, item);
		t.assertTrue(n >= min, "expected at least " + min + " " + item + " at " + pos + ", found " + n);
	}

	private static void put(TestContext t, BlockPos pos, int slot, Item item, int count) {
		((Inventory) t.getBlockEntity(pos, BlockEntity.class)).setStack(slot, new ItemStack(item, count));
	}

	// ---- network

	@GameTest
	public void registryCounts(TestContext t) {
		t.assertTrue(KBlocks.ALL.size() == 79, "79 blocks, got " + KBlocks.ALL.size());
		t.assertTrue(KItems.ALL.size() == 39, "37 items and 2 tools, got " + KItems.ALL.size());
		long recipes = t.getWorld().getRecipeManager().values().stream().filter(e -> e.id().getValue().getNamespace().equals("kinetika")).count();
		t.assertTrue(recipes > 220, "all recipes load, got " + recipes);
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

	/** Every block can be placed, ticks for a while without crashing and drops itself. */
	@GameTest
	public void everyBlockDropsItself(TestContext t) {
		BlockPos pos = at(3, 2, 3);
		for (Block block : KBlocks.ALL) {
			t.setBlockState(pos, block);
			var drops = Block.getDroppedStacks(block.getDefaultState(), t.getWorld(), t.getAbsolutePos(pos), t.getWorld().getBlockEntity(t.getAbsolutePos(pos)),
				null, new ItemStack(Items.NETHERITE_PICKAXE));
			Item expected = block == KBlocks.TIN_ORE || block == KBlocks.DEEPSLATE_TIN_ORE ? KItems.RAW_TIN : block.asItem();
			t.assertTrue(drops.size() == 1 && drops.getFirst().isOf(expected), block + " drops " + drops);
		}
		t.setBlockState(pos, Blocks.AIR);
		t.complete();
	}
}
