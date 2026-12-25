"""Crafting, smelting and machine recipes."""
from common import *
import content11 as v11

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


def machine(kind, name, inputs, outputs, time=100, water=0, fluid="minecraft:water"):
    """inputs / outputs: 'item', ('item', count) and for outputs ('item', count, chance)"""
    ins = [i if isinstance(i, tuple) else (i, 1) for i in inputs]
    outs = [o if isinstance(o, tuple) else (o, 1) for o in outputs]
    r = {"type": k(kind), "inputs": [{"ingredient": i if isinstance(i, dict) else k(i), "count": c} for i, c in ins],
         "outputs": [{"id": k(o[0]), "count": o[1]} | ({"chance": o[2]} if len(o) > 2 else {}) for o in outs], "time": time}
    if water:
        r |= {"fluid": k(fluid), "fluid_amount": water}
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

# ================================================================ version 1.1
WATER_BOTTLE = {"fabric:type": "fabric:components", "base": MC + "potion", "components": {MC + "potion_contents": {"potion": MC + "water"}}}
EGG = "#minecraft:eggs"
BOTTLE, SUGAR, BUCKET, MILK, BERRY = MC + "glass_bottle", MC + "sugar", MC + "bucket", MC + "milk_bucket", MC + "sweet_berries"

# ---- parts
smelt("silicon", MC + "quartz", 0.3)
machine("alloying", "silicon", [(MC + "sand", 2), ("coal_dust", 1)], [("silicon", 1)], 160)
shaped("solar_cell", ["GGG", "SSS", "WWW"], 2, G=MC + "glass", S="silicon", W="copper_wire")
shaped("circuit_board", ["WRW", "SGS"], W="copper_wire", R=MC + "redstone", S="silicon", G="gold_sheet")
shaped("copper_coil", ["WWW", "WNW", "WWW"], 2, W="copper_wire", N=MC + "iron_nugget")
shaped("fuel_injector", [" N ", "SBS", " N "], 2, N="bronze_nugget", S="steel_nugget", B="bronze_sheet")
machine("mixing", "rubber", [("coal_dust", 1)], [("rubber", 2)], 100, 250, "crude_oil")
machine("mixing", "plastic", [("coal_dust", 1)], [("plastic", 2)], 100, 250, "refined_oil")
shaped("conveyor_belt", ["RRR"], 3, name="conveyor_belt_from_rubber", R="rubber")
shaped("canister", [" N ", "SDS", "SSS"], S="iron_sheet", N="steel_nugget", D=MC + "red_dye")
shapeless("blueprint_guide", [MC + "paper", MC + "paper", MC + "blue_dye", "tuff_alloy"])

# ---- transmission and energy
shapeless("steel_cogwheel", ["shaft", "steel_nugget", "steel_nugget", "steel_nugget"])
shapeless("large_steel_cogwheel", ["shaft", "steel_sheet", "steel_sheet"])
shaped("curved_shaft", ["SA", " S"], 2, S="shaft", A="tuff_alloy")
shaped("bronze_curved_shaft", ["SA", " S"], 2, S="shaft", A="bronze_nugget")
shapeless("copper_encased_shaft", ["shaft", "copper_casing"])
shapeless("steel_encased_shaft", ["shaft", "steel_casing"])
shaped("solar_panel", ["CCC", "WTW", " S "], C="solar_cell", W="copper_wire", T="tuff_casing", S="shaft")
shaped("bronze_solar_panel", ["CCC", "CPC", " B "], C="solar_cell", P="solar_panel", B="bronze_casing")
shaped("steel_solar_panel", ["CBC", "CPC", " S "], C="solar_cell", B="circuit_board", P="bronze_solar_panel", S="steel_casing")
shaped("oil_refinery", ["PTP", "ICI", "GFG"], P="fluid_pipe", T="fluid_tank", I="fuel_injector", C="copper_casing", G="bronze_gear", F=MC + "furnace")
shaped("diesel_machine", ["PTP", "ICI", "GKG"], P="fluid_pipe", T="fluid_tank", I="fuel_injector", C="bronze_casing", G="steel_gear", K="copper_coil")
shaped("diesel_generator", ["PIP", "KCK", "GFG"], P="engine_piston", I="fuel_injector", K="copper_coil", C="steel_casing", G="steel_gear", F="flywheel")
shaped("steel_fluid_tank", ["SGS", "GTG", "SGS"], S="steel_sheet", G=MC + "glass", T="fluid_tank")
shaped("express_conveyor", ["CCC", "RGR", "CCC"], 6, C="fast_conveyor", R="rubber", G="steel_gear")
shaped("incinerator", ["IBI", "SCS", "ILI"], I="iron_sheet", B="steel_bars", S="steel_nugget", C="steel_casing", L=MC + "lava_bucket")

# ---- kitchen machines
shaped("fluid_mixer", [" P ", "GCG", " K "], P="propeller", G=MC + "glass", C="copper_casing", K="copper_coil")
shaped("carbonator", ["TBT", "GCG"], T="tin_sheet", B=MC + "bucket", G="small_gear", C="copper_casing")
shaped("industrial_oven", ["SBS", "KCK"], S="iron_sheet", B=MC + "smoker", K="copper_coil", C="steel_casing")
shaped("candy_cooker", ["BUB", "GCG"], B="bronze_sheet", U=MC + "cauldron", G="small_gear", C="bronze_casing")
shaped("freezer", ["TIT", "KCK"], T="tin_sheet", I=MC + "packed_ice", K="circuit_board", C="copper_casing")

