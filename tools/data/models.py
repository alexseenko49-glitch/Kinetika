"""Block states, block models, moving part models and item models."""
import math
from common import *
import content11 as v11

SIDES = ("north", "south", "west", "east", "up", "down")


def rnd(v):
    v = round(v, 4)
    return int(v) if v == int(v) else v


def auto_uv(face, a, b):
    """Vanilla's position based UVs, moved or squeezed into 0..16 for parts that leave the block."""
    x0, y0, z0 = a
    x1, y1, z1 = b
    u0, v0, u1, v1 = {
        "north": (16 - x1, 16 - y1, 16 - x0, 16 - y0), "south": (x0, 16 - y1, x1, 16 - y0),
        "west": (z0, 16 - y1, z1, 16 - y0), "east": (16 - z1, 16 - y1, 16 - z0, 16 - y0),
        "up": (x0, z0, x1, z1), "down": (x0, 16 - z1, x1, 16 - z0)}[face]

    def fit(lo, hi):
        if hi - lo >= 16:
            return 0, 16
        if lo < 0:
            return 0, hi - lo
        if hi > 16:
            return 16 - (hi - lo), 16
        return lo, hi
    (u0, u1), (v0, v1) = fit(u0, u1), fit(v0, v1)
    return [u0, v0, u1, v1]


def box(a, b, tex, rot=None, uv=None, uvrot=None, skip=()):
    """tex: one texture, or a dict of faces with '*' as the default. rot: (axis, angle[, origin])."""
    faces = {}
    for f in SIDES:
        t = tex.get(f, tex.get("*")) if isinstance(tex, dict) else tex
        if t is None or f in skip:
            continue
        faces[f] = {"uv": [rnd(x) for x in (uv or {}).get(f, auto_uv(f, a, b))], "tex": t}
        if uvrot and f in uvrot:
            faces[f]["rotation"] = uvrot[f]
        i, side = {"north": (2, 0), "south": (2, 1), "west": (0, 0), "east": (0, 1), "up": (1, 1), "down": (1, 0)}[f]
        if rot is None and ((side == 0 and a[i] == 0) or (side == 1 and b[i] == 16)):
            faces[f]["cullface"] = f
    e = {"from": list(a), "to": list(b), "faces": faces}
    if rot and rot[1] % 360:
        axis, angle = rot[0], rot[1]
        angle = (angle + 180) % 360 - 180
        e["rotation"] = {"origin": list(rot[2]) if len(rot) > 2 else [8, 8, 8], "axis": axis, "angle": angle}
    return e


def planar(lo, hi):
    """UVs that stretch one texture over lo..hi on the up and down faces."""
    s = 16 / (hi - lo)
    return lambda a, b: {f: [(a[0] - lo) * s, (a[2] - lo) * s, (b[0] - lo) * s, (b[2] - lo) * s] for f in ("up", "down")}


def disc(r, y0, y1, face, rim, span=None):
    """Octagonal drum around the vertical axis. Layers differ by a hair so their tops never fight."""
    half = r * math.tan(math.pi / 8)
    out = []
    # the quarter turn is a separate box, so the wheel face keeps its orientation
    for i, (sx, sz, angle) in enumerate(((half, r, 0), (r, half, 0), (half, r, 45), (r, half, 45))):
        g = 0.012 * i
        a, b = (8 - sx, y0 + g, 8 - sz), (8 + sx, y1 - g, 8 + sz)
        out.append(box(a, b, {"up": face, "down": face, "*": rim}, ("y", angle), planar(*span)(a, b) if span else None))
    return out


def teeth(n, r0, r1, y0, y1, w, tex, offset=0):
    return [box((8 - w / 2, y0, 8 + r0), (8 + w / 2, y1, 8 + r1), tex, ("y", 360 / n * i + offset)) for i in range(n)]


def shaft(y0=0, y1=16):
    h = y1 - y0
    uv = {f: [6, 0, 10, min(16, h)] for f in ("north", "south")} | {f: [0, 0, 4, min(16, h)] for f in ("east", "west")}
    uv |= {f: [6, 6, 10, 10] for f in ("up", "down")}
    return [box((6, y0, 6), (10, y1, 10), {"up": "shaft_end", "down": "shaft_end", "*": "shaft"}, uv=uv)]


def cube(**faces):
    default = faces.pop("all", None)
    return [box((0, 0, 0), (16, 16, 16), {f: faces.get(f, faces.get("side", default)) for f in SIDES},
                uv={f: [0, 0, 16, 16] for f in SIDES})]


def body(a, b, **faces):
    default = faces.pop("side")
    return [box(a, b, {f: faces.get(f, default) for f in SIDES})]


def moved(elements, dx=0, dy=0, dz=0):
    out = []
    for e in elements:
        e = json.loads(json.dumps(e))
        for key in ("from", "to"):
            e[key] = [e[key][0] + dx, e[key][1] + dy, e[key][2] + dz]
        if "rotation" in e:
            o = e["rotation"]["origin"]
            e["rotation"]["origin"] = [o[0] + dx, o[1] + dy, o[2] + dz]
        for f in e["faces"].values():
            f.pop("cullface", None)
        out.append(e)
    return out


def along_x(elements):
    """Lays an upright part down so that it points east (swaps x and y)."""
    face = {"up": "east", "down": "west", "east": "up", "west": "down", "north": "north", "south": "south"}
    turn = {"north": 90, "south": 90, "up": 90, "down": 90}
    out = []
    for e in moved(elements):
        for key in ("from", "to"):
            x, y, z = e[key]
            e[key] = [y, x, z]
        e["faces"] = {face[f]: {**d, **({"rotation": turn[f]} if f in ("north", "south") else {})} for f, d in e["faces"].items()}
        if "rotation" in e:
            x, y, z = e["rotation"]["origin"]
            e["rotation"] = {"origin": [y, x, z], "axis": {"y": "x", "x": "y", "z": "z"}[e["rotation"]["axis"]], "angle": -e["rotation"]["angle"]}
        out.append(e)
    return out


def model(path, elements, particle, display=None):
    textures = {"particle": k("block/" + particle)}
    out = []
    for e in elements:
        faces = {}
        for f, d in e["faces"].items():
            t = d["tex"]
            textures[t] = k("block/" + t)
            faces[f] = {"uv": d["uv"], "texture": "#" + t} | {x: d[x] for x in ("rotation", "cullface") if x in d}
        out.append({"from": [rnd(v) for v in e["from"]], "to": [rnd(v) for v in e["to"]]}
                   | ({"rotation": {**e["rotation"], "origin": [rnd(v) for v in e["rotation"]["origin"]]}} if "rotation" in e else {}) | {"faces": faces})
    m = {"parent": "minecraft:block/block", "textures": textures, "elements": out}
    if display:
        m["display"] = display
    write(ASSETS / f"models/{path}.json", m)


# ---------------------------------------------------------------- moving parts
def saw_blade():
    uv = {"west": [0, 0, 16, 16], "east": [16, 0, 0, 16]}
    return [box((7.75, 0.5, 0.5), (8.25, 15.5, 15.5), {"west": "saw_blade", "east": "saw_blade"}, uv=uv)]


def drill_bit():
    out = [box((7, 6, 7), (9, 13, 9), "shaft")]
    for i, (r, y0, y1) in enumerate(((5, 12, 14.5), (4, 14.5, 17), (3, 17, 19.5), (2, 19.5, 21.5), (1, 21.5, 23))):
        out.append(box((8 - r, y0, 8 - r), (8 + r, y1, 8 + r), "drill_bit", ("y", 22.5 * i)))
    return out


def water_wheel():
    out = disc(4, 3, 13, "windmill_hub", "water_wheel_planks", (3, 13))
    for i in range(8):
        a = 45 * i
        out.append(box((6.5, 4, 11.5), (9.5, 5.5, 25), "water_wheel_planks", ("y", a)))
        out.append(box((6.5, 10.5, 11.5), (9.5, 12, 25), "water_wheel_planks", ("y", a)))
        out.append(box((7.4, 2, 18), (8.6, 14, 28), "water_wheel_paddle", ("y", a)))
        # rim segments: eight chords at radius 16.5
        for y in (3.2, 11.3):
            out.append(box((8 - 7, y, 23.6), (8 + 7, y + 1.5, 25.4), "water_wheel_planks", ("y", a + 22.5)))
    return out


def windmill():
    out = disc(3, 7, 13, "windmill_hub", "windmill_hub", (4, 12))
    for i in range(4):
        a = 90 * i
        out.append(box((7.4, 9, 10), (8.6, 10.2, 31.5), "crank_handle", ("y", a)))
        out.append(box((8.6, 9.4, 13), (13.6, 9.8, 31), "windmill_sail", ("y", a), uv={"up": [0, 0, 16, 16], "down": [0, 0, 16, 16]}))
    return out


def fan_blades(y=11):
    uv = {"up": [0, 0, 16, 16], "down": [0, 0, 16, 16]}
    return [box((1.5, y, 1.5), (14.5, y + 0.3, 14.5), {"up": "fan_blades", "down": "fan_blades"}, uv=uv), box((7, y - 3, 7), (9, y + 1, 9), "shaft")]


