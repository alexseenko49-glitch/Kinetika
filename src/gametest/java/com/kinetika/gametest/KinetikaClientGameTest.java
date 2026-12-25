package com.kinetika.gametest;

import com.kinetika.block.AxisBlock;
import com.kinetika.block.CurvedShaftBlock;
import com.kinetika.block.CurvedShaftBlock.Bend;
import com.kinetika.block.FacingBlockBase;
import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.client.GuideScreen;
import com.kinetika.client.PeriodicTableScreen;
import com.kinetika.fluid.FluidHolder;
import com.kinetika.generator.CreativeMotorEntity;
import com.kinetika.logistics.FacingEntityBlock;
import com.kinetika.registry.KBlocks;
import com.kinetika.registry.KFluids;
import com.kinetika.registry.KItems;
import net.fabricmc.fabric.api.client.gametest.v1.FabricClientGameTest;
import net.fabricmc.fabric.api.client.gametest.v1.context.ClientGameTestContext;
import net.fabricmc.fabric.api.client.gametest.v1.context.TestSingleplayerContext;
import net.fabricmc.fabric.api.client.gametest.v1.screenshot.TestScreenshotOptions;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.CropBlock;
import net.minecraft.client.gui.screen.ingame.CreativeInventoryScreen;
import net.minecraft.component.type.PotionContentsComponent;
import net.minecraft.fluid.Fluid;
import net.minecraft.fluid.Fluids;
import net.minecraft.inventory.Inventory;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.SpawnReason;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.block.enums.DoubleBlockHalf;
import net.minecraft.potion.Potions;
import net.minecraft.registry.Registries;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.state.property.Properties;
import net.minecraft.util.DyeColor;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Direction.Axis;
import net.minecraft.util.math.Vec3d;

import java.util.function.Consumer;

/**
 * Builds a showroom in a real client and photographs it: {@code xvfb-run ./gradlew runClientGameTest}.
 * Pictures land in {@code build/run/clientGameTest/screenshots}.
 */
public class KinetikaClientGameTest implements FabricClientGameTest {
	private static final int GROUND = -60;

	private ServerWorld world;
	private BlockPos origin;

