#!/usr/bin/env python3
"""Checks that every texture named in SPEC.md exists with the right size and alpha rules.

    python3 tools/textures/validate.py        (exit code 1 on any problem)
"""
import json
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', '..', 'src/main/resources/assets/kinetika')

BLOCKS = """
tin_ore deepslate_tin_ore raw_tin_block tin_block bronze_block steel_block tuff_alloy_block
tuff_casing copper_casing bronze_casing steel_casing tuff_port copper_port bronze_port steel_port
shaft shaft_end cogwheel_face cogwheel_teeth large_cogwheel_face flywheel_face flywheel_rim chain chain_drive_side
clutch_side clutch_side_on reverser_side reverser_side_on overdrive_side reducer_side
speed_gauge_face stress_gauge_face gauge_needle kinetic_sensor_side kinetic_sensor_side_on
crank_handle water_wheel_planks water_wheel_paddle windmill_sail windmill_hub
steam_engine_front steam_engine_front_on steam_engine_side steam_engine_top
thermal_engine_side thermal_engine_side_on thermal_engine_bottom
spring_motor_side spring_motor_side_on spring_motor_top creative_motor_side
millstone_top millstone_side millstone_stone crusher_side crusher_top crusher_roller press_side press_head
mixer_side mixer_whisk basin_side basin_inside depot_top depot_side saw_side saw_top saw_blade drill_side drill_bit
fan_side fan_grate fan_blades placer_front placer_side harvester_side harvester_blade magnet_side magnet_top
blade_rotor_side blade_rotor_blade alloy_smelter_front alloy_smelter_front_on alloy_smelter_side alloy_smelter_top
centrifuge_side centrifuge_top centrifuge_drum rolling_mill_side rolling_mill_top rolling_mill_roller
sprinkler_side sprinkler_head fisher_front fisher_side winder_side winder_top
conveyor_belt conveyor_belt_moving conveyor_side fast_conveyor_belt fast_conveyor_belt_moving fast_conveyor_side
splitter_top splitter_side chute_side chute_top filter_chute_side extractor_front extractor_back extractor_side
vault_front vault_side vault_top ejector_top ejector_side
fluid_pipe fluid_pipe_end tank_side tank_top pump_side pump_front
kinetic_lamp kinetic_lamp_on industrial_lamp steel_plating bronze_tiles factory_bricks hazard_block gear_panel
steel_grate steel_catwalk steel_bars industrial_glass framed_bronze_glass
""".split()

ITEMS = """
raw_tin tin_ingot tin_nugget bronze_ingot bronze_nugget steel_ingot steel_nugget tuff_alloy
crushed_iron crushed_gold crushed_copper crushed_tin coal_dust wheat_flour dough
iron_sheet copper_sheet gold_sheet bronze_sheet steel_sheet tin_sheet copper_wire steel_rod
small_gear bronze_gear steel_gear spring mainspring propeller saw_blade drill_head conveyor_belt precision_mechanism
engine_piston item_filter bronze_blend machine_oil wrench clockwork_drill
""".split()

# ---- version 1.1
V10 = set(BLOCKS)
COLORS = """white orange magenta light_blue yellow lime pink gray light_gray cyan purple blue brown green red black""".split()

BLOCKS += """
solar_panel_top bronze_solar_panel_top steel_solar_panel_top
diesel_generator_front diesel_generator_front_on diesel_generator_side diesel_generator_top
oil_refinery_front oil_refinery_front_on oil_refinery_side oil_refinery_top
diesel_machine_front diesel_machine_front_on diesel_machine_side diesel_machine_top steel_tank_side steel_tank_top
curved_shaft_sleeve bronze_curved_shaft_sleeve steel_cogwheel_face steel_cogwheel_teeth large_steel_cogwheel_face
fluid_mixer_front fluid_mixer_front_on fluid_mixer_side fluid_mixer_top
carbonator_front carbonator_front_on carbonator_side carbonator_top
industrial_oven_front industrial_oven_front_on industrial_oven_side industrial_oven_top
candy_cooker_front candy_cooker_front_on candy_cooker_side candy_cooker_top
freezer_front freezer_front_on freezer_side freezer_top incinerator_side incinerator_top
express_conveyor_belt express_conveyor_belt_moving express_conveyor_side
copper_plating tin_tiles dark_factory_bricks kitchen_tiles checkered_tiles asphalt reinforced_concrete
steel_framed_glass industrial_glass_pane_top framed_bronze_glass_pane_top
warning_lamp cool_lamp bronze_lantern bronze_lantern_glow
steel_door_top steel_door_bottom bronze_door_top bronze_door_bottom steel_trapdoor bronze_trapdoor
bronze_grate bronze_catwalk bronze_bars steel_ladder steel_railing steel_beam_side steel_beam_end steel_truss
bronze_pillar_side bronze_pillar_end control_panel_front vent_block
jelly_block sugar_block flour_sack_side flour_sack_top coal_dust_block soda_crate_side soda_crate_top
crude_oil_still refined_oil_still diesel_still crude_oil_flow refined_oil_flow diesel_flow
""".split() + ['painted_plating_' + c for c in COLORS]

