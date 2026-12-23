package com.kinetika.kinetic;

import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.SyncedBlockEntity;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.BlockEntityType;
import net.minecraft.state.property.Properties;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;

import java.util.List;

public class KineticBlockEntity extends SyncedBlockEntity {
	/** Networks are re-solved this often even when nothing changed; that heals chunk borders and slow drifts. */
	private static final int REFRESH_INTERVAL = 100;
	public static final int OIL_DURATION = 20 * 60 * 5;

	private float speed;
	private float capacity;
	private float load;
	private NetworkStatus status = NetworkStatus.IDLE;
	private int oilTicks;
	private long lastSolved = Long.MIN_VALUE / 2;

	public KineticBlockEntity(BlockPos pos, BlockState state) {
		this(KBlockEntities.KINETIC, pos, state);
	}

	public KineticBlockEntity(BlockEntityType<?> type, BlockPos pos, BlockState state) {
		super(type, pos, state);
	}

	public KineticBlock kineticBlock() {
		return (KineticBlock) getCachedState().getBlock();
	}

	/** Signed RPM about the positive direction of the axis. */
	public final float getSpeed() {
		return speed;
	}

	public final float getCapacity() {
		return capacity;
	}

	public final float getLoad() {
		return load;
	}

	public final NetworkStatus getStatus() {
		return status;
	}

	public final boolean isTurning() {
		return speed != 0;
	}

	/** Work done per tick, 1.0 at 64 RPM; doubled while oiled. */
	public final float workRate() {
		return Math.abs(speed) / 64f * (oilTicks > 0 ? 2 : 1);
	}

	public boolean isOiled() {
		return oilTicks > 0;
	}

	public boolean applyOil() {
		if (oilTicks > OIL_DURATION - 100 || getStressImpact() <= 0) {
			return false;
		}
		oilTicks = OIL_DURATION;
		sync();
		return true;
	}

	// ---- network contract ----

	/** Speed this block produces on its own, 0 if it isn't a running generator. */
	public float getGeneratedSpeed() {
		return 0;
	}

	public float getCapacityPerRpm() {
		return kineticBlock().capacityPerRpm;
	}

	public float getStressImpact() {
		return kineticBlock().stressImpact;
	}

	public boolean hasReserveEnergy() {
		return false;
	}

	final void applyNetwork(float newSpeed, float newCapacity, float newLoad, NetworkStatus newStatus) {
		lastSolved = world.getTime();
		boolean speedChanged = newSpeed != speed;
		if (speedChanged || newCapacity != capacity || newLoad != load || newStatus != status) {
			speed = newSpeed;
			capacity = newCapacity;
			load = newLoad;
			status = newStatus;
			sync();
			if (speedChanged) {
				onSpeedChanged();
			}
		}
	}

	protected void onSpeedChanged() {
		world.updateComparators(pos, getCachedState().getBlock());
	}

	public final void markNetworkDirty() {
		if (world != null) {
			KineticSolver.markDirty(world, pos);
		}
	}

	// ---- ticking ----

	@Override
	public final void tick() {
		if (world.isClient()) {
			clientTick();
		} else {
			if (world.getTime() - lastSolved >= REFRESH_INTERVAL) {
				lastSolved = world.getTime();
				markNetworkDirty();
			}
			if (oilTicks > 0 && speed != 0 && --oilTicks == 0) {
				sync();
			}
			serverTick((net.minecraft.server.world.ServerWorld) world);
		}
		super.tick();
	}

	protected void serverTick(net.minecraft.server.world.ServerWorld world) {
	}

	protected void clientTick() {
	}

	protected final void setLit(boolean lit) {
		BlockState state = getCachedState();
		if (state.contains(Properties.LIT) && state.get(Properties.LIT) != lit) {
			world.setBlockState(pos, state.with(Properties.LIT, lit));
		}
	}

	// ---- data ----

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		speed = view.getFloat("Speed", 0);
		capacity = view.getFloat("Capacity", 0);
		load = view.getFloat("Load", 0);
		status = NetworkStatus.byOrdinal(view.getInt("Status", 0));
		oilTicks = view.getInt("Oil", 0);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		view.putFloat("Speed", speed);
		view.putFloat("Capacity", capacity);
		view.putFloat("Load", load);
		view.putInt("Status", status.ordinal());
		view.putInt("Oil", oilTicks);
	}

	/** Lines for the wrench overlay. */
	public void addHudLines(List<Text> lines) {
		lines.add(Text.translatable(status.translationKey()).formatted(status.color));
		lines.add(Text.translatable("hud.kinetika.speed", number(Math.abs(speed))).formatted(Formatting.GRAY));
		lines.add(Text.translatable("hud.kinetika.stress", number(load), number(capacity)).formatted(Formatting.GRAY));
		if (getCapacityPerRpm() > 0) {
			lines.add(Text.translatable("hud.kinetika.generates", number(getCapacityPerRpm() * Math.abs(getGeneratedSpeed()))).formatted(Formatting.AQUA));
		} else if (getStressImpact() > 0) {
			lines.add(Text.translatable("hud.kinetika.uses", number(getStressImpact() * Math.abs(speed))).formatted(Formatting.YELLOW));
		}
		if (oilTicks > 0) {
			lines.add(Text.translatable("hud.kinetika.oiled").formatted(Formatting.GOLD));
		}
	}

	public static String number(float value) {
		return value == Math.round(value) ? Integer.toString(Math.round(value)) : String.format(java.util.Locale.ROOT, "%.1f", value);
	}
}
