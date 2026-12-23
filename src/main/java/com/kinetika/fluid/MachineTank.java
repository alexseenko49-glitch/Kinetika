package com.kinetika.fluid;

import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariant;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidVariantAttributes;
import net.fabricmc.fabric.api.transfer.v1.storage.base.SingleVariantStorage;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.MutableText;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;

import java.util.function.Predicate;

public class MachineTank extends SingleVariantStorage<FluidVariant> {
	private final long capacity;
	private final Runnable onChange;
	private final Predicate<FluidVariant> allowed;

	public MachineTank(int buckets, Runnable onChange, Predicate<FluidVariant> allowed) {
		this.capacity = buckets * FluidConstants.BUCKET;
		this.onChange = onChange;
		this.allowed = allowed;
	}

	@Override
	protected FluidVariant getBlankVariant() {
		return FluidVariant.blank();
	}

	@Override
	protected long getCapacity(FluidVariant variant) {
		return capacity;
	}

	@Override
	protected boolean canInsert(FluidVariant variant) {
		return allowed.test(variant);
	}

	@Override
	protected void onFinalCommit() {
		onChange.run();
	}

	public float fill() {
		return (float) amount / capacity;
	}

	/** The machine itself uses up fluid; no transaction needed. */
	public void drainInternal(long used) {
		if (used <= 0) {
			return;
		}
		long before = amount * 32 / capacity;
		amount = Math.max(0, amount - used);
		if (amount == 0) {
			variant = FluidVariant.blank();
		}
		if (amount == 0 || amount * 32 / capacity != before) {
			onChange.run(); // clients only need to see visible steps
		}
	}

	/** The machine itself makes fluid. */
	public void fillInternal(FluidVariant made, long added) {
		long before = amount * 32 / capacity;
		variant = made;
		amount = Math.min(capacity, amount + added);
		if (before != amount * 32 / capacity) {
			onChange.run();
		}
	}

	public long getCapacity() {
		return capacity;
	}

	public void read(ReadView view) {
		variant = view.read("Fluid", FluidVariant.CODEC).orElse(FluidVariant.blank());
		amount = view.getLong("FluidAmount", 0);
	}

	public void write(WriteView view) {
		view.put("Fluid", FluidVariant.CODEC, variant);
		view.putLong("FluidAmount", amount);
	}

	public Text describe() {
		MutableText name = amount == 0 ? Text.translatable("hud.kinetika.empty") : FluidVariantAttributes.getName(variant).copy();
		return name.append(Text.literal(": " + amount * 1000 / FluidConstants.BUCKET + " / " + capacity * 1000 / FluidConstants.BUCKET + " mB"))
			.formatted(amount == 0 ? Formatting.RED : Formatting.BLUE);
	}
}