	@Override
	public void runTest(ClientGameTestContext context) {
		try (TestSingleplayerContext game = context.worldBuilder().create()) {
			game.getServer().runCommand("gamemode creative @a");
			game.getServer().runCommand("time set 4000");
			game.getServer().runCommand("gamerule advance_time false");
			game.getServer().runCommand("gamerule advance_weather false");
			game.getServer().runCommand("gamerule spawn_mobs false");
			context.runOnClient(client -> {
				client.options.hudHidden = true;
			});
			context.getInput().resizeWindow(1600, 900);
			game.getClientWorld().waitForChunksRender();

			build(game, 700, this::gallery);
			build(game, 400, this::workshop);
			build(game, 440, this::farm);
			build(game, 480, this::city);
			build(game, 520, this::laboratory);
			build(game, 160, this::newMachines);
			build(game, 300, this::cafe);
			build(game, 40, this::gears);
			build(game, 70, this::power);
			build(game, 100, this::factory);
			build(game, 130, this::tools);

			for (int i = 0; i < 21; i++) {
				shot(context, game, 700, new Vec3d(14, 6.5, i * 8 + 10), new Vec3d(14, 1, i * 8 + 1.5), "gallery_" + (i + 1), i == 0 ? 60 : 15);
			}
			shot(context, game, 400, new Vec3d(6.5, 4.6, 5.8), new Vec3d(6.5, 1.9, 0), "workshop", 60);
			shot(context, game, 400, new Vec3d(3, 3.2, 3), new Vec3d(3, 1.4, 0), "workshop_left", 5);
			shot(context, game, 400, new Vec3d(10, 3.2, 3), new Vec3d(10, 1.4, 0), "workshop_right", 5);
			shot(context, game, 400, new Vec3d(20.5, 3.6, 4.6), new Vec3d(20.5, 1.8, 0), "transmission", 10);
			shot(context, game, 440, new Vec3d(5, 4.5, 7.5), new Vec3d(5, 1.8, 0), "farm", 60);
			shot(context, game, 440, new Vec3d(17.5, 3.6, 4.6), new Vec3d(17.5, 1.7, 0), "tesla", 10);
			shot(context, game, 440, new Vec3d(24.5, 3.6, 3.2), new Vec3d(28, 2.2, 0), "borer", 30);
			shot(context, game, 480, new Vec3d(8, 4.4, 9), new Vec3d(8, 2.6, 0), "city", 40);
			shot(context, game, 480, new Vec3d(2.5, 3, 6.5), new Vec3d(3, 2.2, 0), "city_left", 5);
			shot(context, game, 480, new Vec3d(14, 3, 6.5), new Vec3d(13, 2.2, 0), "city_right", 5);
			shot(context, game, 520, new Vec3d(6, 3.8, 5), new Vec3d(6, 1.9, 0), "laboratory", 60);
			shot(context, game, 520, new Vec3d(3, 3, 3), new Vec3d(3, 1.4, 0), "laboratory_left", 5);
			shot(context, game, 520, new Vec3d(9, 3, 3), new Vec3d(9, 1.4, 0), "laboratory_right", 5);
			game.getServer().runCommand("time set 15500");
			shot(context, game, 480, new Vec3d(8, 4.4, 9), new Vec3d(8, 2.6, 0), "city_night", 40);
			game.getServer().runCommand("time set 4000");
			shot(context, game, 40, new Vec3d(4.5, 4.5, 7), new Vec3d(4.5, 3, 0), "gears", 40);
			shot(context, game, 40, new Vec3d(1.6, 3.8, 3), new Vec3d(1.6, 3.5, 0), "gears_close", 5);
			shot(context, game, 40, new Vec3d(15, 2.2, 3.2), new Vec3d(14, 1.5, 0), "gauges", 5);
			shot(context, game, 70, new Vec3d(8, 6.5, 9.5), new Vec3d(8, 3, 0), "power", 60);
			shot(context, game, 70, new Vec3d(16, 3, 5), new Vec3d(15, 1.6, 0), "steam", 5);
			shot(context, game, 100, new Vec3d(5, 4.6, 6.5), new Vec3d(6.8, 2.2, 0), "factory", 40);
			shot(context, game, 100, new Vec3d(5.4, 3.2, 3.4), new Vec3d(6.5, 2, 0.5), "press", 6);
			shot(context, game, 100, new Vec3d(12.5, 4.3, 3.2), new Vec3d(12.5, 2, 0.5), "mixer", 6);
			shot(context, game, 130, new Vec3d(8, 5, 7), new Vec3d(8, 1.2, 0), "tools", 30);
			shot(context, game, 130, new Vec3d(4, 3, 4), new Vec3d(4, 1.4, 0), "tools_left", 5);
			shot(context, game, 130, new Vec3d(12, 3, 4), new Vec3d(12, 1.4, 0), "tools_right", 5);
			shot(context, game, 130, new Vec3d(7, 5, 11.5), new Vec3d(7, 1.6, 6), "processors", 30);

			shot(context, game, 160, new Vec3d(3.5, 6.2, 7), new Vec3d(3.5, 2.2, 0), "solar", 40);
			shot(context, game, 160, new Vec3d(2.6, 3.2, 3.4), new Vec3d(1.6, 2, 0), "curved", 10);
			shot(context, game, 160, new Vec3d(13.5, 4.2, 5.5), new Vec3d(13.5, 1.4, 0), "oil", 20);
			shot(context, game, 160, new Vec3d(23.5, 3.6, 5), new Vec3d(23.5, 1.4, 0), "kitchen", 20);
			shot(context, game, 160, new Vec3d(33.5, 4, 7), new Vec3d(33.5, 0, 1), "oil_lake", 40);
			shot(context, game, 300, new Vec3d(6, 3.2, 10.5), new Vec3d(6, 2, 0), "cafe", 40);
			shot(context, game, 300, new Vec3d(12, 3, 5), new Vec3d(4, 1.6, 0), "cafe_side", 10);

			for (String page : new String[]{"start", "curve", "oil", "soda", "stress", "kinetika:solar_panel", "kinetika:diesel_generator", "kinetika:sweet_soda", "kinetika:painted_plating_red", "kinetika:crusher", "kinetika:assembler", "kinetika:tungsten_ingot", "kinetika:syrniki", "kinetika:tunnel_borer", "chemistry", "nuclear", "kinetika:monazite_ore", "kinetika:light_rare_earths", "kinetika:element_uranium", "kinetika:element_oganesson"}) {
				context.setScreen(() -> new GuideScreen().show(page));
				context.waitTicks(3);
				capture(context, "guide_" + page.replace("kinetika:", ""));
			}
			context.runOnClient(client -> client.getLanguageManager().setLanguage("ru_ru"));
			context.runOnClient(client -> client.reloadResources());
			context.waitTicks(40);
			context.waitFor(client -> client.getOverlay() == null);
			for (String page : new String[]{"oil", "soda", "chemistry", "nuclear", "kinetika:element_iron"}) {
				context.setScreen(() -> new GuideScreen().show(page));
				context.waitTicks(3);
				capture(context, "guide_ru_" + page.replace("kinetika:", ""));
			}
			periodicTable(context, "table_ru");
			context.setScreen(() -> null);
			context.runOnClient(client -> client.getLanguageManager().setLanguage("en_us"));
			context.runOnClient(client -> client.reloadResources());
			context.waitTicks(40);
			context.waitFor(client -> client.getOverlay() == null);

			game.getServer().runCommand("give @a kinetika:element_iron");
			game.getServer().runCommand("give @a kinetika:element_gold");
			context.waitTicks(5);
			periodicTable(context, "table");
			context.runOnClient(client -> client.options.hudHidden = false);
			game.getServer().runCommand("clear @a");
			game.getServer().runCommand("give @a kinetika:wrench");
			context.waitTicks(5);
			shot(context, game, 100, new Vec3d(6.5, 3.6, 3.2), new Vec3d(6.5, 3.5, 0.5), "hud", 60);

			game.getServer().runCommand("clear @a");
			game.getServer().runOnServer(server -> {
				var inventory = server.getPlayerManager().getPlayerList().getFirst().getInventory();
				for (int i = 0; i < 36; i++) {
					inventory.setStack(i, new ItemStack(KItems.ALL.get(KItems.ALL.size() - 36 + i)));
				}
			});
			context.setScreen(() -> null);
			context.runOnClient(client -> client.setScreen(new CreativeInventoryScreen(client.player, client.player.networkHandler.getEnabledFeatures(), false)));
			context.waitTicks(3);
			for (String tab : new String[]{"main", "decor", "items", "chemistry"}) {
				context.runOnClient(client -> ((CreativeInventoryScreen) client.currentScreen).setSelectedItemGroup(Registries.ITEM_GROUP.get(Identifier.of("kinetika", tab))));
				for (int page = 0; page < 5; page++) {
					context.waitTicks(3);
					capture(context, "creative_" + tab + "_" + (page + 1));
					context.getInput().setCursorPos(context.computeOnClient(c -> c.getWindow().getWidth() / 2.0), context.computeOnClient(c -> c.getWindow().getHeight() / 2.0));
					context.getInput().scroll(-5);
				}
			}
			context.setScreen(() -> null);
			context.waitTicks(5);
		}
	}

	private static void periodicTable(ClientGameTestContext context, String name) {
		context.setScreen(PeriodicTableScreen::new);
		context.getInput().setCursorPos(3, 3);
		context.waitTicks(3);
		capture(context, name);
		// iron stands a little left of the middle
		context.getInput().setCursorPos(context.computeOnClient(c -> c.getWindow().getWidth() * 0.45), context.computeOnClient(c -> c.getWindow().getHeight() * 0.45));
		context.waitTicks(3);
		capture(context, name + "_hover");
		context.setScreen(() -> null);
	}

	// ---- scenes; coordinates are relative to the scene, y = 1 stands on the floor

