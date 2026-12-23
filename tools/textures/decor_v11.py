"""Version 1.1 blocks, part 2: decoration, doors, sweets blocks and animated fluids."""
import math
import palette_v11
import blocks_base
from lib import C, R, rgba
from blocks_base import strokes, glass
from blocks_v11 import remap, rivet

B = {}


def tex(f):
    B[f.__name__] = f
    return f


# ------------------------------------------------------------------ enamelled plating
def painted(r):
    c = C(16, fill=(r, 3))
    # full pressed sheet: lit top/left lip, dark joint at the bottom/right
    c.h_(0, 15, 0, r, 5); c.v_(0, 0, 15, r, 4); c.h_(0, 15, 15, r, 1); c.v_(15, 0, 15, r, 1)
    c.h_(1, 14, 14, r, 2); c.v_(14, 1, 14, r, 2)
    # embossed inner field
    c.h_(4, 11, 3, r, 2); c.v_(3, 4, 11, r, 2); c.h_(4, 11, 12, r, 4); c.v_(12, 4, 11, r, 4)
    c.rect(4, 4, 11, 11, r, 3); c.h_(4, 11, 4, r, 4); c.v_(4, 4, 11, r, 4); c.px(4, 4, r, 5)
    c.h_(5, 11, 11, r, 2); c.v_(11, 5, 11, r, 2)
    # enamel gloss
    c.pts(r, 4, (9, 5), (8, 6), (7, 7), (6, 8), (5, 9), (10, 5), (9, 6), (8, 7)); c.pts(r, 5, (9, 5), (8, 6), (10, 5))
    # rivets
    for x, y in ((1, 1), (13, 1), (1, 13), (13, 13)):
        c.px(x, y, r, 6); c.px(x + 1, y, r, 4); c.px(x, y + 1, r, 4); c.px(x + 1, y + 1, r, 1)
    # chips: bare steel with a dark enamel edge on the shaded side
    chips = ((14, 6), (14, 7), (13, 7), (5, 15), (6, 15), (6, 14), (0, 10))
    for x, y in chips: c.px(x, y, 'steel', 5)
    c.pts('steel', 3, (14, 7), (6, 15)); c.pts('steel', 6, (13, 7), (6, 14))
    c.pts(r, 1, (13, 6), (5, 14), (1, 10))
    return c


for _n in palette_v11.PAINT:
    B['painted_plating_' + _n] = lambda r='paint_' + _n: painted(r)


# ------------------------------------------------------------------ plates and tiles
@tex
def copper_plating():
    # upright sheets with staggered joints; rivets weep a little verdigris
    c = C(16, fill=('copper', 4))
    for x0, cut in ((0, 15), (8, 7)):
        c.v_(x0, 0, 15, 'copper', 5); c.v_(x0 + 7, 0, 15, 'copper', 1); c.v_(x0 + 6, 0, 15, 'copper', 3)
        c.h_(x0, x0 + 6, cut, 'copper', 1); c.h_(x0, x0 + 6, cut - 1, 'copper', 3); c.h_(x0, x0 + 6, (cut + 1) % 16, 'copper', 6)
        for y in ((cut + 3) % 16, (cut - 3) % 16):
            for x in (x0 + 1, x0 + 5):
                c.px(x, y, 'copper', 6); c.px(x, y + 1, 'copper', 2)
    strokes(c, 'copper', [(5, 2, 3, 5), (6, 3, 3, 5), (9, 3, 2, 3), (10, 2, 2, 3), (1, 10, 3, 5), (13, 11, 3, 5), (14, 10, 3, 5), (4, 11, 2, 3)])
    c.pts('teal', 3, (5, 14), (11, 6), (12, 6), (9, 12), (2, 14)); c.pts('teal', 4, (5, 13), (4, 14)); c.pts('teal', 2, (4, 15), (5, 15), (12, 7))
    return c


@tex
def tin_tiles():
    # pressed ceiling tin: four coffers with a rosette
    c = C(16)
    F = ['65555554',
         '54333342',
         '53.65.42',
         '536..542',
         '535..332',
         '54.43.52',
         '54444452',
         '42222221']
    for a in range(2):
        for b in range(2):
            c.rect(a * 8, b * 8, a * 8 + 7, b * 8 + 7, 'tin', 4)
            c.art(a * 8, b * 8, F, 'tin')
            c.art(a * 8 + 3, b * 8 + 3, ['65', '42'], 'tin')
            for p, q in ((2, 2), (5, 2), (2, 5), (5, 5)): c.px(a * 8 + p, b * 8 + q, 'tin', 3)
    return c


@tex
def dark_factory_bricks():
    c = remap(blocks_base.factory_bricks(), {'brick': 'soot', 'coal': ('coal', -1), 'steel': ('steel', -1)})
    # soot streaks and a few bricks that still glow with their old red
    for x, y in ((8, 1), (9, 1), (10, 1), (8, 2), (9, 2), (13, 9), (14, 9), (5, 13), (6, 13)):
        q = c.p[y][x]
        if q[0] == 'soot': c.px(x, y, 'brick', max(1, q[1] - 1))
    for x, y in ((1, 5), (2, 5), (2, 6), (11, 13), (12, 14), (3, 9)):
        q = c.p[y][x]
        if q[0] == 'soot': c.px(x, y, 'soot', q[1] - 1)
    return c


