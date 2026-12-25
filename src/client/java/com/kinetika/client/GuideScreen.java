package com.kinetika.client;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.kinetika.Kinetika;
import com.kinetika.kinetic.KineticBlock;
import com.kinetika.kinetic.KineticBlockEntity;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.Click;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.input.KeyInput;
import net.minecraft.client.resource.language.I18n;
import net.minecraft.component.type.PotionContentsComponent;
import net.minecraft.item.BlockItem;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.potion.Potions;
import net.minecraft.registry.Registries;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.registry.tag.TagKey;
import net.minecraft.text.OrderedText;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;
import org.lwjgl.glfw.GLFW;

import java.io.Reader;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;
import java.util.Map;

/**
 * The blueprint guide: chapters on the left edge, their entries beside them and the open page on the right. Its contents
 * are generated from the recipes and descriptions of the mod, see {@code tools/data}.
 */
public class GuideScreen extends Screen {
	private static final int PAPER = 0xF0143A70, PAPER_DARK = 0xF00F2E5C, LINE = 0x18FFFFFF, BORDER = 0xFFBFD8FF;
	private static final int TEXT = 0xFFE6F0FF, SOFT = 0xFFA9C4EC, ACCENT = 0xFFFFD36B, SLOT = 0x50081C3C, HOVER = 0x40FFFFFF;
	private static final int SCROLLBAR = 0x80FFFFFF;
	private static final int TABS = 24, CELL = 18, PAD = 6;
	/** The machine that is drawn in the middle of a recipe. */
	private static final Map<String, String> STATIONS = Map.ofEntries(
		Map.entry("crafting", "minecraft:crafting_table"), Map.entry("smelting", "minecraft:furnace"), Map.entry("stonecutting", "minecraft:stonecutter"),
		Map.entry("milling", "millstone"), Map.entry("crushing", "crusher"), Map.entry("pressing", "mechanical_press"), Map.entry("mixing", "mechanical_mixer"),
		Map.entry("sawing", "mechanical_saw"), Map.entry("centrifuging", "centrifuge"), Map.entry("washing", "mechanical_fan"), Map.entry("rolling", "rolling_mill"),
		Map.entry("alloying", "alloy_smelter"), Map.entry("blending", "fluid_mixer"), Map.entry("carbonating", "carbonator"), Map.entry("baking", "industrial_oven"),
		Map.entry("cooking", "candy_cooker"), Map.entry("freezing", "freezer"),
		Map.entry("turning", "lathe"), Map.entry("polishing", "polisher"), Map.entry("compacting", "compactor"), Map.entry("sifting", "sifter"), Map.entry("crystallizing", "crystallizer"), Map.entry("molding", "molding_press"), Map.entry("weaving", "mechanical_loom"), Map.entry("painting", "painting_machine"), Map.entry("assembling", "assembler"), Map.entry("fermenting", "fermenter"), Map.entry("brewing", "brewing_machine"), Map.entry("frying", "deep_fryer"),
		Map.entry("reacting", "chemical_reactor"), Map.entry("electrolyzing", "electrolyzer"), Map.entry("separating", "element_separator"), Map.entry("distilling", "air_separator"), Map.entry("fusing", "particle_accelerator"));

	/** What was open last; the guide opens there again. */
	private record Place(int chapter, String entry) {
	}

	private record Spot(int x, int y, int w, int h, Runnable action, ItemStack stack) {
		private boolean contains(double px, double py) {
			return px >= x && px < x + w && py >= y && py < y + h;
		}
	}

	private static Place place = new Place(0, "start");
	private final Deque<Place> history = new ArrayDeque<>();
	private final List<Spot> spots = new ArrayList<>();
	private final JsonArray chapters;
	private final JsonObject pages;
	private int left, top, right, bottom, split;
	private int listScroll, pageScroll, listHeight, pageHeight;
	private int recipe;
	private int mouseX, mouseY;
	/** The part of the window that is being drawn; spots outside of it cannot be clicked. */
	private int clipLeft, clipTop, clipRight, clipBottom;