	private void gallery(ServerWorld w) {
		floor(-2, -2, 31, 170);
		for (int i = 0; i < KBlocks.ALL.size(); i++) {
			BlockState state = KBlocks.ALL.get(i).getDefaultState();
			if (state.contains(Properties.HORIZONTAL_FACING)) {
				state = state.with(Properties.HORIZONTAL_FACING, Direction.SOUTH);
			}
			if (state.contains(Properties.FACING)) {
				state = state.with(Properties.FACING, Direction.SOUTH);
			}
			if (state.contains(Properties.AXIS)) {
				state = state.with(Properties.AXIS, Axis.Z);
			}
			set(i % 10 * 3, 1, i / 10 * 4, state);
			if (state.contains(Properties.DOUBLE_BLOCK_HALF)) {
				set(i % 10 * 3, 2, i / 10 * 4, state.with(Properties.DOUBLE_BLOCK_HALF, DoubleBlockHalf.UPPER));
			}
		}
	}

	/** All twelve new processing machines on one shaft, and the new transmission parts. */
	private void workshop(ServerWorld w) {
		floor(-3, -4, 28, 10);
		motor(-1, 1, 0, Direction.EAST, 64);
		Block[] row = {KBlocks.LATHE, KBlocks.POLISHER, KBlocks.COMPACTOR, KBlocks.SIFTER, KBlocks.MOLDING_PRESS, KBlocks.MECHANICAL_LOOM, KBlocks.PAINTING_MACHINE,
			KBlocks.ASSEMBLER, KBlocks.DEEP_FRYER, KBlocks.CRYSTALLIZER, KBlocks.FERMENTER, KBlocks.BREWING_MACHINE, KBlocks.COBBLE_GENERATOR, KBlocks.XP_COLLECTOR};
		Object[] first = {KItems.STEEL_INGOT, Items.GLASS, Items.COAL_BLOCK, Items.GRAVEL, KItems.RUBBER, Items.STRING, Items.WHITE_WOOL, null, Items.POTATO, null, null, null, null, null};
		for (int i = 0; i < row.length; i++) {
			set(i, 1, 0, horizontal(row[i], Direction.SOUTH));
			if (first[i] != null) {
				put(i, 1, 0, 0, (Item) first[i], 64);
			}
		}
		put(6, 1, 0, 1, Items.LIME_DYE, 64);
		for (int x = -2; x < 15; x++) {
			for (int y = 1; y < 5; y++) {
				set(x, y, -3, (y == 1 ? KBlocks.CHIMNEY_BRICKS : y == 4 ? KBlocks.EXHAUST_VENT : x % 5 == 2 ? KBlocks.REINFORCED_GLASS : KBlocks.ALUMINIUM_PLATING).getDefaultState());
			}
		}
		motor(17, 2, 0, Direction.EAST, 32);
		set(18, 2, 0, axis(KBlocks.GLASS_ENCASED_SHAFT, Axis.X));
		set(19, 2, 0, axis(KBlocks.LARGE_BRONZE_COGWHEEL, Axis.X));
		set(20, 2, 0, axis(KBlocks.STEEL_FLYWHEEL, Axis.X));
		set(21, 2, 0, axis(KBlocks.WOODEN_ENCASED_SHAFT, Axis.X));
		set(22, 2, 0, facing(KBlocks.QUAD_REDUCER, Direction.EAST));
		set(23, 2, 0, KBlocks.UNIVERSAL_GEARBOX.getDefaultState());
		set(23, 3, 0, axis(KBlocks.INVERTED_CLUTCH, Axis.Y));
		set(24, 2, 0, horizontal(KBlocks.PULSE_GENERATOR, Direction.SOUTH));
		set(19, 3, 1, axis(KBlocks.BRONZE_COGWHEEL, Axis.X));
		set(18, 1, 2, KBlocks.BRONZE_FLUID_TANK.getDefaultState());
		water(18, 1, 2, 20);
		for (int x = 19; x < 23; x++) {
			set(x, 1, 2, KBlocks.GLASS_FLUID_PIPE.getDefaultState());
		}
		set(23, 1, 2, KBlocks.OIL_DRUM.getDefaultState());
		for (int x = 19; x < 24; x++) {
			connect(x, 1, 2, x < 23 ? KBlocks.GLASS_FLUID_PIPE : KBlocks.OIL_DRUM);
		}
	}

	/** Animal machines, the growth lamp, the tesla coil and the tunnel borer. */
	private void farm(ServerWorld w) {
		floor(-3, -4, 36, 10);
		motor(0, 1, 0, Direction.EAST, 64);
		Block[] row = {KBlocks.MILKING_MACHINE, KBlocks.SHEARING_MACHINE, KBlocks.ANIMAL_FEEDER, KBlocks.HEALING_STATION, KBlocks.MUSIC_BOX};
		for (int i = 0; i < row.length; i++) {
			set(1 + i, 1, 0, horizontal(row[i], Direction.SOUTH));
		}
		put(1, 1, 0, 0, Items.BUCKET, 4);
		put(3, 1, 0, 0, Items.WHEAT, 32);
		for (int x = 0; x < 7; x++) {
			connect(x, 1, 6, KBlocks.ALUMINIUM_RAILING);
		}
		EntityType.SHEEP.spawn(w, origin.add(2, 1, 3), SpawnReason.COMMAND);
		EntityType.COW.spawn(w, origin.add(5, 1, 3), SpawnReason.COMMAND);
		for (int x = 8; x < 11; x++) {
			for (int z = 0; z < 3; z++) {
				set(x, 0, z, Blocks.FARMLAND.getDefaultState());
				set(x, 1, z, Blocks.WHEAT.getDefaultState());
			}
		}
		set(9, 4, 1, facing(KBlocks.GROWTH_LAMP, Direction.DOWN));
		motor(9, 5, 1, Direction.DOWN, 64);

		motor(14, 1, 0, Direction.UP, 128);
		set(14, 2, 0, KBlocks.TESLA_COIL.getDefaultState());
		set(16, 1, 0, horizontal(KBlocks.TREADMILL, Direction.SOUTH));
		set(17, 1, 0, horizontal(KBlocks.SPRING_ACCUMULATOR, Direction.SOUTH));
		set(18, 1, 0, horizontal(KBlocks.BIOFUEL_GENERATOR, Direction.SOUTH));
		put(18, 1, 0, 0, KItems.BIOMASS, 16);
		set(20, 1, 0, horizontal(KBlocks.LIGHTNING_DYNAMO, Direction.SOUTH));
		set(20, 2, 0, Blocks.LIGHTNING_ROD.getDefaultState());
		set(22, 1, 0, KBlocks.RAIN_COLLECTOR.getDefaultState());

		for (int x = 28; x < 36; x++) {
			for (int y = 1; y < 5; y++) {
				for (int z = -3; z < 3; z++) {
					set(x, y, z, Blocks.STONE.getDefaultState());
				}
			}
		}
		motor(26, 2, 0, Direction.EAST, 48);
		set(27, 2, 0, facing(KBlocks.TUNNEL_BORER, Direction.EAST));
		set(27, 1, 0, KBlocks.WOODEN_CRATE.getDefaultState());
	}