# ---- drinks and food
machine("carbonating", "carbonated_water", [WATER_BOTTLE], [("carbonated_water", 1)], 60)
machine("blending", "sweet_soda", [("carbonated_water", 1), (SUGAR, 1), (MC + "black_dye", 2), ("jelly", 1)], [("sweet_soda", 1)], 100)
machine("blending", "apple_juice", [(MC + "apple", 2), (BOTTLE, 1)], [("apple_juice", 1)], 80)
machine("blending", "berry_juice", [(BERRY, 4), (BOTTLE, 1)], [("berry_juice", 1)], 80, 250)
machine("blending", "melon_juice", [(MC + "melon_slice", 4), (BOTTLE, 1)], [("melon_juice", 1)], 80)
machine("blending", "carrot_juice", [(MC + "carrot", 3), (BOTTLE, 1)], [("carrot_juice", 1)], 80, 250)
machine("blending", "berry_soda", [("carbonated_water", 1), (SUGAR, 1), (BERRY, 3)], [("berry_soda", 1)], 100)
machine("blending", "honey_soda", [("carbonated_water", 1), (MC + "honey_bottle", 1)], [("honey_soda", 1), (BOTTLE, 1)], 100)
machine("blending", "energy_drink", [("carbonated_water", 1), (SUGAR, 2), (MC + "glowstone_dust", 1), (MC + "redstone", 1)], [("energy_drink", 1), (BOTTLE, 1)], 120)
machine("blending", "cocoa", [(MILK, 1), (MC + "cocoa_beans", 2), (BOTTLE, 3)], [("cocoa", 3), (BUCKET, 1)], 120)
machine("blending", "milkshake", [(MILK, 1), ("ice_cream", 1), (BOTTLE, 3)], [("milkshake", 3), (BUCKET, 1)], 120)
machine("milling", "cocoa_beans", [MC + "cocoa_beans"], [("cocoa_powder", 2)], 50)
machine("cooking", "gelatin", [(MC + "bone", 1)], [("gelatin", 2)], 100)
machine("cooking", "jelly", [("gelatin", 1), (SUGAR, 1), (BERRY, 1)], [("jelly", 2)], 120)
machine("cooking", "caramel", [(SUGAR, 4)], [("caramel", 4)], 120)
machine("cooking", "marshmallow", [("gelatin", 1), (SUGAR, 2)], [("marshmallow", 3)], 120)
machine("cooking", "chocolate_bar", [("cocoa_powder", 2), (SUGAR, 1), (MILK, 1)], [("chocolate_bar", 4), (BUCKET, 1)], 160)
machine("cooking", "cheese", [(MILK, 1)], [("cheese", 3), (BUCKET, 1)], 160)
shaped("lollipop", ["RC", "S "], R=MC + "red_dye", C="caramel", S=MC + "stick")
machine("freezing", "ice_cream", [(MILK, 1), (SUGAR, 1), (MC + "snowball", 2)], [("ice_cream", 3), (BUCKET, 1)], 160)
machine("freezing", "chocolate_ice_cream", [(MILK, 1), (SUGAR, 1), (MC + "snowball", 2), ("cocoa_powder", 1)], [("chocolate_ice_cream", 3), (BUCKET, 1)], 160)
machine("freezing", "berry_ice_cream", [(MILK, 1), (SUGAR, 1), (MC + "snowball", 2), (BERRY, 2)], [("berry_ice_cream", 3), (BUCKET, 1)], 160)
machine("freezing", "ice", [(MC + "snow_block", 1)], [(MC + "ice", 1)], 80)
machine("freezing", "packed_ice", [(MC + "ice", 4)], [(MC + "packed_ice", 1)], 120)
machine("baking", "bread", [("dough", 1)], [(MC + "bread", 1)], 80)
machine("baking", "burger_bun", [("dough", 1), (MC + "wheat_seeds", 1)], [("burger_bun", 1)], 100)
machine("baking", "donut", [("dough", 1), (SUGAR, 1), (BERRY, 1)], [("donut", 2)], 100)
machine("baking", "croissant", [("dough", 2), (EGG, 1)], [("croissant", 3)], 100)
machine("baking", "waffle", [("wheat_flour", 2), (EGG, 1), (SUGAR, 1)], [("waffle", 3)], 100)
machine("baking", "pancakes", [("wheat_flour", 3), (EGG, 1), (MILK, 1)], [("pancakes", 3), (BUCKET, 1)], 120)
machine("baking", "french_fries", [(MC + "potato", 2)], [("french_fries", 2)], 80)
machine("baking", "pizza", [("dough", 1), ("cheese", 1), (MC + "beetroot", 1)], [("pizza", 3)], 140)
shaped("burger", ["B", "M", "K"], B="burger_bun", M=MC + "cooked_beef", K="cheese", name="burger_plain")
shapeless("burger", ["burger_bun", MC + "cooked_beef", "cheese", MC + "dried_kelp"], 2)

# ---- decoration
def cut(result, base, count):
    add(f"{result}_stonecutting", {"type": MC + "stonecutting", "ingredient": k(base), "result": {"id": k(result), "count": count}})


shaped("copper_plating", ["SS", "SS"], 8, S="copper_sheet")
shaped("tin_tiles", ["SS", "SS"], 8, S="tin_sheet")
shaped("dark_factory_bricks", ["BBB", "BCB", "BBB"], 8, B="factory_bricks", C="coal_dust")
shaped("kitchen_tiles", ["TQT", "QTQ", "TQT"], 8, T=MC + "white_terracotta", Q=MC + "quartz")
shaped("checkered_tiles", ["KB", "BK"], 4, K="kitchen_tiles", B=MC + "polished_blackstone")
machine("mixing", "reinforced_concrete", [(MC + "gravel", 4), (MC + "sand", 4), ("steel_rod", 1)], [("reinforced_concrete", 8)], 160, 1000)
machine("mixing", "asphalt", [(MC + "gravel", 8)], [("asphalt", 8)], 120, 250, "crude_oil")
for prefix, base in {"copper_plating": "copper_plating", "tin_tile": "tin_tiles", "hazard": "hazard_block", "factory_brick": "factory_bricks", "dark_factory_brick": "dark_factory_bricks",
                     "kitchen_tile": "kitchen_tiles", "reinforced_concrete": "reinforced_concrete"}.items():
    shaped(prefix + "_stairs", ["#  ", "## ", "###"], 4, **{"#": base})
    shaped(prefix + "_slab", ["###"], 6, **{"#": base})
    cut(prefix + "_stairs", base, 1)
    cut(prefix + "_slab", base, 2)
shaped("asphalt_slab", ["###"], 6, **{"#": "asphalt"})
for b in ("factory_brick", "dark_factory_brick"):
    shaped(b + "_wall", ["###", "###"], 6, **{"#": b + "s"})
    cut(b + "_wall", b + "s", 1)
shaped("steel_beam", ["S", "R", "S"], 6, S="steel_sheet", R="steel_rod")
shaped("steel_truss", ["R R", " S ", "R R"], 8, R="steel_rod", S="steel_sheet")
shaped("bronze_pillar", ["#", "#"], 2, **{"#": "bronze_tiles"})
shaped("vent_block", ["SSS", "BBB", "SSS"], 6, S="steel_sheet", B="steel_bars")
shaped("control_panel", ["SPS", "RCR", "SPS"], 4, S="steel_sheet", P="plastic", R=MC + "redstone", C="circuit_board")
shaped("steel_framed_glass", ["GSG", "SGS", "GSG"], 5, G=MC + "glass", S="steel_nugget")
for g in ("industrial_glass", "framed_bronze_glass"):
    shaped(g + "_pane", ["###", "###"], 16, **{"#": g})
shaped("bronze_grate", [" S ", "S S", " S "], 4, S="bronze_sheet")
shaped("bronze_catwalk", ["BBB"], 6, B="bronze_grate")
shaped("bronze_bars", ["###", "###"], 16, **{"#": "bronze_ingot"})
shaped("steel_ladder", ["R R", "RRR", "R R"], 12, R="steel_rod")
shaped("steel_railing", ["RSR", "R R"], 8, R="steel_rod", S="steel_nugget")
for m in ("steel", "bronze"):
    shaped(m + "_door", ["SS", "SS", "SS"], 3, S=m + "_sheet")
    shaped(m + "_trapdoor", ["SSS", "SSS"], 4, S=m + "_sheet")
shaped("warning_lamp", ["SRS", "RLR", "SRS"], 4, S="steel_nugget", R=MC + "red_dye", L="industrial_lamp")
shaped("cool_lamp", ["SPS", "PLP", "SPS"], 4, S="steel_nugget", P="plastic", L=MC + "sea_lantern")
shaped("cool_lamp", ["STS", "TLT", "STS"], 2, name="cool_lamp_from_tin", S="steel_nugget", T="tin_nugget", L="industrial_lamp")
shaped("bronze_lantern", ["NNN", "NTN", "NNN"], N="bronze_nugget", T=MC + "torch")
for whole, part, back in (("jelly_block", "jelly", True), ("sugar_block", MC + "sugar", True), ("flour_sack", "wheat_flour", True), ("coal_dust_block", "coal_dust", True)):
    shaped(whole, ["###"] * 3, **{"#": part})
    shapeless(part, [whole], 9, name=part.split(":")[-1] + "_from_block")
shaped("soda_crate", ["SSS", "SSS", "PPP"], S="sweet_soda", P=PLANKS)
shapeless("sweet_soda", ["soda_crate"], 6, name="sweet_soda_from_crate")
for c in v11.COLORS:
    shaped("painted_plating_" + c, ["###", "#D#", "###"], 8, D=f"{MC}{c}_dye", **{"#": "steel_plating"})

# ================================================================ version 1.2
storage("tungsten_ingot", "tungsten_nugget", "tungsten_block")
storage("aluminium_ingot", "aluminium_nugget", "aluminium_block")
storage("raw_tungsten", None, "raw_tungsten_block")
for o in ("tungsten_ore", "deepslate_tungsten_ore"):
    machine("crushing", o, [o], [("crushed_tungsten", 2), ("crushed_tungsten", 1, 0.5), (MC + "cobblestone", 1, 0.15)], 300)