@tex
def kitchen_tiles():
    c = C(16, fill=('cream', 1))
    for a in range(4):
        for b in range(4):
            x, y = a * 4, b * 4
            t = ((a * 3 + b * 5) % 7) in (1, 4)
            c.rect(x, y, x + 2, y + 2, 'cream', 4 if not t else 3)
            c.px(x, y, 'cream', 6); c.px(x + 1, y, 'cream', 5); c.px(x, y + 1, 'cream', 5)
            c.px(x + 2, y + 2, 'cream', 2); c.px(x + 2, y + 1, 'cream', 3); c.px(x + 1, y + 2, 'cream', 3)
            c.px(x + 3, y + 3, 'cream', 0) if (a + b) % 2 else None
    return c


@tex
def checkered_tiles():
    c = C(16)
    for a in range(2):
        for b in range(2):
            x, y = a * 8, b * 8
            r, i = (('cream', 4), ('glaze', 2))[(a + b) % 2]
            c.rect(x, y, x + 7, y + 7, r, i)
            c.h_(x, x + 7, y, r, i + 1); c.v_(x, y, y + 7, r, i + 1)
            c.h_(x, x + 7, y + 7, r, i - 2); c.v_(x + 7, y, y + 7, r, i - 2)
            c.px(x, y, r, 6 if r == 'cream' else 5)
            # polish
            c.pts(r, i + 1, (x + 4, y + 2), (x + 3, y + 3), (x + 2, y + 4)); c.pts(r, i + 2, (x + 3, y + 2), (x + 2, y + 3))
    c.pts('cream', 3, (5, 5), (4, 5), (13, 13), (12, 12)); c.pts('glaze', 1, (13, 5), (5, 13), (4, 13))
    return c


@tex
def asphalt():
    c = C(16, fill=('asphalt', 3))
    strokes(c, 'asphalt', [
        (0, 3, 2, 4), (0, 10, 1, 2), (1, 7, 2, 2), (1, 13, 1, 4), (2, 0, 2, 2), (2, 4, 1, 4), (2, 10, 2, 4), (3, 7, 1, 4), (3, 14, 2, 2),
        (4, 2, 2, 4), (4, 11, 1, 2), (5, 5, 2, 2), (5, 9, 1, 4), (5, 13, 2, 4), (6, 1, 1, 2), (6, 7, 2, 4), (7, 3, 1, 5), (7, 11, 2, 2),
        (8, 0, 2, 4), (8, 5, 1, 2), (8, 8, 1, 4), (8, 14, 1, 4), (9, 6, 2, 4), (9, 10, 1, 2), (10, 2, 2, 2), (10, 12, 2, 4), (11, 5, 1, 4),
        (11, 9, 2, 2), (11, 15, 1, 2), (12, 0, 1, 4), (12, 7, 1, 4), (12, 13, 1, 5), (13, 3, 2, 4), (13, 10, 2, 4), (14, 1, 1, 2), (14, 6, 2, 2),
        (14, 14, 2, 4), (15, 4, 1, 2), (15, 8, 2, 4), (15, 12, 1, 2)])
    c.pts('asphalt', 5, (9, 2), (2, 12), (6, 14))
    return c


@tex
def reinforced_concrete():
    c = C(16, fill=('concrete', 4))
    # shuttering board marks: two lifts of slightly different tone, tie holes and cut rebar ends
    c.rect(0, 8, 15, 15, 'concrete', 3)
    c.h_(0, 15, 0, 'concrete', 5); c.h_(0, 15, 7, 'concrete', 2); c.h_(0, 15, 8, 'concrete', 4); c.h_(0, 15, 15, 'concrete', 2)
    strokes(c, 'concrete', [(2, 5, 5, 5), (3, 0, 2, 3), (5, 8, 4, 3), (4, 14, 3, 5), (10, 1, 5, 4), (11, 10, 3, 2), (12, 3, 2, 2), (13, 9, 4, 4), (6, 2, 3, 3),
                            (1, 12, 2, 3), (9, 8, 2, 4), (14, 0, 3, 2), (5, 4, 2, 5), (0, 9, 3, 4), (8, 13, 2, 3)])
    for x, y in ((3, 4), (11, 4), (7, 11), (15, 11)):
        c.px(x, y, 'steel', 3); c.px(x, y - 1, 'concrete', 1); c.px((x + 15) % 16, y, 'concrete', 2); c.px((x + 1) % 16, y, 'concrete', 5)
        c.px(x, y + 1, 'beet', 5)
    return c


# ------------------------------------------------------------------ glass
@tex
def steel_framed_glass():
    c = C(16)
    glass(c, 0, 0, 15, 15, (150, 185, 205, 52), [(3, 5), (4, 4), (5, 3), (3, 6), (4, 5), (5, 4), (6, 3), (11, 5), (12, 4), (3, 12), (4, 11), (10, 13), (11, 12), (12, 11), (13, 10), (11, 13)])
    r = 'steel'
    c.h_(0, 15, 0, r, 4); c.v_(0, 0, 15, r, 4); c.h_(0, 15, 15, r, 0); c.v_(15, 0, 15, r, 0)
    c.h_(1, 14, 1, r, 2); c.v_(1, 1, 14, r, 2); c.h_(1, 14, 14, r, 3); c.v_(14, 1, 14, r, 3)
    c.v_(7, 2, 13, r, 4); c.v_(8, 2, 13, r, 1); c.h_(2, 13, 7, r, 4); c.h_(2, 13, 8, r, 1)
    c.art(6, 6, ['4544', '5632', '4321', '2211'], r)
    rivet(c, r, (0, 0), (14, 0), (0, 14), (14, 14))
    return c