	public GuideScreen() {
		super(Text.translatable("guide.kinetika.title"));
		JsonObject guide = new JsonObject();
		try (Reader reader = MinecraftClient.getInstance().getResourceManager().openAsReader(Kinetika.id("guide.json"))) {
			guide = JsonParser.parseReader(reader).getAsJsonObject();
		} catch (Exception e) {
			Kinetika.LOGGER.error("The blueprint guide cannot be read", e);
		}
		chapters = guide.has("chapters") ? guide.getAsJsonArray("chapters") : new JsonArray();
		pages = guide.has("pages") ? guide.getAsJsonObject("pages") : new JsonObject();
	}

	/** Opens the page of a lesson or of an item. */
	public GuideScreen show(String entry) {
		for (int i = 0; i < chapters.size(); i++) {
			if (entries(i).contains(entry)) {
				open(new Place(i, entry), true);
				break;
			}
		}
		return this;
	}

	private List<String> entries(int chapter) {
		JsonObject c = chapters.get(chapter).getAsJsonObject();
		List<String> out = new ArrayList<>();
		if (c.has("items")) {
			c.getAsJsonArray("items").forEach(e -> out.add(e.getAsString()));
		} else {
			c.getAsJsonArray("lessons").forEach(e -> out.add(e.getAsJsonObject().get("id").getAsString()));
		}
		return out;
	}

	private void open(Place next, boolean remember) {
		if (next.equals(place)) {
			return;
		}
		if (remember) {
			history.push(place);
		}
		if (next.chapter != place.chapter) {
			listScroll = 0;
		}
		place = next;
		pageScroll = 0;
		recipe = 0;
	}

	@Override
	protected void init() {
		int w = Math.min(width - 16, 440), h = Math.min(height - 16, 256);
		left = (width - w) / 2;
		top = (height - h) / 2;
		right = left + w;
		bottom = top + h;
		split = left + TABS + Math.clamp(w * 30 / 100, 5 * CELL + 12, 7 * CELL + 12);
	}

	@Override
	public boolean shouldPause() {
		return false;
	}

	// ---- input

	@Override
	public boolean mouseClicked(Click click, boolean doubled) {
		if (click.button() == GLFW.GLFW_MOUSE_BUTTON_RIGHT) {
			return back();
		}
		for (Spot spot : List.copyOf(spots)) {
			if (spot.action != null && spot.contains(click.x(), click.y())) {
				spot.action.run();
				return true;
			}
		}
		return super.mouseClicked(click, doubled);
	}

	private boolean back() {
		if (history.isEmpty()) {
			return false;
		}
		open(history.pop(), false);
		return true;
	}

	@Override
	public boolean mouseScrolled(double x, double y, double horizontal, double vertical) {
		int step = (int) Math.round(vertical * CELL);
		if (x < split) {
			listScroll -= step;
		} else {
			pageScroll -= step;
		}
		return true;
	}

	@Override
	public boolean keyPressed(KeyInput input) {
		if (input.key() == GLFW.GLFW_KEY_BACKSPACE) {
			return back();
		}
		if (client.options.inventoryKey.matchesKey(input)) {
			close();
			return true;
		}
		return super.keyPressed(input);
	}

	// ---- drawing

