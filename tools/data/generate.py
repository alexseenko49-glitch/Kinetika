#!/usr/bin/env python3
"""Regenerates every JSON asset of the mod: python3 tools/data/generate.py"""
from common import *
import re

import content, content11, content13, elements, models, recipes

BLOCKS, ITEMS = content.BLOCKS, content.ITEMS


def lang():
    for column, code in enumerate(("en_us", "ru_ru")):
        out = {}
        for kind, table in (("block", BLOCKS), ("item", ITEMS)):
            for name, entry in table.items():
                out[f"{kind}.kinetika.{name}"] = entry[column]
                if entry[2 + column]:
                    out[f"tooltip.kinetika.{name}"] = entry[2 + column]
        out |= {key: entry[column] for key, entry in content.OTHER.items()}
        for name, a in content.ADVANCEMENTS.items():
            out[f"advancements.kinetika.{name}.title"], out[f"advancements.kinetika.{name}.description"] = a[4 + 2 * column], a[5 + 2 * column]
        write(ASSETS / f"lang/{code}.json", out)


def loot():
    decay = {"function": "minecraft:explosion_decay"}
    for name in BLOCKS:
        entry = {"type": "minecraft:item", "name": k(name)}
        if name.endswith("_slab") or name.endswith("_catwalk"):
            entry["functions"] = [{"function": "minecraft:set_count", "count": 2, "add": False, "conditions": [
                {"condition": "minecraft:block_state_property", "block": k(name), "properties": {"type": "double"}}]}, decay]
        if name.endswith("_door"):
            entry["conditions"] = [{"condition": "minecraft:block_state_property", "block": k(name), "properties": {"half": "lower"}}]
        if name.endswith(("tin_ore", "tungsten_ore")):
            silk = {"condition": "minecraft:match_tool", "predicate": {"predicates": {"minecraft:enchantments": [{"enchantments": "minecraft:silk_touch", "levels": {"min": 1}}]}}}
            entry = {"type": "minecraft:alternatives", "children": [entry | {"conditions": [silk]}, {"type": "minecraft:item", "name": "kinetika:raw_" + name.split("_")[-2], "functions": [
                {"function": "minecraft:apply_bonus", "enchantment": "minecraft:fortune", "formula": "minecraft:ore_drops"}, decay]}]}
        write(DATA / f"loot_table/blocks/{name}.json", {"type": "minecraft:block", "pools": [
            {"rolls": 1, "entries": [entry], "conditions": [] if "functions" in entry or "children" in entry else [{"condition": "minecraft:survives_explosion"}]}]})