machine("crushing", "raw_tungsten", ["raw_tungsten"], [("crushed_tungsten", 2)], 240)
machine("crushing", "bauxite", ["bauxite"], [("alumina", 1), ("alumina", 1, 0.5), ("crushed_iron", 1, 0.1)], 120)
machine("crushing", "stone", [MC + "stone"], [("stone_dust", 2)], 80)
machine("alloying", "tungsten_ingot", [("crushed_tungsten", 1), ("coal_dust", 2)], [("tungsten_ingot", 1)], 400)
machine("alloying", "tungsten_from_raw", [("raw_tungsten", 1), ("coal_dust", 3)], [("tungsten_ingot", 1)], 500)
machine("alloying", "aluminium_ingot", [("alumina", 2), ("coal_dust", 1)], [("aluminium_ingot", 1)], 200)
machine("milling", "quartz", [MC + "quartz"], [("quartz_dust", 1)], 60)
machine("milling", "fern", [MC + "fern"], [("tea_leaves", 2)], 40)
machine("milling", "leaves", [("#minecraft:leaves", 2)], [("tea_leaves", 1)], 60)
for m in ("tungsten", "aluminium"):
    machine("pressing", m + "_sheet", [m + "_ingot"], [m + "_sheet"], 60)

# ---- parts
machine("turning", "bearing", ["steel_ingot"], [("bearing", 2)], 100)
machine("turning", "tungsten_rod", ["tungsten_ingot"], [("tungsten_rod", 2)], 160)
machine("turning", "sticks", [LOGS], [(MC + "stick", 20)], 60)
machine("turning", "lightning_rod", [(MC + "copper_ingot", 2)], [(MC + "lightning_rod", 1)], 80)
machine("turning", "blaze_rod", [(MC + "blaze_powder", 5)], [(MC + "blaze_rod", 1)], 120)
machine("rolling", "aluminium_can", ["aluminium_sheet"], [("aluminium_can", 4)], 60)
machine("polishing", "lens", [MC + "glass"], [("lens", 1)], 100)
for rough, fine in (("granite", "polished_granite"), ("diorite", "polished_diorite"), ("andesite", "polished_andesite"), ("cobbled_deepslate", "polished_deepslate"), ("blackstone", "polished_blackstone"),
                    ("tuff", "polished_tuff"), ("basalt", "polished_basalt"), ("stone", "smooth_stone"), ("sandstone", "smooth_sandstone"), ("quartz_block", "smooth_quartz")):
    machine("polishing", fine, [MC + rough], [(MC + fine, 1)], 40)
machine("polishing", "polished_bauxite", ["bauxite"], [("polished_bauxite", 1)], 40)
machine("molding", "ceramic_plate", [(MC + "clay_ball", 2), ("alumina", 1)], [("ceramic_plate", 2)], 100)
machine("molding", "brick", [(MC + "clay_ball", 4)], [(MC + "brick", 5)], 100)
machine("molding", "mud_bricks", [(MC + "packed_mud", 2)], [(MC + "mud_bricks", 3)], 60)
machine("molding", "nether_brick", [(MC + "netherrack", 2)], [(MC + "nether_brick", 3)], 80)
machine("molding", "conveyor_belt", [("rubber", 2)], [("conveyor_belt", 3)], 80)
machine("molding", "bauxite_bricks", [("bauxite", 4)], [("bauxite_bricks", 6)], 80)
machine("molding", "metro_tiles", [("ceramic_plate", 1), (MC + "quartz", 1)], [("metro_tiles", 8)], 100)
machine("weaving", "cable", [("copper_wire", 1), ("rubber", 1)], [("cable", 2)], 60)
machine("weaving", "wool", [(MC + "string", 3)], [(MC + "white_wool", 1)], 60)
machine("weaving", "string", ["#minecraft:wool"], [(MC + "string", 3)], 60)
machine("weaving", "cobweb", [(MC + "string", 5), (MC + "slime_ball", 1)], [(MC + "cobweb", 1)], 100)
machine("weaving", "lead", [(MC + "string", 4), (MC + "leather", 1)], [(MC + "lead", 2)], 80)
machine("weaving", "hemp_leather", [(MC + "vine", 4), (MC + "string", 1)], [(MC + "leather", 1)], 120)
machine("compacting", "biomass_from_leaves", [("#minecraft:leaves", 8)], [("biomass", 1)], 60)
for i, n in (("wheat_seeds", 16), ("wheat", 6), ("sugar_cane", 8), ("potato", 6), ("kelp", 12), ("rotten_flesh", 6), ("bamboo", 16)):
    machine("compacting", "biomass_from_" + i, [(MC + i, n)], [("biomass", 1)], 60)
machine("compacting", "stone", [("stone_dust", 4)], [(MC + "stone", 3)], 60)
machine("compacting", "diamond", [(MC + "coal_block", 16)], [(MC + "diamond", 1)], 1200)
machine("compacting", "bone_block", [(MC + "bone_meal", 6)], [(MC + "bone_block", 1)], 60)
machine("compacting", "obsidian", [(MC + "crying_obsidian", 1)], [(MC + "obsidian", 1)], 100)
machine("compacting", "blue_ice", [(MC + "packed_ice", 6)], [(MC + "blue_ice", 1)], 200)
machine("sifting", "gravel", [MC + "gravel"], [(MC + "flint", 1, 0.4), (MC + "iron_nugget", 2, 0.25), ("aluminium_nugget", 2, 0.15), ("tungsten_nugget", 1, 0.04)], 80)
machine("sifting", "sand", [MC + "sand"], [("quartz_dust", 1, 0.3), (MC + "gold_nugget", 1, 0.1), (MC + "prismarine_shard", 1, 0.03)], 80)
machine("sifting", "dirt", [MC + "dirt"], [(MC + "wheat_seeds", 1, 0.3), (MC + "clay_ball", 1, 0.2), (MC + "potato", 1, 0.05), (MC + "carrot", 1, 0.05)], 80)
machine("sifting", "stone_dust", ["stone_dust"], [("quartz_dust", 1, 0.2), (MC + "redstone", 1, 0.12), ("coal_dust", 1, 0.15), (MC + "emerald", 1, 0.004)], 60)
machine("sifting", "soul_sand", [MC + "soul_sand"], [(MC + "quartz", 1, 0.4), (MC + "nether_wart", 1, 0.05), (MC + "gold_nugget", 2, 0.2)], 80)
machine("crystallizing", "quartz", [("quartz_dust", 1), (MC + "sand", 1)], [(MC + "quartz", 2)], 300, 250)
machine("crystallizing", "amethyst_shard", [("quartz_dust", 2), (MC + "amethyst_shard", 1)], [(MC + "amethyst_shard", 3)], 400, 250)
machine("crystallizing", "prismarine_shard", [("quartz_dust", 1), (MC + "cyan_dye", 1)], [(MC + "prismarine_shard", 2)], 300, 250)
machine("crystallizing", "prismarine_crystals", [("quartz_dust", 1), (MC + "glowstone_dust", 1)], [(MC + "prismarine_crystals", 2)], 300, 250)
machine("crystallizing", "redstone", [("quartz_dust", 2), (MC + "redstone", 1)], [(MC + "redstone", 2)], 300, 250)
machine("crystallizing", "silicon", [("quartz_dust", 1), ("silicon", 1)], [("silicon", 3)], 300, 250)
machine("crystallizing", "echo_shard", [(MC + "sculk", 8), (MC + "amethyst_shard", 4), ("quartz_dust", 4)], [(MC + "echo_shard", 1)], 1200, 1000)
shaped("heating_element", ["WRW", "CCC"], 2, W="copper_wire", R=MC + "redstone", C="ceramic_plate")
shaped("tungsten_gear", [" T ", "TGT", " T "], T="tungsten_ingot", G="steel_gear")
machine("assembling", "processor_chip", [("circuit_board", 1), ("silicon", 2), ("gold_sheet", 1), (MC + "redstone", 2)], [("processor_chip", 1)], 300)
machine("assembling", "drive_unit", [("copper_coil", 1), ("bearing", 1), ("aluminium_sheet", 1), ("cable", 1)], [("drive_unit", 1)], 240)
machine("assembling", "precision_mechanism", [("copper_wire", 4), ("gold_sheet", 1), ("bronze_gear", 1), ("spring", 1), ("bearing", 1)], [("precision_mechanism", 2)], 300)
machine("assembling", "circuit_board", [("copper_wire", 2), (MC + "redstone", 1), ("plastic", 1), ("silicon", 1)], [("circuit_board", 2)], 200)
machine("assembling", "engine_piston", [("steel_sheet", 2), ("steel_rod", 1), ("bearing", 1)], [("engine_piston", 1)], 200)
machine("assembling", "sushi", [(MC + "salmon", 1), (MC + "dried_kelp", 1), (MC + "wheat", 1)], [("sushi", 4)], 100)

