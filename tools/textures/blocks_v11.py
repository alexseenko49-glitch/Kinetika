"""Version 1.1 blocks, part 1: energy, transmission, kitchen machines, logistics."""
import math
import palette_v11                                       # noqa: F401  (registers the new ramps)
import blocks_parts
from lib import C
from casings import casing, plain, gear
from blocks_base import belt, belt_side, strip
from blocks_machines import bolts, plate, furnace

B = {}


def tex(f):
    B[f.__name__] = f
    return f


def pair(f):
    B[f.__name__] = lambda: f(False)
    B[f.__name__ + '_on'] = lambda: f(True)
    return f


def remap(c, table):
    """Exchange materials: {ramp: ramp} or {ramp: (ramp, shade offset)}."""
    n = c.copy()
    for y in range(c.h):
        for x in range(c.w):
            q = c.p[y][x]
            if q and len(q) == 2 and q[0] in table:
                t = table[q[0]]
                n.px(x, y, *((t, q[1]) if isinstance(t, str) else (t[0], q[1] + t[1])))
    return n


def rivet(c, r, *xy):
    for x, y in xy:
        c.px(x, y, r, 6); c.px(x + 1, y, r, 4); c.px(x, y + 1, r, 4); c.px(x + 1, y + 1, r, 1)


# ------------------------------------------------------------------ energy
def solar(frame, cells, lines, base):
    """cells = [(start, size)...] along one axis; lines = silver bus-bar rows/columns."""
    c = C(16, fill=('solar', 0))
    for y0, h in cells:
        for x0, w in cells:
            for y in range(h):
                for x in range(w):
                    i = base
                    if y == 0 or x == 0: i += 1
                    if y == h - 1 or x == w - 1: i -= 1
                    # one broad sky reflection runs over the whole panel
                    k = (x0 + x + y0 + y)
                    i += 1 if k in (9, 10, 11, 12, 13) else 2 if k in (14, 23) else 0
                    c.px(x0 + x, y0 + y, 'solar', i)
    for k in lines:
        c.h_(1, 14, k, 'silver', 2); c.v_(k, 1, 14, 'silver', 2)
    for a in lines:
        for b in lines: c.px(a, b, 'silver', 5)
    c.h_(0, 15, 0, frame, 5); c.v_(0, 0, 15, frame, 4); c.h_(0, 15, 15, frame, 2); c.v_(15, 0, 15, frame, 2)
    c.px(0, 0, frame, 6); c.px(15, 0, frame, 3); c.px(0, 15, frame, 3); c.px(15, 15, frame, 1)
    return c


@tex
def solar_panel_top():
    c = solar('tuff', [(1, 6), (9, 6)], (), 2)
    # chamfered mono-crystalline cells between silver bus bars
    for x0 in (1, 9):
        for y0 in (1, 9):
            c.pts('silver', 1, (x0, y0), (x0 + 5, y0), (x0, y0 + 5), (x0 + 5, y0 + 5))
            c.h_(x0 + 1, x0 + 4, y0 + 3, 'solar', 1)
            c.art(x0 + 1, y0 + 1, ['.65', '65.', '5..'], 'solar')
    c.v_(7, 1, 14, 'silver', 4); c.v_(8, 1, 14, 'silver', 1); c.h_(1, 14, 7, 'silver', 4); c.h_(1, 14, 8, 'silver', 1)
    c.art(7, 7, ['64', '42'], 'silver')
    return c


@tex
def bronze_solar_panel_top():
    c = solar('bronze', [(1, 4), (6, 4), (11, 4)], (5, 10), 2)
    for x0 in (1, 6, 11):
        for y0 in (1, 6, 11):
            c.pts('solar', 5, (x0 + 1, y0 + 1)); c.px(x0 + 2, y0, 'solar', 5); c.px(x0, y0 + 2, 'solar', 5)
    c.pts('solar', 6, (7, 7), (12, 2), (2, 12))
    return c


