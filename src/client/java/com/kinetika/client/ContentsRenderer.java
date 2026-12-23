package com.kinetika.client;

import com.kinetika.fluid.FluidHolder;
import com.kinetika.fluid.MachineTank;
import com.kinetika.fluid.TankEntity;
import com.kinetika.logistics.BasinEntity;
import com.kinetika.util.MachineInventory;
import com.kinetika.util.SyncedBlockEntity;
import net.fabricmc.fabric.api.transfer.v1.client.fluid.FluidVariantRendering;
import net.minecraft.client.item.ItemModelManager;
import net.minecraft.client.render.OverlayTexture;
import net.minecraft.client.render.TexturedRenderLayers;
import net.minecraft.client.render.VertexConsumer;
import net.minecraft.client.render.block.entity.BlockEntityRenderer;
import net.minecraft.client.render.block.entity.BlockEntityRendererFactory;
import net.minecraft.client.render.block.entity.state.BlockEntityRenderState;
import net.minecraft.client.render.command.ModelCommandRenderer;
import net.minecraft.client.render.command.OrderedRenderCommandQueue;
import net.minecraft.client.render.item.ItemRenderState;
import net.minecraft.client.render.state.CameraRenderState;
import net.minecraft.client.texture.Sprite;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.item.ItemDisplayContext;
import net.minecraft.item.ItemStack;
import net.minecraft.util.math.RotationAxis;
import net.minecraft.util.math.Vec3d;

import java.util.ArrayList;
import java.util.List;

/** Shows the items lying on depots and in basins, and the fluid in basins and tanks. */
public class ContentsRenderer<T extends SyncedBlockEntity> implements BlockEntityRenderer<T, ContentsRenderer.State> {
	public static class State extends BlockEntityRenderState {
		private final List<ItemRenderState> items = new ArrayList<>();
		private float itemHeight;
		private boolean spread;
		private Sprite fluid;
		private int fluidColor;
		private float fluidBottom;
		private float fluidTop;
		private float inset;
	}

	private final ItemModelManager itemModels;

	public ContentsRenderer(BlockEntityRendererFactory.Context context) {
		itemModels = context.itemModelManager();
	}

	@Override
	public State createRenderState() {
		return new State();
	}

	@Override
	public void updateRenderState(T be, State state, float tickProgress, Vec3d camera, ModelCommandRenderer.CrumblingOverlayCommand crumbling) {
		BlockEntityRenderer.super.updateRenderState(be, state, tickProgress, camera, crumbling);
		state.items.clear();
		state.fluid = null;
		boolean basin = be instanceof BasinEntity;
		if (be instanceof FluidHolder holder && holder.tank().amount > 0) {
			MachineTank tank = holder.tank();
			state.fluid = FluidVariantRendering.getSprite(tank.variant);
			state.fluidColor = FluidVariantRendering.getColor(tank.variant, be.getWorld(), be.getPos()) | 0xFF000000;
			boolean joined = be instanceof TankEntity && be.getWorld().getBlockEntity(be.getPos().down()) instanceof TankEntity;
			state.fluidBottom = basin ? 0.13f : joined ? 0 : 0.03f;
			state.fluidTop = state.fluidBottom + ((basin ? 0.8f : 0.985f) - state.fluidBottom) * tank.fill();
			state.inset = basin ? 0.126f : 0.03f;
		}
		if (be instanceof MachineInventory inventory) {
			state.spread = basin;
			state.itemHeight = basin ? Math.max(0.17f, state.fluid == null ? 0 : state.fluidTop) : 0.83f;
			for (ItemStack stack : inventory.stacks()) {
				if (!stack.isEmpty() && state.items.size() < 9) {
					ItemRenderState item = new ItemRenderState();
					itemModels.clearAndUpdate(item, stack, ItemDisplayContext.FIXED, be.getWorld(), null, state.items.size());
					state.items.add(item);
				}
			}
		}
	}

	@Override
	public void render(State state, MatrixStack matrices, OrderedRenderCommandQueue queue, CameraRenderState camera) {
		for (int i = 0; i < state.items.size(); i++) {
			matrices.push();
			matrices.translate(0.5f, state.itemHeight + 0.002f * i, 0.5f);
			if (state.spread || i > 0) {
				double angle = i * 2.4; // golden angle keeps any number of items apart
				double radius = state.items.size() == 1 ? 0 : 0.2;
				matrices.translate(Math.cos(angle) * radius, 0, Math.sin(angle) * radius);
			}
			matrices.multiply(RotationAxis.POSITIVE_Y.rotationDegrees(i * 70));
			matrices.multiply(RotationAxis.POSITIVE_X.rotationDegrees(90));
			float scale = state.spread ? 0.35f : 0.5f;
			matrices.scale(scale, scale, scale);
			state.items.get(i).render(matrices, queue, state.lightmapCoordinates, OverlayTexture.DEFAULT_UV, 0);
			matrices.pop();
		}
		if (state.fluid != null) {
			queue.submitCustom(matrices, TexturedRenderLayers.getBlockTranslucentCull(), (entry, vertices) -> box(state, entry, vertices));
		}
	}

	private static void box(State s, MatrixStack.Entry entry, VertexConsumer out) {
		float a = s.inset, b = 1 - s.inset, y0 = s.fluidBottom, y1 = s.fluidTop;
		quad(s, entry, out, 0, 1, 0, a, y1, a, a, y1, b, b, y1, b, b, y1, a, b - a);
		if (a > 0.1f) {
			return; // a basin only shows the surface
		}
		quad(s, entry, out, 0, -1, 0, a, y0, b, a, y0, a, b, y0, a, b, y0, b, b - a);
		quad(s, entry, out, 0, 0, -1, b, y1, a, b, y0, a, a, y0, a, a, y1, a, y1 - y0);
		quad(s, entry, out, 0, 0, 1, a, y1, b, a, y0, b, b, y0, b, b, y1, b, y1 - y0);
		quad(s, entry, out, -1, 0, 0, a, y1, a, a, y0, a, a, y0, b, a, y1, b, y1 - y0);
		quad(s, entry, out, 1, 0, 0, b, y1, b, b, y0, b, b, y0, a, b, y1, a, y1 - y0);
	}

	private static void quad(State s, MatrixStack.Entry entry, VertexConsumer out, float nx, float ny, float nz,
		float x0, float y0, float z0, float x1, float y1, float z1, float x2, float y2, float z2, float x3, float y3, float z3, float height) {
		float u0 = s.fluid.getMinU(), u1 = s.fluid.getMaxU(), v0 = s.fluid.getMinV(), v1 = s.fluid.getFrameV(Math.min(1, height));
		vertex(s, entry, out, x0, y0, z0, u0, v0, nx, ny, nz);
		vertex(s, entry, out, x1, y1, z1, u0, v1, nx, ny, nz);
		vertex(s, entry, out, x2, y2, z2, u1, v1, nx, ny, nz);
		vertex(s, entry, out, x3, y3, z3, u1, v0, nx, ny, nz);
	}

	private static void vertex(State s, MatrixStack.Entry entry, VertexConsumer out, float x, float y, float z, float u, float v, float nx, float ny, float nz) {
		out.vertex(entry, x, y, z).color(s.fluidColor).texture(u, v).overlay(OverlayTexture.DEFAULT_UV).light(s.lightmapCoordinates).normal(entry, nx, ny, nz);
	}
}