def blade_rotor():
    out = [box((5.5, 9, 5.5), (10.5, 14, 10.5), "blade_rotor_side"), box((6.5, 14, 6.5), (9.5, 15, 9.5), "bronze_block")]
    for i in range(4):
        out.append(box((6.5, 11, 10), (10, 12, 30), "blade_rotor_blade", ("y", 90 * i),
                       uv={"up": [0, 0, 16, 16], "down": [0, 0, 16, 16]}, uvrot={"up": 90, "down": 90}))
    return out


PARTS = {
    "shaft": (shaft(), "shaft"),
    "shaft_stub": (shaft(8, 16.05), "shaft"),
    "cogwheel": (disc(6.3, 5.6, 10.4, "cogwheel_face", "cogwheel_teeth", (1.7, 14.3)) + disc(2.6, 4.6, 11.4, "bronze_block", "bronze_block")
                 + teeth(8, 5.6, 8.7, 6.2, 9.8, 2.8, "cogwheel_teeth"), "cogwheel_teeth"),
    "large_cogwheel": (disc(13.6, 5.6, 10.4, "large_cogwheel_face", "cogwheel_teeth", (-6.2, 22.2)) + disc(3.4, 4.6, 11.4, "bronze_block", "bronze_block")
                       + teeth(16, 13, 16.2, 6.2, 9.8, 2.8, "cogwheel_teeth"), "cogwheel_teeth"),
    "flywheel": (disc(14, 4, 12, "flywheel_face", "flywheel_rim", (-6, 22)) + disc(3.4, 3, 13, "bronze_block", "bronze_block"), "flywheel_rim"),
    "gauge_needle": ([box((7.6, 7.2, -0.4), (8.4, 12, -0.1), "gauge_needle"), box((7.1, 7.1, -0.6), (8.9, 8.9, 0), "shaft_end")], "gauge_needle"),
    "hand_crank": (shaft(0, 8) + [box((5.5, 6, 5.5), (10.5, 9.5, 10.5), "bronze_casing"), box((6.6, 7, 9), (9.4, 9, 19), "crank_handle"),
                                  box((6.7, 8.5, 16), (9.3, 15, 18.6), "crank_handle")], "crank_handle"),
    "water_wheel": (water_wheel(), "water_wheel_planks"),
    "windmill": (windmill(), "windmill_sail"),
    "engine_piston": ([box((6.5, 12, 6.5), (9.5, 20, 9.5), "shaft"), box((5, 18, 5), (11, 20.5, 11), "bronze_casing")], "shaft"),
    "millstone": (disc(6.5, 8.2, 13, "millstone_stone", "millstone_stone") + [box((6.5, 13, 6.5), (9.5, 14.5, 9.5), "bronze_block")], "millstone_stone"),
    "crusher_roller": (disc(3.3, 2.1, 13.9, "steel_block", "crusher_roller") + teeth(4, 3, 4.1, 3, 6, 1, "crusher_roller") + teeth(4, 3, 4.1, 8, 11, 1, "crusher_roller", 45), "crusher_roller"),
    "press_head": ([box((3, -3, 3), (13, 1, 13), "press_head"), box((6, 1, 6), (10, 17, 10), "shaft")], "press_head"),
    "mixer_whisk": ([box((7, -4, 7), (9, 14, 9), "shaft")] + [e for i in range(4) for e in (
        box((7.5, -5, 11), (8.5, -4, 12), "mixer_whisk", ("y", 90 * i)),
        box((7.5, -4, 8.5), (8.5, -3, 12), "mixer_whisk", ("y", 90 * i)),
        box((7.5, -9.5, 11), (8.5, -4, 12), "mixer_whisk", ("y", 90 * i)),
        box((7.5, -10, 8), (8.5, -9, 12), "mixer_whisk", ("y", 90 * i)))], "mixer_whisk"),
    "saw_blade": (saw_blade(), "saw_blade"),
    "drill_bit": (drill_bit(), "drill_bit"),
    "fan_blades": (fan_blades(), "fan_blades"),
    "harvester_blade": ([box((7, 0.5, 7), (9, 15.5, 9), "shaft")] + [box((7.5, 1, 9), (8.5, 15, 12.5), "harvester_blade", ("y", 90 * i)) for i in range(4)], "harvester_blade"),
    "blade_rotor": (blade_rotor(), "blade_rotor_blade"),
    "centrifuge_drum": (disc(5.4, 6.2, 14, "centrifuge_top", "centrifuge_drum", (2.6, 13.4)), "centrifuge_drum"),
    "mill_roller": (disc(2.3, 3.05, 12.95, "steel_block", "rolling_mill_roller"), "rolling_mill_roller"),
    "sprinkler_head": ([box((6.5, 9, 6.5), (9.5, 13, 9.5), "shaft"), box((5.5, 13, 5.5), (10.5, 15, 10.5), "sprinkler_head")]
                       + [box((7, 13.3, 1.5), (9, 14.7, 14.5), "sprinkler_head", ("y", 90 * i)) for i in range(2)], "sprinkler_head"),
    "pump_gear": (disc(7.6, 6, 10, "cogwheel_teeth", "cogwheel_teeth") + teeth(8, 6.8, 8.8, 6.3, 9.7, 2.8, "cogwheel_teeth"), "cogwheel_teeth"),
    "ejector_plate": ([box((1, 12.1, 1), (15, 13.8, 15), {"up": "ejector_top", "*": "steel_plating"}, uv={"up": [0, 0, 16, 16]})], "ejector_top"),
}


# ---------------------------------------------------------------- block models
def frame_walls(tex, y0, y1, t, inner=None):
    inner = inner or tex
    return [box((0, y0, 0), (16, y1, t), {"south": inner, "*": tex}), box((0, y0, 16 - t), (16, y1, 16), {"north": inner, "*": tex}),
            box((0, y0, t), (t, y1, 16 - t), {"east": inner, "*": tex}, skip=("north", "south")),
            box((16 - t, y0, t), (16, y1, 16 - t), {"west": inner, "*": tex}, skip=("north", "south"))]


def posts(tex, y0, y1, w=2):
    return [box((x, y0, z), (x + w, y1, z + w), tex) for x in (0, 16 - w) for z in (0, 16 - w)]


def conveyor(prefix, moving):
    belt = prefix + "conveyor_belt" + ("_moving" if moving else "")
    side = prefix + "conveyor_side"
    full = [0, 0, 16, 16]
    out = [box((0, 2, 0), (16, 12, 16), {"up": belt, "down": belt, "north": belt, "south": belt, "east": side, "west": side},
               uv={"up": full, "down": full, "north": [0, 0, 16, 10], "south": [0, 0, 16, 10], "east": [0, 3, 16, 13], "west": [0, 3, 16, 13]})]
    return out + [box((x, 0, z), (x + 2, 2, z + 2), "steel_casing") for x in (1, 13) for z in (2, 12)]


def chute(side):
    full = [0, 0, 16, 16]
    rim = "steel_casing"
    return [box((2, 0, 2), (14, 13, 14), {"up": "chute_top", "down": "chute_top", "*": side}, uv={f: full for f in SIDES}),
            box((1.5, 13, 1.5), (14.5, 16, 3.5), rim), box((1.5, 13, 12.5), (14.5, 16, 14.5), rim),
            box((1.5, 13, 3.5), (3.5, 16, 12.5), rim), box((12.5, 13, 3.5), (14.5, 16, 12.5), rim)]


ports = lambda t: {"east": t, "west": t}
BLOCKS = {}  # name -> (elements, particle)


def b(name, elements, particle):
    BLOCKS[name] = (elements, particle)


for name in ("tin_ore", "deepslate_tin_ore", "raw_tin_block", "tin_block", "bronze_block", "steel_block", "tuff_alloy_block", "tuff_casing", "copper_casing",
             "bronze_casing", "steel_casing", "industrial_lamp", "steel_plating", "bronze_tiles", "factory_bricks", "hazard_block", "gear_panel",
             "steel_grate", "industrial_glass", "framed_bronze_glass"):
    b(name, cube(all=name), name)
CUBES = list(BLOCKS)

# axis blocks, authored upright
b("gearbox", cube(side="tuff_port", up="tuff_casing", down="tuff_casing"), "tuff_casing")
b("encased_shaft", cube(side="tuff_casing", up="tuff_port", down="tuff_port"), "tuff_casing")
b("bronze_encased_shaft", cube(side="bronze_casing", up="bronze_port", down="bronze_port"), "bronze_casing")
b("chain_drive", cube(side="chain_drive_side", up="steel_port", down="steel_port"), "steel_casing")
for n in ("clutch", "reverser", "kinetic_sensor"):
    for s in ("", "_on"):
        b(n + s, cube(side=n + "_side" + s, up="tuff_port", down="tuff_port"), "tuff_casing")
# six-way blocks, authored pointing up
b("overdrive", cube(side="overdrive_side", up="steel_port", down="steel_port"), "steel_casing")
b("reducer", cube(side="reducer_side", up="tuff_port", down="tuff_port"), "tuff_casing")
for s in ("", "_on"):
    b("spring_motor" + s, cube(side="spring_motor_side" + s, up="bronze_port", down="spring_motor_top"), "bronze_casing")
    b("kinetic_lamp" + s, cube(all="kinetic_lamp" + s), "kinetic_lamp")