	private void laboratory(ServerWorld w) {
		for (int x = -3; x <= 16; x++) {
			for (int z = -3; z <= 8; z++) {
				set(x, 0, z, KBlocks.LAB_TILES.getDefaultState());
			}
		}
		Block[] wall = {KBlocks.HELIUM_LAMP, KBlocks.NEON_GAS_LAMP, KBlocks.ARGON_LAMP, KBlocks.KRYPTON_LAMP, KBlocks.XENON_LAMP};
		for (int x = 0; x < 13; x++) {
			set(x, 1, -2, KBlocks.LEAD_BRICKS.getDefaultState());
			set(x, 2, -2, (x % 4 == 2 ? KBlocks.LEAD_GLASS : KBlocks.TITANIUM_PLATING).getDefaultState());
			set(x, 3, -2, (x % 4 == 2 ? KBlocks.LEAD_GLASS : KBlocks.TITANIUM_PLATING).getDefaultState());
			set(x, 4, -2, wall[x % 5].getDefaultState());
		}
		for (int x : new int[]{4, 8}) {
			set(x, 3, -1, KBlocks.PERIODIC_TABLE.getDefaultState().with(Properties.HORIZONTAL_FACING, Direction.SOUTH));
		}
		motor(0, 1, 0, Direction.EAST, 64);
		Block[] row = {KBlocks.ELEMENT_SEPARATOR, KBlocks.AIR_SEPARATOR, KBlocks.ELECTROLYZER, KBlocks.CHEMICAL_REACTOR, KBlocks.PARTICLE_ACCELERATOR};
		for (int i = 0; i < row.length; i++) {
			set(1 + i, 1, 0, horizontal(row[i], Direction.SOUTH));
		}
		put(1, 1, 0, 0, KBlocks.MONAZITE_ORE.asItem(), 64);
		put(2, 1, 0, 0, KItems.ELEMENT_CAPSULE, 64);
		put(3, 1, 0, 0, KItems.ELEMENT_CAPSULE, 64);
		water(3, 1, 0, 4);
		put(4, 1, 0, 0, KItems.ELEMENTS.get(10), 64);
		put(4, 1, 0, 1, KItems.ELEMENTS.get(16), 64);
		put(5, 1, 0, 0, KItems.ELEMENTS.get(97), 64);
		put(5, 1, 0, 1, KItems.ELEMENTS.get(19), 64);
		set(7, 1, 0, horizontal(KBlocks.NUCLEAR_REACTOR, Direction.SOUTH));
		water(7, 1, 0, 8);
		put(7, 1, 0, 0, KItems.FUEL_ROD, 4);
		set(9, 1, 0, horizontal(KBlocks.RADIOISOTOPE_GENERATOR, Direction.SOUTH));
		put(9, 1, 0, 0, KItems.RADIOISOTOPE_BATTERY, 1);
		Block[] ores = {KBlocks.URANIUM_ORE, KBlocks.SULFUR_ORE, KBlocks.CINNABAR_ORE};
		for (int i = 0; i < 3; i++) {
			set(11, 1 + i, 0, ores[i].getDefaultState());
		}
		set(12, 1, 0, KBlocks.FLUORITE_ORE.getDefaultState());
		set(12, 2, 0, KBlocks.ROCK_SALT.getDefaultState());
	}

	/** A street of the new decorative blocks. */
	private void city(ServerWorld w) {
		for (int x = -3; x <= 19; x++) {
			for (int z = -4; z <= 14; z++) {
				set(x, 0, z, (z > 6 ? KBlocks.ASPHALT : z == 6 ? KBlocks.RED_HAZARD_BLOCK : KBlocks.POLISHED_BAUXITE).getDefaultState());
			}
		}
		for (int x = 0; x < 16; x++) {
			DyeColor color = DyeColor.byIndex(x);
			set(x, 1, -2, KBlocks.BAUXITE_BRICKS.getDefaultState());
			set(x, 2, -2, KBlocks.COLORED_BRICKS.get(color).getDefaultState());
			set(x, 3, -2, KBlocks.COLORED_GLASS.get(color).getDefaultState());
			set(x, 4, -2, KBlocks.CORRUGATED_METAL.get(color).getDefaultState());
			set(x, 5, -2, KBlocks.NEON_LAMPS.get(color).getDefaultState());
			set(x, 6, -2, KBlocks.METRO_TILES.getDefaultState());
		}
		BlockState door = KBlocks.ALUMINIUM_DOOR.getDefaultState().with(Properties.HORIZONTAL_FACING, Direction.SOUTH);
		set(8, 1, -2, door);
		set(8, 2, -2, door.with(Properties.DOUBLE_BLOCK_HALF, DoubleBlockHalf.UPPER));
		Block[] props = {KBlocks.SERVER_RACK, KBlocks.MONITOR_WALL, KBlocks.SWITCHBOARD, KBlocks.TOOL_SHELF, KBlocks.RADIATOR, KBlocks.STEEL_VAULT, KBlocks.SIREN};
		for (int i = 0; i < props.length; i++) {
			set(i, 1, 0, props[i].getDefaultState().with(Properties.HORIZONTAL_FACING, Direction.SOUTH));
		}
		set(10, 1, 0, KBlocks.PALLET.getDefaultState());
		set(11, 1, 0, axis2(KBlocks.STEEL_BARREL));
		set(12, 1, 0, axis2(KBlocks.CABLE_SPOOL));
		set(13, 1, 0, KBlocks.PIPE_BUNDLE.getDefaultState().with(Properties.AXIS, Axis.Z));
		set(14, 1, 0, KBlocks.COPPER_PIPE_BUNDLE.getDefaultState().with(Properties.AXIS, Axis.X));
		set(15, 1, 0, KBlocks.OIL_DRUM.getDefaultState());
		set(10, 2, 0, KBlocks.ALUMINIUM_LANTERN.getDefaultState());
		set(11, 2, 0, KBlocks.TUNGSTEN_LAMP.getDefaultState());
		for (int x = 0; x < 6; x++) {
			connect(x, 1, 4, KBlocks.BRONZE_RAILING);
			connect(x + 10, 1, 4, KBlocks.ALUMINIUM_BARS);
		}
		set(17, 1, 0, horizontal(KBlocks.ELEVATOR, Direction.SOUTH));
		set(17, 1, 2, horizontal(KBlocks.LAUNCH_PAD, Direction.SOUTH));
		motor(18, 1, 0, Direction.WEST, 64);
		motor(18, 1, 2, Direction.WEST, 64);
		var husk = EntityType.HUSK.spawn(w, origin.add(8, 1, 1), SpawnReason.COMMAND);
		husk.setAiDisabled(true);
		for (Item piece : new Item[]{KItems.TUNGSTEN_HELMET, KItems.TUNGSTEN_CHESTPLATE, KItems.TUNGSTEN_LEGGINGS, KItems.TUNGSTEN_BOOTS}) {
			ItemStack stack = new ItemStack(piece);
			husk.equipStack(stack.get(DataComponentTypes.EQUIPPABLE).slot(), stack);
		}
		husk.equipStack(EquipmentSlot.MAINHAND, new ItemStack(KItems.TUNGSTEN_PICKAXE));
	}

