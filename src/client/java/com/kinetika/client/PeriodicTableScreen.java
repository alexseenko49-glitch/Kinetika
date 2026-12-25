package com.kinetika.client;

import com.kinetika.chemistry.Element;
import net.minecraft.client.gui.Click;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.input.KeyInput;
import net.minecraft.item.ItemStack;
import net.minecraft.text.Text;

import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

/** All 118 elements in their places. Elements in the player's inventory are framed; a click opens the page of the guide. */
public class PeriodicTableScreen extends Screen {
	private static final int PAPER = 0xF2101C34, BORDER = 0xFFBFD8FF, TEXT = 0xFFFFFFFF, SOFT = 0xFFA9C4EC, OWNED = 0xFFFFE070;
	private static final Map<String, Integer> COLORS = Map.ofEntries(
		Map.entry("nonmetal", 0xFF2E7D4F), Map.entry("noble", 0xFF6B4BB0), Map.entry("alkali", 0xFFB04438), Map.entry("alkaline", 0xFFB4742C),
		Map.entry("transition", 0xFF3A66A6), Map.entry("post", 0xFF4F7A86), Map.entry("metalloid", 0xFF7C7A34), Map.entry("halogen", 0xFF25888A),
		Map.entry("lanthanide", 0xFF9A4A80), Map.entry("actinide", 0xFF87405A), Map.entry("unknown", 0xFF565C6C));

	private int cell, left, top;

	public PeriodicTableScreen() {
		super(Text.translatable("block.kinetika.periodic_table"));
	}

	@Override
	protected void init() {
		cell = Math.clamp(Math.min((width - 16) / 18, (height - 34) / 10), 12, 30);
		left = (width - 18 * cell) / 2;
		top = (height - (9 * cell + cell / 2 + 14)) / 2 + 14;
	}

	@Override
	public boolean shouldPause() {
		return false;
	}

	private int x(Element e) {
		return left + (e.column() - 1) * cell;
	}

	private int y(Element e) {
		return top + (e.row() - 1) * cell + (e.row() > 7 ? cell / 2 : 0);
	}

	private Element at(double mx, double my) {
		for (Element e : Element.ALL) {
			if (mx >= x(e) && mx < x(e) + cell && my >= y(e) && my < y(e) + cell) {
				return e;
			}
		}
		return null;
	}

	@Override
	public boolean mouseClicked(Click click, boolean doubled) {
		Element e = at(click.x(), click.y());
		if (e != null) {
			client.setScreen(new GuideScreen().show("kinetika:" + e.itemName()));
			return true;
		}
		return super.mouseClicked(click, doubled);
	}

	@Override
	public boolean keyPressed(KeyInput input) {
		if (client.options.inventoryKey.matchesKey(input)) {
			close();
			return true;
		}
		return super.keyPressed(input);
	}

	@Override
	public void render(DrawContext g, int mouseX, int mouseY, float delta) {
		super.render(g, mouseX, mouseY, delta);
		int bottom = top + 9 * cell + cell / 2;
		g.fill(left - 5, top - 17, left + 18 * cell + 5, bottom + 5, PAPER);
		g.drawStrokedRectangle(left - 5, top - 17, 18 * cell + 10, bottom - top + 22, BORDER);
		Set<Element> owned = new LinkedHashSet<>();
		if (client.player != null) {
			for (Element e : Element.ALL) {
				if (client.player.getInventory().containsAny(s -> s.isOf(e.item()))) {
					owned.add(e);
				}
			}
		}
		g.drawText(textRenderer, title, left, top - 11, OWNED, false);
		Text count = Text.translatable("chemistry.kinetika.owned", owned.size(), Element.ALL.size());
		g.drawText(textRenderer, count, left + 18 * cell - textRenderer.getWidth(count), top - 11, SOFT, false);

		Element hovered = at(mouseX, mouseY);
		for (Element e : Element.ALL) {
			int x = x(e), y = y(e);
			g.fill(x + 1, y + 1, x + cell, y + cell, COLORS.get(e.category()));
			if (e == hovered) {
				g.fill(x + 1, y + 1, x + cell, y + cell, 0x50FFFFFF);
			}
			if (owned.contains(e)) {
				g.drawStrokedRectangle(x, y, cell + 1, cell + 1, OWNED);
			}
			g.drawText(textRenderer, e.symbol(), x + (cell + 1 - textRenderer.getWidth(e.symbol())) / 2 + 1, y + cell - 10, TEXT, false);
			if (cell >= 17) {
				small(g, Text.literal(Integer.toString(e.number())), x + 3, y + 3, 0xC0FFFFFF);
			}
		}
		for (int row : new int[]{6, 7}) {
			small(g, Text.literal(row == 6 ? "57–71" : "89–103"), left + 2 * cell + 2, top + (row - 1) * cell + cell / 2 - 2, SOFT);
		}
		if (hovered != null) {
			details(g, hovered);
		} else {
			legend(g);
		}
	}

	private void small(DrawContext g, Text text, float x, float y, int color) {
		g.getMatrices().pushMatrix();
		g.getMatrices().translate(x, y);
		g.getMatrices().scale(0.5f, 0.5f);
		g.drawText(textRenderer, text, 0, 0, color, false);
		g.getMatrices().popMatrix();
	}

	/** The gap above the transition metals holds the description of the element under the cursor. */
	private void details(DrawContext g, Element e) {
		int x = left + 2 * cell + 6, y = top + 2;
		ItemStack stack = new ItemStack(e.item());
		g.getMatrices().pushMatrix();
		g.getMatrices().translate(x, y);
		g.getMatrices().scale(2, 2);
		g.drawItemWithoutEntity(stack, 0, 0);
		g.getMatrices().popMatrix();
		g.drawText(textRenderer, stack.getName(), x + 38, y, TEXT, false);
		List<Text> lines = List.of(Text.translatable("chemistry.kinetika.number", e.number(), e.mass()),
			Tooltips.category(e).copy().append(", ").append(Text.translatable("chemistry.kinetika.state." + e.state())),
			Text.translatable(e.radioactive() ? "chemistry.kinetika.radioactive" : "chemistry.kinetika.click"));
		for (int i = 0; i < lines.size(); i++) {
			g.drawText(textRenderer, lines.get(i), x + 38, y + 11 + i * 10, i == 2 && e.radioactive() ? 0xFF7CF07C : SOFT, false);
		}
	}

	private void legend(DrawContext g) {
		int x = left + 2 * cell + 8, y = top + 3, i = 0;
		for (String category : List.of("alkali", "alkaline", "transition", "post", "metalloid", "nonmetal", "halogen", "noble", "lanthanide", "actinide", "unknown")) {
			int cx = x + i % 2 * 5 * cell, cy = y + i / 2 * 8;
			g.fill(cx, cy, cx + 5, cy + 5, COLORS.get(category));
			small(g, Text.translatable("chemistry.kinetika.category." + category), cx + 8, cy + 0.5f, TEXT);
			i++;
		}
	}
}