@tex
def steel_solar_panel_top():
    c = solar('steel', [(1, 3), (4, 3), (9, 3), (12, 3)], (), 3)
    # sixteen fine cells: thin dark right/lower joint; the sky reflection crosses two quarters
    for y0 in (1, 4, 9, 12):
        for x0 in (1, 4, 9, 12):
            i = {1: 0, 4: 1, 9: 2, 12: 3}[x0] + {1: 0, 4: 1, 9: 2, 12: 3}[y0]
            hot = i in (2, 3)
            c.rect(x0, y0, x0 + 2, y0 + 2, 'solar', 1)
            c.rect(x0, y0, x0 + 1, y0 + 1, 'solar', 4 if hot else 3)
            c.h_(x0, x0 + 1, y0, 'solar', 5 if hot else 4); c.px(x0, y0 + 1, 'solar', 5 if hot else 4)
            c.px(x0, y0, 'solar', 6 if hot else 5)
    c.v_(7, 1, 14, 'silver', 4); c.v_(8, 1, 14, 'silver', 1); c.h_(1, 14, 7, 'silver', 4); c.h_(1, 14, 8, 'silver', 1)
    c.art(7, 7, ['64', '42'], 'silver')
    return c


@pair
def diesel_generator_front(on):
    c = plain('steel')
    # radiator grille
    c.window(3, 9, 12, 12, 'steel')
    for y in (9, 11):
        for x in range(3, 13):
            c.px(x, y, *(('amber', (2, 4, 5, 5, 4, 5, 5, 4, 3, 2)[x - 3] - (0 if y == 9 else 1)) if on else ('void', 0)))
    c.h_(3, 12, 10, 'steel', 5); c.h_(3, 12, 12, 'steel', 4)
    for x in (6, 9): c.px(x, 10, 'steel', 6); c.px(x, 12, 'steel', 5)
    # round fuel gauge
    c.art(4, 1, ['..6655..', '.6gggg4.', '6gfffCe3', '5gffCfe3', '5gfCffe2', '4bccdde2', '.33222..'], 'bronze', 'canvas', 'red')
    c.pts('green', 3, (9, 6), (10, 6)); c.pts('amber', 3, (6, 6), (7, 6)); c.pts('red', 3, (5, 6)); c.px(8, 6, 'canvas', 3)
    # glow plugs on both sides
    for x in (3, 12):
        c.rect(x, 4, x, 6, 'void', 1)
        c.px(x, 4, 'red', 6 if on else 2); c.px(x, 5, 'red', 5 if on else 1)
    return c


@tex
def diesel_generator_side():
    c = plain('steel')
    c.window(3, 2, 12, 9, 'steel')
    # two finned cylinders with bronze heads
    for x0 in (3, 9):
        c.art(x0, 2, ['efed', 'edcb', '6543', '2110', '6543', '2110', '6543', '2110'], 'iron', 'bronze')
    c.h_(7, 8, 4, 'copper', 5); c.h_(7, 8, 5, 'copper', 2); c.h_(3, 12, 9, 'steel', 5); c.h_(3, 12, 10, 'steel', 1)
    # red stripe
    c.h_(1, 14, 11, 'red', 4); c.h_(1, 14, 12, 'red', 3); c.h_(1, 5, 11, 'red', 5); c.h_(1, 14, 13, 'steel', 1); c.v_(14, 11, 12, 'red', 2)
    c.pts('steel', 5, (6, 12), (11, 11)); c.px(12, 11, 'steel', 4)
    return c


@tex
def diesel_generator_top():
    c = plain('steel')
    # exhaust stack with a bolted flange, filler cap in the corner
    c.ring(3.1, 4.3, 'iron', 4, cx=6.5, cy=6.5); c.ring(2.4, 3.1, 'iron', 2, lit=-1, cx=6.5, cy=6.5); c.ring(0, 2.5, 'void', 0, lit=0, cx=6.5, cy=6.5)
    c.pts('void', 3, (7, 8), (8, 7)); c.pts('coal', 3, (4, 5), (5, 4))
    for x, y in ((6, 3), (10, 6), (6, 10), (3, 6)): c.px(x, y, 'bronze', 6)
    t = C(); t.art(10, 10, ['655', '543', '432'], 'red'); t.px(11, 11, 'red', 2)
    c.rect(10, 10, 13, 13, 'steel', 1); c.paste(t)
    rivet(c, 'steel', (13, 13))
    return c


@pair
def oil_refinery_front(on):
    c = plain('copper')
    # tall sight glass, two thirds full of black oil with a violet meniscus
    c.window(3, 3, 6, 12, 'bronze')
    c.art(3, 3, ['1122', '1112', '1111', 'eded', 'cbcb', 'bbbc', 'babb', 'bbab', 'abba', 'aaba'], 'void', 'oil')
    c.pts('oil', 5, (4, 6)); c.pts('teal', 3, (5, 9)); c.pts('teal', 2, (5, 10), (4, 11)); c.pts('bglass', 3, (3, 4), (3, 5)); c.pts('oil', 4, (3, 7), (3, 8), (3, 9))
    # flame window
    c.window(9, 8, 12, 12, 'bronze')
    if on:
        c.art(9, 8, ['0010', '1201', '2432', '4654', '5665'], 'amber')
    else:
        c.art(9, 8, ['0000', '1111', '1111', '1121', '2121'], 'void'); c.pts('coal', 3, (10, 12), (12, 12))
    # pressure gauge above the burner
    c.rect(9, 2, 13, 6, 'copper', 2)
    c.art(9, 2, ['.665.', '6gge4', '5gCf3', '4ffe3', '.332.'], 'bronze', 'cream', 'coal'); c.px(12, 3, 'red', 4); c.px(11, 4, 'red', 3)
    return c