b("creative_motor", cube(side="creative_motor_side", up="steel_port"), "creative_motor_side")
b("mechanical_placer", cube(side="placer_side", up="placer_front", down="tuff_port"), "tuff_casing")
b("mechanical_saw", [box((0, 0, 0), (16, 12, 16), {"up": "saw_top", "down": "steel_port", "*": "saw_side"}, uvrot={"up": 90},
                         uv={f: [0, 0, 16, 16] for f in ("north", "south", "east", "west")})]
  + [box((x, 12, 3), (x + 2, 14, 13), "steel_casing") for x in (3, 11)], "steel_casing")
b("mechanical_drill", [box((0, 0, 0), (16, 11, 16), {"up": "steel_port", "down": "steel_port", "*": "drill_side"}, uv={f: [0, 0, 16, 16] for f in ("north", "south", "east", "west")}),
                       box((2.5, 11, 2.5), (13.5, 12.5, 13.5), "bronze_casing")], "steel_casing")
b("mechanical_fan", [box((0, 0, 0), (16, 8, 16), {"up": "chute_top", "down": "steel_port", "*": "fan_side"})] + frame_walls("fan_side", 8, 16, 2, "steel_casing")
  + [box((1, 14.8, 1), (15, 15.2, 15), {"up": "fan_grate", "down": "fan_grate"}, uv={"up": [0, 0, 16, 16], "down": [0, 0, 16, 16]})], "steel_casing")
b("mechanical_magnet", [box((0, 0, 0), (16, 8, 16), {"up": "magnet_top", "down": "steel_port", "*": "magnet_side"}, uv={f: [0, 0, 16, 16] for f in ("north", "south", "east", "west")})]
  + [box((x, 8, 5), (x + 4, 13, 11), "gauge_needle") for x in (2, 10)] + [box((x, 13, 5), (x + 4, 16, 11), "tin_block") for x in (2, 10)], "steel_casing")
b("blade_rotor", [box((0, 0, 0), (16, 9, 16), {"down": "steel_port", "up": "steel_casing", "*": "blade_rotor_side"}, uv={f: [0, 0, 16, 16] for f in ("north", "south", "east", "west")})], "steel_casing")
b("mechanical_pump", [box((2, 0, 2), (14, 16, 14), {"up": "pump_front", "down": "copper_port", "*": "pump_side"}, uv={f: [0, 0, 16, 16] for f in SIDES}),
                      box((1, 0, 1), (15, 2.5, 15), {"down": "copper_port", "*": "copper_casing"}), box((1, 13.5, 1), (15, 16, 15), {"up": "pump_front", "*": "copper_casing"})], "copper_casing")
b("extractor", [box((3, 0, 3), (13, 12, 13), {"down": "extractor_back", "*": "extractor_side"}, uv={f: [0, 0, 16, 16] for f in SIDES}),
                box((2, 11, 2), (14, 14, 14), {"up": "extractor_front", "*": "bronze_casing"}, uv={"up": [0, 0, 16, 16]})], "copper_casing")
# horizontal blocks, authored facing north; the shaft runs west-east
for g in ("speed", "stress"):
    b(g + "_gauge", cube(side="tuff_casing", north=g + "_gauge_face", **ports("tuff_port")), "tuff_casing")
for s in ("", "_on"):
    b("steam_engine" + s, cube(side="steam_engine_side", north="steam_engine_front" + s, up="steam_engine_top", down="copper_casing", **ports("copper_port")), "copper_casing")
    b("thermal_engine" + s, cube(side="thermal_engine_side" + s, up="tuff_casing", down="thermal_engine_bottom", **ports("tuff_port")), "tuff_casing")
    b("alloy_smelter" + s, cube(side="alloy_smelter_side", north="alloy_smelter_front" + s, up="alloy_smelter_top", down="steel_casing", **ports("steel_port")), "steel_casing")
F4 = {f: [0, 0, 16, 16] for f in ("north", "south", "east", "west")}
b("crusher", [box((0, 0, 0), (16, 7, 16), {**ports("steel_port"), "*": "crusher_side", "up": "crusher_top", "down": "steel_casing"}),
              box((0, 7, 0), (1.5, 16, 16), {"west": "steel_port", "*": "steel_casing"}), box((14.5, 7, 0), (16, 16, 16), {"east": "steel_port", "*": "steel_casing"}),
              box((1.5, 7, 0), (14.5, 13, 1.2), "crusher_side"), box((1.5, 7, 14.8), (14.5, 13, 16), "crusher_side")], "steel_casing")
b("mechanical_press", cube(side="press_side", up="steel_casing", down="steel_casing", **ports("steel_port")), "steel_casing")
b("mechanical_mixer", cube(side="mixer_side", up="copper_casing", down="copper_casing", **ports("copper_port")), "copper_casing")
b("mechanical_harvester", body((0, 0, 5), (16, 16, 16), side="harvester_side", up="tuff_casing", down="tuff_casing", **ports("tuff_port"))
  + [box((0, 4, 0), (1.2, 9, 5), "tuff_casing"), box((14.8, 4, 0), (16, 9, 5), "tuff_casing")], "tuff_casing")
b("rolling_mill", [box((0, 0, 0), (16, 6, 16), {"up": "rolling_mill_top", "down": "steel_casing", "*": "rolling_mill_side", **ports("steel_port")}),
                   box((0, 6, 0), (3, 16, 16), {"west": "steel_port", "*": "steel_casing"}), box((13, 6, 0), (16, 16, 16), {"east": "steel_port", "*": "steel_casing"}),
                   box((3, 14.5, 3), (13, 16, 13), "rolling_mill_top")], "steel_casing")
b("auto_fisher", cube(side="fisher_side", north="fisher_front", up="copper_casing", down="copper_casing", **ports("copper_port"))
  + [box((7, 16, 6), (9, 18, 14), "bronze_casing"), box((7.4, 17, -12), (8.6, 18.2, 12), "crank_handle"), box((7.85, -2, -11.8), (8.15, 17.4, -11.5), "windmill_sail"),
     box((7, -4, -12.6), (9, -2, -10.6), "gauge_needle")], "copper_casing")
for p in ("", "fast_"):
    b(p + "conveyor", conveyor(p, False), p + "conveyor_side")
    b(p + "conveyor_on", conveyor(p, True), p + "conveyor_side")
b("splitter", cube(side="splitter_side", up="splitter_top", down="tuff_casing"), "tuff_casing")
b("item_vault", cube(side="vault_side", north="vault_front", up="vault_top", down="vault_top"), "vault_side")
b("ejector", [box((0, 0, 0), (16, 12, 16), {"up": "chute_top", "down": "tuff_casing", "*": "ejector_side", **ports("tuff_port")}, uv={"north": [0, 0, 16, 12], "south": [0, 0, 16, 12]})], "tuff_casing")
# upright machines
b("millstone", [box((0, 0, 0), (16, 8, 16), {"up": "millstone_top", "down": "tuff_port", "*": "millstone_side"}, uv={f: [0, 4, 16, 12] for f in F4})]
  + posts("tuff_casing", 8, 14), "tuff_casing")
b("centrifuge", [box((0, 0, 0), (16, 6, 16), {"down": "steel_port", "*": "steel_casing"}),
                 box((2.2, 6, 14.2), (13.8, 14, 14.6), "centrifuge_side", uv={"south": [2, 3, 14, 13], "north": [2, 3, 14, 13]})]
  + posts("bronze_casing", 6, 14) + frame_walls("bronze_casing", 14, 16, 2), "steel_casing")
b("sprinkler", [box((1, 0, 1), (15, 9, 15), {"up": "copper_casing", "down": "copper_port", "*": "sprinkler_side"}, uv=F4),
                box((5, 9, 5), (11, 11, 11), "bronze_casing")], "copper_casing")
b("winding_station", [box((0, 0, 0), (16, 12, 16), {"up": "winder_top", "down": "bronze_port", "*": "winder_side"}, uv=F4)]
  + [box((0, 12, z), (16, 14, z + 2), "bronze_casing") for z in (0, 14)], "bronze_casing")
b("basin", [box((0, 0, 0), (16, 2, 16), {"up": "basin_inside", "*": "basin_side"})] + frame_walls("basin_side", 2, 14, 2, "basin_inside"), "basin_side")
b("depot", [box((1, 0, 1), (15, 2, 15), "tuff_casing"), box((3, 2, 3), (13, 10, 13), "depot_side"),
            box((0, 10, 0), (16, 13, 16), {"up": "depot_top", "*": "tuff_casing"})], "tuff_casing")