	private void gears(ServerWorld w) {
		floor(-3, -2, 20, 8);
		motor(0, 3, -1, Direction.SOUTH, 16);
		set(0, 3, 0, axis(KBlocks.LARGE_COGWHEEL, Axis.Z));
		set(1, 4, 0, axis(KBlocks.COGWHEEL, Axis.Z));
		set(2, 4, 0, axis(KBlocks.COGWHEEL, Axis.Z));
		set(3, 3, 0, axis(KBlocks.LARGE_COGWHEEL, Axis.Z));
		set(4, 2, 0, axis(KBlocks.COGWHEEL, Axis.Z));
		set(5, 2, 0, axis(KBlocks.COGWHEEL, Axis.Z));
		set(6, 2, 0, axis(KBlocks.COGWHEEL, Axis.Z));
		set(6, 2, 1, axis(KBlocks.FLYWHEEL, Axis.Z));
		set(7, 3, 0, axis(KBlocks.LARGE_COGWHEEL, Axis.Z));

		motor(10, 1, 0, Direction.EAST, 96);
		set(11, 1, 0, axis(KBlocks.SHAFT, Axis.X));
		set(12, 1, 0, horizontal(KBlocks.SPEED_GAUGE, Direction.SOUTH));
		set(13, 1, 0, horizontal(KBlocks.STRESS_GAUGE, Direction.SOUTH));
		set(14, 1, 0, axis(KBlocks.GEARBOX, Axis.Y));
		set(14, 1, 1, facing(KBlocks.KINETIC_LAMP, Direction.UP));
		set(15, 1, 0, axis(KBlocks.CHAIN_DRIVE, Axis.X));
		set(15, 2, 0, axis(KBlocks.CHAIN_DRIVE, Axis.X));
		set(16, 2, 0, axis(KBlocks.CLUTCH, Axis.X));
		set(17, 2, 0, axis(KBlocks.REVERSER, Axis.X));
		set(16, 1, 0, facing(KBlocks.OVERDRIVE, Direction.EAST));
		set(17, 1, 0, axis(KBlocks.ENCASED_SHAFT, Axis.X));
		set(18, 1, 0, axis(KBlocks.SHAFT, Axis.X));
	}

	private void power(ServerWorld w) {
		floor(-3, -4, 21, 10);
		// a trough of running water under the wheel
		for (int x = -2; x < 5; x++) {
			for (int z = -1; z <= 1; z++) {
				set(x, 1, z, KBlocks.FACTORY_BRICKS.getDefaultState());
				if (z != 0) {
					set(x, 2, z, KBlocks.FACTORY_BRICKS.getDefaultState());
				}
			}
		}
		for (int y = 1; y <= 2; y++) {
			set(-3, y, 0, KBlocks.FACTORY_BRICKS.getDefaultState());
		}
		set(-2, 2, 0, Blocks.WATER.getDefaultState());
		set(1, 3, 0, axis(KBlocks.WATER_WHEEL, Axis.Z));
		set(1, 3, 1, axis(KBlocks.SHAFT, Axis.Z));
		set(1, 3, 2, axis(KBlocks.LARGE_COGWHEEL, Axis.Z));
		set(2, 4, 2, axis(KBlocks.COGWHEEL, Axis.Z));

		for (int y = 1; y < 6; y++) {
			set(8, y, -1, KBlocks.STEEL_PLATING.getDefaultState());
		}
		set(8, 5, -1, axis(KBlocks.BRONZE_ENCASED_SHAFT, Axis.Z));
		set(8, 5, 0, facing(KBlocks.WINDMILL, Direction.SOUTH));

		set(13, 1, 0, KBlocks.FLUID_TANK.getDefaultState());
		water(13, 1, 0, 6);
		set(14, 1, 0, Block.postProcessState(facing(KBlocks.MECHANICAL_PUMP, Direction.EAST), world, origin.add(14, 1, 0)));
		set(14, 1, 1, axis(KBlocks.COGWHEEL, Axis.X));
		motor(13, 1, 1, Direction.EAST, 32);
		set(15, 1, 0, KBlocks.FLUID_PIPE.getDefaultState());
		set(16, 1, 0, horizontal(KBlocks.STEAM_ENGINE, Direction.SOUTH));
		water(16, 1, 0, 3);
		put(16, 1, 0, 0, Items.COAL, 16);
		set(17, 1, 0, axis(KBlocks.FLYWHEEL, Axis.X));
		set(18, 1, 0, horizontal(KBlocks.STRESS_GAUGE, Direction.SOUTH));
		set(19, 0, 2, Blocks.MAGMA_BLOCK.getDefaultState());
		set(19, 1, 2, horizontal(KBlocks.THERMAL_ENGINE, Direction.SOUTH));
		set(18, 1, 2, axis(KBlocks.SHAFT, Axis.X));
		set(11, 1, 3, facing(KBlocks.HAND_CRANK, Direction.UP));
	}