@tex
def oil_refinery_side():
    c = plain('copper')
    c.window(3, 3, 12, 12, 'copper')
    # cooling coil: one bronze pipe folded back and forth
    def run(y, x0, x1):
        c.h_(x0, x1, y, 'bronze', 5); c.h_(x0, x1, y + 1, 'bronze', 3)
    run(3, 3, 11); run(7, 4, 11); run(11, 4, 12)
    c.v_(11, 4, 7, 'bronze', 5); c.v_(12, 4, 7, 'bronze', 2); c.px(12, 3, 'bronze', 3); c.px(12, 8, 'void', 1)
    c.v_(3, 8, 11, 'bronze', 5); c.v_(4, 9, 10, 'bronze', 2); c.px(3, 7, 'bronze', 4); c.px(3, 12, 'bronze', 2)
    for x in (5, 8): c.pts('bronze', 6, (x, 3), (x + 1, 7), (x, 11))
    for y in (5, 9): c.h_(4 if y == 5 else 5, 10 if y == 5 else 12, y, 'void', 0)
    # clamps
    for y in (3, 7, 11): c.px(7, y, 'steel', 5); c.px(7, y + 1, 'steel', 3)
    c.px(10, 10, 'oil', 5); c.px(10, 12, 'oil', 1); c.px(11, 12, 'oil', 2)
    return c


@tex
def oil_refinery_top():
    c = plain('copper')
    # bolted flange of the column with a black oil mouth
    c.ring(3.3, 5.4, 'bronze', 4); c.ring(2.9, 3.6, 'bronze', 1, lit=-1); c.ring(0, 2.9, 'oil', 1, lit=0)
    c.pts('oil', 5, (6, 7)); c.pts('oil', 4, (7, 6), (7, 8)); c.pts('teal', 3, (8, 8), (9, 7)); c.pts('oil', 2, (8, 9), (6, 8))
    for x, y in ((7, 3), (12, 7), (8, 12), (3, 8), (4, 4), (11, 4), (4, 11), (11, 11)):
        c.px(x, y, 'steel', 6)
    c.pts('bronze', 1, (8, 3), (12, 8), (9, 12), (3, 9))
    return c


DROP = ['...55...', '...65...', '..6554..', '..6554..', '.665543.', '.655443.', '.554432.', '..4332..']


@pair
def diesel_machine_front(on):
    c = plain('bronze')
    # fuel drop emblem
    plate(c, 4, 2, 11, 9, 'bronze')
    d = 0 if on else -2
    for j, row in enumerate(DROP):
        for i, ch in enumerate(row):
            if ch != '.': c.px(4 + i, 2 + j, 'diesel', int(ch) + d)
    c.pts('diesel', 6 if on else 5, (6, 6), (6, 7))
    # horizontal sight glass
    c.window(3, 12, 12, 12, 'steel')
    c.h_(3, 12, 12, 'diesel', 5 if on else 2)
    c.pts('diesel', 6 if on else 4, (4, 12), (5, 12), (9, 12)); c.pts('diesel', 4 if on else 1, (7, 12), (11, 12), (12, 12))
    c.pts('steel', 6, (3, 11), (12, 11)); c.pts('steel', 5, (7, 11), (8, 11))
    return c


@tex
def diesel_machine_side():
    c = plain('bronze')
    c.window(3, 3, 12, 12, 'bronze')
    # two fuel filters: steel cartridge, red band, amber bowl
    for x0 in (3, 9):
        c.art(x0, 3, ['.54.', '6543', '5432', '5432', '5432', '5432', 'EDDC', 'fedc', 'edcb', '.cb.'], 'iron', 'diesel', 'red')
        c.px(x0 + 1, 9, 'red', 4)
    c.h_(5, 9, 3, 'copper', 5); c.h_(7, 8, 4, 'copper', 2); c.pts('copper', 6, (4, 3), (5, 3)); c.h_(7, 8, 3, 'copper', 5)
    c.pts('iron', 5, (4, 6), (10, 6))
    return c