	@Override
	public void render(DrawContext g, int mouseX, int mouseY, float delta) {
		super.render(g, mouseX, mouseY, delta);
		this.mouseX = mouseX;
		this.mouseY = mouseY;
		spots.clear();
		g.fill(left, top, right, bottom, PAPER);
		g.fill(left, top, left + TABS, bottom, PAPER_DARK);
		for (int x = left + TABS + 10; x < right; x += 10) {
			g.fill(x, top, x + 1, bottom, LINE);
		}
		for (int y = top + 10; y < bottom; y += 10) {
			g.fill(left + TABS, y, right, y + 1, LINE);
		}
		g.drawStrokedRectangle(left, top, right - left, bottom - top, BORDER);
		g.drawStrokedRectangle(left + 2, top + 2, right - left - 4, bottom - top - 4, 0x60BFD8FF);
		g.fill(split, top + 6, split + 1, bottom - 6, 0x60BFD8FF);
		if (chapters.isEmpty()) {
			return;
		}
		clip(left, top, right, bottom);
		tabs(g);

		int listTop = top + 8 + 10 * textRenderer.wrapLines(chapterTitle(place.chapter), split - left - TABS - 12).size();
		int y = top + 8;
		for (OrderedText line : textRenderer.wrapLines(chapterTitle(place.chapter), split - left - TABS - 12)) {
			g.drawText(textRenderer, line, left + TABS + PAD, y, ACCENT, false);
			y += 10;
		}
		listScroll = Math.clamp(listScroll, 0, Math.max(0, listHeight - (bottom - 6 - listTop - 2)));
		clip(left + TABS, listTop + 2, split, bottom - 6);
		g.enableScissor(clipLeft, clipTop, clipRight, clipBottom);
		listHeight = list(g, listTop + 2 - listScroll);
		g.disableScissor();
		scrollbar(g, split - 3, listScroll, listHeight);

		pageScroll = Math.clamp(pageScroll, 0, Math.max(0, pageHeight - (bottom - top - 12)));
		clip(split + 1, top + 6, right - 3, bottom - 6);
		g.enableScissor(clipLeft, clipTop, clipRight, clipBottom);
		int start = top + 8 - pageScroll;
		pageHeight = page(g, split + PAD + 2, start, right - PAD - 6) - start + 4;
		g.disableScissor();
		scrollbar(g, right - 5, pageScroll, pageHeight);

		for (Spot spot : spots) {
			if (!spot.stack.isEmpty() && spot.contains(mouseX, mouseY)) {
				g.drawItemTooltip(textRenderer, spot.stack, mouseX, mouseY);
				break;
			}
		}
	}

	private void clip(int x0, int y0, int x1, int y1) {
		clipLeft = x0;
		clipTop = y0;
		clipRight = x1;
		clipBottom = y1;
	}

	private void scrollbar(DrawContext g, int x, int scroll, int content) {
		int view = clipBottom - clipTop;
		if (content > view) {
			int size = Math.max(8, view * view / content);
			int y = clipTop + (view - size) * scroll / (content - view);
			g.fill(x, y, x + 2, y + size, SCROLLBAR);
		}
	}

	private boolean hovered(int x, int y, int w, int h) {
		return mouseX >= Math.max(x, clipLeft) && mouseX < Math.min(x + w, clipRight) && mouseY >= Math.max(y, clipTop) && mouseY < Math.min(y + h, clipBottom);
	}

	private void spot(int x, int y, int w, int h, Runnable action, ItemStack stack) {
		int x0 = Math.max(x, clipLeft), y0 = Math.max(y, clipTop), x1 = Math.min(x + w, clipRight), y1 = Math.min(y + h, clipBottom);
		if (x1 > x0 && y1 > y0) {
			spots.add(new Spot(x0, y0, x1 - x0, y1 - y0, action, stack));
		}
	}

	private Text chapterTitle(int chapter) {
		return Text.translatable("guide.kinetika.chapter." + chapters.get(chapter).getAsJsonObject().get("id").getAsString());
	}

	private void tabs(DrawContext g) {
		int step = Math.min(24, (bottom - top - 8) / chapters.size());
		for (int i = 0; i < chapters.size(); i++) {
			int x = left + 4, y = top + 5 + i * step;
			boolean open = place.chapter == i;
			if (open || hovered(x - 1, y, CELL, step)) {
				g.fill(x - 1, y - 1, x + 17, y + 17, open ? 0x80FFD36B : HOVER);
			}
			g.drawItemWithoutEntity(stack(chapters.get(i).getAsJsonObject().get("icon").getAsString()), x, y);
			int chapter = i;
			spot(x - 1, y - 1, CELL, step, () -> open(new Place(chapter, entries(chapter).getFirst()), true), ItemStack.EMPTY);
			if (hovered(x - 1, y - 1, CELL, step)) {
				g.drawTooltip(textRenderer, chapterTitle(i), mouseX, mouseY);
			}
		}
	}

