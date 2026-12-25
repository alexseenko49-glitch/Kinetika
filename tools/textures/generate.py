#!/usr/bin/env python3
"""Regenerates every Kinetika texture deterministically:  python3 tools/textures/generate.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_base
import blocks_machines
import blocks_parts
import blocks_v11
import blocks_v12
import chem_v13
import decor_v11
import icon
import items
import items_v11
import items_v12
import machines_v12

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src/main/resources/assets/kinetika')
# animated strips: name -> frametime
MCMETA = {'conveyor_belt_moving': 1, 'fast_conveyor_belt_moving': 1, 'express_conveyor_belt_moving': 1,
          **{f + '_still': 4 for f in ('crude_oil', 'refined_oil', 'diesel')},
          **{f + '_flow': 3 for f in ('crude_oil', 'refined_oil', 'diesel')}}


def main():
    block, item = (os.path.join(ASSETS, 'textures', d) for d in ('block', 'item'))
    os.makedirs(block, exist_ok=True)
    os.makedirs(item, exist_ok=True)
    n = 0
    for mod in (blocks_base, blocks_parts, blocks_machines, blocks_v11, decor_v11, machines_v12, blocks_v12, chem_v13):
        for name, draw in mod.B.items():
            draw().img().save(os.path.join(block, name + '.png'), optimize=True)
            n += 1
    for name, time in MCMETA.items():
        with open(os.path.join(block, name + '.png.mcmeta'), 'w') as f:
            json.dump({'animation': {'frametime': time}}, f)
            f.write('\n')
    for mod in (items, items_v11, items_v12):
        for name, draw in mod.B.items():
            draw().img().save(os.path.join(item, name + '.png'), optimize=True)
            n += 1
    for name, draw in chem_v13.ITEMS.items():
        draw().img().save(os.path.join(item, name + '.png'), optimize=True)
        n += 1
    for name, draw in items_v12.ARMOUR.items():
        path = os.path.join(ASSETS, 'textures/entity/equipment', name + '.png')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        draw().img().save(path, optimize=True)
        n += 1
    icon.draw().save(os.path.join(ASSETS, 'icon.png'), optimize=True)
    print(f'{n} textures + icon written')


if __name__ == '__main__':
    main()