def pane_top(r):
    c = C(16)
    for x in range(16): c.v_(x, 0, 15, r, 2)
    c.v_(6, 0, 15, r, 1); c.v_(7, 0, 15, r, 5); c.v_(8, 0, 15, r, 3); c.v_(9, 0, 15, r, 1)
    for y in (0, 7, 8, 15): c.px(7, y, r, 6); c.px(8, y, r, 4)
    for x in range(16):
        if x not in (6, 7, 8, 9): c.px(x, 7, r, 3); c.px(x, 8, r, 1)
    return c


@tex
def industrial_glass_pane_top(): return pane_top('steel')


@tex
def framed_bronze_glass_pane_top(): return pane_top('bronze')


# ------------------------------------------------------------------ lamps
@tex
def warning_lamp():
    from casings import casing
    c = casing('steel')
    c.window(2, 2, 13, 13, 'steel')
    c.rect(2, 2, 13, 13, 'red', 1)
    # round beacon lens glowing against its red reflector
    c.ring(0, 6.4, 'red', 3, lit=0); c.ring(0, 5.4, 'red', 4); c.ring(0, 4.3, 'red', 5); c.ring(0, 3.0, 'red', 6, lit=0)
    c.ring(0, 1.6, 'amber', 6, lit=0)
    # wire cage: two uprights tied by two hoops
    for y in (4, 11):
        c.h_(2, 13, y, 'steel', 3)
    for x in (5, 10):
        c.v_(x, 2, 13, 'steel', 4)
        for y in (4, 11): c.px(x, y, 'steel', 6)
        c.px(x, 13, 'steel', 2)
    return c


@tex
def cool_lamp():
    from casings import casing
    c = casing('steel')
    c.window(2, 2, 13, 13, 'steel')
    c.rect(2, 2, 13, 13, 'cyan', 1)
    # two fluorescent tubes with end caps and light on the reflector
    for y in (3, 9):
        c.h_(2, 13, y, 'cyan', 4); c.h_(2, 13, y + 1, 'cyan', 6); c.h_(2, 13, y + 2, 'cyan', 5); c.h_(2, 13, y + 3, 'cyan', 3)
        for x, i in ((2, 5), (13, 3)):
            c.v_(x, y, y + 3, 'steel', i); c.px(x, y + 3, 'steel', 2)
        c.pts('cyan', 5, (3, y + 1), (12, y + 1))
    c.h_(2, 13, 7, 'cyan', 2); c.h_(2, 13, 8, 'cyan', 2); c.h_(2, 13, 13, 'cyan', 2); c.h_(2, 13, 2, 'cyan', 1)
    return c


@tex
def bronze_lantern():
    # quiet hammered bronze sheet, tileable
    c = C(16, fill=('bronze', 4))
    for x, y in ((1, 1), (6, 0), (11, 2), (3, 5), (8, 4), (14, 6), (0, 9), (5, 9), (10, 8), (2, 13), (7, 12), (12, 11)):
        for j, row in enumerate(['.55.', '5443', '4433', '.33.']):
            for i, ch in enumerate(row):
                if ch != '.': c.px((x + i) % 16, (y + j) % 16, 'bronze', int(ch))
    c.pts('bronze', 6, (2, 1), (9, 4), (11, 8), (3, 13))
    return c


@tex
def bronze_lantern_glow():
    c = C(16)
    for y in range(16):
        for x in range(16):
            d = max(abs(x - 7.5), abs(y - 7.5))
            e = abs(x - 7.5) + abs(y - 7.5)
            c.px(x, y, 'amber', 6 if e < 5 else 5 if e < 10 else 4)
    # diamond leading of the glass
    for k in range(16):
        c.px(k, (k + 8) % 16, 'amber', 3); c.px(k, (7 - k) % 16, 'amber', 3)
    c.pts('amber', 6, (6, 4), (5, 5), (4, 6), (10, 9), (9, 10))
    return c


# ------------------------------------------------------------------ doors
def door_frame(r, trim):
    c = C(16, 32, fill=(r, 3))
    c.rect(0, 0, 15, 31, r, 4)
    c.h_(0, 15, 0, r, 6); c.v_(0, 0, 31, r, 5); c.v_(15, 0, 31, r, 1); c.h_(0, 15, 31, r, 1)
    c.h_(1, 14, 30, r, 2); c.v_(14, 1, 30, r, 3)
    for y in (3, 4, 26, 27):                             # hinges
        c.px(0, y, 'steel' if r != 'steel' else 'bronze', 5 if y in (3, 26) else 2)
        c.px(1, y, 'steel' if r != 'steel' else 'bronze', 4 if y in (3, 26) else 1)
    return c


def split(c, top):
    n = C(16)
    n.p = [r[:] for r in (c.p[:16] if top else c.p[16:])]
    return n


def sunk_panel(c, x0, y0, x1, y1, r):
    c.rect(x0, y0, x1, y1, r, 3)
    c.h_(x0, x1, y0, r, 1); c.v_(x0, y0, y1, r, 1); c.h_(x0 + 1, x1, y1, r, 5); c.v_(x1, y0 + 1, y1, r, 5)