ITEMS += """
crude_oil_bucket refined_oil_bucket diesel_bucket canister diesel_canister blueprint_guide
silicon solar_cell circuit_board copper_coil fuel_injector rubber plastic
carbonated_water sweet_soda apple_juice berry_juice melon_juice carrot_juice berry_soda honey_soda energy_drink
cocoa milkshake gelatin jelly caramel cocoa_powder chocolate_bar marshmallow
ice_cream chocolate_ice_cream berry_ice_cream donut croissant pizza burger burger_bun french_fries pancakes waffle
cheese lollipop steel_door bronze_door
""".split()

# ---- version 1.2
V11_END = set(BLOCKS)
MACHINES12 = """lathe polisher compactor sifter crystallizer molding_press mechanical_loom painting_machine assembler fermenter
brewing_machine deep_fryer cobble_generator milking_machine shearing_machine animal_feeder xp_collector healing_station music_box
biofuel_generator lightning_dynamo spring_accumulator""".split()
FAMILIES12 = ('colored_bricks', 'neon_lamp', 'industrial_glass', 'corrugated_metal')
BLOCKS += """
tungsten_ore deepslate_tungsten_ore raw_tungsten_block tungsten_block bauxite polished_bauxite bauxite_bricks
aluminium_block aluminium_plating tungsten_plating aluminium_casing tungsten_casing aluminium_port tungsten_port
treadmill_belt treadmill_side tesla_coil_side tesla_coil_top growth_lamp growth_lamp_on elevator_top elevator_side
launch_pad_top launch_pad_side siren_side siren_side_on siren_top lift_chute_side
steel_vault_front steel_vault_side steel_vault_top fast_extractor_front fast_extractor_back fast_extractor_side
bronze_tank_side bronze_tank_top glass_pipe glass_pipe_end rain_collector_top rain_collector_side
pulse_generator_front pulse_generator_front_on pulse_generator_side
bronze_cogwheel_face bronze_cogwheel_teeth large_bronze_cogwheel_face steel_flywheel_face steel_flywheel_rim
quad_overdrive_side quad_overdrive_end quad_reducer_side quad_reducer_end inverted_clutch_side inverted_clutch_side_on
wooden_casing wooden_port tunnel_borer_front tunnel_borer_side tunnel_borer_back borer_head
aluminium_door_top aluminium_door_bottom aluminium_trapdoor aluminium_grate aluminium_catwalk aluminium_bars aluminium_railing
bronze_railing bronze_ladder wooden_crate pallet_top pallet_side steel_barrel_side steel_barrel_top oil_drum_side oil_drum_top
cable_spool_side cable_spool_end radiator_front radiator_side exhaust_vent server_rack_front monitor_wall_front switchboard_front
tool_shelf_front pipe_bundle_side pipe_bundle_end copper_pipe_bundle_side copper_pipe_bundle_end chimney_bricks
aluminium_lantern aluminium_lantern_glow tungsten_lamp red_hazard_block reinforced_glass
rubber_block plastic_block silicon_block metro_tiles chocolate_block
""".split()
BLOCKS += [m + s for m in MACHINES12 for s in ('_front', '_front_on', '_side', '_top')]
BLOCKS += [f + '_' + c for f in FAMILIES12 for c in COLORS]
ITEMS += """
raw_tungsten tungsten_ingot tungsten_nugget tungsten_sheet tungsten_rod tungsten_gear crushed_tungsten alumina aluminium_ingot
aluminium_nugget aluminium_sheet aluminium_can quartz_dust stone_dust lens bearing processor_chip heating_element ceramic_plate
cable biomass drive_unit aluminium_door tungsten_pickaxe tungsten_axe tungsten_shovel tungsten_sword tungsten_hoe tungsten_helmet
tungsten_chestplate tungsten_leggings tungsten_boots clockwork_chainsaw item_magnet
tea_leaves tea berry_tea roasted_grain grain_coffee latte yogurt kefir kvass butter ketchup toast berry_jam jam_toast fried_egg
chicken_nuggets potato_chips fish_sticks sausage hot_dog sandwich shawarma sushi dumplings borscht syrniki cupcake
""".split()
ARMOUR = {'humanoid/tungsten': {(8, 0, 16, 8), (16, 20, 40, 28), (0, 26, 16, 32), (40, 20, 56, 24)},     # must be painted
          'humanoid_leggings/tungsten': {(0, 20, 16, 28), (16, 27, 40, 32)}}

