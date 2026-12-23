"""Crafting, smelting and machine recipes."""
from common import *

MC = "minecraft:"
LOGS = "#minecraft:logs"
PLANKS = "#minecraft:planks"
OUT = {}


def add(name, recipe):
    assert name not in OUT, name
    OUT[name] = recipe


def shaped(result, pattern, count=1, name=None, **key):
    add(name or result, {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": pattern, "key": {c: k(i) for c, i in key.items()}, "result": {"id": k(result), "count": count}})


def shapeless(result, ingredients, count=1, name=None):
    add(name or result, {"type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": [k(i) for i in ingredients], "result": {"id": k(result), "count": count}})


def smelt(result, ingredient, xp=0.5, blasting=True, kinds=None):
    for kind, time in kinds or ([("smelting", 200)] + ([("blasting", 100)] if blasting else [])):
        add(f"{kind}/{result.split(':')[-1]}_from_{ingredient.split(':')[-1]}", {"type": MC + kind, "category": "misc", "ingredient": k(ingredient), "result": {"id": k(result)}, "experience": xp, "cookingtime": time})


def machine(kind, name, inputs, outputs, time=100, water=0):
    """inputs / outputs: 'item', ('item', count) and for outputs ('item', count, chance)"""
    ins = [i if isinstance(i, tuple) else (i, 1) for i in inputs]
    outs = [o if isinstance(o, tuple) else (o, 1) for o in outputs]
    r = {"type": k(kind), "inputs": [{"ingredient": k(i), "count": c} for i, c in ins],
         "outputs": [{"id": k(o[0]), "count": o[1]} | ({"chance": o[2]} if len(o) > 2 else {}) for o in outs], "time": time}
    if water:
        r |= {"fluid": "minecraft:water", "fluid_amount": water}
    add(f"{kind}/{name}", r)


def storage(ingot, nugget, block):
    if nugget:
        shaped(ingot, ["###"] * 3, name=f"{ingot}_from_nuggets", **{"#": nugget})
        shapeless(nugget, [ingot], 9)
    shaped(block, ["###"] * 3, **{"#": ingot})
    shapeless(ingot, [block], 9, name=f"{ingot}_from_block")


# ---- metals
storage("tin_ingot", "tin_nugget", "tin_block")
storage("bronze_ingot", "bronze_nugget", "bronze_block")
storage("steel_ingot", "steel_nugget", "steel_block")
storage("raw_tin", None, "raw_tin_block")
storage("tuff_alloy", None, "tuff_alloy_block")
for ore in ("raw_tin", "tin_ore", "deepslate_tin_ore", "crushed_tin"):
    smelt("tin_ingot", ore, 0.7)
for m in ("iron", "gold", "copper"):
    smelt(MC + m + "_ingot", "crushed_" + m, 0.7)
smelt("bronze_ingot", "bronze_blend", 0.7)
smelt(MC + "bread", "dough", 0.35, kinds=[("smelting", 200), ("smoking", 100)])
shaped("tuff_alloy", ["TN", "NT"], 2, T=MC + "tuff", N=MC + "iron_nugget")
shaped("tuff_alloy", ["TN", "NT"], 2, name="tuff_alloy_from_tin", T=MC + "tuff", N="tin_nugget")
machine("mixing", "tuff_alloy", [(MC + "tuff", 2), (MC + "iron_nugget", 1)], [("tuff_alloy", 3)], 80)

# ---- parts
shaped("small_gear", [" A ", "APA", " A "], 2, A="tuff_alloy", P=PLANKS)
shaped("bronze_gear", [" B ", "BGB", " B "], B="bronze_ingot", G="small_gear")
shaped("steel_gear", [" S ", "SGS", " S "], S="steel_ingot", G="bronze_gear")
shaped("propeller", [" S ", "SGS", " S "], S="iron_sheet", G="small_gear")
shaped("saw_blade", [" S ", "SGS", " S "], S="steel_nugget", G="iron_sheet")
shaped("saw_blade", ["NSN", "SGS", "NSN"], name="saw_blade_from_iron", S="iron_sheet", G="small_gear", N=MC + "iron_nugget")
shaped("drill_head", [" I ", "III", "IGI"], I="iron_sheet", G="small_gear")
shaped("conveyor_belt", ["KKK", "LLL"], 2, K=MC + "dried_kelp", L=MC + "leather")
shaped("conveyor_belt", ["KKK", "KKK"], name="conveyor_belt_from_kelp", K=MC + "dried_kelp")
shaped("engine_piston", ["SSS", " R ", " G "], S="steel_sheet", R="steel_rod", G="bronze_gear")
shaped("precision_mechanism", ["WGW", "BSB", "WTW"], W="copper_wire", G="gold_sheet", B="bronze_gear", S="spring", T="tin_sheet")
shaped("item_filter", ["NWN", "WPW", "NWN"], 2, N="bronze_nugget", W="copper_wire", P=MC + "paper")

# ---- tools
shaped("wrench", ["I I", " A ", " R "], I=MC + "iron_ingot", A="tuff_alloy", R=MC + "red_dye")
shaped("clockwork_drill", ["  D", "MP ", "SM "], D="drill_head", M="steel_gear", P="precision_mechanism", S=MC + "stick")

# ---- casings and transmission
shapeless("tuff_casing", [LOGS, "tuff_alloy"])
shapeless("copper_casing", [LOGS, "copper_sheet"])
shapeless("bronze_casing", [LOGS, "bronze_sheet"])
shapeless("steel_casing", [LOGS, "steel_sheet"])
shaped("shaft", ["A", "A"], 8, A="tuff_alloy")
shapeless("cogwheel", ["shaft", PLANKS])
shapeless("large_cogwheel", ["shaft", PLANKS, PLANKS])
shaped("gearbox", [" C ", "CTC", " C "], C="cogwheel", T="tuff_casing")
shapeless("encased_shaft", ["shaft", "tuff_casing"])
shapeless("bronze_encased_shaft", ["shaft", "bronze_casing"])
shapeless("clutch", ["encased_shaft", MC + "redstone", "iron_sheet"])
shapeless("reverser", ["encased_shaft", MC + "redstone", "cogwheel"])
shaped("overdrive", ["L", "S", "C"], L="cogwheel", S="steel_casing", C="large_cogwheel")
shaped("reducer", ["L", "S", "C"], L="large_cogwheel", S="tuff_casing", C="cogwheel")
shaped("chain_drive", [" I ", "SCS", " I "], 2, I=MC + "iron_chain", S="shaft", C="steel_casing")
shaped("flywheel", ["SSS", "SHS", "SSS"], S="steel_ingot", H="shaft")
shapeless("speed_gauge", ["encased_shaft", MC + "compass"])
shapeless("stress_gauge", ["encased_shaft", MC + "compass", "tin_ingot"])
shapeless("kinetic_sensor", ["encased_shaft", MC + "comparator"])

# ---- generators
shaped("hand_crank", ["PPP", "  A"], P=PLANKS, A="shaft")
shaped("water_wheel", ["PPP", "PSP", "PPP"], P="#minecraft:wooden_slabs", S="shaft")
shaped("windmill", ["WTW", "TST", "WTW"], W="#minecraft:wool", T=MC + "stick", S="shaft")
shaped("steam_engine", [" P ", "PFP", "GCG"], P="engine_piston", F=MC + "blast_furnace", G="steel_gear", C="copper_casing")
shaped("thermal_engine", ["SGS", "MCM"], S="copper_sheet", G="bronze_gear", M=MC + "magma_block", C="tuff_casing")
shaped("spring_motor", ["S", "C", "G"], S="spring", C="bronze_casing", G="bronze_gear")

# ---- machines
shaped("millstone", ["S", "C", "G"], S=MC + "granite", C="tuff_casing", G="cogwheel")
shaped("crusher", ["GDG", "SCS"], G="bronze_gear", D=MC + "diamond", S="steel_sheet", C="steel_casing")
shaped("mechanical_press", ["S", "C", "I"], S="shaft", C="tuff_casing", I=MC + "iron_block")
shaped("mechanical_mixer", ["G", "C", "W"], G="cogwheel", C="copper_casing", W="iron_sheet")
shaped("basin", ["C C", "CCC"], C="copper_sheet")
shapeless("depot", ["tuff_casing", "tuff_alloy"], 2)
shaped("mechanical_saw", ["B", "C", "S"], B="saw_blade", C="tuff_casing", S="shaft")
shaped("mechanical_drill", ["D", "C", "S"], D="drill_head", C="tuff_casing", S="shaft")
shaped("mechanical_fan", ["P", "C", "S"], P="propeller", C="tuff_casing", S="shaft")
shaped("mechanical_placer", ["D", "C", "S"], D=MC + "dispenser", C="tuff_casing", S="shaft")
shaped("mechanical_harvester", ["III", "GCG"], I="iron_sheet", G="small_gear", C="tuff_casing")
shaped("mechanical_magnet", ["I I", "RCR", " S "], I=MC + "iron_ingot", R="copper_wire", C="steel_casing", S="shaft")
shaped("blade_rotor", [" I ", "ICI", " S "], I="steel_sheet", C="steel_casing", S="shaft")
shaped("alloy_smelter", ["CFC", "GTG"], C="copper_sheet", F=MC + "furnace", G="small_gear", T="tuff_casing")
shaped("centrifuge", ["TBT", "GCG"], T="tin_sheet", B=MC + "bucket", G="bronze_gear", C="steel_casing")
shaped("rolling_mill", ["SSS", "GCG"], S="steel_ingot", G="small_gear", C="tuff_casing")
shaped("sprinkler", ["NPN", " C ", " S "], N="copper_sheet", P="fluid_pipe", C="copper_casing", S="shaft")
shaped("auto_fisher", ["F", "C", "G"], F=MC + "fishing_rod", C="copper_casing", G="bronze_gear")
shaped("winding_station", ["S", "C", "G"], S="steel_rod", C="bronze_casing", G="bronze_gear")

# ---- logistics and fluids
shaped("conveyor", ["BBB", "SAS"], 6, B="conveyor_belt", S="shaft", A="tuff_alloy")
shaped("fast_conveyor", ["CCC", "BGB", "CCC"], 6, C="conveyor", B="bronze_sheet", G="bronze_gear")
shapeless("splitter", ["tuff_casing", "small_gear", MC + "hopper"])
shaped("chute", ["I I", "I I", " I "], 4, I="iron_sheet")
shapeless("filter_chute", ["chute", "item_filter"])
shaped("extractor", ["C", "H", "G"], 2, C="copper_sheet", H=MC + "hopper", G="small_gear")
shaped("item_vault", ["SSS", "CHC", "SSS"], S="iron_sheet", C="steel_casing", H=MC + "chest")
shaped("ejector", ["SSS", " P ", "GCG"], S="iron_sheet", P=MC + "piston", G="small_gear", C="tuff_casing")
shaped("fluid_pipe", ["CCC", "   ", "CCC"], 8, C="copper_sheet")
shaped("fluid_tank", ["CGC", "G G", "CGC"], C="copper_sheet", G=MC + "glass")
shaped("mechanical_pump", ["P", "G", "P"], P="fluid_pipe", G="cogwheel")

# ---- decoration
shaped("kinetic_lamp", ["GWG", "WCW", "GWG"], G=MC + "glass", W="copper_wire", C="bronze_casing")
shaped("industrial_lamp", ["SGS", "GLG", "SGS"], 4, S="steel_nugget", G=MC + "glowstone_dust", L=MC + "glass")
shaped("steel_plating", ["SS", "SS"], 8, S="steel_sheet")
shaped("bronze_tiles", ["SS", "SS"], 8, S="bronze_sheet")
for base, prefix in (("steel_plating", "steel_plating"), ("bronze_tiles", "bronze_tile")):
    shaped(prefix + "_stairs", ["#  ", "## ", "###"], 4, **{"#": base})
    shaped(prefix + "_slab", ["###"], 6, **{"#": base})
    for r, c in (("_stairs", 1), ("_slab", 2)):
        add(f"{prefix}{r}_stonecutting", {"type": MC + "stonecutting", "ingredient": k(base), "result": {"id": k(prefix + r), "count": c}})
shaped("factory_bricks", ["BBB", "BNB", "BBB"], 8, B=MC + "bricks", N="steel_nugget")
shaped("hazard_block", ["YSB", "SSS", "BSY"], 8, Y=MC + "yellow_dye", B=MC + "black_dye", S="steel_sheet")
shaped("gear_panel", ["GSG", "SPS", "GSG"], 4, G="small_gear", S="steel_sheet", P="bronze_gear")
shaped("steel_grate", [" S ", "S S", " S "], 4, S="steel_sheet")
shaped("steel_catwalk", ["BBB"], 6, B="steel_grate")
shaped("steel_bars", ["###", "###"], 16, **{"#": "steel_ingot"})
shaped("industrial_glass", ["GGG", "GSG", "GGG"], 8, G=MC + "glass", S="steel_nugget")
shaped("framed_bronze_glass", ["GGG", "GSG", "GGG"], 8, G=MC + "glass", S="bronze_nugget")

# ---- machines: milling (gentle) and crushing (double yield)
for m in ("iron", "gold", "copper"):
    machine("milling", "raw_" + m, [MC + "raw_" + m], [("crushed_" + m, 1), ("crushed_" + m, 1, 0.25)], 160)
    machine("crushing", "raw_" + m, [MC + "raw_" + m], [("crushed_" + m, 2), ("crushed_tin" if m == "copper" else "crushed_copper", 1, 0.1)], 120)
    ore = [MC + m + "_ore", MC + "deepslate_" + m + "_ore"]
    for o in ore:
        n = 5 if m == "copper" else 2
        machine("crushing", o.split(":")[1], [o], [("crushed_" + m, n), ("crushed_" + m, 1, 0.5), (MC + "cobblestone", 1, 0.15)], 200)
machine("milling", "raw_tin", ["raw_tin"], [("crushed_tin", 1), ("crushed_tin", 1, 0.25)], 160)
machine("crushing", "raw_tin", ["raw_tin"], [("crushed_tin", 2), ("crushed_iron", 1, 0.1)], 120)
for o in ("tin_ore", "deepslate_tin_ore"):
    machine("crushing", o, [o], [("crushed_tin", 2), ("crushed_tin", 1, 0.5), (MC + "cobblestone", 1, 0.15)], 200)
for o, r, n in (("coal", "coal", 2), ("diamond", "diamond", 2), ("emerald", "emerald", 2), ("redstone", "redstone", 8), ("lapis", "lapis_lazuli", 12)):
    for p in ("", "deepslate_"):
        machine("crushing", f"{p}{o}_ore", [f"{MC}{p}{o}_ore"], [(MC + r, n), (MC + r, 1, 0.5)], 250)
machine("crushing", "nether_quartz_ore", [MC + "nether_quartz_ore"], [(MC + "quartz", 3), (MC + "quartz", 1, 0.5)], 200)
machine("milling", "coal", [MC + "coal"], [("coal_dust", 1)], 80)
machine("milling", "charcoal", [MC + "charcoal"], [("coal_dust", 1)], 80)
machine("milling", "wheat", [MC + "wheat"], [("wheat_flour", 1), ("wheat_flour", 1, 0.25), (MC + "wheat_seeds", 1, 0.25)], 60)
machine("milling", "bone", [MC + "bone"], [(MC + "bone_meal", 4), (MC + "bone_meal", 2, 0.5)], 60)
machine("milling", "sugar_cane", [MC + "sugar_cane"], [(MC + "sugar", 2), (MC + "sugar", 1, 0.25)], 40)
machine("milling", "blaze_rod", [MC + "blaze_rod"], [(MC + "blaze_powder", 3), (MC + "blaze_powder", 2, 0.25)], 100)
for kind, t in (("milling", 200), ("crushing", 80)):
    machine(kind, "cobblestone", [MC + "cobblestone"], [(MC + "gravel", 1)], t)
    machine(kind, "gravel", [MC + "gravel"], [(MC + "sand", 1), (MC + "flint", 1, 0.2)], t)
    machine(kind, "sandstone", [MC + "sandstone"], [(MC + "sand", 3 if kind == "crushing" else 2)], t)
machine("crushing", "deepslate", [MC + "deepslate"], [(MC + "tuff", 1)], 80)
machine("crushing", "cobbled_deepslate", [MC + "cobbled_deepslate"], [(MC + "tuff", 1)], 80)
machine("crushing", "tuff", [MC + "tuff"], [(MC + "gravel", 1), (MC + "iron_nugget", 1, 0.12), ("tin_nugget", 1, 0.12)], 100)
machine("crushing", "netherrack", [MC + "netherrack"], [(MC + "gravel", 1, 0.5), (MC + "gold_nugget", 1, 0.08)], 60)
machine("crushing", "amethyst_block", [MC + "amethyst_block"], [(MC + "amethyst_shard", 4)], 100)
machine("crushing", "glowstone", [MC + "glowstone"], [(MC + "glowstone_dust", 4)], 60)
for f, d in (("dandelion", "yellow"), ("poppy", "red"), ("cornflower", "blue"), ("blue_orchid", "light_blue"), ("allium", "magenta"), ("azure_bluet", "light_gray"),
             ("red_tulip", "red"), ("orange_tulip", "orange"), ("pink_tulip", "pink"), ("oxeye_daisy", "light_gray"), ("lily_of_the_valley", "white"), ("wither_rose", "black")):
    machine("milling", f, [MC + f], [(f"{MC}{d}_dye", 2), (f"{MC}{d}_dye", 1, 0.25)], 50)

# pressing
for m in ("iron", "gold", "copper"):
    machine("pressing", m + "_sheet", [MC + m + "_ingot"], [m + "_sheet"], 40)
for m in ("tin", "bronze", "steel"):
    machine("pressing", m + "_sheet", [m + "_ingot"], [m + "_sheet"], 40)
machine("pressing", "paper", [(MC + "sugar_cane", 1)], [(MC + "paper", 1)], 40)
machine("pressing", "packed_mud", [MC + "mud"], [(MC + "packed_mud", 1)], 40)

# mixing
machine("mixing", "bronze_blend", [("crushed_copper", 3), ("crushed_tin", 1)], [("bronze_blend", 4)], 120)
machine("mixing", "dough", [("wheat_flour", 2)], [("dough", 2)], 80, 250)
machine("mixing", "machine_oil", [(MC + "dried_kelp", 4), (MC + "slime_ball", 1), (MC + "glass_bottle", 1)], [("machine_oil", 1)], 160, 250)
machine("mixing", "machine_oil_from_seeds", [(MC + "wheat_seeds", 16), (MC + "honeycomb", 1), (MC + "glass_bottle", 1)], [("machine_oil", 1)], 160)
machine("mixing", "mud", [(MC + "dirt", 1)], [(MC + "mud", 1)], 40, 250)
machine("mixing", "clay", [(MC + "sand", 1), (MC + "gravel", 1), (MC + "bone_meal", 1)], [(MC + "clay", 2)], 100, 500)
machine("mixing", "gunpowder", [("coal_dust", 1), (MC + "blaze_powder", 1), (MC + "bone_meal", 1)], [(MC + "gunpowder", 3)], 120)

# alloying
machine("alloying", "bronze_ingot", [(MC + "copper_ingot", 3), ("tin_ingot", 1)], [("bronze_ingot", 4)], 200)
machine("alloying", "bronze_from_blend", ["bronze_blend"], ["bronze_ingot"], 50)
machine("alloying", "steel_ingot", [(MC + "iron_ingot", 1), ("coal_dust", 2)], [("steel_ingot", 1)], 240)
machine("alloying", "steel_from_crushed", [("crushed_iron", 1), ("coal_dust", 2)], [("steel_ingot", 1)], 280)
machine("alloying", "netherite_ingot", [(MC + "netherite_scrap", 3), (MC + "gold_ingot", 3)], [(MC + "netherite_ingot", 1)], 800)

# rolling
machine("rolling", "copper_wire", ["copper_sheet"], [("copper_wire", 2)], 80)
machine("rolling", "steel_rod", ["steel_ingot"], [("steel_rod", 2)], 80)
machine("rolling", "spring", ["steel_rod"], [("spring", 1)], 80)
machine("rolling", "iron_bars", ["iron_sheet"], [(MC + "iron_bars", 4)], 80)
machine("rolling", "iron_chain", [MC + "iron_ingot"], [(MC + "iron_chain", 2)], 80)

# centrifuge
machine("centrifuging", "bronze_blend", [("bronze_blend", 4)], [("crushed_copper", 3), ("crushed_tin", 1)], 160)
machine("centrifuging", "magma_cream", [MC + "magma_cream"], [(MC + "slime_ball", 1), (MC + "blaze_powder", 1)], 120)
machine("centrifuging", "honey_block", [MC + "honey_block"], [(MC + "sugar", 6), (MC + "honeycomb", 1, 0.5)], 160)
machine("centrifuging", "soul_sand", [MC + "soul_sand"], [(MC + "sand", 1), (MC + "quartz", 1, 0.2), (MC + "gold_nugget", 1, 0.1)], 160)
machine("centrifuging", "red_sand", [MC + "red_sand"], [(MC + "sand", 1), (MC + "iron_nugget", 1, 0.25), (MC + "gold_nugget", 1, 0.1)], 120)
machine("centrifuging", "mud", [MC + "mud"], [(MC + "clay_ball", 2), (MC + "dirt", 1, 0.25)], 100)

# washing: nine nuggets or a little more
for m in ("iron", "gold", "copper"):
    machine("washing", "crushed_" + m, ["crushed_" + m], [(MC + m + "_nugget", 10), (MC + m + "_nugget", 4, 0.5)])
machine("washing", "crushed_tin", ["crushed_tin"], [("tin_nugget", 10), ("tin_nugget", 4, 0.5)])
machine("washing", "gravel", [MC + "gravel"], [(MC + "flint", 1, 0.25), (MC + "iron_nugget", 1, 0.12), ("tin_nugget", 1, 0.12)])
machine("washing", "sand", [MC + "sand"], [(MC + "clay_ball", 1, 0.25), (MC + "gold_nugget", 1, 0.03)])
machine("washing", "dirt", [MC + "dirt"], [(MC + "mud", 1)])

# sawing
WOODS = [(w, f"#minecraft:{w}_logs") for w in ("oak", "spruce", "birch", "jungle", "acacia", "dark_oak", "mangrove", "cherry", "pale_oak")]
WOODS += [("crimson", "#minecraft:crimson_stems"), ("warped", "#minecraft:warped_stems")]
for wood, tag in WOODS:
    machine("sawing", wood + "_planks", [tag], [(f"{MC}{wood}_planks", 6)], 60)
machine("sawing", "bamboo_planks", ["#minecraft:bamboo_blocks"], [(MC + "bamboo_planks", 3)], 60)
machine("sawing", "sticks", [PLANKS], [(MC + "stick", 3)], 30)
