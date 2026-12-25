package com.kinetika.gametest;

import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.block.PulseGeneratorBlock;
import com.kinetika.fluid.FluidHolder;
import com.kinetika.item.ItemMagnetItem;
import com.kinetika.kinetic.NetworkStatus;
import com.kinetika.logistics.FacingEntityBlock;
import com.kinetika.logistics.VaultEntity;
import com.kinetika.machine.ElevatorEntity;
import com.kinetika.registry.KBlocks;
import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.gametest.v1.GameTest;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.CropBlock;
import net.minecraft.block.LightningRodBlock;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.ExperienceOrbEntity;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.entity.player.PlayerInventory;
import net.minecraft.fluid.Fluids;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.test.TestContext;
import net.minecraft.util.Hand;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.GameMode;

import static com.kinetika.gametest.KinetikaGameTests.*;

/** The machines and tools of version 1.2. */
public class Version12Tests {
	private static void water(TestContext t, BlockPos pos, int buckets) {
		var tank = ((FluidHolder) t.getBlockEntity(pos, BlockEntity.class)).tank();
		tank.variant = FluidVariant.of(Fluids.WATER);
		tank.amount = buckets * FluidConstants.BUCKET;
	}

	private static void line(TestContext t, Block... machines) {
		motor(t, at(0, 1, 1), Direction.EAST, 256);
		for (int i = 0; i < machines.length; i++) {
			t.setBlockState(at(1 + i, 1, 1), horizontal(machines[i], Direction.SOUTH));
		}
	}

	private static void fill(TestContext t, int machine, Object... stacks) {
		for (int i = 0; i < stacks.length; i += 2) {
			put(t, at(machine, 1, 1), i / 2, (Item) stacks[i], (int) stacks[i + 1]);
		}
	}

	// ---- transmission and energy