	private void newMachines(ServerWorld w) {
		floor(-3, -4, 38, 8);
		Block[] panels = {KBlocks.SOLAR_PANEL, KBlocks.BRONZE_SOLAR_PANEL, KBlocks.STEEL_SOLAR_PANEL};
		for (int i = 0; i < 3; i++) {
			for (int x = 0; x < 2; x++) {
				for (int z = -2; z < 0; z++) {
					set(i * 3 + x, 3, z, panels[i].getDefaultState());
				}
			}
		}
		// down from the field, around the corner and into a crusher
		set(0, 2, -1, axis(KBlocks.SHAFT, Axis.Y));
		set(0, 1, -1, bend(KBlocks.CURVED_SHAFT, Bend.UP_SOUTH));
		set(0, 1, 0, bend(KBlocks.CURVED_SHAFT, Bend.NORTH_EAST));
		set(1, 1, 0, axis(KBlocks.SHAFT, Axis.X));
		set(2, 1, 0, bend(KBlocks.BRONZE_CURVED_SHAFT, Bend.UP_WEST));
		set(2, 2, 0, bend(KBlocks.BRONZE_CURVED_SHAFT, Bend.DOWN_EAST));
		set(3, 2, 0, axis(KBlocks.STEEL_COGWHEEL, Axis.X));
		set(4, 2, 0, axis(KBlocks.STEEL_ENCASED_SHAFT, Axis.X));
		set(5, 2, 0, axis(KBlocks.COPPER_ENCASED_SHAFT, Axis.X));
		set(6, 2, 0, axis(KBlocks.LARGE_STEEL_COGWHEEL, Axis.X));

		motor(10, 1, 0, Direction.EAST, 32);
		set(11, 1, 0, horizontal(KBlocks.OIL_REFINERY, Direction.SOUTH));
		set(12, 1, 0, horizontal(KBlocks.DIESEL_MACHINE, Direction.SOUTH));
		fluid(11, 1, 0, KFluids.CRUDE_OIL.still, 8);
		set(14, 1, 0, horizontal(KBlocks.DIESEL_GENERATOR, Direction.SOUTH));
		fluid(14, 1, 0, KFluids.DIESEL.still, 6);
		set(15, 1, 0, axis(KBlocks.SHAFT, Axis.X));
		int x = 16;
		for (var kind : KFluids.ALL) {
			set(x, 1, 0, KBlocks.STEEL_FLUID_TANK.getDefaultState());
			fluid(x, 1, 0, kind.still, 50);
			x++;
		}

		motor(20, 1, 0, Direction.EAST, 64);
		Block[] kitchen = {KBlocks.CARBONATOR, KBlocks.FLUID_MIXER, KBlocks.CANDY_COOKER, KBlocks.INDUSTRIAL_OVEN, KBlocks.FREEZER};
		for (int i = 0; i < kitchen.length; i++) {
			set(21 + i, 1, 0, horizontal(kitchen[i], Direction.SOUTH));
		}
		put(21, 1, 0, 0, Items.GLASS_BOTTLE, 1);
		((Inventory) world.getBlockEntity(origin.add(21, 1, 0))).setStack(0, PotionContentsComponent.createStack(Items.POTION, Potions.WATER));
		put(22, 1, 0, 0, Items.APPLE, 64);
		put(22, 1, 0, 1, Items.GLASS_BOTTLE, 64);
		put(23, 1, 0, 0, Items.SUGAR, 64);
		put(24, 1, 0, 0, KItems.DOUGH, 64);
		put(25, 1, 0, 0, Items.SNOW_BLOCK, 64);

		for (int i = 0; i < 3; i++) {
			for (int dx = 0; dx < 3; dx++) {
				for (int dz = 0; dz < 3; dz++) {
					set(29 + i * 4 + dx, 0, dz, KFluids.ALL.get(i).block.getDefaultState());
				}
			}
			set(30 + i * 4, 3, -1, KBlocks.STEEL_PLATING.getDefaultState());
			set(30 + i * 4, 3, 0, KFluids.ALL.get(i).block.getDefaultState());
		}
	}

	private static BlockState bend(Block block, Bend bend) {
		return block.getDefaultState().with(CurvedShaftBlock.BEND, bend);
	}

