#!/usr/bin/env python3
"""Regenerates every Kinetika texture deterministically:  python3 tools/textures/generate.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_base
import blocks_machines
import blocks_parts
import icon
import items

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src/main/resources/assets/kinetika')
MCMETA = ('conveyor_belt_moving', 'fast_conveyor_belt_moving')


def main():
    block, item = (os.path.join(ASSETS, 'textures', d) for d in ('block', 'item'))
    os.makedirs(block, exist_ok=True)
    os.makedirs(item, exist_ok=True)
    n = 0
    for mod in (blocks_base, blocks_parts, blocks_machines):
        for name, draw in mod.B.items():
            draw().img().save(os.path.join(block, name + '.png'), optimize=True)
            n += 1
    for name in MCMETA:
        with open(os.path.join(block, name + '.png.mcmeta'), 'w') as f:
            json.dump({'animation': {'frametime': 1}}, f)
            f.write('\n')
    for name, draw in items.B.items():
        draw().img().save(os.path.join(item, name + '.png'), optimize=True)
        n += 1
    icon.draw().save(os.path.join(ASSETS, 'icon.png'), optimize=True)
    print(f'{n} textures + icon written')


if __name__ == '__main__':
    main()