FLUIDS = ('crude_oil', 'refined_oil', 'diesel')
SIZES = {'large_cogwheel_face': (32, 32), 'flywheel_face': (32, 32),
         'conveyor_belt_moving': (16, 256), 'fast_conveyor_belt_moving': (16, 128),
         'large_bronze_cogwheel_face': (32, 32), 'steel_flywheel_face': (32, 32),
         'large_steel_cogwheel_face': (32, 32), 'express_conveyor_belt_moving': (16, 64),
         **{f + '_still': (16, 256) for f in FLUIDS}, **{f + '_flow': (32, 512) for f in FLUIDS}}
TRANSLUCENT = {'industrial_glass', 'framed_bronze_glass', 'tank_side', 'steel_tank_side', 'steel_framed_glass', 'jelly_block', 'bronze_tank_side', 'glass_pipe',
               'glass_pipe_end', 'reinforced_glass', *('industrial_glass_' + c for c in COLORS)}
FIXED_ALPHA = {'diesel_still': 200, 'diesel_flow': 200}
CUTOUT = {'chain', 'saw_blade', 'fan_grate', 'fan_blades', 'steel_grate', 'steel_catwalk', 'steel_bars',
          'bronze_grate', 'bronze_catwalk', 'bronze_bars', 'steel_ladder', 'steel_truss',
          'steel_door_top', 'bronze_door_top', 'steel_trapdoor', 'bronze_trapdoor',
          'borer_head', 'aluminium_door_top', 'aluminium_trapdoor', 'aluminium_grate', 'aluminium_catwalk', 'aluminium_bars',
          'bronze_ladder'}
CUTOUT_OK = {'pallet_top', 'pallet_side'}                   # gaps are allowed, not required
STRIPS = {'conveyor_belt_moving': ('conveyor_belt', 16, 1), 'fast_conveyor_belt_moving': ('fast_conveyor_belt', 8, 2),
          'express_conveyor_belt_moving': ('express_conveyor_belt', 4, 4)}
MCMETA = {**{n: 1 for n in STRIPS}, **{f + '_still': 4 for f in FLUIDS}, **{f + '_flow': 3 for f in FLUIDS}}
ON_PAIRS = [n for n in BLOCKS if n + '_on' in BLOCKS]
V11 = set(BLOCKS) - V10


