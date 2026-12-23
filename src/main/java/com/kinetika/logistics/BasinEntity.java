package com.kinetika.logistics;

import com.kinetika.fluid.FluidHolder;
import com.kinetika.fluid.MachineTank;
import com.kinetika.recipe.MachineRecipe;
import com.kinetika.recipe.MachineType;
import com.kinetika.registry.KBlockEntities;
import com.kinetika.util.MachineInventory;
import net.fabricmc.fabric.api.transfer.v1.fluid.FluidConstants;
import net.minecraft.block.BlockState;
import net.minecraft.entity.ItemEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.storage.ReadView;
import net.minecraft.storage.WriteView;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;

import java.util.Optional;

/** Bowl for the mixer: nine ingredient slots, four result slots and four buckets of fluid. */
public class BasinEntity extends DepotEntity implements FluidHolder {
	private final MachineTank tank = new MachineTank(4, this::sync, v -> true);

	public BasinEntity(BlockPos pos, BlockState state) {
		super(KBlockEntities.BASIN, pos, state, 9, 4);
	}

	@Override
	public MachineTank tank() {
		return tank;
	}

	@Override
	public void tick() {
		if (world instanceof ServerWorld && world.getTime() % 5 == 0) {
			// things thrown into the bowl
			for (ItemEntity entity : world.getEntitiesByClass(ItemEntity.class, new Box(pos).contract(0.1, 0, 0.1), e -> e.getY() < pos.getY() + 0.9)) {
				ItemStack rest = MachineInventory.mergeInto(stacks(), 0, inputSlots(), entity.getStack().copy());
				if (rest.getCount() != entity.getStack().getCount()) {
					inventoryChanged();
					if (rest.isEmpty()) {
						entity.discard();
					} else {
						entity.setStack(rest);
					}
				}
			}
		}
		super.tick();
	}

	public Optional<MachineRecipe> findMix(ServerWorld world) {
		var contents = new MachineRecipe.Contents(inputs(), tank.variant.getFluid(), (int) (tank.amount * 1000 / FluidConstants.BUCKET));
		return MachineRecipe.find(world, MachineType.MIXING, contents).filter(r -> outputsFit(r.maxOutputs()));
	}

	public void finishMix(ServerWorld world) {
		findMix(world).ifPresent(recipe -> {
			recipe.consume(inputs());
			tank.drainInternal(recipe.fluidAmount() * FluidConstants.BUCKET / 1000);
			addOutputs(recipe.roll(world.getRandom()));
		});
	}

	@Override
	protected void readData(ReadView view) {
		super.readData(view);
		tank.read(view);
	}

	@Override
	protected void writeData(WriteView view) {
		super.writeData(view);
		tank.write(view);
	}
}
