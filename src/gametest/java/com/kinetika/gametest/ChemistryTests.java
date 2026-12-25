package com.kinetika.gametest;

import com.kinetika.chemistry.Element;
import com.kinetika.chemistry.GeigerCounterItem;
import com.kinetika.chemistry.RadioactiveItem;
import com.kinetika.fluid.FluidHolder;
import com.kinetika.registry.KBlocks;
import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.gametest.v1.GameTest;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.minecraft.block.Block;
import net.minecraft.block.Blocks;
import net.minecraft.block.CropBlock;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.fluid.Fluids;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.test.TestContext;
import net.minecraft.util.Hand;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.GameMode;

import java.util.HashSet;
import java.util.Set;

import static com.kinetika.gametest.KinetikaGameTests.*;

/** Version 1.3: elements, compounds and nuclear power. */
public class ChemistryTests {
	private static Item element(String symbol) {
		return Element.ALL.stream().filter(e -> e.symbol().equals(symbol)).findFirst().orElseThrow().item();
	}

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
			put(t, at(machine, 1, 1), i / 2, stacks[i] instanceof String s ? element(s) : (Item) stacks[i], (int) stacks[i + 1]);
		}
	}

	@GameTest
	public void tableIsComplete(TestContext t) {
		t.assertTrue(Element.ALL.size() == 118 && KItems.ELEMENTS.size() == 118, "118 elements");
		Set<Integer> cells = new HashSet<>();
		for (Element e : Element.ALL) {
			t.assertTrue(cells.add(e.row() * 100 + e.column()) && e.column() >= 1 && e.column() <= 18, e.symbol() + " has a cell of its own");
		}
		for (String place : new String[]{"H 1 1", "He 1 18", "B 2 13", "Fe 4 8", "Xe 5 18", "La 8 3", "Hf 6 4", "Lr 9 17", "Og 7 18"}) {
			String[] p = place.split(" ");
			Element e = Element.ALL.stream().filter(x -> x.symbol().equals(p[0])).findFirst().orElseThrow();
			t.assertTrue(e.row() == Integer.parseInt(p[1]) && e.column() == Integer.parseInt(p[2]), place + " but is " + e.row() + " " + e.column());
		}
		t.complete();
	}

	@GameTest(maxTicks = 300)
	public void separatorsTakeThingsApart(TestContext t) {
		line(t, KBlocks.ELEMENT_SEPARATOR, KBlocks.AIR_SEPARATOR, KBlocks.ELECTROLYZER, KBlocks.ELECTROLYZER);
		fill(t, 1, KBlocks.URANIUM_ORE.asItem(), 1);
		fill(t, 2, KItems.ELEMENT_CAPSULE, 4);
		fill(t, 3, KItems.ELEMENT_CAPSULE, 3);
		fill(t, 4, KBlocks.ROCK_SALT.asItem(), 1);
		water(t, at(3, 1, 1), 1);
		water(t, at(4, 1, 1), 1);
		t.addInstantFinalTask(() -> {
			has(t, at(1, 1, 1), element("U"), 1);
			has(t, at(2, 1, 1), element("N"), 3);
			has(t, at(2, 1, 1), element("O"), 1);
			has(t, at(3, 1, 1), element("H"), 2);
			has(t, at(4, 1, 1), element("Na"), 2);
			has(t, at(4, 1, 1), element("Cl"), 2);
		});
	}

	@GameTest(maxTicks = 300)
	public void reactionsAndFusion(TestContext t) {
		line(t, KBlocks.CHEMICAL_REACTOR, KBlocks.CHEMICAL_REACTOR, KBlocks.CHEMICAL_REACTOR, KBlocks.PARTICLE_ACCELERATOR);
		fill(t, 1, "Na", 1, "Cl", 1);
		fill(t, 2, "S", 1, "H", 2, "O", 4);
		fill(t, 3, "Sr", 1, "Al", 2, "O", 4, "Eu", 1, "Dy", 1);
		fill(t, 4, "Cf", 1, "Ca", 1);
		t.addInstantFinalTask(() -> {
			has(t, at(1, 1, 1), KItems.TABLE_SALT, 2);
			has(t, at(2, 1, 1), KItems.SULFURIC_ACID, 2);
			has(t, at(3, 1, 1), KItems.GLOW_STICK, 8);
			has(t, at(4, 1, 1), element("Og"), 1);
		});
	}

	@GameTest(maxTicks = 100)
	public void reactorNeedsWater(TestContext t) {
		t.setBlockState(at(1, 1, 1), horizontal(KBlocks.NUCLEAR_REACTOR, Direction.SOUTH));
		t.setBlockState(at(5, 1, 1), horizontal(KBlocks.RADIOISOTOPE_GENERATOR, Direction.SOUTH));
		put(t, at(1, 1, 1), 0, KItems.FUEL_ROD, 1);
		put(t, at(5, 1, 1), 0, KItems.RADIOISOTOPE_BATTERY, 1);
		t.waitAndRun(5, () -> {
			speed(t, at(1, 1, 1), 0);
			speed(t, at(5, 1, 1), 32);
			water(t, at(1, 1, 1), 1);
			t.waitAndRun(5, () -> {
				speed(t, at(1, 1, 1), 256);
				t.setBlockState(at(1, 2, 1), Blocks.REDSTONE_BLOCK);
				t.waitAndRun(5, () -> {
					speed(t, at(1, 1, 1), 0);
					t.complete();
				});
			});
		});
	}

	@GameTest
	public void leadBoxProtects(TestContext t) {
		PlayerEntity careless = t.createMockPlayer(GameMode.SURVIVAL), careful = t.createMockPlayer(GameMode.SURVIVAL);
		careful.getInventory().insertStack(new ItemStack(KItems.LEAD_BOX));
		t.assertTrue(RadioactiveItem.harms(careless) && !RadioactiveItem.harms(careful), "harms only without a lead box");
		t.assertTrue(element("U") instanceof RadioactiveItem && !(element("Fe") instanceof RadioactiveItem), "uranium is radioactive, iron is not");
		t.complete();
	}

	@GameTest
	public void supplies(TestContext t) {
		PlayerEntity player = t.createMockPlayer(GameMode.SURVIVAL);
		player.setHealth(4);
		player.addStatusEffect(new StatusEffectInstance(StatusEffects.POISON, 200));
		player.setStackInHand(Hand.MAIN_HAND, new ItemStack(KItems.MEDICINE, 2));
		player.getMainHandStack().use(t.getWorld(), player, Hand.MAIN_HAND);
		t.assertTrue(player.getHealth() == 14 && !player.hasStatusEffect(StatusEffects.POISON) && player.getMainHandStack().getCount() == 1, "healed, " + player.getHealth());

		for (int x = 1; x < 6; x++) {
			for (int z = 1; z < 6; z++) {
				t.setBlockState(at(x, 1, z), Blocks.FARMLAND);
				t.setBlockState(at(x, 2, z), Blocks.WHEAT);
			}
		}
		player.setStackInHand(Hand.MAIN_HAND, new ItemStack(KItems.FERTILIZER));
		t.useStackOnBlock(player, player.getMainHandStack(), at(3, 1, 3), Direction.UP);
		for (int x = 1; x < 6; x++) {
			for (int z = 1; z < 6; z++) {
				t.assertTrue(t.getBlockState(at(x, 2, z)).get(CropBlock.AGE) > 0, "the whole field grows");
			}
		}
		t.assertTrue(player.getMainHandStack().isEmpty(), "used up");
		t.complete();
	}

	@GameTest
	public void geigerCounterFindsUranium(TestContext t) {
		t.setBlockState(at(6, 1, 2), KBlocks.URANIUM_ORE);
		t.assertTrue(GeigerCounterItem.nearest(t.getWorld(), t.getAbsolutePos(at(1, 1, 1))).orElseThrow().equals(t.getAbsolutePos(at(6, 1, 2))), "finds it");
		t.complete();
	}

	@GameTest(maxTicks = 100)
	public void chemicalOresGenerate(TestContext t) {
		var features = t.getWorld().getRegistryManager().getOrThrow(RegistryKeys.CONFIGURED_FEATURE);
		BlockPos base = t.getAbsolutePos(at(-24, 70, -24));
		for (BlockPos pos : BlockPos.iterate(base, base.add(24, 24, 24))) {
			t.getWorld().setBlockState(pos, (pos.getY() - base.getY() < 12 ? Blocks.DEEPSLATE : Blocks.STONE).getDefaultState(), Block.NOTIFY_LISTENERS);
		}
		Block[] ores = {KBlocks.ROCK_SALT, KBlocks.SULFUR_ORE, KBlocks.FLUORITE_ORE, KBlocks.SPHALERITE_ORE, KBlocks.CINNABAR_ORE, KBlocks.TITANIUM_ORE, KBlocks.PEGMATITE_ORE, KBlocks.MONAZITE_ORE, KBlocks.PLATINUM_ORE, KBlocks.URANIUM_ORE};
		for (int n = 0; n < ores.length; n++) {
			for (int i = 0; i < 4; i++) {
				features.get(net.minecraft.registry.Registries.BLOCK.getId(ores[n])).generate(t.getWorld(), t.getWorld().getChunkManager().getChunkGenerator(), Random.create(10L * n + i),
					base.add(5 + n * 7 % 15, 5 + i * 5, 5 + n * 11 % 15));
			}
		}
		Set<Block> found = new HashSet<>();
		for (BlockPos pos : BlockPos.iterate(base, base.add(24, 24, 24))) {
			found.add(t.getWorld().getBlockState(pos).getBlock());
			t.getWorld().setBlockState(pos, Blocks.AIR.getDefaultState(), Block.NOTIFY_LISTENERS);
		}
		for (Block ore : ores) {
			t.assertTrue(found.contains(ore), "generates " + ore);
		}
		t.complete();
	}
}