@tex
def diesel_machine_top():
    c = plain('bronze')
    # filler neck: steel ring with amber mirror of diesel, red valve cross on it
    c.ring(4.2, 5.4, 'steel', 4); c.ring(3.4, 4.2, 'steel', 1, lit=-1); c.ring(0, 3.4, 'diesel', 3, lit=-1)
    c.pts('diesel', 6, (6, 6), (7, 5)); c.pts('diesel', 5, (6, 7), (8, 5)); c.pts('diesel', 1, (9, 9), (8, 10), (10, 8)); c.pts('diesel', 2, (5, 6), (5, 7), (6, 5))
    for x, y in ((7, 2), (12, 7), (8, 13), (3, 8)): c.px(x, y, 'steel', 6)
    return c


@tex
def steel_tank_side():
    c = C(16)
    r = 'steel'
    for y in range(2, 14):
        for x in range(2, 14): c.px(x, y, (112, 160, 190, 56))
    for x, y in ((3, 7), (4, 6), (5, 5), (6, 4), (7, 3), (3, 8), (4, 7), (5, 6), (6, 5), (7, 4), (8, 3), (8, 12), (9, 11), (10, 10)):
        c.px(x, y, (222, 240, 250, 165))
    c.h_(0, 15, 0, r, 5); c.v_(0, 0, 15, r, 5); c.h_(0, 15, 15, r, 1); c.v_(15, 0, 15, r, 1)
    c.h_(1, 14, 1, r, 3); c.v_(1, 1, 14, r, 3); c.h_(1, 14, 14, r, 4); c.v_(14, 1, 14, r, 4)
    c.px(1, 1, r, 2); c.px(14, 14, r, 6)
    for a, b in ((7, 0), (0, 7), (7, 14), (14, 7)): c.px(a, b, r, 6); c.px(a + 1, b, r, 6 if a == 7 else 3); c.px(a + 1, b + 1, r, 1)
    rivet(c, r, (0, 0), (14, 0), (0, 14), (14, 14))
    for n, y in enumerate((3, 6, 9, 12)):                # four level marks
        c.h_(11, 13, y, 'amber', 5 if n else 6); c.px(10, y, 'amber', 3)
    return c


@tex
def steel_tank_top():
    c = plain('steel')
    # pressure lid: bolted ring, dished centre, bronze vent
    c.ring(4.4, 5.6, 'steel', 5); c.ring(3.8, 4.4, 'steel', 1, lit=-1); c.ring(0, 3.8, 'steel', 4)
    for a in range(8):
        t = math.radians(22.5 + 45 * a)
        c.px(round(7.5 + math.cos(t) * 5), round(7.5 + math.sin(t) * 5), 'bronze', 5 if a in (3, 4, 5, 6) else 3)
    c.art(6, 6, ['.65.', '6AA4', '5AA3', '.32.'], 'bronze', 'void', 'void')
    c.pts('steel', 6, (5, 5), (6, 5), (5, 6))
    return c


