package com.kinetika.machine;

import com.kinetika.kinetic.KineticBlockEntity;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.UsableBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;

/** Plays old melodies in the note block voice of the block below; the speed of the shaft is the tempo. */
public class MusicBoxEntity extends KineticBlockEntity implements UsableBlockEntity {
	private record Tune(String name, int... notes) {
	}

	/** Pairs of note block pitch (0 to 24, -1 rests) and length in eighths. All melodies are in the public domain. */
	private static final Tune[] TUNES = {
		new Tune("ode", 10, 2, 10, 2, 11, 2, 13, 2, 13, 2, 11, 2, 10, 2, 8, 2, 6, 2, 6, 2, 8, 2, 10, 2, 10, 3, 8, 1, 8, 4,
			10, 2, 10, 2, 11, 2, 13, 2, 13, 2, 11, 2, 10, 2, 8, 2, 6, 2, 6, 2, 8, 2, 10, 2, 8, 3, 6, 1, 6, 4),
		new Tune("elise", 22, 1, 21, 1, 22, 1, 21, 1, 22, 1, 17, 1, 20, 1, 18, 1, 15, 3, 6, 1, 10, 1, 15, 1, 17, 3, 10, 1, 14, 1, 17, 1, 18, 3, 10, 1,
			22, 1, 21, 1, 22, 1, 21, 1, 22, 1, 17, 1, 20, 1, 18, 1, 15, 3, 6, 1, 10, 1, 15, 1, 17, 3, 10, 1, 18, 1, 17, 1, 15, 4),
		new Tune("korobeiniki", 22, 2, 17, 1, 18, 1, 20, 2, 18, 1, 17, 1, 15, 2, 15, 1, 18, 1, 22, 2, 20, 1, 18, 1, 17, 3, 18, 1, 20, 2, 22, 2, 18, 2, 15, 2, 15, 4,
			-1, 1, 20, 2, 23, 1, 24, 2, 23, 1, 22, 1, 22, 3, 18, 1, 22, 2, 20, 1, 18, 1, 17, 2, 17, 1, 18, 1, 20, 2, 22, 2, 18, 2, 15, 2, 15, 4),
		new Tune("bells", 10, 2, 10, 2, 10, 4, 10, 2, 10, 2, 10, 4, 10, 2, 13, 2, 6, 3, 8, 1, 10, 8,
			11, 2, 11, 2, 11, 3, 11, 1, 11, 2, 10, 2, 10, 2, 10, 1, 10, 1, 13, 2, 13, 2, 11, 2, 8, 2, 6, 8),
		new Tune("star", 6, 2, 6, 2, 13, 2, 13, 2, 15, 2, 15, 2, 13, 4, 11, 2, 11, 2, 10, 2, 10, 2, 8, 2, 8, 2, 6, 4,
			13, 2, 13, 2, 11, 2, 11, 2, 10, 2, 10, 2, 8, 4, 13, 2, 13, 2, 11, 2, 11, 2, 10, 2, 10, 2, 8, 4)
	};
	private int tune;
	private int next;
	private float wait;

	public MusicBoxEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.MUSIC_BOX, pos, state);
	}

	@Override
	protected void serverTick(ServerWorld world) {
		boolean playing = isTurning() && !world.isReceivingRedstonePower(pos);
		setLit(playing);
		if (!playing || (wait -= Math.clamp(workRate(), 0.25f, 3)) > 0) {
			return;
		}
		int[] notes = TUNES[tune].notes;
		if (next >= notes.length) {
			next = 0;
			wait = 40;
			return;
		}
		int pitch = notes[next];
		wait += notes[next + 1] * 4;
		next += 2;
		if (pitch >= 0) {
			var voice = world.getBlockState(pos.down()).getInstrument();
			if (!voice.canBePitched()) {
				voice = net.minecraft.block.enums.NoteBlockInstrument.HARP;
			}
			world.playSound(null, pos, voice.getSound().value(), SoundCategory.RECORDS, 1.5f, (float) Math.pow(2, (pitch - 12) / 12.0));
			world.spawnParticles(ParticleTypes.NOTE, pos.getX() + 0.5, pos.getY() + 1.2, pos.getZ() + 0.5, 0, pitch / 24.0, 0, 0, 1);
		}
	}

	private Text title() {
		return Text.translatable("hud.kinetika.tune", Text.translatable("tune.kinetika." + TUNES[tune].name)).formatted(Formatting.LIGHT_PURPLE);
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
		tune = (tune + 1) % TUNES.length;
		next = 0;
		wait = 10;
		player.sendMessage(title(), true);
		sync();
		return true;
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		tune = Math.floorMod(view.getInt("Tune", 0), TUNES.length);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putInt("Tune", tune);
	}

	@Override
	public void addHudLines(List<Text> lines) {
		super.addHudLines(lines);
		lines.add(title());
	}
}