	/** A small diner built from the decorative blocks. */
	private void cafe(ServerWorld w) {
		for (int x = -4; x <= 16; x++) {
			for (int z = -4; z <= 12; z++) {
				set(x, 0, z, (z > 5 ? KBlocks.ASPHALT : KBlocks.CHECKERED_TILES).getDefaultState());
			}
		}
		for (int x = 0; x <= 12; x++) {
			set(x, 1, -2, KBlocks.DARK_FACTORY_BRICKS.getDefaultState());
			set(x, 2, -2, KBlocks.KITCHEN_TILES.getDefaultState());
			set(x, 3, -2, KBlocks.KITCHEN_TILES.getDefaultState());
			set(x, 4, -2, KBlocks.PAINTED_PLATING.get(DyeColor.byIndex(x)).getDefaultState());
			set(x, 5, 1, KBlocks.COPPER_PLATING_SLAB.getDefaultState());
			set(x, 5, 0, KBlocks.COPPER_PLATING.getDefaultState());
			set(x, 5, -1, KBlocks.COPPER_PLATING.getDefaultState());
			connect(x, 1, 4, KBlocks.STEEL_RAILING);
		}
		for (int x : new int[]{0, 12}) {
			for (int y = 1; y < 5; y++) {
				set(x, y, 1, axis2(KBlocks.BRONZE_PILLAR));
			}
			for (int y = 1; y < 5; y++) {
				connect(x, y, 0, KBlocks.FRAMED_BRONZE_GLASS_PANE);
				connect(x, y, -1, KBlocks.INDUSTRIAL_GLASS_PANE);
			}
		}
		for (int x = 3; x <= 9; x += 3) {
			set(x, 4, 0, KBlocks.BRONZE_LANTERN.getDefaultState().with(Properties.HANGING, true));
		}
		motor(1, 1, -1, Direction.EAST, 48);
		set(2, 1, -1, horizontal(KBlocks.FLUID_MIXER, Direction.SOUTH));
		set(3, 1, -1, horizontal(KBlocks.CARBONATOR, Direction.SOUTH));
		set(4, 1, -1, horizontal(KBlocks.INDUSTRIAL_OVEN, Direction.SOUTH));
		set(5, 1, -1, horizontal(KBlocks.CANDY_COOKER, Direction.SOUTH));
		set(6, 1, -1, horizontal(KBlocks.FREEZER, Direction.SOUTH));
		set(7, 1, -1, KBlocks.SODA_CRATE.getDefaultState());
		set(7, 2, -1, KBlocks.SODA_CRATE.getDefaultState());
		set(8, 1, -1, KBlocks.FLOUR_SACK.getDefaultState());
		set(9, 1, -1, KBlocks.JELLY_BLOCK.getDefaultState());
		set(10, 1, -1, KBlocks.SUGAR_BLOCK.getDefaultState());
		for (int y = 1; y < 5; y++) {
			set(11, y, -1, KBlocks.STEEL_LADDER.getDefaultState().with(Properties.HORIZONTAL_FACING, Direction.SOUTH));
		}
		Block[] doors = {KBlocks.STEEL_DOOR, KBlocks.BRONZE_DOOR};
		for (int i = 0; i < 2; i++) {
			int x = i == 0 ? -2 : 14;
			BlockState door = doors[i].getDefaultState().with(Properties.HORIZONTAL_FACING, Direction.SOUTH);
			for (int dx = -1; dx <= 1; dx++) {
				for (int y = 1; y < 4; y++) {
					set(x + dx, y, -2, (i == 0 ? KBlocks.FACTORY_BRICKS : KBlocks.REINFORCED_CONCRETE).getDefaultState());
				}
				set(x + dx, 4, -2, (i == 0 ? KBlocks.FACTORY_BRICK_SLAB : KBlocks.REINFORCED_CONCRETE_SLAB).getDefaultState());
			}
			set(x, 2, -2, Blocks.AIR.getDefaultState());
			set(x, 1, -2, door);
			set(x, 2, -2, door.with(Properties.DOUBLE_BLOCK_HALF, DoubleBlockHalf.UPPER));
		}
		connect(-3, 1, 4, KBlocks.FACTORY_BRICK_WALL);
		connect(-2, 1, 4, KBlocks.FACTORY_BRICK_WALL);
		connect(-1, 1, 4, KBlocks.DARK_FACTORY_BRICK_WALL);
		for (int x = -4; x <= 16; x++) {
			set(x, 0, 5, KBlocks.HAZARD_BLOCK.getDefaultState());
		}
		set(14, 1, 3, KBlocks.HAZARD_STAIRS.getDefaultState());
		set(15, 1, 3, KBlocks.WARNING_LAMP.getDefaultState());
		set(13, 1, 3, KBlocks.BRONZE_TRAPDOOR.getDefaultState().with(Properties.OPEN, true).with(Properties.HORIZONTAL_FACING, Direction.SOUTH));
	}

	private static BlockState axis2(Block block) {
		return block.getDefaultState().with(Properties.AXIS, Axis.Y);
	}

	private void connect(int x, int y, int z, Block block) {
		BlockPos pos = origin.add(x, y, z);
		world.setBlockState(pos, Block.postProcessState(block.getDefaultState(), world, pos));
	}

	private void factory(ServerWorld w) {
		floor(-2, -4, 19, 10);
		// iron from the chest is pressed into sheets, copper and tin are mixed next to it
		set(0, 1, 0, Blocks.CHEST.getDefaultState().with(Properties.HORIZONTAL_FACING, Direction.SOUTH));
		put(0, 1, 0, 0, Items.IRON_INGOT, 64);
		put(0, 1, 0, 1, Items.IRON_INGOT, 64);
		set(1, 1, 0, KBlocks.EXTRACTOR.getDefaultState().with(FacingEntityBlock.FACING, Direction.EAST));
		for (int x = 2; x < 6; x++) {
			set(x, 1, 0, horizontal(KBlocks.CONVEYOR, Direction.EAST));
		}
		motor(3, 1, -1, Direction.SOUTH, 32);
		set(6, 1, 0, KBlocks.DEPOT.getDefaultState());
		set(7, 1, 0, KBlocks.EXTRACTOR.getDefaultState().with(FacingEntityBlock.FACING, Direction.EAST));
		set(8, 1, 0, horizontal(KBlocks.FAST_CONVEYOR, Direction.EAST));
		set(9, 1, 0, horizontal(KBlocks.FAST_CONVEYOR, Direction.EAST));
		motor(8, 1, -1, Direction.SOUTH, 32);
		set(10, 1, 0, KBlocks.ITEM_VAULT.getDefaultState());

		motor(3, 3, 0, Direction.EAST, 64);
		set(4, 3, 0, axis(KBlocks.SHAFT, Axis.X));
		set(5, 3, 0, axis(KBlocks.LARGE_COGWHEEL, Axis.X));
		set(6, 3, 0, horizontal(KBlocks.MECHANICAL_PRESS, Direction.SOUTH));
		for (int x = 7; x < 12; x++) {
			set(x, 3, 0, axis(KBlocks.SHAFT, Axis.X));
		}
		set(12, 3, 0, horizontal(KBlocks.MECHANICAL_MIXER, Direction.SOUTH));
		set(12, 1, 0, KBlocks.BASIN.getDefaultState());
		water(12, 1, 0, 2);
		put(12, 1, 0, 0, KItems.WHEAT_FLOUR, 64);
		set(14, 1, 0, KBlocks.BASIN.getDefaultState());
		put(14, 1, 0, 0, Items.COPPER_INGOT, 3);
		put(14, 1, 0, 1, KItems.TIN_INGOT, 1);
		for (int x = 0; x < 16; x++) {
			set(x, 1, -3, KBlocks.FACTORY_BRICKS.getDefaultState());
			set(x, 2, -3, (x % 4 == 1 ? KBlocks.GEAR_PANEL : KBlocks.STEEL_PLATING).getDefaultState());
			set(x, 3, -3, (x % 4 == 1 ? KBlocks.INDUSTRIAL_LAMP : KBlocks.FRAMED_BRONZE_GLASS).getDefaultState());
			set(x, 4, -3, KBlocks.BRONZE_TILES.getDefaultState());
		}
	}