# ---- casings, energy, transmission
shapeless("aluminium_casing", [LOGS, "aluminium_sheet"])
shapeless("tungsten_casing", [LOGS, "tungsten_sheet"])
shaped("treadmill", ["BBB", "SCS"], B="conveyor_belt", S="shaft", C="bronze_casing")
shaped("lightning_dynamo", ["GLG", "KTK", "WDW"], G=MC + "glass", L=MC + "lightning_rod", K="copper_coil", T="tungsten_casing", W="tungsten_gear", D="drive_unit")
shaped("biofuel_generator", ["PBP", "KCK", "GFG"], P="engine_piston", B=MC + "composter", K="copper_coil", C="copper_casing", G="bronze_gear", F=MC + "furnace")
shaped("spring_accumulator", ["MGM", "MCM", "MGM"], M="spring", G="bronze_gear", C="bronze_casing")
shaped("steel_flywheel", ["TST", "SFS", "TST"], T="tungsten_nugget", S="steel_sheet", F="flywheel")
shapeless("bronze_cogwheel", ["shaft", "bronze_nugget", "bronze_nugget", "bronze_nugget"])
shapeless("large_bronze_cogwheel", ["shaft", "bronze_sheet", "bronze_sheet"])
shaped("universal_gearbox", ["CBC", "BGB", "CBC"], C="steel_cogwheel", B="bearing", G="gearbox")
shaped("quad_overdrive", ["O", "B", "O"], O="overdrive", B="bearing")
shaped("quad_reducer", ["O", "B", "O"], O="reducer", B="bearing")
shapeless("inverted_clutch", ["clutch", MC + "redstone_torch"])
shapeless("glass_encased_shaft", ["shaft", "industrial_glass"], name="glass_encased_shaft")
shapeless("wooden_encased_shaft", ["shaft", PLANKS, PLANKS, "tin_nugget"])

# ---- machines
shaped("lathe", ["SRS", "GCG"], S="steel_sheet", R="steel_rod", G="bronze_gear", C="steel_casing")
shaped("polisher", ["SWS", "GCG"], S="aluminium_sheet", W=MC + "grindstone", G="bronze_gear", C="aluminium_casing")
shaped("compactor", ["PTP", "GCG"], P=MC + "piston", T="tungsten_block", G="steel_gear", C="tungsten_casing")
shaped("sifter", ["BBB", "GCG"], B="bronze_bars", G="small_gear", C="bronze_casing")
shaped("crystallizer", ["GLG", "KCK"], G=MC + "glass", L="lens", K="copper_coil", C="aluminium_casing")
shaped("molding_press", ["SPS", "GCG"], S="steel_sheet", P=MC + "piston", G="bronze_gear", C="steel_casing")
shaped("mechanical_loom", ["GLG", " C "], G="bronze_gear", L=MC + "loom", C="bronze_casing")
shaped("painting_machine", ["RYB", "SCS"], R=MC + "red_dye", Y=MC + "yellow_dye", B=MC + "blue_dye", S="aluminium_sheet", C="aluminium_casing")
shaped("assembler", ["PRP", "BCB", "GTG"], P="circuit_board", R="precision_mechanism", B="bearing", C="aluminium_casing", G="steel_gear", T=MC + "crafting_table")
shaped("fermenter", ["BUB", " C "], B="bronze_sheet", U=MC + "barrel", C="bronze_casing")
shaped("brewing_machine", ["THT", " C "], T="copper_sheet", H="heating_element", C="copper_casing")
shaped("deep_fryer", ["I I", "HCH"], I="steel_sheet", H="heating_element", C="steel_casing")
shaped("cobble_generator", ["WGL", " C "], W=MC + "water_bucket", G="steel_gear", L=MC + "lava_bucket", C="steel_casing")
shaped("tunnel_borer", ["DDD", "TPT", "GCG"], D="drill_head", T="tungsten_gear", P="drive_unit", G="tungsten_sheet", C="tungsten_casing")
shaped("milking_machine", ["RBR", "GCG"], R="rubber", B=MC + "bucket", G="small_gear", C="aluminium_casing")
shaped("shearing_machine", ["SBS", "GCG"], S=MC + "shears", B="saw_blade", G="small_gear", C="steel_casing")
shaped("animal_feeder", ["H H", "GCG"], H=MC + "hay_block", G="small_gear", C="bronze_casing")
shaped("growth_lamp", ["ALA", "LCL", "ALA"], A=MC + "amethyst_shard", L="lens", C="aluminium_casing")
shaped("xp_collector", ["LEL", "KCK"], L="lens", E=MC + "ender_pearl", K="copper_coil", C="tungsten_casing")
shaped("healing_station", ["LGL", "PCP"], L="lens", G=MC + "golden_apple", P="processor_chip", C="aluminium_casing")
shaped("tesla_coil", [" T ", "KKK", "KCK"], T="tungsten_block", K="copper_coil", C="steel_casing")
shaped("music_box", ["SNS", "GCG"], S="spring", N=MC + "note_block", G="bronze_gear", C="bronze_casing")
shaped("elevator", ["ABA", "UCU"], 2, A="aluminium_sheet", B=MC + "ender_pearl", U="drive_unit", C="aluminium_casing")
shaped("launch_pad", ["PPP", "SCS"], P="rubber", S="spring", C="tuff_casing")
shaped("siren", ["RLR", "NCN"], R=MC + "red_dye", L="industrial_lamp", N=MC + "note_block", C="tuff_casing")

# ---- logistics
shaped("lift_chute", ["C", "B", "C"], 2, C="chute", B="bearing")
shaped("steel_vault", ["TST", "SVS", "TST"], T="tungsten_sheet", S="steel_sheet", V="item_vault")
shaped("wooden_crate", ["SPS", "P P", "SPS"], S=MC + "stick", P=LOGS)
shaped("fast_extractor", ["E", "D"], E="extractor", D="drive_unit")
shaped("bronze_fluid_tank", ["SGS", "GTG", "SGS"], S="bronze_sheet", G=MC + "glass", T="fluid_tank")
shaped("oil_drum", ["S S", "SDS", "SSS"], S="iron_sheet", D=MC + "red_dye")
shaped("glass_fluid_pipe", ["CCC", "GGG", "CCC"], 8, C="copper_wire", G=MC + "glass")
shaped("bronze_mechanical_pump", ["B", "P", "B"], B="bronze_gear", P="mechanical_pump")
shaped("rain_collector", ["G G", "CHC", " P "], G="copper_sheet", C="tin_sheet", H=MC + "hopper", P="fluid_pipe")
shapeless("pulse_generator", ["encased_shaft", MC + "repeater", MC + "clock"])

