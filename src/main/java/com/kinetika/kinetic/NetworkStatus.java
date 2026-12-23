package com.kinetika.kinetic;

import net.minecraft.util.Formatting;

public enum NetworkStatus {
	IDLE(Formatting.GRAY),
	OK(Formatting.GREEN),
	/** Overloaded, but flywheels are still feeding stored energy into the network. */
	RESERVE(Formatting.GOLD),
	OVERSTRESSED(Formatting.RED),
	JAMMED(Formatting.RED);

	public final Formatting color;

	NetworkStatus(Formatting color) {
		this.color = color;
	}

	public String translationKey() {
		return "hud.kinetika.status." + name().toLowerCase(java.util.Locale.ROOT);
	}

	public static NetworkStatus byOrdinal(int i) {
		return i >= 0 && i < values().length ? values()[i] : IDLE;
	}
}