def steel_door():
    r = 'steel'
    c = door_frame(r, 'bronze')
    # letter-box windows
    for x0 in (3, 9):
        c.rect(x0 - 1, 2, x0 + 4, 9, r, 1); c.h_(x0 - 1, x0 + 4, 9, r, 6); c.v_(x0 + 4, 3, 9, r, 5)
        for y in range(3, 9):
            for x in range(x0, x0 + 4): c.px(x, y, None)
        c.h_(x0, x0 + 3, 5, r, 5); c.h_(x0, x0 + 3, 6, r, 2)
    # lower armour: cross-braced
    sunk_panel(c, 2, 18, 13, 28, r)
    for k in range(9):
        x = 3 + k
        c.px(x, 19 + k, r, 5); c.px(x + 1, 19 + k, r, 5); c.px(x, 20 + k, r, 2) if k < 8 else None
    for k in range(9):
        x = 12 - k
        c.px(x, 19 + k, r, 5); c.px(x - 1, 19 + k, r, 5); c.px(x, 20 + k, r, 2) if k < 8 else None
    rivet(c, r, (7, 22)); rivet(c, 'bronze', (3, 19), (11, 19), (3, 26), (11, 26))
    # handle: same place as on the oak door
    c.rect(11, 13, 14, 16, r, 1)
    c.art(11, 13, ['5554', '6...', '4332'], 'bronze'); c.px(12, 14, r, 2)
    # yellow kick stripe
    for x in range(2, 10): c.px(x, 12, *(('yellow', 4) if x % 4 < 2 else ('coal', 2))); c.px(x, 13, *(('yellow', 3) if (x + 1) % 4 < 2 else ('coal', 1)))
    c.h_(2, 9, 11, r, 2); c.h_(2, 9, 14, r, 5)
    return c


def bronze_door():
    r = 'bronze'
    c = door_frame(r, 'steel')
    # ship's port-hole
    for y in range(1, 14):
        for x in range(1, 15):
            d = math.hypot(x - 7.5, y - 6.5)
            lit = -(x - 7.5 + y - 6.5)
            if d < 3.4: c.px(x, y, None)
            elif d < 4.3: c.px(x, y, 'steel', 2 if lit > 0 else 5)
            elif d < 5.3: c.px(x, y, 'steel', 5 if lit > 2 else 4 if lit > -2 else 3)
            elif d < 6.1: c.px(x, y, r, 2 if lit < 0 else 4)
    for x, y in ((7, 1), (12, 6), (8, 11), (3, 7)): c.px(x, y, 'steel', 6)
    # two tall fluted panels below
    for x0 in (2, 8):
        sunk_panel(c, x0, 18, x0 + 5, 28, r)
        c.raised(x0 + 1, 20, x0 + 4, 26, r, 4)
        c.px(x0 + 2, 22, r, 6)
    c.h_(1, 13, 14, r, 2); c.h_(1, 13, 15, r, 5)
    c.rect(11, 13, 14, 16, r, 1)
    c.art(11, 13, ['5654', '5...', '4332'], 'steel'); c.px(12, 14, r, 2)
    return c


@tex
def steel_door_top(): return split(steel_door(), True)


@tex
def steel_door_bottom(): return split(steel_door(), False)


@tex
def bronze_door_top(): return split(bronze_door(), True)


@tex
def bronze_door_bottom(): return split(bronze_door(), False)


def hatch_frame(r):
    c = C(16, fill=(r, 4))
    c.h_(0, 15, 0, r, 6); c.v_(0, 0, 15, r, 5); c.h_(0, 15, 15, r, 1); c.v_(15, 0, 15, r, 1)
    c.h_(1, 14, 14, r, 3); c.v_(14, 1, 14, r, 3)
    return c


@tex
def steel_trapdoor():
    r = 'steel'
    c = hatch_frame(r)
    for y0 in (3, 9):
        for x0 in (3, 9):
            c.rect(x0 - 1, y0 - 1, x0 + 4, y0 + 4, r, 1); c.h_(x0 - 1, x0 + 4, y0 + 4, r, 5); c.v_(x0 + 4, y0, y0 + 4, r, 5)
            for y in range(y0, y0 + 4):
                for x in range(x0, x0 + 4): c.px(x, y, None)
            for k in range(4): c.px(x0 + k, y0 + k if x0 == y0 else y0 + 3 - k, r, 4)
    c.art(6, 6, ['5554', '5643', '5432', '4321'], 'bronze')
    rivet(c, r, (0, 0), (14, 0), (0, 14), (14, 14))
    return c


@tex
def bronze_trapdoor():
    r = 'bronze'
    c = hatch_frame(r)
    for y in range(1, 15):
        for x in range(1, 15):
            d = math.hypot(x - 7.5, y - 7.5); lit = -(x + y - 15)
            if d < 4.3: c.px(x, y, None)
            elif d < 5.3: c.px(x, y, 'steel', 2 if lit > 0 else 5)
            elif d < 6.4: c.px(x, y, 'steel', 5 if lit > 2 else 4 if lit > -2 else 3)
    c.v_(7, 3, 12, r, 5); c.v_(8, 3, 12, r, 2); c.h_(3, 12, 7, r, 5); c.h_(3, 12, 8, r, 2)
    c.art(6, 6, ['.66.', '6543', '5432', '.32.'], r)
    rivet(c, r, (1, 1), (13, 1), (1, 13), (13, 13))
    return c


# ------------------------------------------------------------------ bronze set, ladders, structure
def _swap(name): return remap(remap(blocks_base.B[name](), {'steel': 'S', 'bronze': 'steel'}), {'S': 'bronze'})