# ---- tools and armour
T = "tungsten_ingot"
R_ = "tungsten_rod"
shaped("tungsten_pickaxe", ["TTT", " R ", " R "], T=T, R=R_)
shaped("tungsten_axe", ["TT", "TR", " R"], T=T, R=R_)
shaped("tungsten_shovel", ["T", "R", "R"], T=T, R=R_)
shaped("tungsten_sword", ["T", "T", "R"], T=T, R=R_)
shaped("tungsten_hoe", ["TT", " R", " R"], T=T, R=R_)
shaped("tungsten_helmet", ["TTT", "T T"], T=T)
shaped("tungsten_chestplate", ["T T", "TTT", "TTT"], T=T)
shaped("tungsten_leggings", ["TTT", "T T", "T T"], T=T)
shaped("tungsten_boots", ["T T", "T T"], T=T)
shaped("clockwork_chainsaw", ["  S", "MP ", "GM "], S="saw_blade", M="steel_gear", P="precision_mechanism", G=MC + "leather")
shaped("item_magnet", ["T T", "I I", "KIK"], T="tungsten_nugget", I=MC + "iron_ingot", K="copper_coil")

# ---- kitchen
machine("blending", "energy_drink_canned", [("aluminium_can", 1), (SUGAR, 1), (MC + "glowstone_dust", 1), (MC + "redstone", 1)], [("energy_drink", 1)], 100, 250)
machine("baking", "roasted_grain", [(MC + "wheat", 1)], [("roasted_grain", 2)], 60)
machine("baking", "toast", [(MC + "bread", 1)], [("toast", 2)], 60)
machine("baking", "cupcake", [("dough", 1), ("butter", 1), (SUGAR, 1), (BERRY, 1)], [("cupcake", 2)], 100)
machine("brewing", "tea", [("tea_leaves", 1), (BOTTLE, 1)], [("tea", 1)], 80, 250)
machine("brewing", "berry_tea", [("tea_leaves", 1), (BERRY, 2), (BOTTLE, 1)], [("berry_tea", 1)], 80, 250)
machine("brewing", "grain_coffee", [("roasted_grain", 1), (BOTTLE, 1)], [("grain_coffee", 1)], 80, 250)
machine("brewing", "latte", [("grain_coffee", 3), (MILK, 1)], [("latte", 3), (BUCKET, 1)], 100)
machine("fermenting", "kefir", [(MILK, 1), (BOTTLE, 3)], [("kefir", 3), (BUCKET, 1)], 400)
machine("fermenting", "yogurt", [(MILK, 1), (BERRY, 2)], [("yogurt", 3), (BUCKET, 1)], 400)
machine("fermenting", "kvass", [(MC + "bread", 1), (SUGAR, 1), (BOTTLE, 3)], [("kvass", 3)], 400, 750)
machine("fermenting", "leather", [(MC + "rotten_flesh", 4), (SUGAR, 1)], [(MC + "leather", 1)], 300, 250)
machine("centrifuging", "butter", [(MILK, 1)], [("butter", 3), (BUCKET, 1)], 120)
machine("cooking", "ketchup", [(MC + "beetroot", 2), (SUGAR, 1)], [("ketchup", 3)], 100)
machine("cooking", "berry_jam", [(BERRY, 3), (SUGAR, 2)], [("berry_jam", 2)], 120)
for meat in ("porkchop", "beef"):
    machine("cooking", "sausage_from_" + meat, [(MC + meat, 1)], [("sausage", 2)], 100)
machine("cooking", "dumplings", [("dough", 1), (MC + "beef", 1)], [("dumplings", 3)], 120)
machine("cooking", "borscht", [(MC + "beetroot", 3), (MC + "potato", 1), (MC + "carrot", 1), (MC + "bowl", 1)], [("borscht", 1)], 160)
machine("frying", "fried_egg", [(EGG, 1)], [("fried_egg", 1)], 50)
machine("frying", "chicken_nuggets", [(MC + "chicken", 1), ("wheat_flour", 1)], [("chicken_nuggets", 3)], 80)
machine("frying", "potato_chips", [(MC + "potato", 1), ("aluminium_nugget", 1)], [("potato_chips", 2)], 60)
machine("frying", "french_fries", [(MC + "potato", 1)], [("french_fries", 2)], 60)
machine("frying", "donut", [("dough", 1), (SUGAR, 1)], [("donut", 2)], 60)
for fish in ("cod", "salmon"):
    machine("frying", "fish_sticks_from_" + fish, [(MC + fish, 1), ("wheat_flour", 1)], [("fish_sticks", 3)], 80)
machine("frying", "syrniki", [("cheese", 2), (EGG, 1), ("wheat_flour", 1)], [("syrniki", 3)], 100)
shapeless("jam_toast", ["toast", "butter", "berry_jam"])
shapeless("hot_dog", ["burger_bun", "sausage", "ketchup"])
shaped("sandwich", ["T", "M", "T"], T="toast", M=MC + "cooked_chicken", name="sandwich_plain")
shapeless("sandwich", ["toast", "toast", "cheese", MC + "cooked_chicken"], 2)
shapeless("shawarma", ["dough", MC + "cooked_chicken", "ketchup", MC + "carrot", "kefir"], 2)

# ---- decoration
def family(base, prefix, wall=False):
    shaped(prefix + "_stairs", ["#  ", "## ", "###"], 4, **{"#": base})
    shaped(prefix + "_slab", ["###"], 6, **{"#": base})
    cut(prefix + "_stairs", base, 1)
    cut(prefix + "_slab", base, 2)
    if wall:
        shaped(prefix + "_wall", ["###", "###"], 6, **{"#": base})
        cut(prefix + "_wall", base, 1)


shaped("polished_bauxite", ["##", "##"], 4, **{"#": "bauxite"})
shaped("bauxite_bricks", ["##", "##"], 4, **{"#": "polished_bauxite"})
cut("polished_bauxite", "bauxite", 1)
cut("bauxite_bricks", "bauxite", 1)
for m in ("aluminium", "tungsten"):
    shaped(m + "_plating", ["SS", "SS"], 8, S=m + "_sheet")
    family(m + "_plating", m + "_plating")
family("bauxite_bricks", "bauxite_brick", True)
shaped("aluminium_door", ["SS", "SS", "SS"], 3, S="aluminium_sheet")
shaped("aluminium_trapdoor", ["SSS", "SSS"], 4, S="aluminium_sheet")
shaped("aluminium_grate", [" S ", "S S", " S "], 4, S="aluminium_sheet")
shaped("aluminium_catwalk", ["BBB"], 6, B="aluminium_grate")
shaped("aluminium_bars", ["###", "###"], 16, **{"#": "aluminium_ingot"})
for m in ("bronze", "aluminium"):
    shaped(m + "_railing", ["RSR", "R R"], 8, R=m + "_ingot", S=m + "_nugget")
