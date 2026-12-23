package com.kinetika.util;

import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;

/** Block entity that reacts to a right click with or without an item. */
public interface UsableBlockEntity {
	/** Quick client-side guess that keeps blocks from being placed against the machine. */
	boolean accepts(ItemStack stack);

	/** Server side: use {@code stack} (it may be shrunk). */
	boolean useWith(PlayerEntity player, ItemStack stack);

	/** Server side: clicked with an empty hand. */
	boolean takeOut(PlayerEntity player);
}