@tex
def bronze_grate(): return _swap('steel_grate')


@tex
def bronze_catwalk(): return _swap('steel_catwalk')


@tex
def bronze_bars(): return _swap('steel_bars')


@tex
def steel_ladder():
    c = C(16)
    r = 'steel'
    for y0 in (1, 5, 9, 13):                             # checkered anti-slip rungs
        c.h_(1, 14, y0, r, 5); c.h_(1, 14, y0 + 1, r, 2)
        for x in range(4, 12, 2): c.px(x, y0, r, 6)
        for x in range(5, 12, 2): c.px(x, y0 + 1, r, 3)
    for x0 in (2, 12):
        c.v_(x0, 0, 15, r, 5); c.v_(x0 + 1, 0, 15, r, 3)
        for y0 in (1, 5, 9, 13):
            c.px(x0, y0, 'bronze', 6); c.px(x0 + 1, y0, 'bronze', 4); c.px(x0, y0 + 1, 'bronze', 3); c.px(x0 + 1, y0 + 1, 'bronze', 2)
    return c


@tex
def steel_railing():
    c = C(16)
    # bundle of 4px tubes, quiet reflections, a coupling every 8px
    for x in range(16):
        c.v_(x, 0, 15, 'steel', (4, 5, 4, 3)[x % 4])
    for x, y in ((1, 2), (5, 5), (9, 1), (13, 6), (1, 10), (5, 12), (9, 11), (13, 13)):
        c.v_(x, y, y + 1, 'steel', 6)
    for y in (7, 15):
        for x in range(16): c.px(x, y, 'steel', (2, 3, 2, 1)[x % 4])
    for x in range(16):
        for y in (0, 8): c.px(x, y, 'steel', (5, 6, 5, 4)[x % 4])
    return c


@tex
def steel_beam_side():
    c = C(16, fill=('steel', 3))
    for x, i in enumerate((4, 6, 4, 1, 0, 2, 3, 3, 3, 3, 3, 4, 1, 6, 4, 2)):
        c.v_(x, 0, 15, 'steel', i)
    # mill marks in the web + rivet pairs in the flanges
    strokes(c, 'steel', [(1, 7, 2, 2), (2, 7, 2, 2), (6, 8, 3, 4), (10, 6, 2, 4), (14, 7, 3, 2)])
    for y in (3, 11):
        for x in (1, 13):
            c.px(x, y, 'bronze', 6); c.px(x + 1, y, 'bronze', 4); c.px(x, y + 1, 'bronze', 3); c.px(x + 1, y + 1, 'bronze', 1)
    # lightening hole
    c.art(6, 5, ['.11.', '1002', '1003', '1004', '1004', '.35.'], 'steel')
    c.h_(5, 11, 15, 'steel', 2); c.h_(5, 11, 0, 'steel', 4)
    return c


@tex
def steel_beam_end():
    c = C(16, fill=('steel', 0))
    # I section: cut faces bright, shadow in the pockets
    for y in range(16):
        for x in (*range(4, 7), *range(9, 12)): c.px(x, y, 'steel', 0 if x in (4, 9) or y == 0 else 1)
    c.rect(0, 0, 3, 15, 'steel', 4); c.rect(12, 0, 15, 15, 'steel', 4)
    c.rect(3, 6, 12, 9, 'steel', 4)
    c.h_(4, 11, 6, 'steel', 6); c.h_(4, 11, 9, 'steel', 2); c.h_(4, 11, 10, 'steel', 0)
    for x0 in (0, 12):
        c.v_(x0, 0, 15, 'steel', 6); c.v_(x0 + 3, 0, 15, 'steel', 2); c.h_(x0, x0 + 3, 0, 'steel', 6); c.h_(x0, x0 + 3, 15, 'steel', 2)
    c.pts('steel', 4, (3, 7), (3, 8), (12, 7), (12, 8), (3, 6)); c.px(12, 6, 'steel', 6)
    strokes(c, 'steel', [(3, 1, 2, 5), (5, 1, 1, 3), (9, 2, 1, 5), (12, 1, 2, 3), (4, 13, 2, 3), (11, 13, 1, 5), (7, 6, 3, 5), (8, 8, 2, 3)])
    return c


@tex
def steel_truss():
    c = C(16)
    r = 'steel'
    for k in range(2, 14):                               # X bracing, 2px bars; the falling one lies on top
        x = 15 - k
        c.px(x, k, r, 4); c.px(x - 1, k, r, 3) if x > 2 else None; c.px(x, k + 1, r, 1) if k < 13 else None
    for k in range(2, 14):
        c.px(k, k, r, 5); c.px(k + 1, k, r, 5) if k < 13 else None; c.px(k, k + 1, r, 2) if k < 13 else None
    c.h_(0, 15, 0, r, 6); c.v_(0, 0, 15, r, 5); c.h_(0, 15, 15, r, 1); c.v_(15, 0, 15, r, 1)
    c.h_(1, 14, 1, r, 3); c.v_(1, 1, 14, r, 3); c.h_(1, 14, 14, r, 4); c.v_(14, 1, 14, r, 3)
    # gusset plates
    for x, y, a in ((2, 2, ['444', '43.', '4..']), (11, 2, ['444', '.43', '..3']), (2, 11, ['4..', '43.', '444']), (11, 11, ['..3', '.43', '444'])):
        c.art(x, y, a, r)
    c.art(6, 6, ['5554', '5AC3', '5CB3', '4321'], r, 'bronze', 'bronze')
    c.art(7, 7, ['64', '42'], 'bronze')
    rivet(c, 'bronze', (1, 1), (13, 1), (1, 13), (13, 13))
    return c