shaped("bronze_ladder", ["R R", "RRR", "R R"], 12, R="bronze_ingot")
shaped("pallet", ["SSS", "P P"], 4, S="#minecraft:wooden_slabs", P=MC + "stick")
shaped("steel_barrel", ["SNS", "S S", "SNS"], 3, S="steel_sheet", N="steel_nugget")
shaped("cable_spool", ["S", "C", "S"], S="#minecraft:wooden_slabs", C="cable")
shaped("radiator", ["RRR", "RRR"], 3, R="aluminium_ingot")
shaped("exhaust_vent", ["SBS", "BPB", "SBS"], 4, S="steel_sheet", B="aluminium_nugget", P="propeller")
shaped("server_rack", ["PLP", "CMC", "PLP"], 4, P="steel_sheet", L=MC + "redstone", C="cable", M="processor_chip")
shaped("monitor_wall", ["GGG", "CMC", "PPP"], 4, G=MC + "glass", C="cable", M="processor_chip", P="plastic")
shaped("switchboard", ["SLS", "CLC", "SLS"], 4, S="steel_sheet", L=MC + "lever", C="cable")
shaped("tool_shelf", ["PPP", "WIA", "PPP"], 2, P=PLANKS, W=MC + "iron_ingot", I=MC + "stick", A="steel_nugget")
shaped("pipe_bundle", ["SS", "SS", "SS"], 6, S="steel_ingot")
shaped("copper_pipe_bundle", ["SS", "SS"], 4, S="fluid_pipe")
shaped("chimney_bricks", ["BNB", "NCN", "BNB"], 4, B=MC + "bricks", N="steel_nugget", C="coal_dust")
shaped("aluminium_lantern", ["NNN", "NTN", "NNN"], N="aluminium_nugget", T=MC + "torch")
shaped("tungsten_lamp", ["GNG", "NRN", "GNG"], 4, G=MC + "glass", N="tungsten_nugget", R=MC + "glowstone")
shaped("red_hazard_block", ["YSB", "SSS", "BSY"], 8, Y=MC + "red_dye", B=MC + "white_dye", S="steel_sheet")
shaped("reinforced_glass", ["GBG", "BGB", "GBG"], 5, G=MC + "glass", B="steel_bars")
for whole, part in (("rubber_block", "rubber"), ("plastic_block", "plastic"), ("silicon_block", "silicon"), ("chocolate_block", "chocolate_bar")):
    shaped(whole, ["###"] * 3, **{"#": part})
    shapeless(part, [whole], 9, name=part + "_from_block")
for c in v11.COLORS:
    dye = f"{MC}{c}_dye"
    shaped("colored_bricks_" + c, ["###", "#D#", "###"], 8, D=dye, **{"#": "factory_bricks"})
    shaped("corrugated_metal_" + c, ["###", " D ", "###"], 12, D=dye, **{"#": "aluminium_sheet"})
    shaped("neon_lamp_" + c, ["GDG", "RLR", "GDG"], 4, G=MC + "glass", D=dye, R=MC + "redstone", L=MC + "glowstone")
    shaped("industrial_glass_" + c, ["###", "#D#", "###"], 8, D=dye, **{"#": "industrial_glass"})
    family("colored_bricks_" + c, f"colored_bricks_{c}")
    family("painted_plating_" + c, f"painted_plating_{c}")
    machine("painting", "painted_plating_" + c, [("steel_plating", 16), (dye, 1)], [("painted_plating_" + c, 16)], 100)
    machine("painting", "colored_bricks_" + c, [("factory_bricks", 16), (dye, 1)], [("colored_bricks_" + c, 16)], 100)
    machine("painting", "industrial_glass_" + c, [("industrial_glass", 16), (dye, 1)], [("industrial_glass_" + c, 16)], 100)
    machine("painting", "corrugated_metal_" + c, [("aluminium_plating", 16), (dye, 1)], [("corrugated_metal_" + c, 16)], 100)
    machine("painting", c + "_concrete", [(MC + "smooth_stone", 16), (dye, 1)], [(f"{MC}{c}_concrete", 16)], 100)
    machine("painting", c + "_terracotta", [(MC + "terracotta", 16), (dye, 1)], [(f"{MC}{c}_terracotta", 16)], 100)
    machine("painting", c + "_wool", [("#minecraft:wool", 16), (dye, 1)], [(f"{MC}{c}_wool", 16)], 100)

# ================================================================ version 1.3: chemistry
from elements import SYMBOL


def el(spec):
    """'Na2 Cl NaOH' style lists: 'Fe2' -> two iron; anything that is no symbol stays an id, 'glass*3' -> three."""
    out = []
    for word in spec.split():
        parts = word.split("@")
        name, count = parts[0].split("*") if "*" in parts[0] else (parts[0], None)
        if count is None:
            symbol = name.rstrip("0123456789")
            if symbol in SYMBOL:
                name, count = SYMBOL[symbol], name[len(symbol):] or 1
        elif name in SYMBOL:
            name = SYMBOL[name]
        entry = (name, int(count or 1))
        out.append(entry + (float(parts[1]),) if len(parts) > 1 else entry)
    return out


def react(name, inputs, outputs, time=120, water=0):
    machine("reacting", name, el(inputs), el(outputs), time, water)


def separate(source, outputs, time=160, count=1):
    machine("separating", source.split(":")[-1].lstrip("#"), [(source, count)], el(outputs), time)


separate("rock_salt", "Na Cl K@.4 Mg@.3 Br@.2 I@.08")
separate("sulfur_ore", "S2 S@.5 Se@.25 Te@.12 As@.1")
separate("fluorite_ore", "F2 Ca Sr@.25 Y@.1 Ce@.08")
separate("sphalerite_ore", "Zn2 Pb@.6 S@.5 Cd@.25 Ag@.25 In@.15 Ga@.15 Ge@.12", 200)
separate("cinnabar_ore", "Hg2 S@.6 Sb@.35 Bi@.3 As@.3 Tl@.12", 200)
separate("titanium_ore", "Ti2 Fe@.6 Zr@.35 V@.3 Nb@.2 Ta@.15 Sc@.12 Hf@.08", 240)
separate("pegmatite_ore", "Li Si@.6 Al@.5 Be@.3 B@.35 K@.4 Rb@.15 Cs@.1", 200)
separate("monazite_ore", "light_rare_earths*2 heavy_rare_earths P@.6 Th@.4 Sc@.1", 240)
separate("light_rare_earths", "La@.5 Ce@.7 Pr@.3 Nd@.5 Sm@.25 Eu@.2 Gd@.25", 160)
separate("heavy_rare_earths", "Tb@.2 Dy@.35 Ho@.2 Er@.3 Tm@.15 Yb@.25 Lu@.15 Y@.7", 160)
separate("platinum_ore", "Pt Pd@.5 Rh@.2 Ru@.2 Os@.12 Ir@.12 Ni@.6 Au@.2", 300)
separate("uranium_ore", "U Pb@.5 Th@.25 Ra@.12 Rn@.12 Ac@.06 Pa@.06 Po@.05", 300)
separate("depleted_fuel_rod", "U Pu@.5 Tc@.35 Cs@.3 Sr@.3 Xe@.25 Np@.2 Pm@.12", 400)
separate("crushed_tungsten", "W Mo@.35 Re@.12 Sn@.2 Fe@.3", 160)
separate(MC + "raw_copper", "Cu2 Co@.25 Ni@.2 As@.1 Se@.1 Ag@.05", 160)
separate(MC + "raw_iron", "Fe2 Mn@.3 Cr@.25 Ni@.15 V@.08 P@.1", 160)
separate(MC + "coal", "C2 S@.15 H@.3 Ge@.03", 80)
separate(MC + "charcoal", "C2 K@.15", 80)
separate(MC + "diamond", "C*8", 200)
separate(MC + "bone_meal", "Ca P@.5", 60)
separate(MC + "emerald", "Be Al Si2 Cr@.5 V@.2", 200)
separate(MC + "lapis_lazuli", "Na@.6 Al@.6 Si@.6 S@.3", 80)
separate(MC + "quartz", "Si O2", 80)
separate(MC + "sand", "Si@.5 O", 60)
separate(MC + "clay_ball", "Al@.4 Si@.5 O", 60)
separate(MC + "calcite", "Ca C O3", 80)
separate(MC + "dripstone_block", "Ca C O3", 80)
separate(MC + "kelp", "I@.08 K@.3 Na@.2", 60)
separate(MC + "amethyst_shard", "Si O2 Mn@.2 Fe@.1", 80)
separate(MC + "prismarine_crystals", "Mg@.4 Br@.2 Co@.1 Si@.5", 80)
separate(MC + "redstone", "Cu@.2 Hg@.08 Fe@.3", 60)
separate(MC + "netherite_scrap", "W Ir@.4 Os@.4 Re@.4 Hf@.3", 300)
separate(MC + "blackstone", "Mg@.5 Fe@.3 Mn@.1 Cr@.1 Ti@.05", 80)
separate(MC + "tuff", "Mg@.2 K@.15 Ba@.15 Si@.4", 80)
separate(MC + "granite", "Si@.5 K@.2 Ba@.1 Li@.04 B@.04", 80)
separate("bauxite", "Al O Ga@.08 Ti@.1 Fe@.2", 100)
METALS = {"iron": "Fe", "gold": "Au", "copper": "Cu", "tin": "Sn", "tungsten": "W", "aluminium": "Al"}
for m, s in METALS.items():
    ingot = (MC if m in ("iron", "gold", "copper") else "") + m + "_ingot"
    separate(ingot, s, 60)
    machine("compacting", m + "_ingot", el(s), [(ingot, 1)], 40)  # not in the reactor: there it would steal the metal from alloys
