package com.kinetika.chemistry;

import com.kinetika.registry.KItems;
import net.minecraft.item.Item;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

/** A chemical element. The table is {@code kinetika_elements.txt}, which the asset generators read as well. */
public record Element(int number, String symbol, String name, String mass, String category, int color) {
	public static final List<Element> ALL = load();
	private static final int[] NOBLE = {0, 2, 10, 18, 36, 54, 86, 118};

	private static List<Element> load() {
		List<Element> out = new ArrayList<>();
		try (var reader = new BufferedReader(new InputStreamReader(
			Objects.requireNonNull(Element.class.getResourceAsStream("/kinetika_elements.txt")), StandardCharsets.UTF_8))) {
			for (String line; (line = reader.readLine()) != null; ) {
				if (!line.startsWith("#") && !line.isBlank()) {
					String[] c = line.split(" ");
					out.add(new Element(Integer.parseInt(c[0]), c[1], c[2], c[3], c[4], Integer.parseInt(c[5], 16)));
				}
			}
		} catch (IOException e) {
			throw new UncheckedIOException(e);
		}
		return List.copyOf(out);
	}

	public String itemName() {
		return "element_" + name;
	}

	public Item item() {
		return KItems.ELEMENTS.get(number - 1);
	}

	public boolean radioactive() {
		return number == 43 || number == 61 || number >= 84;
	}

	/** State at room temperature. */
	public String state() {
		return switch (number) {
			case 1, 2, 7, 8, 9, 10, 17, 18, 36, 54, 86 -> "gas";
			case 35, 80 -> "liquid";
			default -> number > 103 ? "unknown" : "solid";
		};
	}

	/** Row in the table, 1 to 7; lanthanides and actinides are drawn in rows 8 and 9. */
	public int row() {
		return number >= 57 && number <= 71 ? 8 : number >= 89 && number <= 103 ? 9 : period();
	}

	public int period() {
		int p = 1;
		while (number > NOBLE[p]) {
			p++;
		}
		return p;
	}

	/** Column in the table, 1 to 18. */
	public int column() {
		if (row() > 7) {
			return number - (row() == 8 ? 57 : 89) + 3;
		}
		int index = number - NOBLE[period() - 1], length = NOBLE[period()] - NOBLE[period() - 1];
		return index <= 2 && !(number == 2) ? index : 18 - (length - index);
	}
}