b("chute", chute("chute_side"), "steel_casing")
b("filter_chute", chute("filter_chute_side"), "steel_casing")
b("fluid_tank", cube(side="tank_side", up="tank_top", down="tank_top"), "tank_top")
b("fluid_pipe_core", [box((4, 4, 4), (12, 12, 12), "fluid_pipe")], "fluid_pipe")
b("fluid_pipe_arm", [box((4.01, 4.01, 0), (11.99, 11.99, 4), "fluid_pipe"),
                     box((3.2, 3.2, 0), (12.8, 12.8, 1.5), {"north": "fluid_pipe_end", "*": "copper_casing"}, uv={"north": [0, 0, 16, 16]})], "fluid_pipe")
b("steel_catwalk", [box((0, 7, 0), (16, 8, 16), "steel_catwalk")], "steel_catwalk")
b("steel_catwalk_top", [box((0, 15, 0), (16, 16, 16), "steel_catwalk")], "steel_catwalk")
b("steel_catwalk_double", [box((0, 7, 0), (16, 8, 16), "steel_catwalk"), box((0, 15, 0), (16, 16, 16), "steel_catwalk")], "steel_catwalk")

# ---------------------------------------------------------------- version 1.1
def curved_shaft(sleeve, casing, port):
    """Hose from the top to the north side: boxes along a quarter circle around the edge between the two."""
    out = []
    for i in range(6):
        t = math.radians(15 + 12 * i)
        y, z = 16 - 8 * math.sin(t), 8 * math.cos(t)
        w = 2.9 + 0.02 * (i % 2)
        out.append(box((8 - w, y - 1.4, z - w), (8 + w, y + 1.4, z + w), sleeve, ("x", math.degrees(t), (8, y, z))))
    out.append(box((4, 12.2, 4), (12, 14.6, 12), {"up": port, "*": casing}, uv={"up": [0, 0, 16, 16]}))
    out.append(box((4, 4, 1.4), (12, 12, 3.8), {"north": port, "*": casing}, uv={"north": [0, 0, 16, 16]}))
    return out


for n in ("copper_plating", "tin_tiles", "dark_factory_bricks", "kitchen_tiles", "checkered_tiles", "reinforced_concrete", "asphalt", "steel_truss", "vent_block",
          "steel_framed_glass", "bronze_grate", "warning_lamp", "cool_lamp", "sugar_block", "coal_dust_block", *(f"painted_plating_{c}" for c in v11.COLORS)):
    b(n, cube(all=n), n)
    CUBES.append(n)
b("flour_sack", cube(side="flour_sack_side", up="flour_sack_top", down="flour_sack_side"), "flour_sack_side")
b("soda_crate", cube(side="soda_crate_side", up="soda_crate_top", down="soda_crate_side"), "soda_crate_side")
b("incinerator", cube(side="incinerator_side", up="incinerator_top", down="steel_casing"), "incinerator_side")
b("steel_fluid_tank", cube(side="steel_tank_side", up="steel_tank_top", down="steel_tank_top"), "steel_tank_top")
b("jelly_block", cube(all="jelly_block") + [box((3, 3, 3), (13, 13, 13), "jelly_block")], "jelly_block")
for c, p in (("solar_panel", "tuff"), ("bronze_solar_panel", "bronze"), ("steel_solar_panel", "steel")):
    b(c, [box((0, 9, 0), (16, 12, 16), {"up": c + "_top", "*": p + "_casing"}), box((3, 0, 3), (13, 2, 13), {"down": p + "_port", "*": p + "_casing"}, uv={"down": [0, 0, 16, 16]}),
          box((4.5, 2, 4.5), (11.5, 9, 11.5), p + "_casing"), box((2, 7.5, 2), (14, 9, 14), p + "_casing")], p + "_casing")
b("curved_shaft", curved_shaft("curved_shaft_sleeve", "tuff_casing", "tuff_port"), "tuff_casing")
b("bronze_curved_shaft", curved_shaft("bronze_curved_shaft_sleeve", "bronze_casing", "bronze_port"), "bronze_casing")
for n in ("curved_shaft", "bronze_curved_shaft"):
    b(n + "_flat", along_x(BLOCKS[n][0]), BLOCKS[n][1])
b("copper_encased_shaft", cube(side="copper_casing", up="copper_port", down="copper_port"), "copper_casing")
b("steel_encased_shaft", cube(side="steel_casing", up="steel_port", down="steel_port"), "steel_casing")
b("steel_beam", cube(side="steel_beam_side", up="steel_beam_end", down="steel_beam_end"), "steel_beam_side")
b("bronze_pillar", cube(side="bronze_pillar_side", up="bronze_pillar_end", down="bronze_pillar_end"), "bronze_pillar_side")
b("control_panel", cube(side="steel_casing", north="control_panel_front"), "steel_casing")
_top = lambda a, b_, tex: [box(a, b_, tex)]
MACHINES11 = {
    "oil_refinery": ("copper", _top((2, 16, 9), (6, 23, 13), "oil_refinery_side") + _top((1.5, 21, 8.5), (6.5, 22.5, 13.5), "copper_casing") + _top((9, 16, 3), (14, 19, 8), "copper_casing")),
    "diesel_machine": ("bronze", _top((4, 16, 4), (12, 19, 12), "diesel_machine_side") + _top((6.5, 19, 6.5), (9.5, 20.5, 9.5), "copper_casing")),
    "diesel_generator": ("steel", _top((11, 16, 10), (14, 22, 13), "steel_block") + _top((10.5, 21, 9.5), (14.5, 22.5, 13.5), "steel_casing")),
    "carbonator": ("copper", _top((3, 16, 5), (7, 21, 11), "carbonator_side") + _top((9, 16, 6.5), (12, 18.5, 9.5), "bronze_casing")),
    "industrial_oven": ("steel", _top((11, 16, 11), (14, 19, 14), "steel_casing")),
    "candy_cooker": ("bronze", frame_walls("bronze_casing", 16, 17.5, 2)),
    "freezer": ("copper", _top((3, 16, 3), (13, 17.5, 13), "freezer_side")),
}
for n, (port, extra) in MACHINES11.items():
    for s in ("", "_on"):
        b(n + s, cube(side=n + "_side", north=n + "_front" + s, up=n + "_top", down=port + "_casing", **ports(port + "_port")) + extra, port + "_casing")
for s in ("", "_on"):
    b("fluid_mixer" + s, [box((0, 0, 0), (16, 14, 16), {"north": "fluid_mixer_front" + s, "up": "fluid_mixer_top", "down": "copper_casing", "south": "fluid_mixer_side", **ports("copper_port")}, uv=F4)]
      + frame_walls("copper_casing", 14, 15.5, 2), "copper_casing")
    b("express_conveyor" + s, conveyor("express_", bool(s)), "express_conveyor_side")
LIT_HORIZONTAL = [*MACHINES11, "fluid_mixer", "express_conveyor"]
_steel = {"cogwheel_face": "steel_cogwheel_face", "large_cogwheel_face": "large_steel_cogwheel_face", "cogwheel_teeth": "steel_cogwheel_teeth"}
for n in ("cogwheel", "large_cogwheel"):
    elements = json.loads(json.dumps(PARTS[n][0]))
    for e in elements:
        for f in e["faces"].values():
            f["tex"] = _steel.get(f["tex"], f["tex"])
    PARTS[n.replace("cogwheel", "steel_cogwheel")] = (elements, "steel_cogwheel_teeth")
PARTS["blender_head"] = ([box((7, 12, 7), (9, 19, 9), "shaft"), box((6, 18.5, 6), (10, 20, 10), "bronze_casing")]
                         + [box((7.2, 14.4, 3), (8.8, 15.2, 13), "mixer_whisk", ("y", 90 * i)) for i in range(2)], "mixer_whisk")
b("bronze_catwalk", [box((0, 7, 0), (16, 8, 16), "bronze_catwalk")], "bronze_catwalk")
b("bronze_catwalk_top", [box((0, 15, 0), (16, 16, 16), "bronze_catwalk")], "bronze_catwalk")
b("bronze_catwalk_double", BLOCKS["bronze_catwalk"][0] + BLOCKS["bronze_catwalk_top"][0], "bronze_catwalk")

# ---------------------------------------------------------------- version 1.2, first part
MACHINES12 = {n: metal for metal, names in {
    "steel": "lathe molding_press deep_fryer cobble_generator shearing_machine", "aluminium": "polisher crystallizer painting_machine milking_machine healing_station",
    "tungsten": "compactor assembler xp_collector lightning_dynamo", "bronze": "sifter mechanical_loom fermenter animal_feeder music_box spring_accumulator", "copper": "brewing_machine biofuel_generator"}.items() for n in names.split()}
MACHINES12 |= {"chemical_reactor": "aluminium", "electrolyzer": "copper", "element_separator": "steel", "air_separator": "aluminium", "particle_accelerator": "tungsten",
               "nuclear_reactor": "tungsten", "radioisotope_generator": "tungsten"}