def tags():
    def tag(ns, path, values):
        write(RES / f"data/{ns}/tags/{path}.json", {"values": values})
    ends = lambda *suffixes: [k(n) for n in BLOCKS if n.endswith(suffixes)]
    shovel, axe, hoe = ["sugar_block", "coal_dust_block"], ["soda_crate", "wooden_crate", "pallet", "cable_spool", "tool_shelf", "wooden_encased_shaft", "periodic_table"], ["flour_sack"]
    tag("minecraft", "block/mineable/pickaxe", [k(n) for n in BLOCKS if n not in shovel + axe + hoe])
    tag("minecraft", "block/mineable/shovel", list(map(k, shovel)))
    tag("minecraft", "block/mineable/axe", list(map(k, axe)))
    tag("minecraft", "block/mineable/hoe", list(map(k, hoe)))
    tag("minecraft", "block/climbable", ["kinetika:steel_ladder", "kinetika:bronze_ladder"])
    tag("minecraft", "block/needs_stone_tool", ["kinetika:tin_ore", "kinetika:deepslate_tin_ore", "kinetika:raw_tin_block", "kinetika:tin_block", "kinetika:bronze_block", "kinetika:aluminium_block"])
    tag("minecraft", "block/needs_iron_tool", ["kinetika:tungsten_ore", "kinetika:deepslate_tungsten_ore", "kinetika:raw_tungsten_block", "kinetika:tungsten_block", "kinetika:titanium_block", "kinetika:platinum_ore", "kinetika:uranium_ore", "kinetika:titanium_ore", "kinetika:monazite_ore", "kinetika:steel_block", "kinetika:reinforced_concrete", "kinetika:reinforced_concrete_stairs", "kinetika:reinforced_concrete_slab"])
    tag("kinetika", "block/mineable/clockwork_drill", ["#minecraft:mineable/pickaxe", "#minecraft:mineable/shovel"])
    for kind in ("block", "item"):
        tag("minecraft", kind + "/stairs", ends("_stairs"))
        tag("minecraft", kind + "/slabs", ends("_slab"))
        for group, suffix in (("walls", "_wall"), ("doors", "_door"), ("trapdoors", "_trapdoor"), ("fences", "_railing"), ("lanterns", "_lantern")):
            tag("minecraft", f"{kind}/{group}", ends(suffix))
        tag("c", kind + "/ores/tin", ["kinetika:tin_ore", "kinetika:deepslate_tin_ore"])
        tag("c", kind + "/ores/tungsten", ["kinetika:tungsten_ore", "kinetika:deepslate_tungsten_ore"])
        tag("c", kind + "/ores", ["#c:ores/tin", "#c:ores/tungsten"])
        for m in ("tin", "bronze", "steel", "tungsten", "aluminium"):
            tag("c", f"{kind}/storage_blocks/{m}", [f"kinetika:{m}_block"])
    for m in ("tin", "bronze", "steel", "tungsten", "aluminium"):
        tag("c", "item/ingots/" + m, [f"kinetika:{m}_ingot"])
        tag("c", "item/nuggets/" + m, [f"kinetika:{m}_nugget"])
    for m in ("tin", "bronze", "steel", "iron", "gold", "copper", "tungsten", "aluminium"):
        tag("c", "item/plates/" + m, [f"kinetika:{m}_sheet"])
    tag("c", "item/raw_materials/tin", ["kinetika:raw_tin"])
    tag("c", "item/tools/wrench", ["kinetika:wrench"])
    tag("c", "item/ingots/titanium", ["kinetika:titanium_ingot"])
    tag("c", "item/raw_materials/tungsten", ["kinetika:raw_tungsten"])
    tag("kinetika", "item/tungsten_tool_materials", ["kinetika:tungsten_ingot"])
    tag("minecraft", "item/enchantable/mining", ["kinetika:clockwork_drill", "kinetika:clockwork_chainsaw"])
    for tool in ("pickaxe", "axe", "shovel", "sword", "hoe"):
        tag("minecraft", f"item/{tool}s", [f"kinetika:tungsten_{tool}"])
    for vanilla, piece in (("head", "helmet"), ("chest", "chestplate"), ("leg", "leggings"), ("foot", "boots")):
        tag("minecraft", f"item/{vanilla}_armor", [f"kinetika:tungsten_{piece}"])