separate("silicon", "Si", 60)
machine("compacting", "silicon", el("Si"), [("silicon", 1)], 40)
machine("compacting", "coal", el("C2"), [(MC + "coal", 1)], 40)

machine("distilling", "air", [("element_capsule", 4)], el("N3 O Ar@.4 Ne@.12 He@.1 Kr@.08 Xe@.04"), 160)
machine("electrolyzing", "water", [("element_capsule", 3)], el("H2 O"), 100, 250)
machine("electrolyzing", "rock_salt", [("rock_salt", 1)], el("Na2 Cl2 K@.3 H"), 120, 250)
machine("electrolyzing", "table_salt", [("table_salt", 1)], el("Na Cl"), 80, 250)
machine("electrolyzing", "alumina", [("alumina", 1)], el("Al O"), 120, 250)
machine("electrolyzing", "fluorite", [("fluorite_ore", 1)], el("Ca2 F3"), 160, 250)
shaped("element_capsule", [" T ", "G G", " T "], 8, T="tin_nugget", G=MC + "glass")

# ---- compounds, by their real formulas
react("table_salt", "Na Cl", "table_salt*2")
react("hydrochloric_acid", "H Cl", "hydrochloric_acid*1")
react("sulfuric_acid", "S H2 O4", "sulfuric_acid*2", 200)
react("sulfuric_acid_bulk", "S4 H8 O*16 catalyst*1", "sulfuric_acid*12 catalyst*1", 400)
react("ammonia", "N H3", "ammonia*1")
react("ammonia_bulk", "N4 H*12 catalyst*1", "ammonia*6 catalyst*1", 300)
react("ammonia_ruthenium", "N4 H*12 Ru", "ammonia*12", 300)
react("nitric_acid", "ammonia*1 O2", "nitric_acid*1")
react("sodium_hydroxide", "Na O H", "sodium_hydroxide*1", 100)
react("sodium_hydroxide_in_water", "Na2", "sodium_hydroxide*2 H", 100, 250)
react("carbon_dioxide", "C O2", "carbon_dioxide*1", 80)
react("methane", "C H4", "methane*1")
react("hydrogen_peroxide", "H2 O2", "hydrogen_peroxide*1")
react("baking_soda", "sodium_hydroxide*1 carbon_dioxide*1", "baking_soda*2")
react("fertilizer", "ammonia*1 P K", "fertilizer*4")
react("fertilizer_from_bone_meal", f"nitric_acid*1 {MC}bone_meal*4 K", "fertilizer*6")
react("soap", "sodium_hydroxide*1 butter*2", "soap*3", 160, 250)
react("medicine", "C4 H4 O2 I", "medicine*2", 200, 250)
for isotope in ("Tc", "At", "Lu", "Ac", "Ra", "Gd", "Rn"):
    react("medicine_with_" + SYMBOL[isotope], f"C4 H4 O2 {isotope}", "medicine*8", 200, 250)
react("thermoelement", "Bi2 Te3", "thermoelement*2", 160)
react("thermoelement_antimony", "Sb2 Te3", "thermoelement*2", 160)
react("thermoelement_selenium", "Bi2 Se3", "thermoelement*1", 160)
react("semiconductor", "Ga As", "semiconductor*1", 200)
react("semiconductor_phosphide", "In P", "semiconductor*1", 200)
react("semiconductor_germanium", "Ge2 Sb", "semiconductor*1", 200)
react("neodymium_magnet", "Nd2 Fe*14 B", "neodymium_magnet*3", 240)
react("samarium_magnet", "Sm Co5", "neodymium_magnet*2", 240)
react("magnet_dysprosium", "Nd2 Fe*14 B Dy", "neodymium_magnet*6", 240)
react("magnet_terbium", "Nd2 Fe*14 B Tb", "neodymium_magnet*6", 240)
react("lithium_battery", "Li Co O2", "lithium_battery*1", 160)
react("lithium_battery_phosphate", "Li Fe P O4", "lithium_battery*1", 160)
react("superconductor", "Y Ba2 Cu3 O7", "superconductor*1", 300)
react("superconductor_thallium", "Tl2 Ba2 Ca2 Cu3 O*10", "superconductor*3", 300)
react("superconductor_niobium", "Nb3 Sn", "superconductor*1", 300)
react("superconductor_lanthanum", "La2 Sr Cu O4", "superconductor*1", 300)
for doping in ("Nd", "Er", "Ho", "Tm", "Yb"):
    react("laser_crystal_" + SYMBOL[doping], f"Y3 Al5 O*12 {doping}", "laser_crystal*2", 300)
react("ruby_laser_crystal", "Al4 O6 Cr", "laser_crystal*1", 300)
react("glow_powder", "Sr Al2 O4 Eu Dy", "glow_stick*8", 200)
react("glow_powder_zinc", "Zn S Cu", "glow_stick*2", 200)
react("catalyst", "Pt Pd Rh", "catalyst*2", 200)
react("catalyst_cerium", "Pt Ce2 O4", "catalyst*1", 200)
react("titanium_ingot", "Ti6 Al V", "titanium_ingot*6", 200)
react("titanium_scandium", "Ti6 Al Sc", "titanium_ingot*8", 200)
for heavy in ("Re", "Ta", "Hf", "Mo", "Nb", "W"):
    react("superalloy_" + SYMBOL[heavy], f"Ni4 Co Cr {heavy}", "superalloy_ingot*4", 240)
react("steel_alloy", "Fe8 C Mn", "steel_ingot*9", 160)
react("stainless_steel", "Fe8 Cr Ni C", "steel_ingot*12", 160)
react("bronze_beryllium", "Cu8 Be", "bronze_ingot*10", 160)
react("bronze_ingot", "Cu3 Sn", "bronze_ingot*4", 100)
for clock in ("Cs", "Rb"):
    react("precision_mechanism_" + SYMBOL[clock], f"bronze_gear*1 gold_sheet*1 copper_wire*2 {clock}", "precision_mechanism*3", 200)
for hard in ("Os", "Ir", "Ru"):
    react("bearing_" + SYMBOL[hard], f"steel_ingot*2 {hard}", "bearing*8", 160)

# ---- what compounds are good for
for m in ("iron", "gold", "copper"):
    react(f"leached_{m}", f"{MC}raw_{m}*4 sulfuric_acid*1", f"crushed_{m}*12", 160)