@tex
def bronze_pillar_side():
    c = C(16)
    # fluted shaft: three flutes between rounded ribs, darker towards the right
    prof = (2, 4, 5, 6, 4, 1, 3, 5, 5, 4, 1, 2, 4, 4, 3, 1)
    for x, i in enumerate(prof): c.v_(x, 0, 15, 'bronze', i)
    c.v_(5, 0, 15, 'bronze', 1); c.v_(10, 0, 15, 'bronze', 1)
    for x, y, n, i in ((3, 3, 4, 5), (8, 9, 3, 6), (7, 2, 3, 6), (13, 6, 4, 5), (2, 10, 4, 4), (12, 12, 3, 3), (4, 7, 3, 3)):
        c.v_(x, y, y + n - 1, 'bronze', i)
    return c


@tex
def bronze_pillar_end():
    c = C(16, fill=('bronze', 4))
    c.raised(0, 0, 15, 15, 'bronze', 4)
    c.ring(5.4, 6.4, 'bronze', 2, lit=-1); c.ring(3.9, 5.4, 'bronze', 5); c.ring(3.0, 3.9, 'bronze', 2, lit=-1)
    c.ring(0, 3.0, 'steel', 4); c.art(7, 7, ['65', '53'], 'steel')
    for x, y in ((2, 2), (13, 2), (2, 13), (13, 13)): c.px(x, y, 'bronze', 6); c.px(x, y + 1, 'bronze', 2) if y == 2 else None
    return c


@tex
def control_panel_front():
    from casings import casing
    c = casing('steel')
    c.rect(2, 2, 13, 13, 'steel', 2); c.h_(2, 13, 2, 'steel', 1); c.v_(2, 2, 13, 'steel', 1); c.h_(3, 13, 13, 'steel', 4); c.v_(13, 3, 13, 'steel', 4)
    # round dial on the left, green scope on the right
    c.art(3, 3, ['.555.', '56663', '56653', '54443', '.222.'], 'cream')
    c.pts('red', 3, (5, 5), (6, 4)); c.px(5, 6, 'steel', 1); c.pts('teal', 3, (4, 6))
    c.rect(9, 3, 12, 7, 'teal', 0); c.h_(9, 12, 7, 'steel', 5); c.v_(12, 3, 6, 'teal', 1)
    c.pts('green', 5, (9, 5), (10, 4), (11, 5), (12, 6)); c.pts('green', 6, (10, 4)); c.pts('teal', 2, (9, 3), (10, 3), (11, 3))
    # row of pilot lights
    for x, r, i in ((3, 'red', 4), (5, 'amber', 4), (7, 'green', 5), (9, 'cyan', 4), (11, 'green', 5)):
        c.px(x, 9, r, i); c.px(x + 1, 9, 'steel', 1); c.px(x, 10, r, 1)
    # sliders: slot with a bright knob
    c.rect(3, 11, 12, 12, 'steel', 1)
    for x, up in ((3, 1), (6, 0), (9, 1), (12, 0)):
        c.v_(x, 11, 12, 'void', 0); c.px(x, 11 if up else 12, 'cream', 6)
    c.pts('steel', 3, (4, 11), (5, 11), (7, 11), (8, 11), (10, 11), (11, 11))
    return c


@tex
def vent_block():
    from casings import casing
    c = casing('steel')
    c.window(2, 2, 13, 13, 'steel')
    for y in (2, 5, 8, 11):
        c.h_(2, 13, y, 'steel', 6); c.h_(2, 13, y + 1, 'steel', 4); c.h_(2, 13, y + 2, 'void', 0)
        c.px(2, y, 'steel', 4); c.px(13, y, 'steel', 3); c.px(13, y + 1, 'steel', 2)
        c.pts('steel', 5, (3, y + 1), (4, y + 1))
    c.h_(2, 13, 13, 'void', 1)
    return c


# ------------------------------------------------------------------ food blocks
@tex
def jelly_block():
    c = C(16)
    col = R['syrup']
    for y in range(16):
        for x in range(16):
            e = min(x, y, 15 - x, 15 - y)
            i, a = ((5, 235) if e == 0 else (3, 190) if e == 1 else (4, 150))
            if e == 0 and (x == 15 or y == 15): i = 3
            if e == 0 and (x in (0, 15)) and (y in (0, 15)): i = 6 if x == y == 0 else 4
            if e >= 4: i, a = 3, 175
            c.px(x, y, col[i] + (a,))
    # inner cube edge and wet glints
    for k in range(4, 12): c.px(k, 4, col[4] + (195,)); c.px(4, k, col[4] + (195,)); c.px(k, 11, col[2] + (195,)); c.px(11, k, col[2] + (195,))
    for x, y in ((2, 3), (3, 2), (2, 2), (4, 2), (2, 4)): c.px(x, y, col[6] + (235,))
    for x, y in ((12, 13), (13, 12), (13, 13), (6, 6), (7, 6), (6, 7)): c.px(x, y, col[5] + (215,))
    for x, y in ((9, 8), (7, 10), (9, 6)): c.px(x, y, col[5] + (190,))
    return c