# ------------------------------------------------------------------ transmission
def sleeve(r):
    """Corrugated flexible hose: smooth round ribs, quiet speculars; seamless in both directions."""
    c = C(16)
    for y in range(16):
        for x in range(16):
            i = (4, 5, 3, 1)[y % 4]
            k = (x + (y // 4) * 2) % 16
            if y % 4 == 1 and k in (3, 4, 5, 6, 12): i = 6
            if y % 4 == 0 and k in (4, 5): i = 5
            if y % 4 == 2 and k in (9, 10, 11): i = 2
            if y % 4 == 3 and (x % 8) in (6, 7, 0): i = 0
            c.px(x, y, r, i)
    return c


@tex
def curved_shaft_sleeve(): return sleeve('tuff')


@tex
def bronze_curved_shaft_sleeve(): return sleeve('bronze')


@tex
def steel_cogwheel_face():
    c = remap(blocks_parts.cogwheel_face(), {'wood': 'STEEL', 'steel': 'void'})
    c = remap(c, {'STEEL': 'steel'})
    # same wheel as the wooden one: open web, four machined spokes, round bronze hub
    c.ring(0, 4.6, 'void', 1, lit=0)
    for k in range(3, 13):
        c.px(7, k, 'steel', 6 if k < 8 else 5); c.px(8, k, 'steel', 3 if k < 8 else 2)
        c.px(k, 7, 'steel', 6 if k < 8 else 5); c.px(k, 8, 'steel', 3 if k < 8 else 2)
    c.art(5, 5, ['.6655.', '665554', '65BB43', '55AA43', '544332', '.4322.'], 'bronze', 'void', 'void')
    c.px(7, 3, 'bronze', 6)
    return c


@tex
def steel_cogwheel_teeth():
    c = remap(blocks_parts.cogwheel_teeth(), {'wood': 'steel'})
    return c


@tex
def large_steel_cogwheel_face():
    c = remap(blocks_parts.large_cogwheel_face(), {'steel': 'BRZ', 'wood': 'steel'})
    c = remap(c, {'BRZ': 'bronze'})
    c.rect(14, 14, 17, 17, 'void', 1); c.h_(14, 17, 14, 'void', 0)
    c.pts('red', 4, (15, 3), (16, 3)); c.pts('red', 2, (15, 4), (16, 4))
    return c


# ------------------------------------------------------------------ kitchen machines
def enamel(c, x0, y0, x1, y1, r='cream', trim='teal'):
    """Raised cream enamel plate with a thin coloured trim line."""
    c.rect(x0, y0, x1, y1, r, 4)
    c.h_(x0, x1, y0, r, 6); c.v_(x0, y0, y1, r, 5)
    c.h_(x0, x1, y1, r, 2); c.v_(x1, y0 + 1, y1, r, 2)
    if trim:
        c.h_(x0 + 1, x1 - 1, y0 + 1, trim, 4); c.v_(x0 + 1, y0 + 1, y1 - 1, trim, 4)
        c.h_(x0 + 1, x1 - 1, y1 - 1, trim, 3); c.v_(x1 - 1, y0 + 2, y1 - 1, trim, 3)
        c.px(x0 + 1, y0 + 1, trim, 5)


def porthole(c, metal, x=7.5, y=7.5, r=5.4):
    c.ring(r - 1.3, r, metal, 4, cx=x, cy=y); c.ring(r - 1.9, r - 1.2, metal, 1, lit=-1, cx=x, cy=y)


# teal and pink chasing each other round the drain
SWIRL = ['..effe..',
         '.fFGGFe.',
         'eFFeefED',
         'fFefFeED',
         'eedFFeEC',
         'edDeedDC',
         '.dDEEDc.',
         '..CDCb..']


@pair
def fluid_mixer_front(on):
    c = plain('copper')
    porthole(c, 'bronze')
    d = 0 if on else -2
    for j, row in enumerate(SWIRL):
        for i, ch in enumerate(row):
            if ch == '.': continue
            r, k = ('teal', 'abcdefg'.index(ch)) if ch.islower() else ('pink', 'ABCDEFG'.index(ch))
            c.px(4 + i, 4 + j, r, max(0, k + d))
    c.pts('cream', 6 if on else 4, (5, 5)); c.pts('cream', 5 if on else 3, (6, 4), (4, 6))
    # latch and hinge
    c.art(13, 6, ['6', '5', '4', '3'], 'cream'); c.art(1, 7, ['65', '32'], 'steel')
    return c


@tex
def fluid_mixer_side():
    c = plain('copper')
    enamel(c, 3, 3, 12, 12)
    # one drop out of two liquids
    c.rect(5, 5, 10, 10, 'cream', 4)
    c.art(5, 5, ['..fE..', '..eD..', '.feED.', 'ffeEDC', 'eedDDC', '.dcCB.'], 'teal', 'teal', 'pink')
    c.px(6, 8, 'teal', 6)
    return c


@tex
def fluid_mixer_top():
    c = plain('copper')
    # glass lid ring around the filling hole
    c.ring(4.5, 5.9, 'bglass', 3); c.ring(5.2, 5.9, 'bglass', 1); c.ring(3.7, 4.6, 'bglass', 5, lit=-1)
    c.ring(3.0, 3.8, 'bronze', 2, lit=-1); c.ring(0, 3.1, 'void', 0, lit=0)
    c.pts('bglass', 6, (4, 5), (5, 4), (4, 4), (3, 6), (6, 3)); c.pts('bglass', 6, (11, 10), (10, 11))
    c.pts('teal', 2, (7, 9), (8, 9), (9, 8)); c.pts('teal', 3, (8, 8)); c.pts('pink', 2, (6, 7), (6, 8)); c.px(7, 8, 'pink', 3)
    return c


@pair
def carbonator_front(on):
    c = plain('tin')
    # big bubble porthole
    porthole(c, 'steel', 6.5, 8.5, 5.0)
    W = ['.1221.', '122321', '223233', '232332', '132231', '.2321.']
    for j, row in enumerate(W):
        for i, ch in enumerate(row):
            if ch != '.': c.px(4 + i, 6 + j, 'blue', int(ch) + (1 if on else -1))
    for x, y, i in ((5, 10, 6), (7, 8, 6), (5, 7, 5), (8, 10, 5), (8, 6, 6), (6, 11, 5)):
        c.px(x, y, 'blue', i if on else i - 3)
    # pressure dial
    c.ring(1.5, 2.6, 'bronze', 4, cx=11, cy=4); c.ring(0, 1.6, 'cream', 5, lit=0, cx=11, cy=4)
    c.px(11, 4, 'coal', 2); c.px(12, 3, 'red', 4); c.px(10, 5, 'teal', 3)
    # feed pipe
    c.v_(11, 7, 12, 'bronze', 5); c.v_(12, 7, 12, 'bronze', 2); c.px(11, 9, 'bronze', 6)
    return c


@tex
def carbonator_side():
    c = plain('tin')
    c.window(3, 3, 12, 12, 'tin')
    # strapped CO2 bottles
    for x0, r in ((3, 'teal'), (9, 'red')):
        c.art(x0, 3, ['.dc.', '.54.', '6543', '6543', '5543', '6543', '5543', '5543', '5432', '4332'], r, 'bronze')
    c.h_(5, 10, 3, 'bronze', 4); c.pts('bronze', 6, (4, 3), (7, 3), (10, 3)); c.px(8, 3, 'bronze', 2)
    for y, i in ((7, 5), (8, 2)): c.h_(3, 12, y, 'steel', i)
    c.pts('bronze', 6, (7, 7)); c.pts('bronze', 2, (8, 8))
    return c


@tex
def carbonator_top():
    c = plain('tin')
    c.ring(3.9, 5.2, 'steel', 4); c.ring(0, 3.9, 'steel', 2, lit=-1)
    # five-spoke gas valve
    c.art(4, 4, ['..5665..', '.54..54.', '5.5..4.4', '6..65..3', '6..53..3', '5.4..4.3', '.43..33.', '..4332..'], 'red')
    c.art(7, 7, ['64', '42'], 'bronze')
    for x, y in ((4, 4), (11, 4), (4, 11), (11, 11)): c.px(x, y, 'steel', 1)
    return c


@pair
def industrial_oven_front(on):
    c = plain('steel')
    # control strip: cream enamel with three knobs
    c.rect(2, 2, 13, 4, 'cream', 4); c.h_(2, 13, 2, 'cream', 6); c.h_(2, 13, 4, 'cream', 2)
    for x in (3, 6): c.px(x, 3, 'coal', 1); c.px(x + 1, 3, 'coal', 4)
    c.px(9, 3, 'teal', 3); c.px(10, 3, 'teal', 4)
    c.px(12, 3, 'red', 6 if on else 1)
    # wide window with a loaf on the rack
    c.window(3, 7, 12, 11, 'steel')
    if on:
        c.art(3, 7, ['3455555543', '4565665654', '4566666654', '3456666543', '2344554432'], 'amber')
        c.art(5, 8, ['.1221.', '122121', '111111'], 'bread')
    else:
        c.art(3, 7, ['0000000000', '0111111111', '0111111111', '0111111111', '0111111111'], 'void')
        c.art(5, 8, ['.1111.', '121110', '111100'], 'coal')
    c.h_(3, 12, 11, 'steel', 4); c.pts('steel', 1, (5, 11), (8, 11), (11, 11))
    # door handle
    c.h_(3, 12, 13, 'iron', 5); c.px(3, 13, 'iron', 6); c.px(12, 13, 'iron', 3); c.h_(3, 12, 6, 'steel', 1)
    return c


@tex
def industrial_oven_side():
    c = plain('steel')
    enamel(c, 3, 3, 12, 12)
    c.rect(5, 5, 10, 10, 'cream', 4)
    for y in (5, 7, 9):                                  # pressed cooling slots
        c.h_(5, 10, y, 'void', 1); c.h_(5, 10, y + 1, 'cream', 6)
        c.px(5, y, 'cream', 2)
    return c


@tex
def industrial_oven_top():
    c = plain('steel')
    # steel hob with a square flue
    c.raised(3, 3, 12, 12, 'steel', 4)
    c.window(5, 5, 10, 10, 'iron')
    for y in range(5, 11):
        c.h_(5, 10, y, *(('iron', 4) if y % 2 else ('void', 0)))
        if y % 2: c.px(5, y, 'iron', 6); c.px(10, y, 'iron', 2)
    c.pts('amber', 1, (7, 6), (8, 8), (7, 10)); c.pts('amber', 0, (8, 6), (9, 8), (6, 8), (8, 10))
    rivet(c, 'bronze', (3, 3), (11, 3), (3, 11), (11, 11))
    return c


@pair
def candy_cooker_front(on):
    c = plain('bronze')
    c.window(3, 3, 12, 12, 'bronze')
    # round-bottomed kettle filled with syrup
    c.h_(3, 12, 4, 'copper', 5); c.h_(3, 12, 5, 'copper', 2); c.pts('copper', 6, (4, 4), (5, 4))
    S = ['5455654545', '4543445454', '.43544343.', '..433433..', '...2322...'] if on else ['3233432323', '2321223232', '.21322121.', '..211211..', '...1011...']
    c.art(3, 5, S, 'syrup')
    for x, y in ((3, 7), (4, 8), (5, 9)): c.px(x, y, 'copper', 5)
    for x, y in ((12, 7), (11, 8), (10, 9)): c.px(x, y, 'copper', 2)
    c.h_(6, 9, 10, 'copper', 3); c.pts('copper', 2, (9, 10))
    # bubbles over the rim, burner below
    c.pts('syrup', 6 if on else 4, (6, 5), (10, 6), (7, 7)); c.pts('syrup', 5 if on else 2, (5, 3), (9, 3), (8, 3))
    if on:
        c.art(3, 11, ['.34.55.43.', '3565665653'], 'amber')
    else:
        c.h_(3, 12, 12, 'coal', 3); c.pts('coal', 1, (5, 12), (8, 12), (11, 12))
    return c


@tex
def candy_cooker_side():
    c = plain('bronze')
    enamel(c, 3, 3, 12, 12, 'cream', None)
    # swirl candy emblem in a dark ring
    c.ring(0, 4.7, 'syrup', 1, lit=0)
    for y in range(4, 12):
        for x in range(4, 12):
            dx, dy = x - 7.4, y - 7.4
            d = math.hypot(dx, dy)
            if d < 4.0:
                s = (math.atan2(dy, dx) / (2 * math.pi) + d / 3.7) % 1
                c.px(x, y, *(('red', 4 if dx + dy < 2 else 3) if s < .5 else ('white', 6 if dx + dy < 2 else 4)))
    return c


@tex
def candy_cooker_top():
    c = plain('bronze')
    c.ring(4.7, 6.0, 'copper', 4); c.ring(4.0, 4.8, 'copper', 1, lit=-1); c.ring(0, 4.1, 'syrup', 3, lit=0)
    c.art(4, 4, ['..1222..', '.233432.', '22345332', '23443233', '23332354', '23323443', '.333443.', '..3433..'], 'syrup')
    c.pts('syrup', 6, (7, 6), (10, 8), (6, 9)); c.pts('syrup', 5, (8, 6), (10, 9), (5, 9))
    c.art(1, 7, ['65', '32'], 'steel'); c.art(13, 7, ['65', '32'], 'steel')
    return c


FLAKE = ['....66....',
         '.6..66..6.',
         '..6.66.5..',
         '...6665...',
         '6666665555',
         '6666555555',
         '...6554...',
         '..5.54.4..',
         '.5..54..4.',
         '....54....']


@pair
def freezer_front(on):
    c = plain('ice')
    plate(c, 3, 3, 12, 12, 'ice')
    if on:
        c.rect(3, 3, 12, 12, 'cyan', 1); c.ring(0, 4.9, 'cyan', 2, lit=0); c.ring(0, 2.6, 'cyan', 3, lit=0)
        c.h_(3, 12, 3, 'cyan', 0); c.v_(3, 3, 12, 'cyan', 0)
        c.art(3, 3, FLAKE, 'cyan')
    else:
        c.rect(3, 3, 12, 12, 'blue', 1); c.h_(3, 12, 3, 'blue', 0); c.v_(3, 3, 12, 'blue', 0)
        c.art(3, 3, FLAKE, 'ice'); c.shade(3, 3, 12, 12, 0)
        for y in range(3, 13):
            for x in range(3, 13):
                q = c.p[y][x]
                if q[0] == 'ice': c.px(x, y, 'ice', q[1] - 2)
    return c


@tex
def freezer_side():
    c = plain('ice')
    # condenser coil behind a guard
    c.window(3, 4, 12, 11, 'ice')
    for n, y in enumerate((4, 6, 8, 10)):
        c.h_(3, 12, y, 'steel', 5); c.h_(3, 12, y + 1, 'void', 0)
        c.px(12 if n % 2 == 0 else 3, y + 1, 'steel', 4)
    c.px(12, 11, 'steel', 3); c.px(3, 11, 'void', 0)
    for x in (6, 9):
        c.v_(x, 4, 11, 'steel', 3); c.pts('steel', 6, *[(x, y) for y in (4, 6, 8, 10)])
    # frost collecting on the lower lip
    c.pts('ice', 6, (4, 11), (5, 11), (5, 10), (10, 11), (11, 11), (11, 10), (12, 11), (4, 10))
    return c


@tex
def freezer_top():
    c = plain('ice')
    # condenser fan in a round guard
    c.ring(4.6, 5.9, 'ice', 5); c.ring(4.0, 4.7, 'ice', 1, lit=-1); c.ring(0, 4.1, 'void', 1, lit=0)
    c.art(4, 4, ['..665...', '..655...', '...55.66', '55564655', '44453555', '43.44...', '...443..', '...332..'], 'cyan')
    c.art(7, 7, ['65', '53'], 'steel')
    return c


# ------------------------------------------------------------------ logistics
@tex
def incinerator_side():
    c = plain('steel')
    for y in (3, 6, 9):
        c.window(4, y, 11, y + 1, 'steel')
        c.art(4, y, [('12344321', '23566532')[k] for k in (0, 1)], 'amber')
    for y in (3, 6, 9): c.h_(3, 12, y - 1, 'coal', 1); c.pts('coal', 2, (4, y - 1), (9, y - 1))
    c.h_(3, 12, 12, 'steel', 5); c.h_(3, 12, 11, 'steel', 2)
    c.pts('coal', 1, (6, 5), (7, 5), (9, 8), (6, 8))
    return c


@tex
def incinerator_top():
    c = plain('steel')
    c.window(3, 3, 12, 12, 'steel')
    c.art(3, 3, ['0000000000',
                 '0111111110',
                 '01bAAbBA10',
                 '01ACDBAB11',
                 '01BDFECA11',
                 '01CEGFDB11',
                 '01BCEDCA11',
                 '01ABCBBA11',
                 '0111AA1110',
                 '0011111100'], 'void', 'coal', 'amber')
    # two hinged flaps folded open
    c.v_(3, 3, 12, 'steel', 5); c.v_(4, 3, 12, 'steel', 3); c.v_(12, 3, 12, 'steel', 2); c.v_(11, 3, 12, 'steel', 4)
    for x in (3, 11):
        for y in (4, 10): c.px(x, y, 'bronze', 6); c.px(x + 1, y, 'bronze', 3)
    c.pts('amber', 1, (4, 7), (4, 8), (11, 7), (11, 8)); c.pts('amber', 2, (5, 8))
    return c


def express_belt():
    c = belt(False)
    for y in range(16):                                  # clean rubber, steel guide edges with teal cleats
        c.h_(2, 13, y, 'rubber', {0: 3, 1: 3, 2: 3, 3: 2}[y % 4])
        c.px(1, y, 'steel', (6, 5, 5, 2)[y % 4]); c.px(14, y, 'steel', (5, 4, 4, 1)[y % 4])
        c.px(2, y, 'rubber', 1); c.px(13, y, 'rubber', 4)
    # one three-stage chevron per 16px: bright tip with a fading tail, so that 4px steps never look like standing still
    for oy, r, i in ((0, 'teal', 5), (4, 'teal', 3), (8, 'steel', 4)):
        for x in range(3, 13):
            d = int(abs(x - 7.5)); l = x < 8
            c.px(x, (oy + d) % 16, r, i + (1 if l else 0)); c.px(x, (oy + d + 1) % 16, r, i - (0 if l else 1))
            c.px(x, (oy + d + 2) % 16, 'rubber', 1)
    return c


@tex
def express_conveyor_belt(): return express_belt()


@tex
def express_conveyor_belt_moving(): return strip(express_belt(), 4, 4)


@tex
def express_conveyor_side():
    c = belt_side('steel', 'teal')
    for x0 in (1, 9):                                    # bronze rollers stand out from the steel frame
        c.art(x0, 5, ['.1111.', '145531', '156431', '144321', '113211', '.1111.'], 'iron'); c.art(x0 + 2, 7, ['64', '42'], 'teal')
    c.h_(0, 15, 3, 'teal', 4); c.h_(0, 15, 12, 'teal', 2)
    return c
