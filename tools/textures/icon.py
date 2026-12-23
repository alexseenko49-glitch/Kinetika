"""Mod icon: 64x64 pixel art gear emblem, upscaled x2."""
import math
from PIL import Image
from lib import C


def draw():
    c = C(64, fill=('steel', 1))
    q = 31.5
    # riveted steel badge
    c.rect(0, 0, 63, 63, 'steel', 0)
    c.rect(1, 1, 62, 62, 'steel', 4); c.rect(1, 1, 61, 2, 'steel', 6); c.rect(1, 1, 2, 61, 'steel', 5)
    c.rect(3, 3, 60, 60, 'steel', 3); c.rect(2, 60, 62, 62, 'steel', 2); c.rect(60, 2, 62, 62, 'steel', 2)
    c.rect(5, 5, 58, 58, 'void', 0); c.rect(6, 6, 58, 58, 'steel', 1); c.h_(6, 58, 58, 'steel', 4); c.v_(58, 6, 58, 'steel', 4)
    for y in range(6, 58):                      # blueprint-like diagonal hatch
        for x in range(6, 58):
            if (x + y) % 8 < 2: c.px(x, y, 'steel', 2)

    def gearshape(cx, cy, r, tooth, n, ramp, rot=0.0, sh=0):
        for y in range(64):
            for x in range(64):
                dx, dy = x - cx, y - cy
                d = math.hypot(dx, dy)
                a = ((math.atan2(dy, dx) / (2 * math.pi) * n + rot) % 1)
                rr = r + (tooth if abs(a - .5) < .27 - (d - r) * .012 else 0)
                if d <= rr:
                    yield x, y, dx, dy, d, rr

    big = (28.5, 34.5, 17, 5, 10, 'bronze', 0.0)
    small = (46.5, 16.5, 7.4, 3, 8, 'tin', 0.5)
    for g in (big, small):                      # shadows
        for x, y, *_ in gearshape(g[0] + 2, g[1] + 2, *g[2:]):
            if 6 <= x < 58 and 6 <= y < 58: c.px(x, y, 'void', 0)
    for g in (small, big):
        ramp = g[5]
        cells = {(x, y): (dx, dy, d, rr) for x, y, dx, dy, d, rr in gearshape(*g)}
        for (x, y), (dx, dy, d, rr) in cells.items():
            i = 4
            if (x - 1, y) not in cells or (x, y - 1) not in cells: i = 6
            elif (x + 1, y) not in cells or (x, y + 1) not in cells: i = 2
            elif (x - 2, y) not in cells or (x, y - 2) not in cells: i = 5
            elif (x + 2, y) not in cells or (x, y + 2) not in cells: i = 3
            c.px(x, y, ramp, i)
        for x in range(64):                      # outline
            for y in range(64):
                if (x, y) not in cells and any((x + a, y + b) in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    c.px(x, y, ramp, 0)
    cx, cy = big[:2]
    c.ring(12.2, 13.4, 'bronze', 2, cx, cy, -1); c.ring(11.2, 12.2, 'void', 0, cx, cy, 0)
    c.ring(-1, 11.2, 'void', 1, cx, cy, 0)
    for y in range(64):                          # four broad spokes
        for x in range(64):
            dx, dy = x - cx, y - cy
            if math.hypot(dx, dy) < 12.6:
                for u, v in ((dx, dy), (dy, dx)):
                    if abs(u) < 3:
                        c.px(x, y, 'bronze', 6 if u == -2.5 else 5 if u < -1 else 4 if u < 1 else 3 if u < 2 else 1)
    c.ring(-1, 7.6, 'bronze', 4, cx, cy); c.ring(6.6, 7.6, 'bronze', 1, cx, cy, 0); c.ring(5.6, 6.6, 'bronze', 5, cx, cy)
    c.ring(-1, 4.2, 'void', 0, cx, cy, 0); c.ring(3.2, 4.2, 'blue', 2, cx, cy, -1); c.ring(-1, 3.2, 'blue', 4, cx, cy)
    c.px(27, 33, 'blue', 6); c.px(28, 33, 'blue', 6); c.px(27, 34, 'blue', 6)
    sx, sy = small[:2]
    c.ring(-1, 3.4, 'tin', 1, sx, sy, 0); c.ring(-1, 2.4, 'void', 0, sx, sy, 0); c.ring(3.4, 4.6, 'tin', 5, sx, sy)
    for x, y in ((3, 3), (59, 3), (3, 59), (59, 59)):
        c.rect(x, y, x + 1, y + 1, 'bronze', 4); c.px(x, y, 'bronze', 6); c.px(x + 1, y + 1, 'bronze', 1)
    return c.img().resize((128, 128), Image.NEAREST)
