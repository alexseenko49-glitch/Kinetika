package com.kinetika.client;

import com.kinetika.chemistry.Element;
import com.kinetika.Kinetika;
import com.kinetika.kinetic.KineticBlock;
import com.kinetika.kinetic.KineticBlockEntity;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.resource.language.I18n;
import net.minecraft.item.BlockItem;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.tooltip.TooltipType;
import net.minecraft.registry.Registries;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.Identifier;

import java.util.List;

/** Shift tooltips: what a block does, or how a part is made. Texts live in the language files. */
public final class Tooltips {
	private Tooltips() {
	}

	public static Text category(Element e) {
		return Text.translatable("chemistry.kinetika.category." + e.category());
	}

	private static void describe(Element e, List<Text> lines) {
		lines.add(1, Text.literal(e.number() + " · " + e.symbol() + " · " + e.mass()).withColor(e.color()));
		lines.add(2, category(e).copy().append(", ").append(Text.translatable("chemistry.kinetika.state." + e.state())).formatted(Formatting.GRAY));
		if (e.radioactive()) {
			lines.add(3, Text.translatable("chemistry.kinetika.radioactive").formatted(Formatting.GREEN));
		}
	}

	public static void append(ItemStack stack, Item.TooltipContext context, TooltipType type, List<Text> lines) {
		Identifier id = Registries.ITEM.getId(stack.getItem());
		if (!id.getNamespace().equals(Kinetika.MOD_ID)) {
			return;
		}
		String key = "tooltip.kinetika." + id.getPath();
		if (id.getPath().startsWith("element_")) {
			Element.ALL.stream().filter(e -> e.itemName().equals(id.getPath())).findFirst().ifPresent(e -> describe(e, lines));
			return;
		}
		KineticBlock kinetic = stack.getItem() instanceof BlockItem item && item.getBlock() instanceof KineticBlock block ? block : null;
		boolean stats = kinetic != null && (kinetic.stressImpact > 0 || kinetic.capacityPerRpm > 0);
		if (!I18n.hasTranslation(key) && !stats) {
			return;
		}
		if (!MinecraftClient.getInstance().isShiftPressed()) {
			lines.add(1, Text.translatable("tooltip.kinetika.hold_shift").formatted(Formatting.DARK_GRAY));
			return;
		}
		int at = 1;
		if (I18n.hasTranslation(key)) {
			for (String line : I18n.translate(key).split("\n")) {
				lines.add(at++, Text.literal(line).formatted(Formatting.GRAY));
			}
		}
		if (stats) {
			boolean generator = kinetic.capacityPerRpm > 0;
			lines.add(at, Text.translatable(generator ? "tooltip.kinetika.capacity" : "tooltip.kinetika.impact",
				KineticBlockEntity.number(generator ? kinetic.capacityPerRpm : kinetic.stressImpact)).formatted(generator ? Formatting.AQUA : Formatting.YELLOW));
		}
	}
}