@tex
def sugar_block():
    c = C(16, fill=('white', 4))
    # packed crystals: little lit cubes that interlock and wrap round the edges
    K = ['.665.', '66554', '55443', '54433', '.332.']
    M = ['.65.', '6554', '5443', '.32.']
    S = ['65.', '543', '.32']
    for rows, X, Y in ((M, 5, 0), (K, 10, 1), (S, 0, 1), (M, 2, 4), (S, 7, 5), (K, 14, 6), (M, 10, 7), (K, 5, 8), (S, 1, 9), (M, 12, 11), (S, 9, 12), (K, 0, 12), (S, 5, 13), (S, 14, 3)):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.': c.px((X + i) % 16, (Y + j) % 16, 'white', int(ch))
    for x, y in ((11, 2), (6, 9), (1, 13), (3, 5)): c.px(x, y, 'white', 6)
    for x, y in ((8, 7), (9, 6), (4, 11), (13, 10)): c.px(x, y, 'ice', 3)
    return c


def weave(c, x0, y0, x1, y1, r='burlap', i=4):
    """Loose sacking: calm ground with short over-and-under threads."""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            d = 0
            if y % 2 == 0 and (x + y) % 4 == 0: d = -1
            if y % 2 == 1 and (x + y) % 8 == 1: d = 1
            c.px(x, y, r, i + d)


@tex
def flour_sack_side():
    c = C(16, fill=('burlap', 4))
    weave(c, 0, 0, 15, 15)
    # puffed edges and folds under the tie
    c.v_(0, 0, 15, 'burlap', 5); c.v_(15, 0, 15, 'burlap', 1); c.v_(14, 1, 14, 'burlap', 2); c.h_(0, 15, 15, 'burlap', 1); c.h_(1, 14, 14, 'burlap', 2)
    c.h_(0, 15, 0, 'burlap', 5)
    for x, n in ((3, 3), (7, 2), (12, 3)): c.v_(x, 1, n, 'burlap', 2); c.v_(x + 1, 1, n, 'burlap', 6)
    # stencilled label with a wheat ear
    c.rect(3, 4, 12, 12, 'flour', 4); c.h_(3, 12, 4, 'flour', 5); c.h_(3, 12, 12, 'flour', 2); c.v_(12, 4, 12, 'flour', 2)
    c.art(5, 4, ['...3..', '..33..', '3.32.3', '33.233', '.3323.', '3.32.3', '33.233', '.3323.', '..22..'], 'gold')
    c.pts('gold', 4, (5, 6), (6, 7), (5, 9), (6, 10), (8, 4), (7, 5)); c.pts('gold', 1, (7, 12), (8, 12), (8, 9), (8, 6))
    c.h_(3, 12, 13, 'red', 3)
    for x in range(4, 13, 3): c.px(x, 13, 'red', 5)
    return c


@tex
def flour_sack_top():
    c = C(16, fill=('burlap', 4))
    weave(c, 0, 0, 15, 15)
    c.h_(0, 15, 0, 'burlap', 5); c.v_(0, 0, 15, 'burlap', 5); c.h_(0, 15, 15, 'burlap', 1); c.v_(15, 0, 15, 'burlap', 1)
    # gathered folds: dark creases with one lit flank run into the red cord
    for x0, y0, dx, dy, n in ((7, 3, 0, -1, 3), (8, 12, 0, 1, 3), (3, 8, -1, 0, 3), (12, 7, 1, 0, 3), (4, 4, -1, -1, 3), (11, 4, 1, -1, 3), (4, 11, -1, 1, 3), (11, 11, 1, 1, 3)):
        for k in range(n):
            x, y = x0 + dx * k, y0 + dy * k
            c.px(x, y, 'burlap', 1 if k == 0 else 2); c.px(x + (1 if dx == 0 or dy else 0), y + (1 if dy == 0 else 0), 'burlap', 6)
    c.ring(2.9, 4.2, 'red', 3); c.ring(3.6, 4.2, 'red', 2)
    c.ring(0, 2.9, 'burlap', 5); c.pts('burlap', 2, (7, 6), (8, 8), (6, 8), (9, 7)); c.pts('burlap', 6, (6, 6), (7, 7), (6, 7)); c.px(8, 7, 'burlap', 1)
    c.art(10, 10, ['43.', '.43', '..3'], 'red'); c.pts('red', 4, (10, 11), (10, 12)); c.px(9, 12, 'red', 3)
    return c


@tex
def coal_dust_block():
    c = C(16, fill=('coal', 2))
    # settled drifts of fine dust with a few glossy grains
    for y in range(16):
        for x in range(16):
            w = y + 2 * math.sin((x + 1) * math.pi / 8)
            k = int(w) % 8
            c.px(x, y, 'coal', (3, 3, 2, 2, 2, 2, 1, 1)[k])
    strokes(c, 'coal', [(0, 4, 2, 2), (1, 11, 2, 4), (2, 2, 1, 4), (3, 7, 2, 1), (4, 13, 2, 1), (5, 3, 2, 3), (6, 9, 1, 4), (7, 6, 2, 3), (7, 14, 2, 3),
                        (9, 1, 2, 1), (9, 10, 2, 4), (10, 5, 1, 4), (11, 12, 2, 1), (12, 3, 2, 3), (13, 8, 2, 3), (14, 0, 1, 4), (14, 13, 2, 3), (15, 6, 2, 1)])
    c.pts('coal', 5, (2, 2), (9, 6), (5, 10), (13, 1), (0, 14)); c.pts('coal', 6, (10, 9)); c.pts('coal', 0, (3, 3), (10, 7), (6, 11), (14, 2), (11, 10))
    return c