	private int list(DrawContext g, int start) {
		int x0 = left + TABS + PAD, y = start;
		JsonObject chapter = chapters.get(place.chapter).getAsJsonObject();
		if (chapter.has("lessons")) {
			for (JsonElement e : chapter.getAsJsonArray("lessons")) {
				JsonObject lesson = e.getAsJsonObject();
				String id = lesson.get("id").getAsString();
				var lines = textRenderer.wrapLines(Text.translatable("guide.kinetika.lesson." + id), split - x0 - 24);
				int h = Math.max(CELL, lines.size() * 9 + 2);
				boolean open = id.equals(place.entry);
				if (open || hovered(x0 - 2, y, split - x0 - 2, h)) {
					g.fill(x0 - 2, y, split - 4, y + h, open ? 0x50FFD36B : HOVER);
				}
				g.drawItemWithoutEntity(stack(lesson.get("icon").getAsString()), x0 - 1, y + (h - 16) / 2);
				for (int i = 0; i < lines.size(); i++) {
					g.drawText(textRenderer, lines.get(i), x0 + 18, y + (h - lines.size() * 9) / 2 + i * 9 + 1, TEXT, false);
				}
				spot(x0 - 2, y, split - x0 - 2, h, () -> open(new Place(place.chapter, id), true), ItemStack.EMPTY);
				y += h + 1;
			}
			return y - start;
		}
		int columns = (split - x0 - 4) / CELL;
		List<String> items = entries(place.chapter);
		for (int i = 0; i < items.size(); i++) {
			String id = items.get(i);
			int x = x0 + i % columns * CELL, cy = y + i / columns * CELL;
			if (id.equals(place.entry)) {
				g.fill(x, cy, x + 17, cy + 17, 0x80FFD36B);
			}
			icon(g, id, 1, x, cy, false);
		}
		return Math.ceilDiv(items.size(), columns) * CELL;
	}

	/** Draws an item that leads to its page. */
	private void icon(DrawContext g, String id, int count, int x, int y, boolean slot) {
		if (cy(y)) {
			ItemStack stack = stack(id).copyWithCount(count);
			if (slot) {
				g.fill(x, y, x + 17, y + 17, SLOT);
			}
			if (hovered(x, y, 17, 17)) {
				g.fill(x, y, x + 17, y + 17, HOVER);
			}
			g.drawItemWithoutEntity(stack, x, y);
			g.drawStackOverlay(textRenderer, stack, x, y);
			String target = Registries.ITEM.getId(stack.getItem()).toString();
			spot(x, y, 17, 17, pages.has(target) ? () -> show(target) : null, stack);
		}
	}

	private boolean cy(int y) {
		return y + CELL > clipTop && y < clipBottom;
	}

	private int text(DrawContext g, Text text, int x, int y, int x1, int color) {
		for (OrderedText line : textRenderer.wrapLines(text, x1 - x)) {
			g.drawText(textRenderer, line, x, y, color, false);
			y += 10;
		}
		return y;
	}

	private int page(DrawContext g, int x, int y, int x1) {
		return pages.has(place.entry) ? itemPage(g, pages.getAsJsonObject(place.entry), x, y, x1) : lessonPage(g, x, y, x1);
	}

	private int lessonPage(DrawContext g, int x, int y, int x1) {
		String key = "guide.kinetika.lesson." + place.entry;
		y = text(g, Text.translatable(key), x, y, x1, ACCENT) + 3;
		for (JsonElement e : chapters.get(0).getAsJsonObject().getAsJsonArray("lessons")) {
			JsonObject lesson = e.getAsJsonObject();
			if (!lesson.get("id").getAsString().equals(place.entry)) {
				continue;
			}
			JsonArray rows = lesson.getAsJsonArray("scheme");
			g.fill(x, y, x1, y + rows.size() * CELL + 6, SLOT);
			g.drawStrokedRectangle(x, y, x1 - x, rows.size() * CELL + 6, 0x60BFD8FF);
			int widest = 0;
			for (JsonElement row : rows) {
				widest = Math.max(widest, row.getAsJsonArray().size());
			}
			int x0 = (x + x1 - widest * CELL) / 2;
			y += 3;
			for (JsonElement row : rows) {
				int cx = x0;
				for (JsonElement cell : row.getAsJsonArray()) {
					String c = cell.getAsString();
					switch (c) {
						case "." -> {
						}
						case ">" -> arrow(g, cx + 2, y + 8);
						case "+", "v" -> g.drawCenteredTextWithShadow(textRenderer, c.equals("v") ? "↓" : c, cx + 8, y + 5, TEXT);
						default -> icon(g, c, 1, cx, y, false);
					}
					cx += CELL;
				}
				y += CELL;
			}
			y += 9;
		}
		for (String paragraph : I18n.translate(key + ".text").split("\n")) {
			y = text(g, Text.literal(paragraph), x, y, x1, TEXT) + 3;
		}
		return y;
	}