EXTRA12 = {
    "chemical_reactor": _top((3, 16, 3), (7, 20, 7), "industrial_glass_lime") + _top((9, 16, 9), (13, 22, 13), "industrial_glass_light_blue") + _top((9, 16, 3), (12, 18, 6), "copper_casing"),
    "electrolyzer": _top((4, 16, 6), (6, 21, 10), "copper_casing") + _top((10, 16, 6), (12, 21, 10), "steel_casing"),
    "air_separator": _top((5, 16, 5), (11, 24, 11), "aluminium_casing") + _top((4, 19, 4), (12, 20, 12), "steel_casing"),
    "element_separator": _top((4, 16, 4), (12, 18, 12), "steel_casing"), "nuclear_reactor": [e for x in (4, 10) for z in (4, 10) for e in _top((x, 16, z), (x + 2, 20, z + 2), "steel_casing")],
    "particle_accelerator": frame_walls("tungsten_casing", 16, 18, 3), "radioisotope_generator": [e for x in (2, 5, 8, 11) for e in _top((x + 0.5, 16, 2), (x + 1.5, 19, 14), "aluminium_casing")],
    "deep_fryer": frame_walls("steel_casing", 16, 17.5, 2), "crystallizer": _top((4, 16, 4), (12, 20, 12), "crystallizer_side") + _top((3, 20, 3), (13, 21.5, 13), "aluminium_casing"),
    "brewing_machine": _top((5, 16, 5), (11, 20, 11), "copper_casing") + _top((6.5, 20, 6.5), (9.5, 21.5, 9.5), "bronze_casing"), "fermenter": _top((6, 16, 6), (10, 18, 10), "bronze_casing"),
    "biofuel_generator": _top((11, 16, 11), (14, 22, 14), "copper_casing"), "lightning_dynamo": _top((5, 16, 5), (11, 17, 11), "copper_casing"), "music_box": _top((1, 16, 13.5), (15, 24, 15), "music_box_side"),
    "cobble_generator": frame_walls("steel_casing", 16, 17, 2), "xp_collector": _top((5.5, 16, 5.5), (10.5, 18, 10.5), "tungsten_casing"), "molding_press": _top((5, 16, 5), (11, 18, 11), "steel_casing"),
    "assembler": _top((10, 16, 10), (14, 19, 14), "tungsten_casing"), "milking_machine": _top((3, 16, 5), (8, 20, 11), "aluminium_casing"),
}
for n, metal in MACHINES12.items():
    for s in ("", "_on"):
        b(n + s, cube(side=n + "_side", north=n + "_front" + s, up=n + "_top", down=metal + "_casing", **ports(metal + "_port")) + EXTRA12.get(n, []), metal + "_casing")
for s in ("", "_on"):
    b("pulse_generator" + s, cube(side="pulse_generator_side", north="pulse_generator_front" + s, **ports("tuff_port")), "tuff_casing")
    b("growth_lamp" + s, cube(all="growth_lamp" + s), "growth_lamp")
    b("siren" + s, [box((2, 0, 2), (14, 3, 14), {"up": "siren_top", "*": "steel_casing"}, uv={"up": [0, 0, 16, 16]}),
                    box((4, 3, 4), (12, 14, 12), {"up": "siren_top", "*": "siren_side" + s}, uv={f: [0, 0, 16, 16] for f in SIDES})], "steel_casing")
    b("inverted_clutch" + s, cube(side="inverted_clutch_side" + s, up="tuff_port", down="tuff_port"), "tuff_casing")
LIT12 = [*MACHINES12, "pulse_generator", "siren"]
b("treadmill", [box((0, 0, 0), (16, 14, 16), {"down": "bronze_casing", "north": "treadmill_side", "south": "treadmill_side", **ports("bronze_port")}, uv=F4, skip=("up",)),
                box((2, 14, 0), (14, 15, 16), {"up": "treadmill_belt", "*": "treadmill_belt"}, uv={"up": [0, 0, 16, 16]}),
                box((0, 14, 0), (2, 16, 16), "bronze_casing"), box((14, 14, 0), (16, 16, 16), "bronze_casing")]
  + [box((0, 16, 0), (2, 26, 2), "bronze_casing"), box((14, 16, 0), (16, 26, 2), "bronze_casing"), box((0, 26, 0), (16, 28, 2), "treadmill_side")], "bronze_casing")
b("elevator", cube(side="elevator_side", up="elevator_top", down="aluminium_casing", **ports("aluminium_port")), "aluminium_casing")
b("launch_pad", [box((0, 0, 0), (16, 6, 16), {"up": "tuff_casing", "down": "tuff_casing", "*": "launch_pad_side"}, uv={f: [0, 5, 16, 11] for f in F4}),
                 box((1, 6, 1), (15, 8, 15), {"up": "launch_pad_top", "*": "launch_pad_side"}, uv={"up": [0, 0, 16, 16]})], "tuff_casing")
b("tesla_coil", [box((0, 0, 0), (16, 4, 16), {"down": "steel_port", "*": "steel_casing"}), box((4, 4, 4), (12, 11, 12), "tesla_coil_side", uv=F4),
                 box((3, 11, 3), (13, 16, 13), {"up": "tesla_coil_top", "*": "tungsten_block"}, uv={"up": [0, 0, 16, 16]})], "steel_casing")
b("tunnel_borer", [box((0, 0, 0), (16, 13, 16), {"down": "tunnel_borer_back", "up": "tunnel_borer_front", "*": "tunnel_borer_side"}, uv=F4), box((5.5, 13, 5.5), (10.5, 16, 10.5), "tungsten_casing")], "tungsten_casing")
b("lift_chute", [box((2, 0, 2), (14, 16, 14), {"up": "chute_top", "down": "chute_top", "*": "lift_chute_side"}, uv={f: [0, 0, 16, 16] for f in SIDES})]
  + [box((0, 5, 5), (2, 11, 11), {"west": "aluminium_port", "*": "aluminium_casing"}), box((14, 5, 5), (16, 11, 11), {"east": "aluminium_port", "*": "aluminium_casing"})], "aluminium_casing")
b("steel_vault", cube(side="steel_vault_side", north="steel_vault_front", up="steel_vault_top", down="steel_vault_top"), "steel_vault_side")
b("wooden_crate", cube(all="wooden_crate"), "wooden_crate")
b("rain_collector", [box((1, 0, 1), (15, 11, 15), {"up": "copper_casing", "down": "copper_port", "*": "rain_collector_side"}, uv=F4),
                     box((0, 11, 0), (16, 16, 16), {"up": "rain_collector_top", "*": "copper_casing"}, uv={"up": [0, 0, 16, 16]})], "copper_casing")
b("bronze_fluid_tank", cube(side="bronze_tank_side", up="bronze_tank_top", down="bronze_tank_top"), "bronze_tank_top")
b("oil_drum", [box((1, 0, 1), (15, 16, 15), {"up": "oil_drum_top", "down": "oil_drum_top", "*": "oil_drum_side"}, uv={f: [0, 0, 16, 16] for f in SIDES})]
  + [box((0.5, y, 0.5), (15.5, y + 1, 15.5), "gauge_needle") for y in (5, 10)], "oil_drum_side")


def retexture(elements, swap):
    elements = json.loads(json.dumps(elements))
    for e in elements:
        for f in e["faces"].values():
            f["tex"] = swap.get(f["tex"], f["tex"])
    return elements


_GLASS_PIPE = {"fluid_pipe": "glass_pipe", "fluid_pipe_end": "glass_pipe_end"}
b("glass_fluid_pipe_core", retexture(BLOCKS["fluid_pipe_core"][0], _GLASS_PIPE), "glass_pipe_end")
b("glass_fluid_pipe_arm", retexture(BLOCKS["fluid_pipe_arm"][0], _GLASS_PIPE), "glass_pipe_end")
b("fast_extractor", retexture(BLOCKS["extractor"][0], {"extractor_" + p: "fast_extractor_" + p for p in ("front", "back", "side")} | {"bronze_casing": "steel_casing"}), "steel_casing")
b("bronze_mechanical_pump", retexture(BLOCKS["mechanical_pump"][0], {"copper_port": "bronze_port", "copper_casing": "bronze_casing"}), "bronze_casing")
b("universal_gearbox", cube(all="tungsten_port"), "tungsten_casing")
b("quad_overdrive", cube(side="quad_overdrive_side", up="quad_overdrive_end", down="quad_overdrive_end"), "tungsten_casing")
b("quad_reducer", cube(side="quad_reducer_side", up="quad_reducer_end", down="quad_reducer_end"), "tungsten_casing")
b("glass_encased_shaft", [box((0, 0, 0), (16, 16, 16), "industrial_glass", skip=("up", "down")), box((0, 0, 0), (16, 1.5, 16), {"down": "steel_port", "*": "steel_casing"}),
                          box((0, 14.5, 0), (16, 16, 16), {"up": "steel_port", "*": "steel_casing"})], "steel_casing")
b("wooden_encased_shaft", cube(side="wooden_casing", up="wooden_port", down="wooden_port"), "wooden_casing")
for n in ("steel_barrel",):
    b(n, cube(side=n + "_side", up=n + "_top", down=n + "_top"), n + "_side")
for n in ("cable_spool", "pipe_bundle", "copper_pipe_bundle"):
    b(n, cube(side=n + "_side", up=n + "_end", down=n + "_end"), n + "_side")