def main():
    errors = []
    err = errors.append

    # the lists above must not drift from the spec text
    spec = open(os.path.join(HERE, 'SPEC.md')).read()
    for n in BLOCKS + ITEMS:
        base = re.sub(r'_(front_on|front|side|top)$', '', n)
        if base in MACHINES12: n = base
        fam = [f for f in FAMILIES12 if n.startswith(f + '_')]
        if fam: n = fam[0]
        if not re.search(r'\b%s\b' % n, spec):
            err(f'{n}: not mentioned in SPEC.md')

    def load(kind, name):
        p = os.path.join(ASSETS, 'textures', kind, name + '.png')
        if not os.path.exists(p):
            err(f'{kind}/{name}: missing')
            return None
        im = Image.open(p)
        if im.mode != 'RGBA':
            err(f'{kind}/{name}: mode {im.mode}, expected RGBA')
        return im.convert('RGBA')

    imgs = {}
    for n in BLOCKS:
        im = load('block', n)
        if im is None:
            continue
        imgs[n] = im
        if im.size != SIZES.get(n, (16, 16)):
            err(f'block/{n}: size {im.size}')
        a = set(im.getchannel('A').tobytes())
        if n in FIXED_ALPHA:
            if a != {FIXED_ALPHA[n]}: err(f'block/{n}: alpha must be {FIXED_ALPHA[n]} everywhere')
        elif n in TRANSLUCENT:
            if a == {255}: err(f'block/{n}: should be see-through')
        elif n in CUTOUT:
            if a != {0, 255}: err(f'block/{n}: cutout needs alpha 0 and 255 only, has {sorted(a)[:5]}')
        elif n in CUTOUT_OK:
            if not a <= {0, 255}: err(f'block/{n}: alpha must be 0 or 255')
        elif a != {255}:
            err(f'block/{n}: must be fully opaque')
    for n in ITEMS:
        im = load('item', n)
        if im is None:
            continue
        if im.size != (16, 16): err(f'item/{n}: size {im.size}')
        if set(im.getchannel('A').tobytes()) != {0, 255}: err(f'item/{n}: alpha must be exactly 0/255')

    for n, (base, frames, step) in STRIPS.items():
        if n in imgs and base in imgs:
            b, s = imgs[base], imgs[n]
            for f in range(frames):
                for y in range(16):
                    if s.crop((0, f * 16 + y, 16, f * 16 + y + 1)).tobytes() != \
                            b.crop((0, (y + f * step) % 16, 16, (y + f * step) % 16 + 1)).tobytes():
                        err(f'block/{n}: frame {f} is not the base scrolled up by {f * step}px')
                        break
    for n, t in MCMETA.items():
        meta = os.path.join(ASSETS, 'textures', 'block', n + '.png.mcmeta')
        if not os.path.exists(meta): err(f'{n}.png.mcmeta missing')
        elif json.load(open(meta)) != {'animation': {'frametime': t}}: err(f'{n}.png.mcmeta: unexpected content')

    def change(p, q):
        """Mean absolute difference of the colour channels of two equally sized images."""
        p, q = p.convert('RGB').tobytes(), q.convert('RGB').tobytes()
        return sum(abs(u - v) for u, v in zip(p, q)) / len(p)

    # fluid strips: 16 different frames, no jump at the loop point, no seam at the tile borders
    for f in FLUIDS:
        for n, w in ((f + '_still', 16), (f + '_flow', 32)):
            if n not in imgs or imgs[n].size != SIZES[n]:
                continue
            fr = [imgs[n].crop((0, k * w, w, k * w + w)) for k in range(16)]
            if len({x.tobytes() for x in fr}) != 16: err(f'block/{n}: repeated frames')
            step = [change(fr[k], fr[(k + 1) % 16]) for k in range(16)]
            if step[15] > max(step[:15]) * 1.25: err(f'block/{n}: visible jump at the loop point')
            for k, x in enumerate(fr):
                cols = [change(x.crop((i, 0, i + 1, w)), x.crop(((i + 1) % w, 0, (i + 1) % w + 1, w))) for i in range(w)]
                rows = [change(x.crop((0, i, w, i + 1)), x.crop((0, (i + 1) % w, w, (i + 1) % w + 1))) for i in range(w)]
                if cols[-1] > max(cols[:-1]) * 1.6 or rows[-1] > max(rows[:-1]) * 1.6:
                    err(f'block/{n}: frame {k} does not tile')
            if n.endswith('_flow'):                      # frame k+1 must be frame k moved DOWN by one pixel
                down = Image.new('RGBA', (w, w))
                down.paste(fr[0], (0, 1)); down.paste(fr[0].crop((0, w - 1, w, w)), (0, 0))
                if change(down, fr[1]) >= step[0]: err(f'block/{n}: does not flow down')
    for n in ON_PAIRS:
        if n in imgs and n + '_on' in imgs and imgs[n].tobytes() == imgs[n + '_on'].tobytes():
            err(f'block/{n}: on state is identical to off state')
        # "differs only in the lit part": the frame (outer 2px) and at least a third of the face stay untouched
        if n in imgs and n + '_on' in imgs and n in V11:
            p, q = imgs[n], imgs[n + '_on']
            diff = [(x, y) for y in range(16) for x in range(16) if p.getpixel((x, y)) != q.getpixel((x, y))]
            if len(diff) > 170 or any(min(x, y) < 2 or max(x, y) > 13 for x, y in diff):
                err(f'block/{n}: on state changes more than the lit part')

    for n, areas in ARMOUR.items():
        im = load('entity/equipment', n)
        if im is None: continue
        if im.size != (64, 32): err(f'{n}: size {im.size}'); continue
        if set(im.getchannel('A').tobytes()) != {0, 255}: err(f'{n}: alpha must be exactly 0/255')
        for box in areas:
            part = im.getchannel('A').crop(box).tobytes()
            if part.count(255) < len(part) * .6: err(f'{n}: area {box} is mostly empty')
        for box in ((32, 0, 64, 16), (56, 16, 64, 32), (0, 0, 8, 8), (24, 0, 32, 8)):
            if any(im.getchannel('A').crop(box).tobytes()): err(f'{n}: paint outside of the armour layout in {box}')

    icon = os.path.join(ASSETS, 'icon.png')
    if not os.path.exists(icon): err('icon.png missing')
    elif Image.open(icon).size != (128, 128): err('icon.png: must be 128x128')

    for kind, names in (('block', BLOCKS), ('item', ITEMS)):
        for f in sorted(os.listdir(os.path.join(ASSETS, 'textures', kind))):
            if f.endswith('.png') and f[:-4] not in names:
                print(f'note: {kind}/{f} is not in the spec')
    for e in errors:
        print('ERROR', e)
    print(f'{len(BLOCKS)} block + {len(ITEMS)} item textures checked, {len(errors)} error(s)')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
