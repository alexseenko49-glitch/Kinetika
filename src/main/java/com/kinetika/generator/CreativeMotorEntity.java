package com.kinetika.generator;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.UsableBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.text.Text;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;

/** Practically endless power. Click to change the speed, sneak-click to reverse. */
public class CreativeMotorEntity extends GeneratorEntity implements UsableBlockEntity {
	private int setting = 64;

	public CreativeMotorEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.CREATIVE_MOTOR, pos, state);
	}

	public void setSpeedSetting(int rpm) {
		setting = rpm;
		markDirty();
	}

	@Override
	protected void serverTick(ServerWorld world) {
		generate(setting);
	}

	@Override
	public boolean accepts(ItemStack stack) {
		return false;
	}

	@Override
	public boolean useWith(PlayerEntity player, ItemStack stack) {
		return false;
	}

	@Override
	public boolean takeOut(PlayerEntity player) {
		int magnitude = Math.abs(setting);
		setSpeedSetting(player.isSneaking() ? -setting : Integer.signum(setting) * (magnitude >= 256 ? 16 : magnitude * 2));
		player.sendMessage(Text.translatable("hud.kinetika.speed", setting), true);
		return true;
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		setting = view.getInt("Setting", 64);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putInt("Setting", setting);
	}
}