def advancements():
    for name, (parent, icon, item, frame, *_) in content.ADVANCEMENTS.items():
        key = f"advancements.kinetika.{name}."
        display = {"icon": {"id": k(icon)}, "title": {"translate": key + "title"}, "description": {"translate": key + "description"}, "frame": frame}
        if parent is None:
            display["background"] = "kinetika:block/tuff_casing"
        write(DATA / f"advancement/{name}.json", ({"parent": k(parent)} if parent else {}) | {"display": display, "criteria": {
            criterion: {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": k(n)}]}}
                                 for n, criterion in ([(item, "has_item")] if item else [(e["id"], e["id"]) for e in elements.TABLE])}})
    # recipes appear in the book as soon as one of their Kinetika ingredients (or tuff) has been picked up
    for name, r in recipes.OUT.items():
        if not r["type"].startswith("minecraft:crafting"):
            continue
        used = set(r.get("ingredients") or r["key"].values())
        own = sorted(i for i in used if i.startswith("kinetika:")) or sorted(i for i in used if not i.startswith("#")) or sorted(used)
        criteria = {"has_the_recipe": {"trigger": "minecraft:recipe_unlocked", "conditions": {"recipe": k(name)}}}
        criteria |= {f"has_{n}": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": i}]}} for n, i in enumerate(own)}
        write(DATA / f"advancement/recipes/{name}.json", {"parent": "minecraft:recipes/root", "criteria": criteria,
                                                          "requirements": [list(criteria)], "rewards": {"recipes": [k(name)]}})


def world():
    targets = [{"state": {"Name": k(block)}, "target": {"predicate_type": "minecraft:tag_match", "tag": f"minecraft:{rock}_ore_replaceables"}}
               for block, rock in (("tin_ore", "stone"), ("deepslate_tin_ore", "deepslate"))]
    write(DATA / "worldgen/configured_feature/ore_tin.json", {"type": "minecraft:ore", "config": {"size": 9, "discard_chance_on_air_exposure": 0, "targets": targets}})
    write(DATA / "worldgen/placed_feature/ore_tin.json", {"feature": "kinetika:ore_tin", "placement": [
        {"type": "minecraft:count", "count": 12}, {"type": "minecraft:in_square"},
        {"type": "minecraft:height_range", "height": {"type": "minecraft:trapezoid", "min_inclusive": {"absolute": -8}, "max_inclusive": {"absolute": 72}}}, {"type": "minecraft:biome"}]})
    rare = [{"state": {"Name": k(block)}, "target": {"predicate_type": "minecraft:tag_match", "tag": f"minecraft:{rock}_ore_replaceables"}}
            for block, rock in (("tungsten_ore", "stone"), ("deepslate_tungsten_ore", "deepslate"))]
    write(DATA / "worldgen/configured_feature/ore_tungsten.json", {"type": "minecraft:ore", "config": {"size": 5, "discard_chance_on_air_exposure": 0.3, "targets": rare}})
    write(DATA / "worldgen/placed_feature/ore_tungsten.json", {"feature": "kinetika:ore_tungsten", "placement": [
        {"type": "minecraft:count", "count": 5}, {"type": "minecraft:in_square"},
        {"type": "minecraft:height_range", "height": {"type": "minecraft:trapezoid", "min_inclusive": {"absolute": -72}, "max_inclusive": {"absolute": 16}}}, {"type": "minecraft:biome"}]})
    write(DATA / "worldgen/configured_feature/ore_bauxite.json", {"type": "minecraft:ore", "config": {"size": 40, "discard_chance_on_air_exposure": 0, "targets": [
        {"state": {"Name": "kinetika:bauxite"}, "target": {"predicate_type": "minecraft:tag_match", "tag": "minecraft:stone_ore_replaceables"}}]}})
    write(DATA / "worldgen/placed_feature/ore_bauxite.json", {"feature": "kinetika:ore_bauxite", "placement": [
        {"type": "minecraft:count", "count": 1}, {"type": "minecraft:in_square"},
        {"type": "minecraft:height_range", "height": {"type": "minecraft:uniform", "min_inclusive": {"absolute": 8}, "max_inclusive": {"absolute": 96}}}, {"type": "minecraft:biome"}]})
    # chemistry: (block, blob size, tries per chunk, lowest, highest)
    for name, size, count, low, high in (("rock_salt", 40, 1, 0, 80), ("sulfur_ore", 9, 5, -32, 64), ("fluorite_ore", 8, 4, -48, 48), ("sphalerite_ore", 9, 6, -40, 64), ("cinnabar_ore", 7, 4, -56, 32),
                                         ("titanium_ore", 8, 5, -56, 40), ("pegmatite_ore", 14, 2, -24, 72), ("monazite_ore", 7, 4, -56, 24), ("platinum_ore", 4, 3, -64, 0), ("uranium_ore", 4, 3, -64, 8)):
        both = [{"state": {"Name": k(name)}, "target": {"predicate_type": "minecraft:tag_match", "tag": f"minecraft:{rock}_ore_replaceables"}} for rock in ("stone", "deepslate")]
        write(DATA / f"worldgen/configured_feature/{name}.json", {"type": "minecraft:ore", "config": {"size": size, "discard_chance_on_air_exposure": 0, "targets": both}})
        write(DATA / f"worldgen/placed_feature/{name}.json", {"feature": k(name), "placement": [{"type": "minecraft:count", "count": count}, {"type": "minecraft:in_square"},
            {"type": "minecraft:height_range", "height": {"type": "minecraft:uniform", "min_inclusive": {"absolute": low}, "max_inclusive": {"absolute": high}}}, {"type": "minecraft:biome"}]})
    # little lakes of crude oil: one try in 96 chunks, and only where a cave has a floor
    simple = lambda name, **p: {"type": "minecraft:simple_state_provider", "state": {"Name": name} | ({"Properties": p} if p else {})}
    write(DATA / "worldgen/configured_feature/oil_lake.json", {"type": "minecraft:lake", "config": {"barrier": simple("minecraft:tuff"), "fluid": simple("kinetika:crude_oil", level="0")}})
    write(DATA / "worldgen/placed_feature/oil_lake.json", {"feature": "kinetika:oil_lake", "placement": [
        {"type": "minecraft:rarity_filter", "chance": 96}, {"type": "minecraft:in_square"},
        {"type": "minecraft:height_range", "height": {"type": "minecraft:uniform", "min_inclusive": {"above_bottom": 16}, "max_inclusive": {"absolute": 56}}},
        {"type": "minecraft:environment_scan", "direction_of_search": "down", "max_steps": 32, "target_condition": {"type": "minecraft:all_of", "predicates": [
            {"type": "minecraft:not", "predicate": {"type": "minecraft:matching_blocks", "blocks": "minecraft:air"}}, {"type": "minecraft:inside_world_bounds", "offset": [0, -5, 0]}]}},
        {"type": "minecraft:surface_relative_threshold_filter", "heightmap": "OCEAN_FLOOR_WG", "max_inclusive": -5}, {"type": "minecraft:biome"}]})
    write(DATA / "damage_type/blades.json", {"message_id": "kinetika.blades", "scaling": "never", "exhaustion": 0.1})


def ingredient(i):
    """Ids and tags as they are; the only custom ingredient is the water bottle."""
    return i["base"] if isinstance(i, dict) else i


def handbook():
    """assets/kinetika/guide.json: chapters, lessons, how to connect every machine and all recipes of the mod."""
    made, used = {}, {}
    for r in recipes.OUT.values():
        kind = r["type"].split(":")[1]
        entry = {"kind": "crafting" if kind.startswith("crafting") else kind}
        if "pattern" in r:
            rows = [row.ljust(3) for row in r["pattern"]] + ["   "] * (3 - len(r["pattern"]))
            entry["grid"] = [r["key"].get(c, "") for row in rows for c in row]
            ins = [i for i in entry["grid"] if i]
        elif "inputs" in r:
            entry["inputs"] = [[ingredient(i["ingredient"]), i.get("count", 1)] for i in r["inputs"]]
            entry |= {"time": r["time"]} if "time" in r else {}
            entry |= {"fluid": r["fluid"], "fluid_amount": r["fluid_amount"]} if "fluid" in r else {}
            ins = [i for i, _ in entry["inputs"]]
        else:
            ins = [ingredient(i) for i in r.get("ingredients") or [r["ingredient"]]]
            if "ingredients" in r:
                entry["grid"] = ins + [""] * (9 - len(ins))
            else:
                entry["inputs"] = [[ins[0], 1]]
        outs = [[o["id"], o.get("count", 1), o.get("chance", 1)] for o in r.get("outputs", [])] or [[r["result"]["id"], r["result"].get("count", 1), 1]]
        entry["outputs"] = outs
        for o in outs:
            if entry not in made.setdefault(o[0], []) and not (len(outs) > 1 and o[2] < 1 and o != outs[0]):
                made[o[0]].append(entry)
            for i in ins:
                if i not in (o[0], "minecraft:potion") and o[0] != "minecraft:bucket" and o[0] not in used.setdefault(i, []):
                    used[i].append(o[0])
    fluid = lambda a, machine, b_: {"kind": "fluid", "inputs": [[k(a), 1], [k(machine), 1]], "outputs": [[k(b_), 1, 1]]}
    made["kinetika:refined_oil_bucket"] = [fluid("crude_oil_bucket", "oil_refinery", "refined_oil_bucket")]
    made["kinetika:diesel_bucket"] = [fluid("refined_oil_bucket", "diesel_machine", "diesel_bucket")]
    made["kinetika:diesel_canister"] = [fluid("canister", "diesel_machine", "diesel_canister")]
    made["kinetika:depleted_fuel_rod"] = [fluid("fuel_rod", "nuclear_reactor", "depleted_fuel_rod")]
    made["kinetika:mainspring"] = [fluid("spring", "winding_station", "mainspring")]
    made["kinetika:crude_oil_bucket"] = [{"kind": "world", "inputs": [["minecraft:bucket", 1]], "outputs": [["kinetika:crude_oil_bucket", 1, 1]]}]
    listed = {n for c in content11.CHAPTERS.values() for n in c[3] or ()}
    rest = {"parts": [n for n in ITEMS if n not in listed], "decor": [n for n in BLOCKS if n not in listed]}
    chapters = [{"id": "lessons", "icon": "kinetika:blueprint_guide", "lessons": []}]
    lang_extra = [{"guide.kinetika.chapter.lessons": content11.CHAPTER_LESSONS[1 + c]} for c in range(2)]
    for name, (icon, en, ru, scheme, text_en, text_ru) in content11.LESSONS.items():
        width = max(len(row.split()) for row in scheme)
        chapters[0]["lessons"].append({"id": name, "icon": k(icon), "scheme": [[c if c in (".", "+", ">", "v") else k(c) for c in row.split()] for row in scheme]})
        assert width <= 8, name
        for row in scheme:
            for c in row.split():
                assert c in (".", "+", ">", "v") or ":" in c or c in BLOCKS or c in ITEMS, (name, c)
        for out, title, text in zip(lang_extra, (en, ru), (text_en, text_ru)):
            out |= {f"guide.kinetika.lesson.{name}": title, f"guide.kinetika.lesson.{name}.text": text}
    pages = {}
    for name, (icon, en, ru, members) in content11.CHAPTERS.items():
        members = members or rest[name]
        chapters.append({"id": name, "icon": k(icon), "items": [k(m) for m in members]})
        for out, title in zip(lang_extra, (en, ru)):
            out[f"guide.kinetika.chapter.{name}"] = title
        for m in members:
            entry = (BLOCKS | ITEMS)[m]
            assert entry[2] or name == "decor", f"the handbook does not explain {m}"
            page = {"recipes": made.get(k(m), []), "used": used.get(k(m), [])[:14]}
            if m in content11.CONNECT:
                page["connect"] = content11.CONNECT[m]
            pages[k(m)] = page
    functional = {n for c in ("power", "transmission", "machines", "world", "logistics") for n in content11.CHAPTERS[c][3]}
    assert not functional - set(content11.CONNECT), functional - set(content11.CONNECT)
    assert {k(n) for n in [*BLOCKS, *ITEMS]} == set(pages), {k(n) for n in [*BLOCKS, *ITEMS]} ^ set(pages)
    for name, texts in content11.CONNECT_TEXT.items():
        for out, text in zip(lang_extra, texts):
            out["guide.kinetika.connect." + name] = text
    path = ASSETS / "guide.json"
    path.write_text(json.dumps({"chapters": chapters, "pages": pages}, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    for code, extra in zip(("en_us", "ru_ru"), lang_extra):
        path = ASSETS / f"lang/{code}.json"
        write(path, json.loads(path.read_text(encoding="utf-8")) | extra)


def check():
    """Everything except the creative motor must be obtainable starting from vanilla items."""
    have = {"kinetika:raw_tin", "kinetika:tin_ore", "kinetika:deepslate_tin_ore", "kinetika:tungsten_ore", "kinetika:deepslate_tungsten_ore", "kinetika:raw_tungsten", "kinetika:bauxite",
            *(k(n) for n in BLOCKS if n in ("rock_salt", "sulfur_ore", "fluorite_ore", "sphalerite_ore", "cinnabar_ore", "titanium_ore", "pegmatite_ore", "monazite_ore", "platinum_ore", "uranium_ore"))}
    ok = lambda i: not i.startswith("kinetika:") or i in have
    needs = {"pressing": ["mechanical_press", "depot"], "mixing": ["mechanical_mixer", "basin"], "milling": ["millstone", "hand_crank"], "crushing": ["crusher"],
             "alloying": ["alloy_smelter"], "rolling": ["rolling_mill"], "centrifuging": ["centrifuge"], "washing": ["mechanical_fan"], "sawing": ["mechanical_saw"],
             "blending": ["fluid_mixer"], "carbonating": ["carbonator"], "baking": ["industrial_oven"], "cooking": ["candy_cooker"], "freezing": ["freezer"],
             "turning": ["lathe"], "polishing": ["polisher"], "compacting": ["compactor"], "sifting": ["sifter"], "crystallizing": ["crystallizer"], "molding": ["molding_press"], "weaving": ["mechanical_loom"],
             "painting": ["painting_machine"], "assembling": ["assembler"], "fermenting": ["fermenter"], "brewing": ["brewing_machine"], "frying": ["deep_fryer"],
             "reacting": ["chemical_reactor"], "electrolyzing": ["electrolyzer"], "separating": ["element_separator"], "distilling": ["air_separator"], "fusing": ["particle_accelerator"]}
    # liquids: what comes out of the machine once its input can be made
    chain = {"kinetika:refined_oil_bucket": ["kinetika:oil_refinery", "kinetika:crude_oil_bucket"], "kinetika:diesel_bucket": ["kinetika:diesel_machine", "kinetika:refined_oil_bucket"],
             "kinetika:diesel_canister": ["kinetika:diesel_bucket", "kinetika:canister"], "kinetika:mainspring": ["kinetika:spring", "kinetika:winding_station"], "kinetika:depleted_fuel_rod": ["kinetika:fuel_rod", "kinetika:nuclear_reactor"]}
    have.add("kinetika:crude_oil_bucket")  # found in caves
    grew = True
    while grew:
        grew = False
        for r in recipes.OUT.values():
            kind = r["type"].split(":")[1]
            ins = [ingredient(i["ingredient"]) for i in r["inputs"]] + ([r["fluid"] + "_bucket"] if "fluid" in r else []) if "inputs" in r else r.get("ingredients") or (list(r["key"].values()) if "key" in r else [r["ingredient"]])
            outs = [o["id"] for o in r.get("outputs", [])] or [r["result"]["id"]]
            if all(map(ok, ins)) and all(k(m) in have for m in needs.get(kind, [])) and not set(outs) <= have:
                have |= set(outs)
                grew = True
        for made, wanted in chain.items():
            if made not in have and set(wanted) <= have:
                have.add(made)
                grew = True
    missing = {k(n) for n in [*BLOCKS, *ITEMS]} - have - {"kinetika:creative_motor"}
    assert not missing, f"unobtainable: {missing}"
    assert (len(BLOCKS), len(ITEMS)) == (416, 292), (len(BLOCKS), len(ITEMS))
    slots = {"reacting": 5, "electrolyzing": 2, "separating": 1, "distilling": 1, "fusing": 2, "compacting": 1, "assembling": 9}
    consumed = set()
    for name, recipe in recipes.OUT.items():
        ins = [i["ingredient"] for i in recipe.get("inputs", [])]
        assert len(ins) <= slots.get(name.split("/")[0], 9), f"too many inputs: {name}"
        consumed |= {i for i in [*map(ingredient, ins), *recipe.get("ingredients", []), *recipe.get("key", {}).values()]}
    print("elements without a use:", [e["symbol"] for e in elements.TABLE if k(e["id"]) not in consumed])
    natural = {o["id"] for n, recipe in recipes.OUT.items() if not n.startswith("fusing/") for o in recipe.get("outputs", [])}
    assert {e["n"] for e in elements.TABLE if k(e["id"]) not in natural} == content13.MADE, {e["symbol"] for e in elements.TABLE if k(e["id"]) not in natural}
    # every referenced texture exists, every texture is used
    used = set()
    for f in (ASSETS / "models").rglob("*.json"):
        used |= {t for t in json.loads(f.read_text()).get("textures", {}).values() if t.startswith("kinetika:")}
    for t in used:
        if not (ASSETS / f"textures/{t.split(':')[1]}.png").exists():
            missing.add(t)
    assert not missing, f"no texture: {sorted(missing)}"
    existing = {k(str(p.relative_to(ASSETS / "textures").with_suffix(""))) for p in (ASSETS / "textures").rglob("*.png")}
    print("unused textures:", sorted(t for t in existing - used if "/equipment/" not in t))
    # every model that an item or a block state asks for exists
    for f in [*(ASSETS / "items").glob("*.json"), *(ASSETS / "blockstates").glob("*.json")]:
        for m in re.findall(r'"model": "kinetika:([^"]+)"', f.read_text()):
            assert (ASSETS / f"models/{m}.json").exists(), f"{f.name}: no model {m}"
    for name, recipe in recipes.OUT.items():
        assert len(recipe.get("outputs", [])) <= (8 if name.startswith(("separating/", "distilling/")) else 4), f"too many outputs: {name}"
    for n in BLOCKS:
        assert (ASSETS / f"blockstates/{n}.json").exists(), n


if __name__ == "__main__":
    clean(DATA, RES / "data/minecraft", RES / "data/c", ASSETS / "lang")
    models.generate({"blocks": list(BLOCKS), "items": list(ITEMS)})
    lang()
    handbook()
    loot()
    tags()
    advancements()
    world()
    for name, recipe in recipes.OUT.items():
        write(DATA / f"recipe/{name}.json", recipe)
    check()
    print(len(BLOCKS), "blocks,", len(ITEMS), "items,", len(recipes.OUT), "recipes")