b("pallet", [box((0, 3.5, 0), (16, 5, 16), {"up": "pallet_top", "down": "pallet_top", "*": "pallet_side"}, uv={"up": [0, 0, 16, 16], "down": [0, 0, 16, 16]}),
             *[box((x, 0, 0), (x + 3, 3.5, 16), "pallet_side") for x in (0, 6.5, 13)]], "pallet_side")
b("periodic_table", [box((0, 0, 14), (16, 16, 16), {"north": "periodic_table", "*": "wooden_casing"}, uv={"north": [0, 0, 16, 16]})], "wooden_casing")
for n, back in (("server_rack", "steel_casing"), ("monitor_wall", "steel_casing"), ("switchboard", "steel_casing"), ("tool_shelf", "wooden_casing")):
    b(n, cube(side=back, north=n + "_front"), back)
b("radiator", cube(side="radiator_side", north="radiator_front", south="radiator_front"), "radiator_side")
for m in ("aluminium",):
    b(m + "_catwalk", [box((0, 7, 0), (16, 8, 16), m + "_catwalk")], m + "_catwalk")
    b(m + "_catwalk_top", [box((0, 15, 0), (16, 16, 16), m + "_catwalk")], m + "_catwalk")
    b(m + "_catwalk_double", BLOCKS[m + "_catwalk"][0] + BLOCKS[m + "_catwalk_top"][0], m + "_catwalk")
import content11
COLORS = list(content11.COLORS)
CUBES12 = ("tungsten_ore deepslate_tungsten_ore raw_tungsten_block tungsten_block aluminium_block bauxite polished_bauxite bauxite_bricks aluminium_plating tungsten_plating aluminium_casing tungsten_casing "
           "aluminium_grate exhaust_vent chimney_bricks tungsten_lamp red_hazard_block reinforced_glass rubber_block plastic_block silicon_block metro_tiles chocolate_block "
           "rock_salt sulfur_ore fluorite_ore sphalerite_ore cinnabar_ore titanium_ore pegmatite_ore monazite_ore platinum_ore uranium_ore "
           "helium_lamp neon_gas_lamp argon_lamp krypton_lamp xenon_lamp titanium_block titanium_plating lead_bricks lead_glass lab_tiles").split()
CUBES12 += [f"{f}_{c}" for f in ("colored_bricks", "corrugated_metal", "neon_lamp", "industrial_glass") for c in COLORS]
for n in CUBES12:
    b(n, cube(all=n), n)
_bronze = {"cogwheel_face": "bronze_cogwheel_face", "large_cogwheel_face": "large_bronze_cogwheel_face", "cogwheel_teeth": "bronze_cogwheel_teeth"}
for n in ("cogwheel", "large_cogwheel"):
    PARTS[n.replace("cogwheel", "bronze_cogwheel")] = (retexture(PARTS[n][0], _bronze), "bronze_cogwheel_teeth")
PARTS["steel_flywheel"] = (retexture(PARTS["flywheel"][0], {"flywheel_face": "steel_flywheel_face", "flywheel_rim": "steel_flywheel_rim", "bronze_block": "tungsten_block"}), "steel_flywheel_rim")
PARTS["borer_head"] = ([box((0, 14.5, 0), (16, 15, 16), {"up": "borer_head", "down": "borer_head"}, uv={"up": [0, 0, 16, 16], "down": [0, 0, 16, 16]}), box((6.5, 13, 6.5), (9.5, 17, 9.5), "tungsten_block")]
                       + [box((7.2, 14.8, 1 + 4 * i), (8.8, 16.6, 2.6 + 4 * i), "drill_bit", ("y", 45 * j)) for j in range(4) for i in (0, 3)], "tungsten_block")
FACE_BLOCKS12 = ["universal_gearbox", "quad_overdrive", "quad_reducer", "tunnel_borer", "fast_extractor", "bronze_mechanical_pump"]
AXIS_BLOCKS12 = ["glass_encased_shaft", "wooden_encased_shaft", "steel_barrel", "cable_spool", "pipe_bundle", "copper_pipe_bundle"]
HORIZONTAL12 = ["treadmill", "elevator", "launch_pad", "lift_chute", "steel_vault", "wooden_crate", "server_rack", "monitor_wall", "switchboard", "tool_shelf", "radiator", "periodic_table"]


def lantern(y, metal="bronze"):
    return [box((5, y, 5), (11, y + 1, 11), metal + "_lantern"), box((5.5, y + 1, 5.5), (10.5, y + 6, 10.5), metal + "_lantern_glow"),
            *[box((x, y + 1, z), (x + 1, y + 6, z + 1), metal + "_lantern") for x in (5, 10) for z in (5, 10)],
            box((4.5, y + 6, 4.5), (11.5, y + 7, 11.5), metal + "_lantern"), box((6.5, y + 7, 6.5), (9.5, y + 8.5, 9.5), metal + "_lantern")]


b("aluminium_lantern", lantern(0, "aluminium"), "aluminium_lantern")
b("aluminium_lantern_hanging", lantern(2, "aluminium") + [box((7.3, 10.5, 7.3), (8.7, 16, 8.7), "aluminium_lantern")], "aluminium_lantern")
b("bronze_lantern", lantern(0), "bronze_lantern")
b("bronze_lantern_hanging", lantern(2) + [box((7.3, 10.5, 7.3), (8.7, 16, 8.7), "bronze_lantern")], "bronze_lantern")

# item icons of blocks whose moving parts belong to the picture: name -> (elements, scale, y offset)
P = lambda n: moved(PARTS[n][0])
M = lambda n: moved(BLOCKS[n][0])
ITEM_MODELS = {
    "shaft": (P("shaft"), 0.75), "cogwheel": (P("shaft") + P("cogwheel"), 0.62), "large_cogwheel": (P("shaft") + P("large_cogwheel"), 0.42),
    "flywheel": (P("shaft") + P("flywheel"), 0.45), "hand_crank": (P("hand_crank"), 0.62), "water_wheel": (P("shaft") + P("water_wheel"), 0.3),
    "windmill": (P("shaft") + P("windmill"), 0.3), "fluid_pipe": (M("fluid_pipe_core") + M("fluid_pipe_arm") + [
        box((4.01, 4.01, 12), (11.99, 11.99, 16), "fluid_pipe"), box((3.2, 3.2, 14.5), (12.8, 12.8, 16), {"south": "fluid_pipe_end", "*": "copper_casing"}, uv={"south": [0, 0, 16, 16]})], 0.625),
    "steam_engine": (M("steam_engine") + P("engine_piston"), 0.56), "millstone": (M("millstone") + P("millstone"), 0.625),
    "crusher": (M("crusher") + moved(along_x(PARTS["crusher_roller"][0]), 0, 4, -4) + moved(along_x(PARTS["crusher_roller"][0]), 0, 4, 4), 0.625),
    "rolling_mill": (M("rolling_mill") + moved(along_x(PARTS["mill_roller"][0]), 0, 0.5) + moved(along_x(PARTS["mill_roller"][0]), 0, 5.5), 0.625),
    "mechanical_press": (M("mechanical_press") + P("press_head"), 0.56), "mechanical_mixer": (M("mechanical_mixer") + P("mixer_whisk"), 0.46),
    "mechanical_saw": (M("mechanical_saw") + moved(PARTS["saw_blade"][0], 0, 6.7), 0.5), "mechanical_drill": (M("mechanical_drill") + P("drill_bit"), 0.5),
    "mechanical_fan": (M("mechanical_fan") + P("fan_blades"), 0.625), "blade_rotor": (M("blade_rotor") + P("blade_rotor"), 0.36),
    "mechanical_harvester": (M("mechanical_harvester") + moved(along_x(PARTS["harvester_blade"][0]), 0, -1.6, -7), 0.55),
    "centrifuge": (M("centrifuge") + P("centrifuge_drum"), 0.625), "sprinkler": (M("sprinkler") + P("sprinkler_head"), 0.625),
    "mechanical_pump": (M("mechanical_pump") + P("pump_gear"), 0.58), "ejector": (M("ejector") + P("ejector_plate"), 0.625),
    "speed_gauge": (M("speed_gauge") + P("gauge_needle"), 0.625), "stress_gauge": (M("stress_gauge") + P("gauge_needle"), 0.625),
    "auto_fisher": (M("auto_fisher"), 0.45),
    "steel_cogwheel": (P("shaft") + P("steel_cogwheel"), 0.62), "large_steel_cogwheel": (P("shaft") + P("large_steel_cogwheel"), 0.42),
    "curved_shaft": (M("curved_shaft"), 0.8), "bronze_curved_shaft": (M("bronze_curved_shaft"), 0.8),
    "fluid_mixer": (M("fluid_mixer") + P("blender_head"), 0.58), "diesel_generator": (moved(BLOCKS["diesel_generator"][0]), 0.56),
    "oil_refinery": (moved(BLOCKS["oil_refinery"][0], 0, -2), 0.54), "bronze_lantern": (moved(BLOCKS["bronze_lantern"][0], 0, 3), 1.0),
}

