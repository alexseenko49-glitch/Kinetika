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

SIZES = {'large_cogwheel_face': (32, 32), 'flywheel_face': (32, 32),
         'conveyor_belt_moving': (16, 256), 'fast_conveyor_belt_moving': (16, 128)}
TRANSLUCENT = {'industrial_glass', 'framed_bronze_glass', 'tank_side'}
CUTOUT = {'chain', 'saw_blade', 'fan_grate', 'fan_blades', 'steel_grate', 'steel_catwalk', 'steel_bars'}
STRIPS = {'conveyor_belt_moving': ('conveyor_belt', 16, 1), 'fast_conveyor_belt_moving': ('fast_conveyor_belt', 8, 2)}
ON_PAIRS = [n for n in BLOCKS if n + '_on' in BLOCKS]


def main():
    errors = []
    err = errors.append

    # the lists above must not drift from the spec text
    spec = open(os.path.join(HERE, 'SPEC.md')).read()
    for n in BLOCKS + ITEMS:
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
        if n in TRANSLUCENT:
            if a == {255}: err(f'block/{n}: should be see-through')
        elif n in CUTOUT:
            if a != {0, 255}: err(f'block/{n}: cutout needs alpha 0 and 255 only, has {sorted(a)[:5]}')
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
        meta = os.path.join(ASSETS, 'textures', 'block', n + '.png.mcmeta')
        if not os.path.exists(meta): err(f'{n}.png.mcmeta missing')
        elif json.load(open(meta)) != {'animation': {'frametime': 1}}: err(f'{n}.png.mcmeta: unexpected content')
    for n in ON_PAIRS:
        if n in imgs and n + '_on' in imgs and imgs[n].tobytes() == imgs[n + '_on'].tobytes():
            err(f'block/{n}: on state is identical to off state')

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
