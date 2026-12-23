package com.kinetika.gametest;

import com.kinetika.block.AxisBlock;
import com.kinetika.block.FacingBlockBase;
import com.kinetika.block.HorizontalBlockBase;
import com.kinetika.fluid.FluidHolder;
import com.kinetika.generator.CreativeMotorEntity;
import com.kinetika.logistics.FacingEntityBlock;
import com.kinetika.registry.KBlocks;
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
import net.minecraft.fluid.Fluids;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.registry.Registries;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.state.property.Properties;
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

			build(game, 0, this::gallery);
			build(game, 40, this::gears);
			build(game, 70, this::power);
			build(game, 100, this::factory);
			build(game, 130, this::tools);

			for (int i = 0; i < 4; i++) {
				shot(context, game, 0, new Vec3d(14, 6.5, i * 8 + 10), new Vec3d(14, 1, i * 8 + 1.5), "gallery_" + (i + 1), i == 0 ? 60 : 15);
			}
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

			context.runOnClient(client -> client.options.hudHidden = false);
			game.getServer().runCommand("give @a kinetika:wrench");
			context.waitTicks(5);
			shot(context, game, 100, new Vec3d(6.5, 3.6, 3.2), new Vec3d(6.5, 3.5, 0.5), "hud", 60);

			game.getServer().runCommand("clear @a");
			game.getServer().runOnServer(server -> {
				var inventory = server.getPlayerManager().getPlayerList().getFirst().getInventory();
				for (int i = 0; i < 36 && i < KItems.ALL.size(); i++) {
					inventory.setStack(i, new ItemStack(KItems.ALL.get(i)));
				}
			});
			context.setScreen(() -> null);
			context.runOnClient(client -> client.setScreen(new CreativeInventoryScreen(client.player, client.player.networkHandler.getEnabledFeatures(), false)));
			context.waitTicks(3);
			context.runOnClient(client -> {
				CreativeInventoryScreen screen = (CreativeInventoryScreen) client.currentScreen;
				screen.setSelectedItemGroup(Registries.ITEM_GROUP.get(Identifier.of("kinetika", "main")));
			});
			for (int page = 0; page < 3; page++) {
				context.waitTicks(3);
				capture(context, "creative_tab_" + (page + 1));
				context.getInput().setCursorPos(context.computeOnClient(c -> c.getWindow().getWidth() / 2.0), context.computeOnClient(c -> c.getWindow().getHeight() / 2.0));
				context.getInput().scroll(-5);
			}
			context.setScreen(() -> null);
			context.waitTicks(5);
		}
	}

	// ---- scenes; coordinates are relative to the scene, y = 1 stands on the floor

	private void gallery(ServerWorld w) {
		floor(-2, -2, 31, 33);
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
		}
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
		var tank = ((FluidHolder) world.getBlockEntity(origin.add(x, y, z))).tank();
		tank.variant = FluidVariant.of(Fluids.WATER);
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