	private static void arrow(DrawContext g, int x, int y) {
		g.fill(x, y, x + 10, y + 1, TEXT);
		g.fill(x + 7, y - 2, x + 8, y + 3, TEXT);
		g.fill(x + 8, y - 1, x + 9, y + 2, TEXT);
	}

	private int itemPage(DrawContext g, JsonObject page, int x, int y, int x1) {
		ItemStack stack = stack(place.entry);
		g.fill(x, y, x + 34, y + 34, SLOT);
		g.drawStrokedRectangle(x, y, 34, 34, 0x60BFD8FF);
		g.getMatrices().pushMatrix();
		g.getMatrices().translate(x + 1, y + 1);
		g.getMatrices().scale(2, 2);
		g.drawItemWithoutEntity(stack, 0, 0);
		g.getMatrices().popMatrix();
		int ty = text(g, stack.getName(), x + 40, y + 2, x1, ACCENT);
		if (stack.getItem() instanceof BlockItem item && item.getBlock() instanceof KineticBlock kinetic && (kinetic.capacityPerRpm > 0 || kinetic.stressImpact > 0)) {
			boolean generator = kinetic.capacityPerRpm > 0;
			ty = text(g, Text.translatable(generator ? "tooltip.kinetika.capacity" : "tooltip.kinetika.impact",
				KineticBlockEntity.number(generator ? kinetic.capacityPerRpm : kinetic.stressImpact)), x + 40, ty, x1, SOFT);
		}
		y = Math.max(ty, y + 36) + 3;

		String tip = "tooltip.kinetika." + Identifier.of(place.entry).getPath();
		y = text(g, I18n.hasTranslation(tip) ? Text.literal(I18n.translate(tip).replace('\n', ' ')) : Text.translatable("guide.kinetika.decor"), x, y, x1, TEXT) + 4;
		if (page.has("connect")) {
			y = text(g, Text.translatable("guide.kinetika.connect"), x, y, x1, ACCENT);
			y = text(g, Text.translatable("guide.kinetika.connect." + page.get("connect").getAsString()), x, y, x1, TEXT) + 4;
		}

		JsonArray recipes = page.getAsJsonArray("recipes");
		if (recipes.isEmpty()) {
			y = text(g, Text.translatable("guide.kinetika.no_recipe"), x, y, x1, SOFT) + 4;
		} else {
			recipe = Math.floorMod(recipe, recipes.size());
			y = recipe(g, recipes.get(recipe).getAsJsonObject(), recipes.size(), x, y, x1) + 5;
		}

		JsonArray used = page.getAsJsonArray("used");
		if (!used.isEmpty()) {
			y = text(g, Text.translatable("guide.kinetika.used_in"), x, y, x1, ACCENT) + 1;
			int columns = (x1 - x) / CELL;
			for (int i = 0; i < used.size(); i++) {
				icon(g, used.get(i).getAsString(), 1, x + i % columns * CELL, y + i / columns * CELL, false);
			}
			y += Math.ceilDiv(used.size(), columns) * CELL;
		}
		return y;
	}