AXIS = {"y": {}, "x": {"x": 90, "y": 90}, "z": {"x": 90}}
FACE_UP = {"up": {}, "down": {"x": 180}, "north": {"x": 90}, "south": {"x": 90, "y": 180}, "east": {"x": 90, "y": 90}, "west": {"x": 90, "y": 270}}
ITEM_MODELS |= {
    "bronze_cogwheel": (P("shaft") + P("bronze_cogwheel"), 0.62), "large_bronze_cogwheel": (P("shaft") + P("large_bronze_cogwheel"), 0.42), "steel_flywheel": (P("shaft") + P("steel_flywheel"), 0.45),
    "tunnel_borer": (M("tunnel_borer") + P("borer_head"), 0.55), "glass_encased_shaft": (M("glass_encased_shaft") + P("shaft"), 0.625), "bronze_mechanical_pump": (M("bronze_mechanical_pump") + P("pump_gear"), 0.56),
    "treadmill": (M("treadmill"), 0.45), "glass_fluid_pipe": (retexture(ITEM_MODELS["fluid_pipe"][0], _GLASS_PIPE), 0.625),
}
HORIZONTAL = {"north": {}, "east": {"y": 90}, "south": {"y": 180}, "west": {"y": 270}}
AXIS_BLOCKS = ["copper_encased_shaft", "steel_encased_shaft", "steel_beam", "bronze_pillar", "gearbox", "encased_shaft", "bronze_encased_shaft", "chain_drive"]
FACE_BLOCKS = ["overdrive", "reducer", "creative_motor", "mechanical_placer", "mechanical_saw", "mechanical_drill", "mechanical_fan", "mechanical_magnet",
               "blade_rotor", "mechanical_pump", "extractor"]
HORIZONTAL_BLOCKS = ["control_panel", "speed_gauge", "stress_gauge", "crusher", "mechanical_press", "mechanical_mixer", "mechanical_harvester", "rolling_mill", "auto_fisher",
                     "item_vault", "ejector", "splitter"]
SIMPLE = CUBES + ["flour_sack", "soda_crate", "incinerator", "steel_fluid_tank", "jelly_block", "solar_panel", "bronze_solar_panel", "steel_solar_panel", "millstone", "centrifuge", "sprinkler", "winding_station", "basin", "depot", "chute", "filter_chute", "fluid_tank"]
INVISIBLE = {"bronze_cogwheel": "bronze_cogwheel_teeth", "large_bronze_cogwheel": "bronze_cogwheel_teeth", "steel_flywheel": "steel_flywheel_rim", "steel_cogwheel": "steel_cogwheel_teeth", "large_steel_cogwheel": "steel_cogwheel_teeth", "shaft": "shaft", "cogwheel": "cogwheel_teeth", "large_cogwheel": "cogwheel_teeth", "flywheel": "flywheel_rim", "hand_crank": "crank_handle",
             "water_wheel": "water_wheel_planks", "windmill": "crank_handle"}


def state(name, variants):
    write(ASSETS / f"blockstates/{name}.json", {"variants": variants})


def ref(name, rot=None):
    return {"model": k("block/" + name), **(rot or {})}


def stairs_and_slab(base, prefix, stairs=True):
    tex = k("block/" + base)
    for suffix, parent in (("_stairs", "stairs"), ("_stairs_inner", "inner_stairs"), ("_stairs_outer", "outer_stairs"), ("_slab", "slab"), ("_slab_top", "slab_top")):
        if not stairs and "stairs" in suffix:
            continue
        write(ASSETS / f"models/block/{prefix}{suffix}.json", {"parent": "minecraft:block/" + parent, "textures": {"bottom": tex, "top": tex, "side": tex}})
    state(prefix + "_slab", {"type=bottom": ref(prefix + "_slab"), "type=top": ref(prefix + "_slab_top"), "type=double": ref(base)})
    if not stairs:
        return
    yaw = {"east": 0, "south": 90, "west": 180, "north": 270}
    variants = {}
    for facing, y0 in yaw.items():
        for half in ("bottom", "top"):
            for shape in ("straight", "inner_left", "inner_right", "outer_left", "outer_right"):
                y = y0
                if shape.endswith("left") and half == "bottom":
                    y -= 90
                if shape.endswith("right") and half == "top":
                    y += 90
                m = ref(prefix + "_stairs" + ("" if shape == "straight" else "_" + shape.split("_")[0]))
                if half == "top":
                    m["x"] = 180
                if y % 360:
                    m["y"] = y % 360
                if len(m) > 1:
                    m["uvlock"] = True
                variants[f"facing={facing},half={half},shape={shape}"] = m
    state(prefix + "_stairs", variants)


def generate(items):
    clean(ASSETS / "blockstates", ASSETS / "models", ASSETS / "items")
    for name, (elements, particle) in PARTS.items():
        model("part/" + name, elements, particle)
    for name, (elements, particle) in BLOCKS.items():
        model("block/" + name, elements, particle)
    for name, particle in INVISIBLE.items():
        write(ASSETS / f"models/block/{name}.json", {"textures": {"particle": k("block/" + particle)}})
        state(name, {"": ref(name)})
    for name in SIMPLE + CUBES12 + ["pallet", "tesla_coil", "rain_collector", "bronze_fluid_tank", "oil_drum"]:
        state(name, {"": ref(name)})
    for name in AXIS_BLOCKS + AXIS_BLOCKS12:
        state(name, {f"axis={a}": ref(name, r) for a, r in AXIS.items()})
    for name in ("clutch", "reverser"):
        state(name, {f"axis={a},powered={p}": ref(name + ("_on" if p == "true" else ""), r) for a, r in AXIS.items() for p in ("false", "true")})
    state("inverted_clutch", {f"axis={a},powered={p}": ref("inverted_clutch" + ("_on" if p == "true" else ""), r) for a, r in AXIS.items() for p in ("false", "true")})
    state("kinetic_sensor", {f"axis={a},power={p}": ref("kinetic_sensor" + ("_on" if p else ""), r) for a, r in AXIS.items() for p in range(16)})
    for name in FACE_BLOCKS + FACE_BLOCKS12:
        state(name, {f"facing={f}": ref(name, r) for f, r in FACE_UP.items()})
    for name in ("spring_motor", "kinetic_lamp", "growth_lamp"):
        state(name, {f"facing={f},lit={l}": ref(name + ("_on" if l == "true" else ""), r) for f, r in FACE_UP.items() for l in ("false", "true")})
    for name in HORIZONTAL_BLOCKS + HORIZONTAL12:
        variants = {f"facing={f}": ref(name, r) for f, r in HORIZONTAL.items()}
        if name == "splitter":
            variants |= {"facing=up": ref(name), "facing=down": ref(name)}
        state(name, variants)
    for name in ("steam_engine", "thermal_engine", "alloy_smelter", "conveyor", "fast_conveyor", *LIT_HORIZONTAL, *LIT12):
        state(name, {f"facing={f},lit={l}": ref(name + ("_on" if l == "true" else ""), r) for f, r in HORIZONTAL.items() for l in ("false", "true")})
    for n in ("steel_catwalk", "bronze_catwalk", "aluminium_catwalk"):
        state(n, {"type=bottom": ref(n), "type=top": ref(n + "_top"), "type=double": ref(n + "_double")})
    stairs_and_slab("steel_plating", "steel_plating")
    stairs_and_slab("bronze_tiles", "bronze_tile")
    for pipe in ("fluid_pipe", "glass_fluid_pipe"):
        write(ASSETS / f"blockstates/{pipe}.json", {"multipart": [{"apply": ref(pipe + "_core")}] + [
            {"when": {d: "true"}, "apply": ref(pipe + "_arm", r)}
            for d, r in {**HORIZONTAL, "up": {"x": 270}, "down": {"x": 90}}.items()]})
    for metal in ("steel", "bronze", "aluminium"):
        bars(metal + "_bars", metal + "_bars", metal + "_bars")
    for glass in ("industrial_glass", "framed_bronze_glass"):
        panes(glass)
    version11()

    for name, (elements, scale) in ITEM_MODELS.items():
        s = [scale] * 3
        model("item/" + name, elements, elements[0]["faces"]["north"]["tex"] if "north" in elements[0]["faces"] else "steel_casing", {
            "gui": {"rotation": [30, 225, 0], "translation": [0, 0, 0], "scale": s},
            "ground": {"translation": [0, 3, 0], "scale": [scale * 0.4] * 3}, "fixed": {"scale": [scale * 0.8] * 3},
            "thirdperson_righthand": {"rotation": [75, 45, 0], "translation": [0, 2.5, 0], "scale": [scale * 0.6] * 3},
            "firstperson_righthand": {"rotation": [0, 45, 0], "scale": [scale * 0.65] * 3},
            "firstperson_lefthand": {"rotation": [0, 225, 0], "scale": [scale * 0.65] * 3}})
    for name in items["blocks"]:
        where = "item" if name in ITEM_MODELS or name in FLAT_ICONS else "block"
        write(ASSETS / f"items/{name}.json", {"model": {"type": "minecraft:model", "model": k(f"{where}/{BLOCK_ICONS.get(name, name)}")}})
    for name, texture in FLAT_ICONS.items():
        write(ASSETS / f"models/item/{name}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": k(texture)}})
    for name in items["items"]:
        parent = "handheld" if name in ("wrench", "clockwork_drill", "clockwork_chainsaw", *(f"tungsten_{t}" for t in ("pickaxe", "axe", "shovel", "sword", "hoe"))) else "generated"
        write(ASSETS / f"models/item/{name}.json", {"parent": "minecraft:item/" + parent, "textures": {"layer0": k("item/" + name)}})
        write(ASSETS / f"items/{name}.json", {"model": {"type": "minecraft:model", "model": k("item/" + name)}})