react("leached_tin", "raw_tin*4 sulfuric_acid*1", "crushed_tin*12", 160)
react("leached_tungsten", "raw_tungsten*2 sulfuric_acid*1", "crushed_tungsten*6", 160)
react("alumina", "bauxite*4 sodium_hydroxide*1", "alumina*10", 160, 250)
react("circuit_board", "copper_sheet*1 plastic*1 hydrochloric_acid*1", "circuit_board*3", 160)
react("lens", f"nitric_acid*1 Ag {MC}glass*4", "lens*6", 160)
react("crown_glass", f"B {MC}sand*8", MC + "glass*12", 160)
react("plastic", "methane*2", "plastic*3", 120)
react("plastic_fluorine", "C2 F4", "plastic*6", 120)
react("rubber", "methane*2 S", "rubber*4", 120)
react("bleached_wool", "hydrogen_peroxide*1 #minecraft:wool*16", MC + "white_wool*16", 100)
react("gunpowder", f"S K {MC}charcoal*2", MC + "gunpowder*4", 100)
react("glowstone_dust", "Kr P", MC + "glowstone_dust*4", 100)
machine("blending", "carbonated_water_bulk", [(BOTTLE, 3), ("carbon_dioxide", 1)], [("carbonated_water", 3)], 80, 750)
machine("frying", "salted_chips", [(MC + "potato", 1), ("aluminium_nugget", 1), ("table_salt", 1)], [("potato_chips", 4)], 60)
machine("frying", "salted_fries", [(MC + "potato", 1), ("table_salt", 1)], [("french_fries", 4)], 60)
react("raised_dough", "wheat_flour*3 baking_soda*1", "dough*5", 80, 250)
machine("assembling", "processor_chip_semiconductor", [("circuit_board", 1), ("semiconductor", 1), ("gold_sheet", 1), (MC + "redstone", 1)], [("processor_chip", 2)], 300)
machine("assembling", "drive_unit_magnet", [("copper_coil", 1), ("neodymium_magnet", 1), ("aluminium_sheet", 1), ("cable", 1)], [("drive_unit", 3)], 240)
for name, spec, dye, n in (("cobalt", "Co Al2 O4", "blue", 16), ("chromium", "Cr2 O3", "green", 12), ("cadmium", "Cd S", "yellow", 12), ("cadmium_selenide", "Cd Se", "red", 12), ("titanium", "Ti O2", "white", 16),
                           ("manganese", "Mn Ba P", "purple", 12), ("copper", "Cu Ba Si4", "cyan", 12), ("praseodymium", "Pr Zr Si", "lime", 16), ("carbon", "C2 O", "black", 4), ("iron", "Fe2 O3", "brown", 8),
                           ("lead", "Pb3 Cr", "orange", 16), ("neodymium", "Nd Si O2", "magenta", 16), ("bromine", "Br C2 Cu", "light_blue", 12), ("erbium", "Er O3", "pink", 16), ("magnesium", "Mg C", "gray", 8), ("zinc", "Zn O C", "light_gray", 8)):
    react(f"{dye}_dye", spec, f"{MC}{dye}_dye*{n}", 100)

# ---- the nuclear part; every fusion is a reaction that has been used for real
react("fuel_rod", "U3 Zr", "fuel_rod*1", 300)
react("fuel_rod_thorium", "Th4 Zr", "fuel_rod*1", 300)
react("fuel_rod_plutonium", "Pu Zr", "fuel_rod*2", 300)
react("fuel_rod_hafnium", "U3 Zr Hf", "fuel_rod*2", 300)
for isotope, n in (("Pu", 2), ("Po", 1), ("Am", 2), ("Cm", 3), ("Sr", 1), ("Pm", 1), ("Np", 1)):
    react("radioisotope_battery_" + SYMBOL[isotope], f"thermoelement*2 {isotope}{2 if isotope == 'Sr' else ''} Pb", f"radioisotope_battery*{n}", 300)
for made, parts in {"Tc": "Mo H", "Pm": "Nd H", "Po": "Bi H", "At": "Bi He", "Fr": "Au O", "Au": "Hg H", "Np": "U H", "Pu": "U He", "Am": "Pu H", "Cm": "Pu He", "Bk": "Am He", "Cf": "Cm He", "Es": "U N", "Fm": "U O",
                    "Md": "Es He", "No": "Cm C", "Lr": "Cf B", "Rf": "Cf C", "Db": "Cf N", "Sg": "Cf O", "Bh": "Bi Cr", "Hs": "Pb Fe", "Mt": "Bi Fe", "Ds": "Pb Ni", "Rg": "Bi Ni", "Cn": "Pb Zn", "Nh": "Bi Zn",
                    "Fl": "Pu Ca", "Mc": "Am Ca", "Lv": "Cm Ca", "Ts": "Bk Ca", "Og": "Cf Ca"}.items():
    machine("fusing", SYMBOL[made], el(parts), el(made), 400 if made == "Au" else 200 + 4 * max(0, list(SYMBOL).index(made) - 60))

# ---- crafting
C_ = "element_capsule"
shaped("element_separator", ["GCG", "KLK", "PMP"], G=MC + "glass", C=C_, K="copper_coil", L="lens", P="steel_sheet", M="steel_casing")
shaped("air_separator", ["FCF", "SMS"], F="propeller", C=C_, S="aluminium_sheet", M="aluminium_casing")
shaped("electrolyzer", ["CKC", "RMR", "SSS"], C=C_, K="copper_coil", R=MC + "coal_block", M="copper_casing", S="copper_sheet")
shaped("chemical_reactor", ["CGC", "HMH", "PPP"], C=C_, G=MC + "glass", H="heating_element", M="aluminium_casing", P="ceramic_plate")
shaped("particle_accelerator", ["NSN", "LMP", "NSN"], N="neodymium_magnet", S="superconductor", L="laser_crystal", M="tungsten_casing", P="processor_chip")
shaped("nuclear_reactor", ["ALA", "GMP", "ALA"], A="superalloy_ingot", L="lead_bricks", G="lead_glass", M="tungsten_casing", P="processor_chip")
shaped("radioisotope_generator", ["LTL", "KMK", "LTL"], L=SYMBOL["Pb"], T="thermoelement", K="copper_coil", M="tungsten_casing")
shaped("periodic_table", ["SSS", "PPP", "SSS"], S=MC + "stick", P=MC + "paper")
shaped("lead_box", ["LLL", "LCL", "LLL"], L=SYMBOL["Pb"], C=MC + "chest")
shaped("geiger_counter", [" C ", "TBT", " P "], C=C_, T="aluminium_sheet", B="lithium_battery", P="circuit_board")
shaped("helium_balloon", ["RRR", "RHR", " S "], 3, R="rubber", H=SYMBOL["He"], S=MC + "string")
for gas, lamp in (("He", "helium_lamp"), ("Ne", "neon_gas_lamp"), ("Ar", "argon_lamp"), ("Kr", "krypton_lamp"), ("Xe", "xenon_lamp")):
    shaped(lamp, ["GNG", "NEN", "GNG"], 8, G=MC + "glass", N="aluminium_nugget", E=SYMBOL[gas])
shaped("titanium_block", ["###"] * 3, **{"#": "titanium_ingot"})
shapeless("titanium_ingot", ["titanium_block"], 9, name="titanium_ingot_from_block")
shaped("titanium_plating", ["##", "##"], 16, **{"#": "titanium_ingot"})
shaped("lead_bricks", ["BLB", "LBL", "BLB"], 5, B=MC + "stone_bricks", L=SYMBOL["Pb"])
shaped("lead_glass", ["GLG", "LGL", "GLG"], 5, G=MC + "glass", L=SYMBOL["Pb"])
shaped("lab_tiles", ["CQ", "QC"], 8, C="ceramic_plate", Q=MC + "quartz")