	private int recipe(DrawContext g, JsonObject r, int total, int x, int y, int x1) {
		String kind = r.get("kind").getAsString();
		String station = STATIONS.get(kind);
		Text title = station == null || station.startsWith("minecraft:") ? Text.translatable("guide.kinetika.kind." + kind) : stack(Kinetika.id(station).toString()).getName();
		if (total > 1) {
			Text label = Text.translatable("guide.kinetika.recipe", recipe + 1, total);
			int w = textRenderer.getWidth(label);
			g.drawText(textRenderer, label, x1 - w - 10, y, SOFT, false);
			button(g, "<", x1 - w - 19, y, -1);
			button(g, ">", x1 - 7, y, 1);
			y = Math.max(y + 10, text(g, title, x, y, x1 - w - 24, ACCENT));
		} else {
			y = text(g, title, x, y, x1, ACCENT);
		}
		y += 1;
		int rows, middle;
		if (r.has("grid")) {
			JsonArray grid = r.getAsJsonArray("grid");
			rows = 3;
			for (int i = 0; i < 9; i++) {
				int sx = x + i % 3 * CELL, sy = y + i / 3 * CELL;
				String id = grid.get(i).getAsString();
				if (id.isEmpty()) {
					g.fill(sx, sy, sx + 17, sy + 17, SLOT);
				} else {
					icon(g, id, 1, sx, sy, true);
				}
			}
			middle = x + 3 * CELL + 3;
		} else {
			JsonArray inputs = r.getAsJsonArray("inputs");
			int columns = Math.min(3, inputs.size());
			rows = Math.ceilDiv(inputs.size(), 3);
			for (int i = 0; i < inputs.size(); i++) {
				JsonArray in = inputs.get(i).getAsJsonArray();
				icon(g, in.get(0).getAsString(), in.get(1).getAsInt(), x + i % 3 * CELL, y + i / 3 * CELL, true);
			}
			middle = x + columns * CELL + 3;
		}
		JsonArray outputs = r.getAsJsonArray("outputs");
		boolean chances = outputs.asList().stream().anyMatch(o -> o.getAsJsonArray().get(2).getAsFloat() < 1);
		int cy = y + (rows - 1) * CELL / 2;
		arrow(g, middle, cy + 8);
		int out = middle + 14;
		if (station != null && !kind.equals("crafting")) {
			icon(g, station.contains(":") ? station : Kinetika.id(station).toString(), 1, out, cy, false);
			arrow(g, out + 20, cy + 8);
			out += 34;
		}
		int line = chances ? CELL + 11 : CELL, base = cy;
		for (int i = 0; i < outputs.size(); i++) {
			JsonArray o = outputs.get(i).getAsJsonArray();
			int ox = out + i % 4 * (chances ? 24 : CELL);
			cy = base + i / 4 * line;
			icon(g, o.get(0).getAsString(), o.get(1).getAsInt(), ox, cy, true);
			if (o.get(2).getAsFloat() < 1) {
				g.drawText(textRenderer, Text.translatable("guide.kinetika.chance", Math.round(o.get(2).getAsFloat() * 100)), ox, cy + 19, SOFT, false);
			}
		}
		y += Math.max(rows * CELL, cy - y + CELL + (chances ? 10 : 0)) + 1;
		if (r.has("fluid")) {
			Text fluid = Registries.FLUID.get(Identifier.of(r.get("fluid").getAsString())).getDefaultState().getBlockState().getBlock().getName();
			y = text(g, Text.translatable("guide.kinetika.water", r.get("fluid_amount").getAsInt(), fluid), x, y, x1, SOFT);
		}
		if (r.has("time")) {
			y = text(g, Text.translatable("guide.kinetika.time", KineticBlockEntity.number(r.get("time").getAsInt() / 20f)), x, y, x1, SOFT);
		}
		return y;
	}

	private void button(DrawContext g, String label, int x, int y, int step) {
		g.drawText(textRenderer, label, x, y, hovered(x - 2, y - 2, 10, 12) ? ACCENT : TEXT, false);
		spot(x - 2, y - 2, 10, 12, () -> recipe += step, ItemStack.EMPTY);
	}

	/** Tags show their members in turn. */
	private static ItemStack stack(String id) {
		if (id.startsWith("#")) {
			List<Item> members = new ArrayList<>();
			Registries.ITEM.iterateEntries(TagKey.of(RegistryKeys.ITEM, Identifier.of(id.substring(1)))).forEach(e -> members.add(e.value()));
			return members.isEmpty() ? new ItemStack(Items.BARRIER) : new ItemStack(members.get((int) (System.currentTimeMillis() / 1000 % members.size())));
		}
		if (id.equals("minecraft:potion")) {
			return PotionContentsComponent.createStack(Items.POTION, Potions.WATER);
		}
		return new ItemStack(Registries.ITEM.get(Identifier.of(id)));
	}
}
