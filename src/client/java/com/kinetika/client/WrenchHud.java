package com.kinetika.client;

import com.kinetika.Kinetika;
import com.kinetika.fluid.FluidHolder;
import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.machine.InventoryMachineEntity;
import com.kinetika.registry.KItems;
import com.kinetika.util.MachineInventory;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.render.RenderTickCounter;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;
import net.minecraft.util.hit.BlockHitResult;

import java.util.ArrayList;
import java.util.List;

/** Readings of the block under the crosshair while a wrench is in hand. */
public final class WrenchHud {
	public static final Identifier ID = Kinetika.id("wrench_hud");

	private WrenchHud() {
	}

	public static void render(DrawContext context, RenderTickCounter tickCounter) {
		MinecraftClient client = MinecraftClient.getInstance();
		PlayerEntity player = client.player;
		if (player == null || client.world == null || client.options.hudHidden || client.currentScreen != null
			|| !(player.getMainHandStack().isOf(KItems.WRENCH) || player.getOffHandStack().isOf(KItems.WRENCH))
			|| !(client.crosshairTarget instanceof BlockHitResult hit)) {
			return;
		}
		BlockEntity be = client.world.getBlockEntity(hit.getBlockPos());
		List<Text> lines = new ArrayList<>();
		if (be instanceof KineticBlockEntity kinetic) {
			kinetic.addHudLines(lines);
		} else if (be instanceof MachineInventory || be instanceof FluidHolder) {
			if (be instanceof FluidHolder holder) {
				lines.add(holder.tank().describe());
			}
			if (be instanceof MachineInventory inventory) {
				InventoryMachineEntity.addStacks(lines, inventory.stacks());
			}
		} else {
			return;
		}
		Text title = be.getCachedState().getBlock().getName();
		int width = client.textRenderer.getWidth(title);
		for (Text line : lines) {
			width = Math.max(width, client.textRenderer.getWidth(line));
		}
		int x = context.getScaledWindowWidth() / 2 + 14;
		int y = context.getScaledWindowHeight() / 2 + 8;
		int height = 14 + lines.size() * 10;
		context.fill(x - 4, y - 4, x + width + 4, y + height, 0xC0181410);
		context.drawStrokedRectangle(x - 5, y - 5, width + 10, height + 6, 0xFFB87A33);
		context.drawTextWithShadow(client.textRenderer, title, x, y, 0xFFFFD27F);
		for (int i = 0; i < lines.size(); i++) {
			context.drawTextWithShadow(client.textRenderer, lines.get(i), x, y + 12 + i * 10, 0xFFFFFFFF);
		}
	}
}