@tex
def soda_crate_side():
    c = C(16, fill=('wood', 1))
    for y0, h in ((0, 4), (5, 6), (12, 4)):              # three slats, dark gaps with bottles behind
        c.rect(0, y0, 15, y0 + h - 1, 'wood', 5)
        c.h_(0, 15, y0, 'wood', 6); c.h_(0, 15, y0 + h - 1, 'wood', 3)
    strokes(c, 'wood', [(1, 4, 4, 4), (2, 9, 3, 4), (6, 1, 1, 4), (9, 14, 2, 4), (13, 5, 4, 4), (14, 9, 3, 4)])
    for y in (4, 11):
        c.h_(0, 15, y, 'void', 0)
        for x in (3, 7, 11): c.px(x, y, 'cola', 3); c.px(x + 1, y, 'cola', 4)
    # corner posts
    for x in (0, 13):
        c.rect(x, 0, x + 2, 15, 'wood', 4); c.v_(x, 0, 15, 'wood', 6); c.v_(x + 2, 0, 15, 'wood', 2)
        for y in (2, 7, 13): c.px(x + 1, y, 'steel', 6); c.px(x + 1, y + 1, 'steel', 1)
    # red painted band with a cream wave
    c.rect(3, 6, 12, 9, 'red', 3); c.h_(3, 12, 6, 'red', 4); c.h_(3, 12, 9, 'red', 2)
    c.pts('cream', 6, (3, 8), (4, 8), (5, 7), (6, 7), (10, 7), (11, 7)); c.pts('cream', 5, (7, 7), (8, 8), (9, 8), (12, 7)); c.pts('red', 2, (5, 8), (6, 8), (10, 8), (11, 8))
    return c


@tex
def soda_crate_top():
    c = C(16, fill=('void', 0))
    c.h_(0, 15, 0, 'wood', 6); c.v_(0, 0, 15, 'wood', 6); c.h_(0, 15, 15, 'wood', 3); c.v_(15, 0, 15, 'wood', 3)
    for a in range(3):
        for b in range(3):
            c.art(1 + a * 5, 1 + b * 5, ['.55.', '5643', '5432', '.32.'], 'red')
            c.px(2 + a * 5, 2 + b * 5, 'cream', 6); c.px(3 + a * 5, 2 + b * 5, 'red', 5)
            for p, q in ((0, 0), (3, 0), (0, 3), (3, 3)): c.px(1 + a * 5 + p, 1 + b * 5 + q, 'cola', 2 if (p, q) == (0, 0) else 1)
    for k in (5, 10):
        c.v_(k, 1, 14, 'wood', 4); c.h_(1, 14, k, 'wood', 4)
    for k in (5, 10):
        for q in (5, 10): c.px(k, q, 'wood', 5)
    return c


# ------------------------------------------------------------------ fluids
T = 2 * math.pi


def quant(v, cuts):
    return sum(v > k for k in cuts)


def fluid(field, w, frames, tone, alpha=255):
    """Renders field(x, y, t) -> tone(v, x, y) for every frame into one vertical strip."""
    c = C(w, w * frames)
    for f in range(frames):
        for y in range(w):
            for x in range(w):
                r, i = tone(*field(x, y, f))
                c.px(x, f * w + y, R[r][i] + (alpha,))
    return c


def still_field(x, y, f):
    """Slow convection cells; periodic in x, y (16) and f (16)."""
    t = T * f / 16
    u, v = T * x / 16, T * y / 16
    wu, wv = u + .9 * math.sin(2 * v + t), v + .9 * math.sin(u - t)
    a = math.sin(wu + .4) * math.cos(wv) * 1.5 + .9 * math.sin(2 * wv - u + t)
    b = .75 * math.cos(2 * u + v - t) + .5 * math.sin(3 * u - 2 * v + t)
    return a + b, math.sin(u - 2 * v + 1.4 * math.sin(u + t))


def flow_field(x, y, f):
    """Streaks that travel down 1px per frame; period 16 in both axes, so any 16x16 crop of the sprite tiles."""
    y = (y - f) % 16
    u, v = T * x / 16, T * y / 16
    s = math.sin(3 * u + 1.2 * math.sin(v)) + .9 * math.sin(2 * u + 1.5 * math.sin(v + 1)) + .9 * math.sin(v + 2.2 * math.sin(u + .6))
    return s, math.sin(u + 2 * v + 1.3 * math.sin(2 * u))


def tone_crude(v, g):
    i = quant(v, (-1.7, -.6, .8, 1.75))
    if i == 4: return ('teal', 2) if g > .55 else ('oil', 5) if g < -.6 else ('oil', 4)
    if i == 3: return ('teal', 1) if g > .75 else ('oil', 3)
    return 'oil', i


def tone_refined(v, g):
    i = quant(v, (-1.9, -.9, .3, 1.4, 2.1))
    return 'refined', min(5, i)


def tone_diesel(v, g):
    i = quant(v, (-1.9, -.8, .7, 1.7))
    return 'diesel', i + 2 if i < 4 else 6


for _f, _t, _a in (('crude_oil', tone_crude, 255), ('refined_oil', tone_refined, 255), ('diesel', tone_diesel, 200)):
    B[_f + '_still'] = lambda t=_t, a=_a: fluid(still_field, 16, 16, t, a)
    B[_f + '_flow'] = lambda t=_t, a=_a: fluid(flow_field, 32, 16, t, a)