	private void tools(ServerWorld w) {
		floor(-2, -4, 19, 10);
		Block[] tools = {KBlocks.MECHANICAL_SAW, KBlocks.MECHANICAL_DRILL, KBlocks.MECHANICAL_FAN, KBlocks.BLADE_ROTOR, KBlocks.MECHANICAL_MAGNET,
			KBlocks.MECHANICAL_PLACER, KBlocks.HAND_CRANK};
		for (int i = 0; i < tools.length; i++) {
			set(i * 2, 1, 0, facing(tools[i], Direction.SOUTH));
			motor(i * 2, 1, -1, Direction.SOUTH, 32);
		}
		motor(14, 1, 0, Direction.EAST, 32);
		set(15, 1, 0, horizontal(KBlocks.MECHANICAL_HARVESTER, Direction.SOUTH));
		set(15, 0, 2, Blocks.FARMLAND.getDefaultState());
		set(15, 1, 2, Blocks.WHEAT.getDefaultState().with(CropBlock.AGE, 5));
		set(16, 1, 0, horizontal(KBlocks.AUTO_FISHER, Direction.SOUTH));

		motor(0, 1, 6, Direction.EAST, 32);
		set(1, 1, 6, horizontal(KBlocks.CRUSHER, Direction.SOUTH));
		put(1, 1, 6, 0, Items.RAW_IRON, 64);
		set(2, 1, 6, axis(KBlocks.SHAFT, Axis.X));
		set(3, 1, 6, horizontal(KBlocks.ROLLING_MILL, Direction.SOUTH));
		put(3, 1, 6, 0, KItems.STEEL_INGOT, 64);
		set(4, 1, 6, axis(KBlocks.SHAFT, Axis.X));
		set(5, 1, 6, horizontal(KBlocks.ALLOY_SMELTER, Direction.SOUTH));
		put(5, 1, 6, 0, Items.COPPER_INGOT, 63);
		put(5, 1, 6, 1, KItems.TIN_INGOT, 21);
		set(6, 1, 6, horizontal(KBlocks.EJECTOR, Direction.SOUTH));
		Block[] upright = {KBlocks.MILLSTONE, KBlocks.CENTRIFUGE, KBlocks.WINDING_STATION, KBlocks.SPRINKLER};
		for (int i = 0; i < upright.length; i++) {
			motor(8 + i * 2, 1, 6, Direction.UP, 32);
			set(8 + i * 2, 2, 6, upright[i].getDefaultState());
		}
		put(12, 2, 6, 0, KItems.SPRING, 1);
	}

	// ---- helpers

	private void build(TestSingleplayerContext game, int z, Consumer<ServerWorld> scene) {
		game.getServer().runCommand("tp @a 8 -50 " + z);
		game.getClientWorld().waitForChunksRender();
		game.getServer().runOnServer(server -> {
			world = server.getOverworld();
			origin = new BlockPos(0, GROUND - 1, z);
			scene.accept(world);
		});
	}

	private void floor(int x1, int z1, int x2, int z2) {
		for (int x = x1; x <= x2; x++) {
			for (int z = z1; z <= z2; z++) {
				set(x, 0, z, ((x + z) % 2 == 0 ? Blocks.POLISHED_ANDESITE : Blocks.SMOOTH_STONE).getDefaultState());
			}
		}
	}

	private void set(int x, int y, int z, BlockState state) {
		world.setBlockState(origin.add(x, y, z), state);
	}

	private void motor(int x, int y, int z, Direction facing, int rpm) {
		set(x, y, z, facing(KBlocks.CREATIVE_MOTOR, facing));
		((CreativeMotorEntity) world.getBlockEntity(origin.add(x, y, z))).setSpeedSetting(rpm);
	}

	private void put(int x, int y, int z, int slot, Item item, int count) {
		((Inventory) world.getBlockEntity(origin.add(x, y, z))).setStack(slot, new ItemStack(item, count));
	}

	private void water(int x, int y, int z, int buckets) {
		fluid(x, y, z, Fluids.WATER, buckets);
	}

	private void fluid(int x, int y, int z, Fluid fluid, int buckets) {
		var tank = ((FluidHolder) world.getBlockEntity(origin.add(x, y, z))).tank();
		tank.variant = FluidVariant.of(fluid);
		tank.amount = buckets * FluidConstants.BUCKET;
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

	private void shot(ClientGameTestContext context, TestSingleplayerContext game, int z, Vec3d eye, Vec3d target, String name, int wait) {
		game.getServer().runOnServer(server -> server.getPlayerManager().getPlayerList().forEach(player -> {
			player.getAbilities().flying = true;
			player.setVelocity(0, 0, 0);
			player.sendAbilitiesUpdate();
		}));
		double y = GROUND - 1;
		game.getServer().runCommand(String.format(java.util.Locale.ROOT, "execute as @a run tp @s %.2f %.2f %.2f facing %.2f %.2f %.2f",
			eye.x + 0.5, eye.y + y - 1.62, eye.z + z + 0.5, target.x + 0.5, target.y + y - 1.62, target.z + z + 0.5));
		context.waitTicks(wait);
		game.getClientWorld().waitForChunksRender();
		capture(context, name);
	}

	private static void capture(ClientGameTestContext context, String name) {
		context.takeScreenshot(TestScreenshotOptions.of(name).disableCounterPrefix());
	}
}
