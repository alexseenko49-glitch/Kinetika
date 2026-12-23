package com.kinetika.item;

import com.kinetika.Kinetika;
import com.kinetika.registry.KItems;
import com.mojang.serialization.Codec;
import net.fabricmc.fabric.api.attachment.v1.AttachmentRegistry;
import net.fabricmc.fabric.api.attachment.v1.AttachmentType;
import net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Hand;
import net.minecraft.world.World;

/** Opens the illustrated handbook. Every player gets one on the first join. */
public class BlueprintGuideItem extends Item {
	private static final AttachmentType<Boolean> RECEIVED = AttachmentRegistry.create(Kinetika.id("received_guide"),
		builder -> builder.persistent(Codec.BOOL).copyOnDeath());
	/** Set by the client; the server has no screens. */
	public static Runnable openScreen = () -> {
	};

	public BlueprintGuideItem(Settings settings) {
		super(settings);
	}

	public static void registerEvents() {
		ServerPlayConnectionEvents.JOIN.register((handler, sender, server) -> giveOnce(handler.getPlayer()));
	}

	public static boolean giveOnce(PlayerEntity player) {
		if (player.hasAttached(RECEIVED)) {
			return false;
		}
		player.setAttached(RECEIVED, true);
		player.getInventory().offerOrDrop(new ItemStack(KItems.BLUEPRINT_GUIDE));
		return true;
	}

	@Override
	public ActionResult use(World world, PlayerEntity user, Hand hand) {
		if (world.isClient()) {
			openScreen.run();
		}
		return ActionResult.SUCCESS;
	}
}
