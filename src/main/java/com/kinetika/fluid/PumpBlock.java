package com.kinetika.fluid;

import com.kinetika.block.FacingBlockBase;

/** Moves fluid towards its front. Driven by the gear ring around it. */
public class PumpBlock extends FacingBlockBase {
	public PumpBlock(Settings settings) {
		super(settings, PumpEntity::new, Shafts.COG, Placement.AWAY);
	}
}
