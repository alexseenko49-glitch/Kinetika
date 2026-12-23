package com.kinetika.item;

import com.kinetika.registry.KComponents;
import com.kinetika.registry.KItems;
import net.minecraft.component.type.TooltipDisplayComponent;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.tooltip.TooltipType;
import net.minecraft.text.MutableText;
import net.minecraft.text.Text;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Formatting;
import net.minecraft.util.Hand;
import net.minecraft.world.World;

import java.util.ArrayList;
import java.util.List;
import java.util.function.Consumer;

/** List of up to nine items. Right click adds or removes the item in the other hand, sneaking clears the list. */
public class ItemFilterItem extends Item {
	public static final int MAX_ENTRIES = 9;

	public ItemFilterItem(Settings settings) {
		super(settings);
	}

	/** {@code filter} may be empty (anything goes), a plain item, or an item filter. */
	public static boolean matches(ItemStack filter, ItemStack stack) {
		if (filter.isEmpty()) {
			return true;
		}
		return filter.isOf(KItems.ITEM_FILTER) ? entries(filter).contains(stack.getItem()) : filter.isOf(stack.getItem());
	}

	public static List<Item> entries(ItemStack filter) {
		return filter.getOrDefault(KComponents.FILTER_ITEMS, List.of());
	}

	public static Text describe(ItemStack filter) {
		if (filter.isEmpty()) {
			return Text.translatable("message.kinetika.filter_cleared");
		}
		if (!filter.isOf(KItems.ITEM_FILTER)) {
			return Text.translatable("message.kinetika.filter_set", filter.getName());
		}
		MutableText names = Text.empty();
		for (Item item : entries(filter)) {
			names.append(names.getSiblings().isEmpty() ? "" : ", ").append(item.getName());
		}
		return Text.translatable("message.kinetika.filter_set", names);
	}

	@Override
	public ActionResult use(World world, PlayerEntity user, Hand hand) {
		ItemStack filter = user.getStackInHand(hand);
		ItemStack other = user.getStackInHand(hand == Hand.MAIN_HAND ? Hand.OFF_HAND : Hand.MAIN_HAND);
		if (world.isClient()) {
			return ActionResult.SUCCESS;
		}
		List<Item> items = new ArrayList<>(entries(filter));
		if (user.isSneaking()) {
			items.clear();
		} else if (other.isEmpty() || other.isOf(this)) {
			user.sendMessage(Text.translatable("message.kinetika.filter_hint"), true);
			return ActionResult.SUCCESS;
		} else if (!items.remove(other.getItem()) && items.size() < MAX_ENTRIES) {
			items.add(other.getItem());
		}
		filter.set(KComponents.FILTER_ITEMS, List.copyOf(items));
		user.sendMessage(describe(filter), true);
		return ActionResult.SUCCESS;
	}

	@Override
	public void appendTooltip(ItemStack stack, TooltipContext context, TooltipDisplayComponent display, Consumer<Text> lines, TooltipType type) {
		for (Item item : entries(stack)) {
			lines.accept(Text.literal("• ").append(item.getName()).formatted(Formatting.GRAY));
		}
	}
}