FLAT_ICONS = {"periodic_table": "block/periodic_table", "aluminium_bars": "block/aluminium_bars", "bronze_ladder": "block/bronze_ladder", "aluminium_door": "item/aluminium_door", "steel_bars": "block/steel_bars", "bronze_bars": "block/bronze_bars", "industrial_glass_pane": "block/industrial_glass",
              "framed_bronze_glass_pane": "block/framed_bronze_glass", "steel_ladder": "block/steel_ladder", "steel_door": "item/steel_door", "bronze_door": "item/bronze_door"}
DIRS = ("east", "north", "south", "west")


def bars(name, side, edge):
    t = {"bars": k("block/" + side), "edge": k("block/" + edge)}
    for part in ("post_ends", "post", "cap", "cap_alt", "side", "side_alt"):
        write(ASSETS / f"models/block/{name}_{part}.json", {"parent": "minecraft:block/template_bars_" + part, "textures": t})
    only = lambda *on: {d: "true" if d in on else "false" for d in DIRS}
    p = lambda part, rot=None: ref(f"{name}_{part}", rot)
    parts = [{"apply": p("post_ends")}, {"apply": p("post"), "when": only()},
             {"apply": p("cap"), "when": only("north")}, {"apply": p("cap", {"y": 90}), "when": only("east")},
             {"apply": p("cap_alt"), "when": only("south")}, {"apply": p("cap_alt", {"y": 90}), "when": only("west")},
             {"apply": p("side"), "when": {"north": "true"}}, {"apply": p("side", {"y": 90}), "when": {"east": "true"}},
             {"apply": p("side_alt"), "when": {"south": "true"}}, {"apply": p("side_alt", {"y": 90}), "when": {"west": "true"}}]
    write(ASSETS / f"blockstates/{name}.json", {"multipart": parts})


def panes(glass):
    name = glass + "_pane"
    t = {"pane": k("block/" + glass), "edge": k(f"block/{name}_top")}
    for part in ("post", "side", "side_alt", "noside", "noside_alt"):
        write(ASSETS / f"models/block/{name}_{part}.json", {"parent": "minecraft:block/template_glass_pane_" + part, "textures": t})
    p = lambda part, rot=None: ref(f"{name}_{part}", rot)
    yes = {"north": p("side"), "east": p("side", {"y": 90}), "south": p("side_alt"), "west": p("side_alt", {"y": 90})}
    no = {"north": p("noside"), "east": p("noside_alt"), "south": p("noside_alt", {"y": 90}), "west": p("noside", {"y": 270})}
    write(ASSETS / f"blockstates/{name}.json", {"multipart": [{"apply": p("post")}] + [{"apply": m, "when": {d: "true"}} for d, m in yes.items()]
                                                + [{"apply": m, "when": {d: "false"}} for d, m in no.items()]})


def derived(name, parent, **textures):
    write(ASSETS / f"models/block/{name}.json", {"parent": "minecraft:block/" + parent, "textures": {t: k("block/" + v) for t, v in textures.items()}})


def door(name):
    variants = {}
    for half in ("bottom", "top"):
        for shape in ("left", "left_open", "right", "right_open"):
            derived(f"{name}_{half}_{shape}", f"door_{half}_{shape}", bottom=name + "_bottom", top=name + "_top")
    for facing, y in (("east", 0), ("south", 90), ("west", 180), ("north", 270)):
        for half in ("lower", "upper"):
            for hinge in ("left", "right"):
                for is_open in (False, True):
                    turn = (y + (0 if not is_open else 90 if hinge == "left" else 270)) % 360
                    variants[f"facing={facing},half={half},hinge={hinge},open={str(is_open).lower()}"] = ref(
                        f"{name}_{'bottom' if half == 'lower' else 'top'}_{hinge}{'_open' if is_open else ''}", {"y": turn} if turn else None)
    state(name, variants)


def trapdoor(name):
    for part in ("bottom", "top", "open"):
        derived(f"{name}_{part}", f"template_orientable_trapdoor_{part}", texture=name)
    variants = {}
    for facing, y in (("north", 0), ("east", 90), ("south", 180), ("west", 270)):
        for half in ("bottom", "top"):
            variants[f"facing={facing},half={half},open=false"] = ref(f"{name}_{half}", {"y": y} if y else None)
            rot = ({"x": 180, "y": (y + 180) % 360} if half == "top" else {"y": y})
            variants[f"facing={facing},half={half},open=true"] = ref(f"{name}_open", {a: v for a, v in rot.items() if v})
    state(name, variants)


def wall(name, texture):
    for part, parent in (("post", "template_wall_post"), ("side", "template_wall_side"), ("side_tall", "template_wall_side_tall"), ("inventory", "wall_inventory")):
        derived(f"{name}_{part}", parent, wall=texture)
    parts = [{"apply": ref(name + "_post"), "when": {"up": "true"}}]
    for d, r in HORIZONTAL.items():
        for height, part in (("low", "side"), ("tall", "side_tall")):
            parts.append({"apply": ref(f"{name}_{part}", {**r, "uvlock": True}), "when": {d: height}})
    write(ASSETS / f"blockstates/{name}.json", {"multipart": parts})


def fence(name, texture):
    for part in ("post", "side", "inventory"):
        derived(f"{name}_{part}", "fence_" + part, texture=texture)
    write(ASSETS / f"blockstates/{name}.json", {"multipart": [{"apply": ref(name + "_post")}] + [
        {"apply": ref(name + "_side", {**r, "uvlock": True}), "when": {d: "true"}} for d, r in HORIZONTAL.items()]})


BLOCK_ICONS = {"factory_brick_wall": "factory_brick_wall_inventory", "dark_factory_brick_wall": "dark_factory_brick_wall_inventory", "steel_railing": "steel_railing_inventory",
               "steel_trapdoor": "steel_trapdoor_bottom", "bronze_trapdoor": "bronze_trapdoor_bottom", "aluminium_trapdoor": "aluminium_trapdoor_bottom",
               **{n: n + "_inventory" for n in ("aluminium_railing", "bronze_railing", "bauxite_brick_wall")}}
FLUIDS = ("crude_oil", "refined_oil", "diesel")


def version11():
    bends = {"up_north": {}, "up_east": {"y": 90}, "up_south": {"y": 180}, "up_west": {"y": 270}, "down_north": {"x": 90}, "down_east": {"x": 90, "y": 90},
             "down_south": {"x": 90, "y": 180}, "down_west": {"x": 90, "y": 270}}
    flat = {"north_east": {}, "south_east": {"y": 90}, "south_west": {"y": 180}, "north_west": {"y": 270}}
    for n in ("curved_shaft", "bronze_curved_shaft"):
        state(n, {f"bend={b_}": ref(n, r) for b_, r in bends.items()} | {f"bend={b_}": ref(n + "_flat", r) for b_, r in flat.items()})
    for base, prefix in (("copper_plating", "copper_plating"), ("tin_tiles", "tin_tile"), ("hazard_block", "hazard"), ("factory_bricks", "factory_brick"), ("dark_factory_bricks", "dark_factory_brick"),
                         ("kitchen_tiles", "kitchen_tile"), ("reinforced_concrete", "reinforced_concrete"), ("asphalt", "asphalt"),
                         ("bauxite_bricks", "bauxite_brick"), ("aluminium_plating", "aluminium_plating"), ("tungsten_plating", "tungsten_plating"),
                         *((f"{f}_{c}", f"{f}_{c}") for f in ("colored_bricks", "painted_plating") for c in COLORS)):
        stairs_and_slab(base, prefix, base != "asphalt")
    wall("factory_brick_wall", "factory_bricks")
    wall("dark_factory_brick_wall", "dark_factory_bricks")
    wall("bauxite_brick_wall", "bauxite_bricks")
    for metal in ("steel", "bronze", "aluminium"):
        fence(metal + "_railing", metal + "_railing")
        door(metal + "_door")
        trapdoor(metal + "_trapdoor")
    for n in ("steel_ladder", "bronze_ladder"):
        derived(n, "ladder", texture=n, particle=n)
        state(n, {f"facing={f}": ref(n, r) for f, r in HORIZONTAL.items()})
    for n in ("bronze_lantern", "aluminium_lantern"):
        state(n, {"hanging=false": ref(n), "hanging=true": ref(n + "_hanging")})
    write(ASSETS / "equipment/tungsten.json", {"layers": {layer: [{"texture": "kinetika:tungsten"}] for layer in ("humanoid", "humanoid_leggings")}})
    for f in FLUIDS:
        write(ASSETS / f"models/block/{f}.json", {"textures": {"particle": k(f"block/{f}_still")}})
        state(f, {"": ref(f)})