	@GameTest
	public void newGearsAndRatios(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 16);
		t.setBlockState(at(2, 1, 1), facing(KBlocks.QUAD_OVERDRIVE, Direction.EAST));
		t.setBlockState(at(3, 1, 1), axis(KBlocks.LARGE_BRONZE_COGWHEEL, Axis.X));
		t.setBlockState(at(3, 2, 2), axis(KBlocks.BRONZE_COGWHEEL, Axis.X));
		t.setBlockState(at(4, 1, 1), facing(KBlocks.QUAD_REDUCER, Direction.EAST));
		t.setBlockState(at(5, 1, 1), KBlocks.UNIVERSAL_GEARBOX);
		t.setBlockState(at(5, 2, 1), axis(KBlocks.GLASS_ENCASED_SHAFT, Axis.Y));
		t.setBlockState(at(5, 1, 2), axis(KBlocks.WOODEN_ENCASED_SHAFT, Axis.Z));
		t.waitAndRun(4, () -> {
			speed(t, at(3, 1, 1), 64);
			speed(t, at(3, 2, 2), -128);
			speed(t, at(5, 1, 1), 16);
			speed(t, at(5, 2, 1), 16);
			speed(t, at(5, 1, 2), 16);
			t.complete();
		});
	}

	@GameTest
	public void invertedClutch(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 64);
		t.setBlockState(at(2, 1, 1), axis(KBlocks.INVERTED_CLUTCH, Axis.X));
		t.setBlockState(at(3, 1, 1), axis(KBlocks.SHAFT, Axis.X));
		t.waitAndRun(4, () -> {
			speed(t, at(3, 1, 1), 0);
			t.setBlockState(at(2, 2, 1), Blocks.REDSTONE_BLOCK);
			t.waitAndRun(4, () -> {
				speed(t, at(3, 1, 1), 64);
				t.complete();
			});
		});
	}

	@GameTest(maxTicks = 200)
	public void accumulatorChargesAndReleases(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 1), horizontal(KBlocks.SPRING_ACCUMULATOR, Direction.SOUTH));
		t.setBlockState(at(3, 1, 1), axis(KBlocks.SHAFT, Axis.X));
		t.waitAndRun(60, () -> {
			t.setBlockState(at(1, 1, 1), Blocks.AIR);
			t.waitAndRun(4, () -> {
				speed(t, at(3, 1, 1), 0);
				t.setBlockState(at(2, 2, 1), Blocks.REDSTONE_BLOCK);
				t.waitAndRun(4, () -> {
					speed(t, at(3, 1, 1), 64);
					// about sixty ticks at 256 RPM and 8 SU give some eighty at 64 RPM and 24 SU
					t.waitAndRun(100, () -> {
						speed(t, at(3, 1, 1), 0);
						t.complete();
					});
				});
			});
		});
	}

	@GameTest
	public void lightningGivesPower(TestContext t) {
		t.setBlockState(at(2, 1, 2), horizontal(KBlocks.LIGHTNING_DYNAMO, Direction.SOUTH));
		t.setBlockState(at(2, 2, 2), Blocks.LIGHTNING_ROD);
		t.waitAndRun(2, () -> {
			speed(t, at(2, 1, 2), 0);
			BlockState rod = t.getBlockState(at(2, 2, 2));
			((LightningRodBlock) rod.getBlock()).setPowered(rod, t.getWorld(), t.getAbsolutePos(at(2, 2, 2)));
			t.waitAndRun(15, () -> {
				speed(t, at(2, 1, 2), 256);
				t.complete();
			});
		});
	}

	@GameTest(maxTicks = 60)
	public void biofuelAndTreadmill(TestContext t) {
		t.setBlockState(at(1, 1, 1), horizontal(KBlocks.BIOFUEL_GENERATOR, Direction.SOUTH));
		put(t, at(1, 1, 1), 0, KItems.BIOMASS, 1);
		t.setBlockState(at(4, 1, 4), horizontal(KBlocks.TREADMILL, Direction.SOUTH));
		t.spawnEntity(EntityType.COW, at(4, 2, 4));
		t.waitAndRun(30, () -> {
			speed(t, at(1, 1, 1), 48);
			speed(t, at(4, 1, 4), 32);
			t.complete();
		});
	}

	@GameTest(maxTicks = 100)
	public void pulseGeneratorPulses(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 60);
		t.setBlockState(at(2, 1, 1), horizontal(KBlocks.PULSE_GENERATOR, Direction.SOUTH));
		int[] rises = new int[1];
		boolean[] last = new boolean[1];
		for (int i = 5; i < 85; i++) {
			t.runAtTick(i, () -> {
				boolean lit = t.getBlockState(at(2, 1, 1)).get(PulseGeneratorBlock.LIT);
				rises[0] += lit && !last[0] ? 1 : 0;
				last[0] = lit;
			});
		}
		t.runAtTick(86, () -> {
			t.assertTrue(rises[0] >= 4 && rises[0] <= 5, "about one pulse a second, got " + rises[0] + " in four");
			t.complete();
		});
	}

	// ---- processing

	@GameTest(maxTicks = 300)
	public void dryMachines(TestContext t) {
		line(t, KBlocks.LATHE, KBlocks.POLISHER, KBlocks.COMPACTOR, KBlocks.SIFTER, KBlocks.MOLDING_PRESS, KBlocks.MECHANICAL_LOOM);
		fill(t, 1, KItems.STEEL_INGOT, 1);
		fill(t, 2, Items.GLASS, 1);
		fill(t, 3, Items.OAK_LEAVES, 8);
		fill(t, 4, Items.GRAVEL, 40);
		fill(t, 5, Items.CLAY_BALL, 2, KItems.ALUMINA, 1);
		fill(t, 6, KItems.COPPER_WIRE, 1, KItems.RUBBER, 1);
		t.addInstantFinalTask(() -> {
			has(t, at(1, 1, 1), KItems.BEARING, 2);
			has(t, at(2, 1, 1), KItems.LENS, 1);
			has(t, at(3, 1, 1), KItems.BIOMASS, 1);
			has(t, at(4, 1, 1), Items.FLINT, 1);
			has(t, at(5, 1, 1), KItems.CERAMIC_PLATE, 2);
			has(t, at(6, 1, 1), KItems.CABLE, 2);
		});
	}

	@GameTest(maxTicks = 400)
	public void wetMachinesAndAssembler(TestContext t) {
		line(t, KBlocks.PAINTING_MACHINE, KBlocks.ASSEMBLER, KBlocks.DEEP_FRYER, KBlocks.CRYSTALLIZER, KBlocks.FERMENTER, KBlocks.BREWING_MACHINE);
		fill(t, 1, Items.WHITE_WOOL, 16, Items.RED_DYE, 1);
		fill(t, 2, KItems.CIRCUIT_BOARD, 1, KItems.SILICON, 2, KItems.GOLD_SHEET, 1, Items.REDSTONE, 2);
		fill(t, 3, Items.CHICKEN, 1, KItems.WHEAT_FLOUR, 1);
		fill(t, 4, KItems.QUARTZ_DUST, 1, Items.SAND, 1);
		fill(t, 5, Items.MILK_BUCKET, 1, Items.GLASS_BOTTLE, 3);
		fill(t, 6, KItems.TEA_LEAVES, 1, Items.GLASS_BOTTLE, 1);
		water(t, at(4, 1, 1), 1);
		water(t, at(6, 1, 1), 1);
		t.addInstantFinalTask(() -> {
			has(t, at(1, 1, 1), Items.RED_WOOL, 16);
			has(t, at(2, 1, 1), KItems.PROCESSOR_CHIP, 1);
			has(t, at(3, 1, 1), KItems.CHICKEN_NUGGETS, 3);
			has(t, at(4, 1, 1), Items.QUARTZ, 2);
			has(t, at(5, 1, 1), KItems.KEFIR, 3);
			has(t, at(5, 1, 1), Items.BUCKET, 1);
			has(t, at(6, 1, 1), KItems.TEA, 1);
		});
	}

	@GameTest(maxTicks = 300)
	public void oreToMetal(TestContext t) {
		line(t, KBlocks.CRUSHER, KBlocks.CRUSHER, KBlocks.ALLOY_SMELTER, KBlocks.ALLOY_SMELTER);
		fill(t, 1, KBlocks.TUNGSTEN_ORE.asItem(), 1);
		fill(t, 2, KBlocks.BAUXITE.asItem(), 2);
		fill(t, 3, KItems.CRUSHED_TUNGSTEN, 1, KItems.COAL_DUST, 2);
		fill(t, 4, KItems.ALUMINA, 2, KItems.COAL_DUST, 1);
		t.addInstantFinalTask(() -> {
			has(t, at(1, 1, 1), KItems.CRUSHED_TUNGSTEN, 2);
			has(t, at(2, 1, 1), KItems.ALUMINA, 2);
			has(t, at(3, 1, 1), KItems.TUNGSTEN_INGOT, 1);
			has(t, at(4, 1, 1), KItems.ALUMINIUM_INGOT, 1);
		});
	}

	@GameTest(maxTicks = 200)
	public void cobblestoneFallsIntoChest(TestContext t) {
		motor(t, at(1, 2, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 2, 1), horizontal(KBlocks.COBBLE_GENERATOR, Direction.SOUTH));
		t.setBlockState(at(2, 1, 1), Blocks.CHEST);
		t.addInstantFinalTask(() -> has(t, at(2, 1, 1), Items.COBBLESTONE, 3));
	}

	// ---- world

	@GameTest(maxTicks = 600)
	public void borerCutsTunnel(TestContext t) {
		motor(t, at(0, 2, 2), Direction.EAST, 256);
		t.setBlockState(at(1, 2, 2), facing(KBlocks.TUNNEL_BORER, Direction.EAST));
		t.setBlockState(at(1, 1, 2), Blocks.CHEST);
		for (BlockPos pos : BlockPos.iterate(at(2, 1, 1), at(4, 3, 3))) {
			t.setBlockState(pos.toImmutable(), Blocks.STONE);
		}
		t.addInstantFinalTask(() -> {
			for (BlockPos pos : BlockPos.iterate(at(2, 1, 1), at(4, 3, 3))) {
				t.expectBlock(Blocks.AIR, pos.toImmutable());
			}
			has(t, at(1, 1, 2), Items.COBBLESTONE, 27);
		});
	}

	private static void pen(TestContext t) {
		for (int x = 0; x < 8; x++) {
			for (int z = 0; z < 8; z++) {
				if (x == 0 || z == 0 || x == 7 || z == 7) {
					t.setBlockState(at(x, 1, z), Blocks.GLASS);
					t.setBlockState(at(x, 2, z), Blocks.GLASS);
				}
			}
		}
	}

	@GameTest(maxTicks = 300)
	public void farmMachines(TestContext t) {
		pen(t);
		motor(t, at(1, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(2, 1, 1), horizontal(KBlocks.MILKING_MACHINE, Direction.SOUTH));
		t.setBlockState(at(3, 1, 1), horizontal(KBlocks.SHEARING_MACHINE, Direction.SOUTH));
		t.setBlockState(at(4, 1, 1), horizontal(KBlocks.ANIMAL_FEEDER, Direction.SOUTH));
		t.setBlockState(at(3, 2, 1), Blocks.CHEST);
		put(t, at(2, 1, 1), 0, Items.BUCKET, 1);
		put(t, at(4, 1, 1), 0, Items.CARROT, 8);
		t.spawnMob(EntityType.COW, at(2, 1, 3)).setAiDisabled(true);
		t.spawnMob(EntityType.SHEEP, at(4, 1, 3)).setAiDisabled(true);
		t.spawnEntity(EntityType.PIG, at(3, 1, 5));
		t.spawnEntity(EntityType.PIG, at(4, 1, 5));
		t.addInstantFinalTask(() -> {
			has(t, at(2, 1, 1), Items.MILK_BUCKET, 1);
			has(t, at(3, 2, 1), Items.WHITE_WOOL, 1);
			int pigs = t.getWorld().getEntitiesByType(EntityType.PIG, new Box(t.getAbsolutePos(at(3, 1, 3))).expand(5), e -> true).size();
			t.assertTrue(pigs >= 3, "the pigs had a piglet");
		});
	}

	@GameTest(maxTicks = 900)
	public void lampGrowsWheat(TestContext t) {
		motor(t, at(2, 4, 3), Direction.EAST, 256);
		t.setBlockState(at(3, 4, 3), KBlocks.GROWTH_LAMP);
		for (int x = 2; x < 5; x++) {
			for (int z = 2; z < 5; z++) {
				t.setBlockState(at(x, 1, z), Blocks.FARMLAND);
				t.setBlockState(at(x, 2, z), Blocks.WHEAT);
			}
		}
		t.addInstantFinalTask(() -> {
			int ages = 0;
			for (int x = 2; x < 5; x++) {
				for (int z = 2; z < 5; z++) {
					ages += t.getBlockState(at(x, 2, z)).get(CropBlock.AGE);
				}
			}
			t.assertTrue(ages > 20, "wheat grows, total age " + ages);
		});
	}

	@GameTest(maxTicks = 200)
	public void experienceIsCollected(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 128);
		t.setBlockState(at(2, 1, 1), horizontal(KBlocks.XP_COLLECTOR, Direction.SOUTH));
		ExperienceOrbEntity.spawn(t.getWorld(), t.getAbsolutePos(at(5, 1, 4)).toCenterPos(), 50);
		for (int i = 0; i < 40; i++) {
			ExperienceOrbEntity.spawn(t.getWorld(), t.getAbsolutePos(at(5, 1, 4)).toCenterPos(), 3);
		}
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		t.waitAndRun(120, () -> {
			t.useBlock(at(2, 1, 1), player);
			t.assertTrue(player.totalExperience == 170, "170 points, got " + player.totalExperience);
			t.complete();
		});
	}

	@GameTest(maxTicks = 300)
	public void teslaCoilAndHealing(TestContext t) {
		pen(t);
		motor(t, at(1, 1, 1), Direction.UP, 256);
		t.setBlockState(at(1, 2, 1), KBlocks.TESLA_COIL);
		motor(t, at(3, 1, 1), Direction.EAST, 256);
		t.setBlockState(at(4, 1, 1), horizontal(KBlocks.HEALING_STATION, Direction.SOUTH));
		var cow = t.spawnMob(EntityType.COW, at(5, 1, 4));
		cow.setHealth(2);
		var husk = t.spawnMob(EntityType.HUSK, at(3, 1, 4));
		husk.setAiDisabled(true);
		t.addInstantFinalTask(() -> {
			t.assertTrue(!husk.isAlive(), "the husk is struck down");
			t.assertTrue(cow.isAlive() && cow.getHealth() > 5, "the cow is healed and not struck");
		});
	}

	@GameTest
	public void elevatorRides(TestContext t) {
		for (int y : new int[]{1, 5}) {
			motor(t, at(2, y, 3), Direction.EAST, 64);
			t.setBlockState(at(3, y, 3), horizontal(KBlocks.ELEVATOR, Direction.SOUTH));
		}
		t.waitAndRun(4, () -> {
			var player = t.createMockCreativeServerPlayerInWorld();
			player.requestTeleport(t.getAbsolutePos(at(3, 2, 3)).getX() + 0.5, t.getAbsolutePos(at(3, 2, 3)).getY(), t.getAbsolutePos(at(3, 2, 3)).getZ() + 0.5);
			t.assertTrue(t.getBlockEntity(at(3, 1, 3), ElevatorEntity.class).ride(t.getWorld(), player, Direction.UP), "goes up");
			t.assertTrue(player.getY() == t.getAbsolutePos(at(3, 6, 3)).getY(), "stands on the upper elevator, y " + player.getY());
			t.assertTrue(!t.getBlockEntity(at(3, 5, 3), ElevatorEntity.class).ride(t.getWorld(), player, Direction.UP), "nothing further up");
			player.discard();
			t.complete();
		});
	}

	@GameTest(maxTicks = 100)
	public void launchPadThrows(TestContext t) {
		motor(t, at(2, 1, 3), Direction.EAST, 128);
		t.setBlockState(at(3, 1, 3), horizontal(KBlocks.LAUNCH_PAD, Direction.SOUTH));
		var item = t.spawnItem(Items.APPLE, 3.5f, 2, 3.5f);
		double floor = t.getAbsolutePos(at(3, 1, 3)).getY();
		double[] top = new double[1];
		for (int i = 1; i < 60; i++) {
			t.runAtTick(i, () -> top[0] = Math.max(top[0], item.getY() - floor));
		}
		t.runAtTick(61, () -> {
			t.assertTrue(top[0] > 5, "flies high, " + top[0]);
			t.complete();
		});
	}

	@GameTest(maxTicks = 100)
	public void sirenWarns(TestContext t) {
		motor(t, at(2, 1, 3), Direction.EAST, 64);
		t.setBlockState(at(3, 1, 3), horizontal(KBlocks.SIREN, Direction.SOUTH));
		t.setBlockState(at(3, 1, 4), Blocks.REDSTONE_BLOCK);
		t.addInstantFinalTask(() -> t.assertTrue(t.getBlockState(at(3, 1, 3)).get(HorizontalBlockBase.LIT), "flashes"));
	}

	// ---- logistics

	@GameTest(maxTicks = 200)
	public void liftChutesCarryUp(TestContext t) {
		t.setBlockState(at(3, 1, 3), Blocks.CHEST);
		put(t, at(3, 1, 3), 0, Items.APPLE, 40);
		for (int y = 2; y < 5; y++) {
			t.setBlockState(at(3, y, 3), horizontal(KBlocks.LIFT_CHUTE, Direction.SOUTH));
		}
		t.setBlockState(at(3, 5, 3), KBlocks.WOODEN_CRATE);
		motor(t, at(2, 3, 3), Direction.EAST, 128);
		t.addInstantFinalTask(() -> has(t, at(3, 5, 3), Items.APPLE, 40));
	}

	@GameTest(maxTicks = 100)
	public void fastExtractorAndVault(TestContext t) {
		t.setBlockState(at(1, 1, 1), KBlocks.STEEL_VAULT);
		t.setBlockState(at(2, 1, 1), KBlocks.FAST_EXTRACTOR.getDefaultState().with(FacingEntityBlock.FACING, Direction.EAST));
		t.setBlockState(at(3, 1, 1), KBlocks.ITEM_VAULT);
		VaultEntity vault = t.getBlockEntity(at(1, 1, 1), VaultEntity.class);
		t.assertTrue(vault.size() == 108, "108 slots");
		for (int slot = 60; slot < 70; slot++) {
			vault.setStack(slot, new ItemStack(Items.COBBLESTONE, 64));
		}
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		player.setSneaking(true);
		var second = vault.createMenu(1, new PlayerInventory(player, new net.minecraft.entity.EntityEquipment()), player);
		t.assertTrue(second != null, "opens");
		t.addInstantFinalTask(() -> has(t, at(3, 1, 1), Items.COBBLESTONE, 640));
	}

	@GameTest(maxTicks = 200)
	public void glassPipeAndBronzePump(TestContext t) {
		t.setBlockState(at(1, 1, 1), KBlocks.BRONZE_FLUID_TANK);
		water(t, at(1, 1, 1), 32);
		t.setBlockState(at(2, 1, 1), facing(KBlocks.BRONZE_MECHANICAL_PUMP, Direction.EAST));
		t.setBlockState(at(3, 1, 1), KBlocks.GLASS_FLUID_PIPE);
		t.setBlockState(at(4, 1, 1), KBlocks.FLUID_PIPE);
		t.setBlockState(at(5, 1, 1), KBlocks.OIL_DRUM);
		motor(t, at(1, 1, 2), Direction.EAST, 128);
		t.setBlockState(at(2, 1, 2), axis(KBlocks.COGWHEEL, Axis.X));
		t.addInstantFinalTask(() -> {
			var tank = ((FluidHolder) t.getBlockEntity(at(5, 1, 1), BlockEntity.class)).tank();
			t.assertTrue(tank.amount == 8 * FluidConstants.BUCKET, "the drum is full, " + tank.amount);
		});
	}

	// ---- items

	@GameTest
	public void tungstenGear(TestContext t) {
		ItemStack pickaxe = new ItemStack(KItems.TUNGSTEN_PICKAXE);
		t.assertTrue(pickaxe.isSuitableFor(Blocks.OBSIDIAN.getDefaultState()) && pickaxe.getMaxDamage() == 2400, "mines obsidian");
		t.assertTrue(new ItemStack(KItems.TUNGSTEN_AXE).getMiningSpeedMultiplier(Blocks.OAK_LOG.getDefaultState()) > 8, "chops");
		var husk = t.spawnMob(EntityType.HUSK, at(3, 1, 3));
		for (Item piece : new Item[]{KItems.TUNGSTEN_HELMET, KItems.TUNGSTEN_CHESTPLATE, KItems.TUNGSTEN_LEGGINGS, KItems.TUNGSTEN_BOOTS}) {
			ItemStack stack = new ItemStack(piece);
			husk.equipStack(stack.get(DataComponentTypes.EQUIPPABLE).slot(), stack);
		}
		t.waitAndRun(3, () -> {
			double armor = husk.getAttributeValue(EntityAttributes.ARMOR);
			t.assertTrue(armor == 22, "twenty armour points and the two of a husk, got " + armor);
			t.complete();
		});
	}

	@GameTest
	public void chainsawFellsTree(TestContext t) {
		for (int y = 1; y < 7; y++) {
			t.setBlockState(at(3, y, 3), Blocks.OAK_LOG);
		}
		t.setBlockState(at(4, 6, 4), Blocks.OAK_LOG);
		var player = t.createMockCreativeServerPlayerInWorld();
		player.changeGameMode(GameMode.SURVIVAL);
		player.setPosition(t.getAbsolutePos(at(2, 1, 3)).toCenterPos());
		player.setStackInHand(Hand.MAIN_HAND, new ItemStack(KItems.CLOCKWORK_CHAINSAW));
		player.interactionManager.tryBreakBlock(t.getAbsolutePos(at(3, 1, 3)));
		t.expectBlock(Blocks.AIR, at(3, 6, 3));
		t.expectBlock(Blocks.AIR, at(4, 6, 4));
		t.assertTrue(player.getMainHandStack().getDamage() == 7, "one tick of the spring for each log, " + player.getMainHandStack().getDamage());
		player.discard();
		t.complete();
	}

	@GameTest
	public void magnetSwitches(TestContext t) {
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		player.setPosition(t.getAbsolutePos(at(1, 1, 1)).toBottomCenterPos());
		ItemStack magnet = new ItemStack(KItems.ITEM_MAGNET);
		player.setStackInHand(Hand.MAIN_HAND, magnet);
		var item = t.spawnItem(Items.APPLE, 5.5f, 1, 1.5f);
		item.setToDefaultPickupDelay();
		item.resetPickupDelay();
		magnet.inventoryTick(t.getWorld(), player, null);
		double before = item.getVelocity().x;
		magnet.use(t.getWorld(), player, Hand.MAIN_HAND);
		t.assertTrue(ItemMagnetItem.isOn(magnet), "on");
		magnet.inventoryTick(t.getWorld(), player, null);
		t.assertTrue(item.getVelocity().x < -0.2 && before > -0.2, "pulls only while on: " + item.getVelocity());
		t.complete();
	}

	@GameTest(maxTicks = 100)
	public void oresGenerate(TestContext t) {
		var features = t.getWorld().getRegistryManager().getOrThrow(RegistryKeys.CONFIGURED_FEATURE);
		BlockPos base = t.getAbsolutePos(at(-24, 40, -24));
		for (BlockPos pos : BlockPos.iterate(base, base.add(24, 24, 24))) {
			t.getWorld().setBlockState(pos, Blocks.STONE.getDefaultState(), Block.NOTIFY_LISTENERS);
		}
		for (String ore : new String[]{"ore_tungsten", "ore_bauxite"}) {
			for (int i = 0; i < 6; i++) {
				features.get(com.kinetika.Kinetika.id(ore)).generate(t.getWorld(), t.getWorld().getChunkManager().getChunkGenerator(), Random.create(i), base.add(12, 12, 12));
			}
		}
		int tungsten = 0, bauxite = 0;
		for (BlockPos pos : BlockPos.iterate(base, base.add(24, 24, 24))) {
			BlockState state = t.getWorld().getBlockState(pos);
			tungsten += state.isOf(KBlocks.TUNGSTEN_ORE) ? 1 : 0;
			bauxite += state.isOf(KBlocks.BAUXITE) ? 1 : 0;
			t.getWorld().setBlockState(pos, Blocks.AIR.getDefaultState(), Block.NOTIFY_LISTENERS);
		}
		t.assertTrue(tungsten > 0 && bauxite > 20, tungsten + " tungsten, " + bauxite + " bauxite");
		t.complete();
	}

	@GameTest(maxTicks = 100)
	public void steelFlywheelLastsLonger(TestContext t) {
		motor(t, at(1, 1, 1), Direction.EAST, 64);
		t.setBlockState(at(2, 1, 1), axis(KBlocks.STEEL_FLYWHEEL, Axis.X));
		t.waitAndRun(20, () -> {
			t.assertTrue(kinetic(t, at(2, 1, 1)).hasReserveEnergy() && kinetic(t, at(2, 1, 1)).getStatus() == NetworkStatus.OK, "charges");
			t.complete();
		});
	}
}
