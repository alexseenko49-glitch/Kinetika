#!/usr/bin/env python3
"""Regenerates every JSON asset of the mod: python3 tools/data/generate.py"""
from common import *
import content, models, recipes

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
        if name.endswith("_slab") or name == "steel_catwalk":
            entry["functions"] = [{"function": "minecraft:set_count", "count": 2, "add": False, "conditions": [
                {"condition": "minecraft:block_state_property", "block": k(name), "properties": {"type": "double"}}]}, decay]
        if name.endswith("tin_ore"):
            silk = {"condition": "minecraft:match_tool", "predicate": {"predicates": {"minecraft:enchantments": [{"enchantments": "minecraft:silk_touch", "levels": {"min": 1}}]}}}
            entry = {"type": "minecraft:alternatives", "children": [entry | {"conditions": [silk]}, {"type": "minecraft:item", "name": "kinetika:raw_tin", "functions": [
                {"function": "minecraft:apply_bonus", "enchantment": "minecraft:fortune", "formula": "minecraft:ore_drops"}, decay]}]}
        write(DATA / f"loot_table/blocks/{name}.json", {"type": "minecraft:block", "pools": [
            {"rolls": 1, "entries": [entry], "conditions": [] if "functions" in entry or "children" in entry else [{"condition": "minecraft:survives_explosion"}]}]})


def tags():
    def tag(ns, path, values):
        write(RES / f"data/{ns}/tags/{path}.json", {"values": values})
    all_blocks = [k(n) for n in BLOCKS]
    tag("minecraft", "block/mineable/pickaxe", all_blocks)
    tag("minecraft", "block/needs_stone_tool", ["kinetika:tin_ore", "kinetika:deepslate_tin_ore", "kinetika:raw_tin_block", "kinetika:tin_block", "kinetika:bronze_block"])
    tag("minecraft", "block/needs_iron_tool", ["kinetika:steel_block"])
    tag("kinetika", "block/mineable/clockwork_drill", ["#minecraft:mineable/pickaxe", "#minecraft:mineable/shovel"])
    for kind in ("block", "item"):
        tag("minecraft", kind + "/stairs", ["kinetika:steel_plating_stairs", "kinetika:bronze_tile_stairs"])
        tag("minecraft", kind + "/slabs", ["kinetika:steel_plating_slab", "kinetika:bronze_tile_slab"])
        tag("c", kind + "/ores/tin", ["kinetika:tin_ore", "kinetika:deepslate_tin_ore"])
        tag("c", kind + "/ores", ["#c:ores/tin"])
        for m in ("tin", "bronze", "steel"):
            tag("c", f"{kind}/storage_blocks/{m}", [f"kinetika:{m}_block"])
    for m in ("tin", "bronze", "steel"):
        tag("c", "item/ingots/" + m, [f"kinetika:{m}_ingot"])
        tag("c", "item/nuggets/" + m, [f"kinetika:{m}_nugget"])
    for m in ("tin", "bronze", "steel", "iron", "gold", "copper"):
        tag("c", "item/plates/" + m, [f"kinetika:{m}_sheet"])
    tag("c", "item/raw_materials/tin", ["kinetika:raw_tin"])
    tag("c", "item/tools/wrench", ["kinetika:wrench"])
    tag("minecraft", "item/enchantable/mining", ["kinetika:clockwork_drill"])


def advancements():
    for name, (parent, icon, item, frame, *_) in content.ADVANCEMENTS.items():
        key = f"advancements.kinetika.{name}."
        display = {"icon": {"id": k(icon)}, "title": {"translate": key + "title"}, "description": {"translate": key + "description"}, "frame": frame}
        if parent is None:
            display["background"] = "kinetika:block/tuff_casing"
        write(DATA / f"advancement/{name}.json", ({"parent": k(parent)} if parent else {}) | {"display": display, "criteria": {
            "has_item": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": k(item)}]}}}})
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
    write(DATA / "damage_type/blades.json", {"message_id": "kinetika.blades", "scaling": "never", "exhaustion": 0.1})


def check():
    """Everything except the creative motor must be obtainable starting from vanilla items."""
    have = {"kinetika:raw_tin", "kinetika:tin_ore", "kinetika:deepslate_tin_ore"}
    ok = lambda i: not i.startswith("kinetika:") or i in have
    needs = {"pressing": ["mechanical_press", "depot"], "mixing": ["mechanical_mixer", "basin"], "milling": ["millstone", "hand_crank"], "crushing": ["crusher"],
             "alloying": ["alloy_smelter"], "rolling": ["rolling_mill"], "centrifuging": ["centrifuge"], "washing": ["mechanical_fan"], "sawing": ["mechanical_saw"]}
    grew = True
    while grew:
        grew = False
        for r in recipes.OUT.values():
            kind = r["type"].split(":")[1]
            ins = [i["ingredient"] for i in r["inputs"]] if "inputs" in r else r.get("ingredients") or (list(r["key"].values()) if "key" in r else [r["ingredient"]])
            outs = [o["id"] for o in r.get("outputs", [])] or [r["result"]["id"]]
            if all(map(ok, ins)) and all(k(m) in have for m in needs.get(kind, [])) and not set(outs) <= have:
                have |= set(outs)
                grew = True
        if "kinetika:spring" in have and "kinetika:winding_station" in have and "kinetika:mainspring" not in have:
            have.add("kinetika:mainspring")
            grew = True
    missing = {k(n) for n in [*BLOCKS, *ITEMS]} - have - {"kinetika:creative_motor"}
    assert not missing, f"unobtainable: {missing}"
    assert (len(BLOCKS), len(ITEMS)) == (79, 39), (len(BLOCKS), len(ITEMS))
    # every referenced texture exists, every texture is used
    used = set()
    for f in (ASSETS / "models").rglob("*.json"):
        used |= {t for t in json.loads(f.read_text()).get("textures", {}).values() if t.startswith("kinetika:")}
    for t in used:
        assert (ASSETS / f"textures/{t.split(':')[1]}.png").exists(), t
    existing = {k(str(p.relative_to(ASSETS / "textures").with_suffix(""))) for p in (ASSETS / "textures").rglob("*.png")}
    print("unused textures:", sorted(existing - used))
    for n in BLOCKS:
        assert (ASSETS / f"blockstates/{n}.json").exists(), n


if __name__ == "__main__":
    clean(DATA, RES / "data/minecraft", RES / "data/c", ASSETS / "lang")
    models.generate({"blocks": list(BLOCKS), "items": list(ITEMS)})
    lang()
    loot()
    tags()
    advancements()
    world()
    for name, recipe in recipes.OUT.items():
        write(DATA / f"recipe/{name}.json", recipe)
    check()
    print(len(BLOCKS), "blocks,", len(ITEMS), "items,", len(recipes.OUT), "recipes")
