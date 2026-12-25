package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.UsableBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.entity.ExperienceOrbEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.storage.NbtWriteView;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.ErrorReporter;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Vec3d;

import java.util.List;

/** Draws in experience orbs and keeps the points: an empty hand takes them out, a glass bottle fills up. */
public class XpCollectorEntity extends KineticBlockEntity implements UsableBlockEntity {
	private static final int BOTTLE = 9;
	private static final int MAX = 100_000;
	private int points;

	public XpCollectorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.XP_COLLECTOR, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		setLit(isTurning());
		if (!isTurning() || points >= MAX) {
			return;
		}
		double radius = Math.clamp(Math.abs(getSpeed()) / 10, 4, 16);
		Vec3d centre = Vec3d.ofCenter(pos);
		for (ExperienceOrbEntity orb : world.getEntitiesByClass(ExperienceOrbEntity.class, new Box(pos).expand(radius), e -> true)) {
			Vec3d way = centre.subtract(orb.getEntityPos());
			if (way.length() < 1.3) {
				points = Math.min(MAX, points + worth(orb));
				orb.discard();
				world.playSound(null, pos, SoundEvents.ENTITY_EXPERIENCE_ORB_PICKUP, SoundCategory.BLOCKS, 0.1f, 0.7f);
				sync();
			} else {
				orb.setVelocity(orb.getVelocity().multiply(0.8).add(way.normalize().multiply(0.12)));
				orb.velocityDirty = true;
			}
		}
	}

	/** Equal orbs merge into one that counts several times; the number is only visible in its saved data. */
	private static int worth(ExperienceOrbEntity orb) {
		NbtWriteView view = NbtWriteView.create(ErrorReporter.EMPTY, orb.getRegistryManager());
		orb.writeData(view);
		return orb.getValue() * Math.max(1, view.getNbt().getInt("Count", 1));
	}

	@Override
	public boolean accepts(ItemStack stack) {
		return stack.isOf(Items.GLASS_BOTTLE);
	}

	@Override
	public boolean useWith(PlayerEntity player, ItemStack stack) {
		if (!stack.isOf(Items.GLASS_BOTTLE) || points < BOTTLE) {
			return false;
		}
		points -= BOTTLE;
		stack.decrement(1);
		player.getInventory().offerOrDrop(new ItemStack(Items.EXPERIENCE_BOTTLE));
		world.playSound(null, pos, SoundEvents.ITEM_BOTTLE_FILL, SoundCategory.BLOCKS, 0.7f, 1.2f);
		sync();
		return true;
	}

	@Override
	public boolean takeOut(PlayerEntity player) {
		if (points == 0) {
			return false;
		}
		player.addExperience(points);
		points = 0;
		world.playSound(null, pos, SoundEvents.ENTITY_PLAYER_LEVELUP, SoundCategory.BLOCKS, 0.4f, 1.2f);
		sync();
		return true;
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		points = view.getInt("Points", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putInt("Points", points);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(Text.translatable("hud.kinetika.points", points).formatted(Formatting.GREEN));
	}
}
