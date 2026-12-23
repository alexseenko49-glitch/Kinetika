"""Machine faces. Every face starts from one of the four casings and carries one readable emblem."""
import math
from lib import C
from casings import casing, plain, port, lamp, gear
from blocks_base import strokes

B = {}


def tex(f):
    B[f.__name__] = f
    return f


def pair(f):
    """Registers <name> and <name>_on; f(on) draws both so that they differ only in the lit part."""
    B[f.__name__] = lambda: f(False)
    B[f.__name__ + '_on'] = lambda: f(True)
    return f


def bolts(c, r, *xy):
    for x, y in xy:
        c.px(x, y, r, 6); c.px(x + 1, y + 1, 'void', 1)


def emboss(c, x, y, rows, r, i=5):
    """Enamel inlay ('#'), lit pixel on top ('+'), with a 1px dark drop shadow."""
    for j, row in enumerate(rows):
        for k, ch in enumerate(row):
            if ch != '.':
                q = c.p[y + j + 1][x + k + 1] if y + j + 1 < c.h and x + k + 1 < c.w else None
                if q and len(q) == 2: c.px(x + k + 1, y + j + 1, q[0], 1)
    for j, row in enumerate(rows):
        for k, ch in enumerate(row):
            if ch != '.':
                c.px(x + k, y + j, r, i + (1 if ch == '+' else -1 if ch == '-' else 0))


def plate(c, x0, y0, x1, y1, r):
    """Dark enamel name-plate that emblems sit on."""
    c.window(x0, y0, x1, y1, r)
    c.rect(x0, y0, x1, y1, 'void', 2)
    c.h_(x0, x1, y0, 'void', 0); c.v_(x0, y0, y1, 'void', 0)


def chevrons(c, x0, y0, n, up, r, i=4, w=8):
    """n bold chevrons, 2px thick with a 2px gap; lit on the left arm."""
    for k in range(n):
        for x in range(w):
            d = abs(x - (w - 1) / 2) - .5
            d = int(d if up else (w / 2 - 1) - d)
            left = x < w / 2
            c.px(x0 + x, y0 + k * 4 + d, r, i + (1 if left else 0))
            c.px(x0 + x, y0 + k * 4 + d + 1, r, i - (0 if left else 1))


# ------------------------------------------------------------------ transmission
@tex
def chain_drive_side():
    c = casing('steel')
    c.window(4, 2, 11, 13, 'steel')
    # two chain runs around the sprockets
    for x in (4, 11):
        for y in range(2, 14):
            c.px(x, y, 'iron', 4 if y % 2 else 2)
    for y0, r in ((2, 'bronze'), (8, 'bronze')):
        c.art(5, y0, ['.6655.', '655544', '65AA43', '54AA33', '443332', '.3322.'], r, 'void', 'void')
    for x in (5, 10):
        for y in (2, 7, 8, 13):
            c.px(x, y, 'iron', 3)
    c.pts('steel', 5, (7, 4), (8, 11)); c.pts('steel', 2, (8, 5), (7, 10))
    return c


@pair
def clutch_side(on):
    c = plain('tuff')
    c.window(3, 7, 12, 11, 'tuff')
    # two friction discs pulled apart on one axis
    c.v_(5, 7, 11, 'teal', 4); c.v_(6, 7, 11, 'teal', 3); c.px(5, 7, 'teal', 5); c.px(6, 11, 'teal', 1)
    c.v_(9, 7, 11, 'teal', 4); c.v_(10, 7, 11, 'teal', 2); c.px(9, 7, 'teal', 5); c.px(10, 11, 'teal', 1)
    c.h_(3, 4, 8, 'iron', 6); c.h_(11, 12, 8, 'iron', 5); c.h_(3, 4, 10, 'iron', 2); c.h_(11, 12, 10, 'iron', 2)
    c.h_(3, 4, 9, 'iron', 4); c.h_(11, 12, 9, 'iron', 4)
    c.rect(5, 3, 10, 5, 'void', 1); c.h_(5, 10, 5, 'tuff', 5)
    c.art(6, 3, ['5665', '4554'] if on else ['1221', '1110'], 'red')
    if on: c.pts('red', 2, (5, 3), (5, 4), (10, 3), (10, 4))
    return c


@pair
def reverser_side(on):
    c = plain('tuff')
    plate(c, 3, 6, 12, 12, 'tuff')
    c.rect(5, 2, 10, 4, 'void', 1)
    c.art(6, 2, ['5665', '4554'] if on else ['1221', '1110'], 'red')
    if on: c.pts('red', 2, (5, 2), (5, 3), (10, 2), (10, 3))
    # counter-rotating arrows
    c.art(3, 6, ['..6..', '.665.', '6.6.5', '..6..', '..5..', '..5..', '..4..'], 'canvas')
    c.art(8, 6, ['..5..', '..5..', '..5..', '..4..', '5.4.3', '.443.', '..3..'], 'teal')
    return c


@tex
def overdrive_side():
    c = plain('steel')
    plate(c, 3, 3, 12, 12, 'steel')
    chevrons(c, 4, 3, 2, True, 'amber', 3)
    c.art(6, 9, ['.65.', '6..4', '5..3', '.43.'], 'iron')
    return c


@tex
def reducer_side():
    c = plain('tuff')
    plate(c, 3, 3, 12, 12, 'tuff')
    c.art(5, 3, ['6.65.4', '.6..4.', '.5..3.', '5.43.3'], 'bronze')
    chevrons(c, 4, 5, 2, False, 'teal', 4)
    return c


def dial(c, metal):
    c.ring(5.0, 6.5, metal, 4)
    c.ring(5.0, 5.7, metal, 2, lit=-1)
    c.ring(0, 5.0, 'canvas', 5, lit=0)
    for x in range(5, 11): c.px(x, 3, 'canvas', 3)
    for y in range(5, 11): c.px(3, y, 'canvas', 3)
    c.pts('canvas', 3, (4, 4)); c.pts('canvas', 6, (11, 9), (10, 10), (9, 11), (10, 11), (11, 10))


@tex
def speed_gauge_face():
    c = casing('tuff'); dial(c, 'bronze')
    # tick marks, teal "fast" zone on the right
    c.pts('coal', 2, (4, 10), (3, 8), (4, 5), (6, 3), (8, 3))
    c.pts('coal', 4, (5, 10), (4, 8), (5, 5), (6, 4), (8, 4))
    c.pts('teal', 3, (10, 3), (10, 4), (11, 4), (12, 5), (11, 5), (12, 6), (12, 7), (12, 8), (12, 9), (12, 10), (11, 11), (11, 10))
    c.pts('teal', 4, (11, 6), (11, 7), (11, 8), (11, 9))
    c.pts('teal', 2, (7, 10), (7, 11), (7, 12), (8, 11))              # play mark
    c.art(7, 7, ['63', '31'], 'steel')
    return c


@tex
def stress_gauge_face():
    c = casing('tuff'); dial(c, 'steel')
    G = [(4, 11), (3, 10), (3, 9), (3, 8), (3, 7)]
    Y = [(3, 6), (3, 5), (4, 4), (5, 4), (5, 3), (6, 3), (7, 3), (8, 3)]
    Rr = [(9, 3), (10, 3), (10, 4), (11, 4), (12, 5), (12, 6), (12, 7), (12, 8), (12, 9), (12, 10), (11, 11)]
    for l, r, i in ((G, 'green', 4), (Y, 'amber', 4), (Rr, 'red', 4)):
        c.pts(r, i, *l)
    c.pts('green', 3, (4, 10), (4, 9)); c.pts('amber', 3, (4, 5), (6, 4)); c.pts('red', 3, (11, 5), (11, 10), (11, 9))
    # small weight pictogram
    c.pts('coal', 2, (7, 10), (8, 10)); c.h_(6, 9, 11, 'coal', 3)
    c.art(7, 7, ['63', '31'], 'steel')
    return c


@pair
def kinetic_sensor_side(on):
    c = plain('tuff')
    c.ring(3.6, 4.9, 'steel', 4); c.ring(3.0, 3.7, 'steel', 1, lit=-1)
    c.ring(0, 3.2, 'red', 1, lit=0)
    if on:
        c.art(5, 5, ['.3443.', '345543', '456654', '456654', '345543', '.3443.'], 'red')
    else:
        c.art(5, 5, ['.1111.', '122211', '123211', '122111', '111110', '.1110.'], 'red')
    c.px(6, 6, 'canvas', 6 if on else 3)
    for x, y in ((7, 2), (7, 12), (2, 7), (12, 7)):      # pick-up coils
        c.art(x, y, ['64', '42'], 'copper')
    return c


# ------------------------------------------------------------------ generators
def furnace(c, on, x0, y0, x1, y1):
    """Fire box: coal bed, flames when lit."""
    c.rect(x0, y0, x1, y1, 'void', 1)
    c.h_(x0, x1, y0, 'void', 0)
    if on:
        F = ['2.....2...', '32..2.32.2', '43.2343323', '5434554444', '6556665655']
        w, h = x1 - x0 + 1, y1 - y0 + 1
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                ch = F[max(0, 5 - (y1 - y) - 1)][(x - x0) % 10]
                c.px(x, y, 'amber', 1 if ch == '.' else int(ch))
    else:
        for x in range(x0, x1 + 1):
            c.px(x, y1, 'coal', (3, 2, 4, 3)[x % 4]); c.px(x, y1 - 1, 'coal', (1, 3, 2, 1)[x % 4])


@pair
def steam_engine_front(on):
    c = plain('copper')
    # pressure manifold on top
    c.h_(3, 12, 3, 'steel', 1); c.art(3, 3, ['5655555443', '3221122211'], 'bronze')
    c.px(5, 4, 'void', 1); c.px(10, 4, 'void', 1)
    # arched iron door
    D = ['..444444..', '.45555554.', '45......43', '45......43', '44......43', '44......32', '4333333332', '2222222221']
    c.art(3, 5, D, 'steel')
    c.rect(5, 7, 10, 10, 'void', 1)
    furnace(c, on, 5, 7, 10, 10)
    for x in (6, 9):                                     # grate bars
        c.v_(x, 7, 10, 'steel', 2)
    c.px(4, 6, 'steel', 6); c.px(3, 12, 'steel', 2)
    c.pts('bronze', 6, (4, 11), (11, 11)); c.pts('bronze', 5, (12, 8)); c.px(12, 9, 'bronze', 2)
    if on: c.h_(5, 10, 11, 'amber', 1); c.pts('amber', 2, (6, 11), (9, 11))
    return c


@tex
def steam_engine_side():
    c = plain('copper')
    # two vertical pressure pipes with a cross-over and a valve wheel
    for x in (4, 10):
        for dx, i in enumerate((5, 4, 2)):
            c.v_(x + dx - (0 if x == 4 else 0), 3, 12, 'bronze', i)
        c.v_(x + 3 if x == 4 else x - 1, 4, 12, 'copper', 1 if x == 4 else 2)
        for y in (4, 11):
            c.h_(x - 1 if x == 4 else x, x + 2, y, 'steel', 5); c.px(x + 2, y, 'steel', 2)
            c.h_(x, x + 2, y + 1, 'steel', 1)
    c.h_(7, 9, 7, 'bronze', 5); c.h_(7, 9, 8, 'bronze', 4); c.h_(7, 9, 9, 'bronze', 2)
    c.art(6, 6, ['.55.', '5AA4', '4AA3', '.33.'], 'red', 'void', 'bronze')
    c.art(7, 7, ['64', '42'], 'bronze')
    return c


@tex
def steam_engine_top():
    c = plain('copper')
    c.ring(4.0, 5.2, 'steel', 4); c.ring(3.2, 4.0, 'steel', 1, lit=-1)
    c.ring(0, 3.2, 'iron', 4); c.ring(0, 1.5, 'bronze', 4)
    c.px(7, 7, 'bronze', 6); c.px(8, 8, 'bronze', 2)
    for x, y in ((7, 3), (12, 7), (8, 12), (3, 8)): c.px(x, y, 'bronze', 6)
    return c


@pair
def thermal_engine_side(on):
    c = plain('tuff')
    # copper heat fins around an ember core
    c.window(4, 3, 11, 12, 'tuff')
    for n, y in enumerate((3, 5, 7, 9, 11)):
        c.h_(4, 11, y, 'copper', 5); c.px(11, y, 'copper', 2); c.px(4, y, 'copper', 6)
        c.h_(4, 11, y + 1, 'void', 0)
        if on:
            for x in range(5, 11): c.px(x, y + 1, 'amber', (2, 3, 5, 5, 3, 2)[x - 5])
            c.px(4, y + 1, 'amber', 0); c.px(11, y + 1, 'amber', 0)
    for y in (3, 5, 7, 9, 11):
        c.px(7, y, 'steel', 5); c.px(8, y, 'steel', 3)
    return c


@tex
def thermal_engine_bottom():
    c = plain('tuff')
    c.window(3, 3, 12, 12, 'tuff')
    for x in (3, 5, 7, 9, 11):
        c.v_(x, 3, 12, 'steel', 4); c.px(x, 3, 'steel', 6); c.v_(x + 1, 3, 12, 'void', 0)
        c.v_(x + 1, 6, 9, 'amber', 0); c.pts('amber', 1, (x + 1, 7), (x + 1, 8))
    for y in (5, 10):
        c.h_(3, 12, y, 'steel', 5); c.h_(3, 12, y + 1, 'steel', 2)
    return c


SPIRAL = ['..555555..', '.5......4.', '5..5555..4', '5.5....4.4', '5.5.54.4.4',
          '5.5.4..4.3', '4.4.4444.3'[:10], '4..4....3.'[:10], '.4..33333.'[:10], '..33......'[:10]]


@pair
def spring_motor_side(on):
    c = plain('bronze')
    c.ring(5.0, 6.2, 'bronze', 5); c.ring(4.7, 5.3, 'bronze', 1, lit=0)
    c.ring(0, 4.8, 'void', 1, lit=0)
    S = ['..6555..',
         '.5....5.',
         '6..55..4',
         '5.5..4.4',
         '5.4.44.4',
         '5..4...3',
         '.4....3.',
         '..4433..']
    r = 'blue' if on else 'steel'
    c.art(4, 4, S, r)
    if on:                                               # halo between the coils
        for y in range(4, 12):
            for x in range(4, 12):
                if c.p[y][x][0] == 'void': c.px(x, y, 'blue', 0)
        c.px(7, 7, 'blue', 6)
    c.art(7, 7, ['65', '53'], 'bronze' if not on else 'blue')
    return c


@tex
def spring_motor_top():
    c = plain('bronze')
    c.ring(3.8, 5.2, 'steel', 4); c.ring(0, 3.8, 'bronze', 3, lit=-1); c.ring(0, 2.2, 'steel', 1, lit=0)
    # square winding socket and direction arrow
    c.rect(6, 6, 9, 9, 'void', 0); c.pts('steel', 5, (6, 9), (9, 9), (9, 6), (7, 9), (8, 9)); c.pts('steel', 3, (9, 7), (9, 8))
    c.pts('red', 4, (5, 4), (6, 3), (7, 3), (8, 3), (9, 3), (10, 4)); c.pts('red', 5, (10, 5), (10, 3), (9, 5)) ; c.px(11, 5, 'red', 3)
    return c


@tex
def creative_motor_side():
    c = casing('purple')
    c.rect(4, 4, 11, 11, 'purple', 1)
    c.ring(4.4, 5.4, 'purple', 4); c.ring(0, 4.4, 'purple', 0, lit=0)
    # four-pointed star with an impossible teal core
    c.art(3, 3, ['....66....', '....65....', '....65....', '...6655...', '6666555555', '5555444444'[:10], '...5544...',
                 '....54....', '....54....', '....44....'], 'purple')
    c.art(6, 6, ['.55.', '5664', '5643', '.43.'], 'teal')
    c.pts('teal', 4, (5, 5), (10, 5), (5, 10), (10, 10))
    return c


# ------------------------------------------------------------------ processing machines
@tex
def millstone_top():
    c = plain('tuff')
    c.ring(5.2, 6.5, 'granite', 4); c.ring(3.9, 5.2, 'granite', 3, lit=-1)
    c.ring(2.8, 3.9, 'granite', 1, lit=-1); c.ring(0, 2.8, 'void', 0, lit=0)
    for x, y in ((7, 2), (13, 7), (8, 13), (2, 8), (11, 3), (12, 11), (3, 4), (4, 12)):   # dressing grooves
        c.px(x, y, 'granite', 1)
    c.pts('flour', 3, (5, 10), (6, 11), (10, 4), (11, 6)); c.pts('flour', 1, (4, 9), (10, 11))
    return c


@tex
def millstone_side():
    c = plain('tuff')
    c.window(2, 5, 13, 10, 'tuff')
    c.h_(1, 14, 4, 'tuff', 1); c.h_(1, 14, 11, 'tuff', 5)
    # two stones turning on each other
    for y, i in ((5, 5), (6, 4), (7, 2), (8, 0), (9, 4), (10, 3)):
        c.h_(2, 13, y, 'granite', i)
    for x in (3, 6, 9, 12):
        c.pts('granite', 2, (x, 5), (x, 6)); c.pts('granite', 1, (x + 1, 9), (x, 10))
        c.pts('granite', 6, (x - 1, 5))
    c.h_(2, 13, 8, 'void', 0); c.pts('flour', 3, (5, 8), (6, 8), (9, 8), (12, 8)); c.pts('flour', 4, (10, 8), (3, 8))
    c.h_(4, 11, 3, 'tuff', 2); c.h_(4, 11, 12, 'tuff', 4)
    return c


@tex
def crusher_side():
    c = plain('steel')
    c.window(3, 3, 12, 9, 'steel')
    # spiked roll seen end-on, rubble around it
    c.art(4, 3, ['..5.5...', '.655554.', '..5AA4..', '655AA443', '.554433.', '.5.44.3.', '...3....'], 'iron', 'void', 'void')
    c.pts('granite', 5, (3, 3), (4, 3), (11, 4)); c.pts('granite', 3, (3, 4), (12, 4), (3, 9), (4, 9), (11, 9), (12, 9)); c.pts('granite', 4, (12, 8), (3, 8))
    # hazard strip
    for x in range(3, 13):
        for y in (11, 12):
            c.px(x, y, *(('yellow', 4 if y == 11 else 3) if (x + y) % 4 < 2 else ('coal', 1)))
    return c


@tex
def crusher_top():
    c = casing('steel')
    c.window(3, 3, 12, 12, 'steel')
    J = ['5550001444', '4555010443', '5550001444', '4545010343', '5550001444',
         '4555010443', '5550001444', '4545010343', '5550001444', '3433010332']
    c.art(3, 3, J, 'iron')
    for y in range(3, 13):
        for x in range(3, 13):
            if c.p[y][x][1] < 2: c.px(x, y, 'void', 0 if x == 7 else 1)
    c.h_(3, 12, 3, 'steel', 1)
    for y in range(4, 13, 2):                             # tooth flanks
        c.px(3, y, 'steel', 4); c.px(4, y, 'steel', 5); c.px(11, y, 'steel', 3); c.px(12, y, 'steel', 3)
    return c


@tex
def press_side():
    c = plain('steel')
    # guide columns and ram
    for x in (3, 11):
        c.v_(x, 3, 12, 'bronze', 5); c.v_(x + 1, 3, 12, 'bronze', 2)
    c.window(6, 3, 9, 12, 'steel')
    c.v_(6, 3, 8, 'iron', 5); c.v_(7, 3, 8, 'iron', 6); c.v_(8, 3, 8, 'iron', 4); c.v_(9, 3, 8, 'iron', 2)
    c.h_(5, 10, 8, 'steel', 6); c.h_(5, 10, 9, 'steel', 4); c.h_(5, 10, 10, 'steel', 2)
    c.pts('steel', 1, (6, 11), (7, 11), (8, 11), (9, 11)); c.h_(6, 9, 12, 'bronze', 4)
    return c


@tex
def mixer_side():
    c = plain('copper')
    c.window(4, 4, 11, 11, 'copper')
    # vortex emblem in enamel
    c.art(4, 4, ['.45555..', '45.....5', '4..555.4', '..4..4.4', '3.4.4..3', '3.444..3', '3.....32', '..33332.'], 'teal')
    for x, y in ((7, 3), (8, 12), (3, 8), (12, 7)): c.px(x, y, 'copper', 6)
    return c


@tex
def basin_side():
    c = casing('copper')
    # barrel shape: rolled rim, belly with two hoops
    for y, i in enumerate((6, 5, 3, 1, 4, 4, 4, 4, 4, 4, 3, 3, 3, 1, 4, 2)):
        c.h_(0, 15, y, 'copper', i)
    for y in range(4, 13):
        c.px(0, y, 'copper', 5); c.px(1, y, 'copper', 5); c.px(14, y, 'copper', 3); c.px(15, y, 'copper', 2)
    for y in (6, 11):
        c.h_(0, 15, y, 'bronze', 5); c.h_(0, 15, y + 1, 'bronze', 2)
        for x in (2, 7, 12): c.px(x, y, 'bronze', 6); c.px(x + 1, y + 1, 'bronze', 1)
    c.v_(7, 8, 10, 'copper', 2); c.v_(8, 8, 10, 'copper', 5); c.v_(7, 4, 5, 'copper', 2); c.v_(8, 4, 5, 'copper', 5)
    strokes(c, 'copper', [(4, 3, 3, 5), (9, 3, 2, 5), (9, 11, 2, 3), (5, 11, 2, 3)])
    c.pts('teal', 3, (4, 8), (5, 8), (4, 9), (12, 13), (13, 13)); c.px(3, 8, 'teal', 4)
    return c


@tex
def depot_top():
    c = plain('tuff')
    c.ring(5.0, 6.4, 'bronze', 4); c.ring(4.3, 5.2, 'steel', 1, lit=-1)
    c.ring(0, 4.3, 'steel', 4, lit=-1); c.ring(1.8, 2.8, 'steel', 3, lit=-1); c.ring(0, 1.8, 'steel', 5, lit=0)
    c.px(7, 7, 'steel', 6); c.px(8, 8, 'steel', 4)
    return c


@tex
def depot_side():
    c = plain('tuff')
    # table top band + pedestal
    c.h_(0, 15, 0, 'bronze', 5); c.h_(0, 15, 1, 'bronze', 4); c.h_(0, 15, 2, 'bronze', 2); c.h_(0, 15, 3, 'tuff', 1)
    for x in (2, 7, 12): c.px(x, 1, 'bronze', 6); c.px(x + 1, 2, 'bronze', 1)
    c.rect(5, 5, 10, 12, 'tuff', 4); c.v_(5, 5, 12, 'tuff', 6); c.v_(10, 5, 12, 'tuff', 2); c.v_(11, 5, 12, 'tuff', 1)
    c.h_(5, 10, 8, 'steel', 5); c.h_(5, 10, 9, 'steel', 2)
    return c


@tex
def saw_side():
    c = plain('steel')
    # half of the blade behind a guard
    c.window(3, 3, 12, 8, 'steel')
    c.art(3, 3, ['...5.6.5..', '.6.55555.4', '.55566555.', '6555555544', '.555AA544.', '6555AA5443'], 'iron', 'void', 'void')
    c.pts('bronze', 5, (7, 7), (8, 7)); c.pts('bronze', 3, (7, 8), (8, 8))
    c.art(3, 10, ['5555555555', '4444444443', '2222222221'], 'steel')
    bolts(c, 'bronze', (4, 11), (7, 11), (11, 11))
    return c


@tex
def saw_top():
    c = plain('steel')
    c.window(2, 7, 13, 8, 'steel')
    # guide rollers and hazard marks beside the slot
    for x in range(3, 13):
        for y in (4, 11):
            c.px(x, y, *(('yellow', 4) if (x + (0 if y == 4 else 1)) % 4 < 2 else ('coal', 1)))
    c.h_(3, 12, 3, 'steel', 1); c.h_(3, 12, 5, 'steel', 4); c.h_(3, 12, 10, 'steel', 3)
    c.h_(2, 13, 6, 'steel', 1); c.h_(2, 13, 9, 'steel', 6)
    return c


@tex
def drill_side():
    c = plain('steel')
    # cone emblem pointing along the bore
    c.window(3, 3, 12, 8, 'steel')
    c.art(3, 3, ['....65....', '..665543..', '..544333..', '...6543...', '...5433...', '....64....'], 'iron')
    for x in range(3, 13):
        for y in (10, 11, 12):
            c.px(x, y, *(('yellow', 5 if y == 10 else 4 if y == 11 else 3) if (x - y) % 6 < 3 else ('coal', 2 if y < 12 else 1)))
    return c


@tex
def fan_side():
    c = plain('steel')
    for y in (3, 6, 9):                                   # louvres
        c.h_(4, 11, y, 'steel', 6); c.h_(4, 11, y + 1, 'steel', 4); c.h_(4, 11, y + 2, 'void', 0)
        c.px(3, y, 'steel', 1); c.px(3, y + 1, 'steel', 1); c.px(3, y + 2, 'steel', 1)
        c.px(11, y, 'steel', 4); c.px(11, y + 1, 'steel', 3)
    c.h_(3, 12, 12, 'steel', 4)
    for y in (4, 7, 10): c.pts('teal', 4, (5, y)); c.px(6, y, 'teal', 3)
    return c


@tex
def placer_front():
    c = plain('tuff')
    c.window(5, 5, 10, 10, 'tuff')
    c.rect(5, 5, 10, 10, 'void', 0); c.h_(5, 10, 10, 'void', 2)
    # four bronze fingers closing on the opening
    F = ['55......54', '565....543', '.565..443.', '..55..33..', '..........', '..........', '..44..22..', '.544..332.', '544....332', '43......21']
    c.art(3, 3, F, 'bronze')
    return c


@tex
def placer_side():
    c = plain('tuff')
    plate(c, 3, 4, 12, 9, 'tuff')
    # arrow pushing a block out
    c.art(3, 4, ['...5..6555', '....5.6443', '555554.443'[:6] + '5443', '444443'[:6] + '5443', '....3.5443', '...3..3332'], 'canvas')
    for y in range(4, 10):
        for x in range(3, 9):
            if c.p[y][x][0] == 'canvas': c.px(x, y, 'teal', c.p[y][x][1])
    c.h_(3, 12, 11, 'steel', 5); c.h_(3, 12, 12, 'steel', 2)
    return c


@tex
def harvester_side():
    c = plain('tuff')
    c.window(4, 3, 11, 12, 'tuff')
    c.rect(4, 3, 11, 12, 'green', 1); c.h_(4, 11, 3, 'green', 0); c.v_(4, 3, 12, 'green', 0)
    # wheat ear in enamel
    c.art(4, 3, ['...55...', '..5665..', '.5.54.4.', '.65..54.', '..5544..', '.5.54.4.', '.65..54.', '..5544..', '...43...', '...43...'], 'yellow')
    return c


@tex
def magnet_side():
    c = plain('steel')
    M = ['..555554..', '.55444443.', '5544443433', '554....433', '554....433', '554....433', '443....332', 'gge....ffd', 'ffe....eec', 'ddc....ccb']
    c.shade(4, 4, 11, 11, -1)
    c.art(3, 3, M, 'red', 'iron')
    for y in range(6, 13): c.px(6, y, 'steel', 1)
    c.pts('blue', 5, (8, 8), (9, 10), (8, 11)); c.pts('blue', 4, (7, 9), (8, 9), (8, 12))
    return c


@tex
def magnet_top():
    c = plain('steel')
    c.raised(3, 3, 7, 12, 'red', 3); c.raised(8, 3, 12, 12, 'iron', 4)
    c.v_(7, 3, 12, 'red', 1)
    # copper coil lashing across both poles
    for y in (6, 8):
        c.h_(3, 12, y, 'copper', 5); c.h_(3, 12, y + 1, 'copper', 2)
        for x in range(3, 13, 2): c.px(x, y, 'copper', 6)
    return c


@tex
def blade_rotor_side():
    c = plain('steel')
    c.window(3, 3, 12, 12, 'steel')
    X = ['66......56', '465....564', '.465..564.', '..465564..', '...4664...', '...5645...', '..564345..', '.564..345.', '564....345', 'ge......eg']
    X[9] = 'dc......cd'; X[8] = 'fe4....3ef'
    c.art(3, 3, X, 'iron', 'bronze')
    c.art(7, 7, ['64', '42'], 'red')
    return c


def crucible_glow(c, on):
    # viewing slot of a crucible
    M = ['3445443443', '4566556654', '5666666665', '4555555554'] if on else None
    for y in range(4):
        for x in range(8):
            if on: c.px(4 + x, 7 + y, 'amber', int(M[y][x + 1]))
            else: c.px(4 + x, 7 + y, 'void', 0 if y == 0 else 1)
    if not on:
        for x, i in zip(range(4, 12), (2, 3, 2, 4, 3, 2, 3, 2)): c.px(x, 10, 'coal', i)
        for x in (5, 8, 9): c.px(x, 9, 'coal', 2)


def brickwork(c, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            row = (y - y0) // 3
            k = (x + (0 if row % 2 else 3)) % 6
            v = (y - y0) % 3
            if v == 2 or k == 5: c.px(x, y, 'brick', 1)
            else: c.px(x, y, 'brick', (5 if v == 0 else 4) - (x // 6 + row) % 2)


@pair
def alloy_smelter_front(on):
    c = casing('steel')
    brickwork(c, 3, 3, 12, 12)
    c.window(4, 7, 11, 10, 'steel')
    c.h_(3, 12, 6, 'steel', 5); c.h_(3, 12, 5, 'steel', 6); c.v_(3, 6, 11, 'steel', 4); c.v_(12, 6, 11, 'steel', 2); c.h_(3, 12, 11, 'steel', 3)
    c.pts('steel', 2, (3, 5), (12, 5))
    crucible_glow(c, on)
    for x in (6, 9): c.v_(x, 7, 10, 'steel', 1)
    c.h_(6, 9, 12, 'steel', 2); c.pts('bronze', 6, (5, 5), (10, 5))
    c.art(6, 3, ['1111', '0000'], 'void')
    if on: c.h_(6, 9, 4, 'amber', 2); c.h_(6, 9, 12, 'amber', 1)
    return c


@tex
def alloy_smelter_side():
    c = casing('steel')
    brickwork(c, 3, 3, 12, 12)
    c.h_(2, 13, 7, 'steel', 6); c.h_(2, 13, 8, 'steel', 2)
    c.pts('bronze', 5, (4, 7), (8, 7), (11, 7)); c.pts('bronze', 2, (4, 8), (8, 8), (11, 8))
    return c


@tex
def alloy_smelter_top():
    c = casing('steel')
    brickwork(c, 3, 3, 12, 12)
    c.ring(4.0, 5.4, 'steel', 4); c.ring(3.1, 4.0, 'void', 1, lit=0); c.ring(0, 3.2, 'void', 0, lit=0)
    c.pts('amber', 1, (7, 8), (8, 9), (9, 7), (6, 7), (8, 6)); c.pts('amber', 2, (7, 7), (8, 8)); c.px(8, 7, 'amber', 3)
    return c


@tex
def centrifuge_side():
    c = plain('steel')
    c.window(4, 4, 11, 11, 'steel')
    for x in range(4, 12): c.v_(x, 4, 11, 'iron', (2, 3, 5, 6, 4, 3, 2, 1)[x - 4])
    for y in (5, 7, 9):
        for x in ((5, 7, 9) if y != 7 else (6, 8, 10)): c.px(x, y, 'void', 1)
    c.h_(4, 11, 4, 'steel', 1); c.h_(4, 11, 11, 'bronze', 3); c.h_(4, 11, 10, 'bronze', 5)
    c.h_(5, 10, 13, 'teal', 3); c.pts('teal', 5, (5, 13), (6, 13))
    return c


@tex
def centrifuge_top():
    c = plain('steel')
    c.ring(5.2, 6.5, 'bronze', 4); c.ring(4.4, 5.2, 'steel', 1, lit=-1); c.ring(0, 4.4, 'steel', 4)
    # three-armed lid clamp
    for a in (-90, 30, 150):
        t = math.radians(a)
        for r in (1, 2, 3, 4):
            c.px(round(7.5 + math.cos(t) * r), round(7.5 + math.sin(t) * r), 'iron', 5 if r < 4 else 3)
    c.ring(0, 1.6, 'bronze', 4); c.px(7, 7, 'bronze', 6); c.px(8, 8, 'bronze', 2)
    return c


@tex
def rolling_mill_side():
    c = plain('steel')
    c.window(4, 3, 11, 12, 'steel')
    for y in (3, 8):
        c.art(5, y, ['.4654.'[0:6], '465543', '55AA33', '54AA32', '.3322.'], 'iron', 'void', 'void')
        c.pts('bronze', 5, (7, y + 2)); c.pts('bronze', 3, (8, y + 3))
    c.h_(3, 12, 7, 'copper', 5); c.h_(4, 12, 8, 'copper', 2); c.px(3, 7, 'copper', 6)
    return c


@tex
def rolling_mill_top():
    c = plain('steel')
    c.window(3, 5, 12, 10, 'steel')
    for y, i in zip(range(5, 11), (2, 4, 6, 5, 3, 1)): c.h_(3, 12, y, 'iron', i)
    c.pts('iron', 3, (5, 7), (6, 7), (9, 8)); c.pts('red', 4, (3, 6), (3, 7))
    c.h_(3, 12, 3, 'steel', 2); c.h_(3, 12, 12, 'steel', 4)
    for x in (4, 7, 11): c.pts('bronze', 6, (x, 3), (x, 12))
    return c


@tex
def sprinkler_side():
    c = plain('copper')
    c.window(4, 4, 11, 11, 'copper')
    c.rect(4, 4, 11, 11, 'blue', 0); c.h_(4, 11, 4, 'void', 0)
    # droplet emblem
    c.art(4, 4, ['...55...', '...54...', '..5443..', '.565433.', '.564332.', '.554332.', '..4332..', '........'], 'blue')
    return c


@tex
def fisher_front():
    c = plain('copper')
    c.ring(4.9, 6.3, 'bronze', 4); c.ring(4.3, 5.0, 'bronze', 1, lit=-1); c.ring(0, 4.4, 'blue', 1, lit=0)
    c.art(4, 8, ['34433443', '22222222', '.122221.', '..1111..'], 'blue')
    # hook on a line
    c.v_(8, 3, 7, 'canvas', 5); c.pts('iron', 6, (8, 8), (8, 9), (5, 8)); c.pts('iron', 5, (8, 10), (5, 9), (7, 11), (6, 11)); c.px(5, 10, 'iron', 4); c.px(7, 7, 'bronze', 5)
    c.pts('blue', 3, (5, 5), (6, 5)); c.px(5, 6, 'blue', 2)
    return c


@tex
def fisher_side():
    c = plain('copper')
    c.window(3, 5, 12, 11, 'copper')
    c.rect(3, 5, 12, 11, 'blue', 0); c.h_(3, 12, 5, 'void', 0)
    c.art(3, 6, ['.5..4555..', '.54555554.', '..55555A54', '.434444443', '.3..3333..'], 'teal', 'void', 'void')
    c.pts('teal', 6, (8, 7)); c.pts('teal', 3, (7, 8), (7, 9))
    c.h_(4, 11, 3, 'copper', 3)
    return c


@tex
def winder_side():
    c = plain('bronze')
    c.window(3, 4, 12, 11, 'bronze')
    # coil spring lying in a cradle
    for x in range(3, 13):
        k = x % 2
        for y in range(5, 10):
            c.px(x, y, 'steel', ((4, 6, 5, 4, 2) if k else (1, 1, 2, 1, 0))[y - 5])
    c.h_(3, 12, 10, 'wood', 5); c.h_(3, 12, 11, 'wood', 2)
    c.v_(3, 5, 9, 'bronze', 5); c.v_(12, 5, 9, 'bronze', 3)
    return c


@tex
def winder_top():
    c = plain('bronze')
    c.window(4, 3, 11, 12, 'bronze')
    for y in range(3, 13):                                # slanted windings seen from above
        for x in range(4, 12):
            k = (y * 2 + (x - 4) // 3) % 4
            d = (2, 5, 6, 6, 5, 4, 3, 1)[x - 4]
            c.px(x, y, 'steel', d if k < 2 else max(0, d - 4))
    c.h_(4, 11, 3, 'wood', 4); c.h_(4, 11, 12, 'wood', 3)
    c.pts('blue', 5, (7, 3), (8, 3)); c.pts('blue', 3, (7, 12), (8, 12))
    return c


# ------------------------------------------------------------------ logistics
@tex
def splitter_top():
    c = plain('tuff')
    plate(c, 3, 3, 12, 12, 'tuff')
    # in from the south, out to west / north / east
    c.art(3, 3, ['....65....', '...6554...', '..655443..', '.6..54..4.', '6655554443', '5555444433', '.5..43..3.',
                 '....43....', '....43....', '....32....'], 'teal')
    c.art(7, 7, ['65', '53'], 'bronze')
    return c


@tex
def splitter_side():
    c = plain('tuff')
    c.window(4, 6, 11, 12, 'tuff')
    c.rect(4, 6, 11, 12, 'void', 0)
    c.v_(7, 6, 12, 'bronze', 5); c.v_(8, 6, 12, 'bronze', 2)
    c.h_(4, 11, 11, 'rubber', 4); c.h_(4, 11, 12, 'rubber', 2)
    c.pts('bronze', 6, (7, 6)); c.h_(4, 6, 4, 'teal', 4); c.h_(9, 11, 4, 'teal', 4); c.pts('teal', 5, (4, 4), (9, 4))
    return c


def chute(r='steel'):
    c = casing('steel')
    # folded sheet duct: ribs run downwards
    c.rect(3, 3, 12, 12, 'steel', 3)
    for x in (3, 7, 11):
        c.v_(x, 3, 12, 'steel', 5); c.v_(x + 1, 3, 12, 'steel', 1)
    c.h_(3, 12, 3, 'steel', 1)
    for y in (7,):
        c.h_(1, 14, y, 'steel', 6); c.h_(1, 14, y + 1, 'steel', 2)
    return c


@tex
def chute_side():
    c = chute()
    chevrons(c, 4, 8, 1, False, 'teal', 4)
    return c


@tex
def filter_chute_side():
    c = chute()
    c.window(4, 4, 11, 11, 'bronze')
    for y in range(4, 12):                                # sieve mesh
        for x in range(4, 12):
            if x % 2 == 0 or y % 2 == 0: c.px(x, y, 'bronze', 4 if x % 2 == 0 and y % 2 == 0 else 3)
            else: c.px(x, y, 'void', 0)
    c.h_(3, 12, 3, 'bronze', 5); c.v_(3, 3, 12, 'bronze', 5); c.h_(3, 12, 12, 'bronze', 2); c.v_(12, 3, 12, 'bronze', 2)
    for p in ((3, 3), (12, 3), (3, 12), (12, 12)): c.px(*p, 'bronze', 6)
    c.art(6, 6, ['.55.', '5654', '4543', '.33.'], 'teal')
    return c


@tex
def chute_top():
    c = casing('steel')
    c.window(3, 3, 12, 12, 'steel')
    c.rect(3, 3, 12, 12, 'void', 0)
    c.h_(3, 12, 3, 'steel', 1); c.h_(4, 11, 4, 'steel', 0); c.v_(3, 3, 12, 'steel', 1); c.v_(12, 4, 12, 'steel', 3); c.h_(4, 12, 12, 'steel', 3)
    c.v_(11, 5, 11, 'steel', 1); c.h_(5, 11, 11, 'steel', 1)
    return c


@tex
def extractor_front():
    c = plain('copper')
    # protruding mouth with rubber flaps
    c.raised(3, 3, 12, 12, 'bronze', 4)
    c.window(5, 5, 10, 10, 'bronze'); c.rect(5, 5, 10, 10, 'void', 0)
    for x in (5, 7, 9):
        c.v_(x, 5, 9, 'rubber', 4); c.v_(x + 1, 5, 9, 'rubber', 2)
    c.h_(5, 10, 5, 'rubber', 1)
    for p in ((4, 4), (11, 4), (4, 11), (11, 11)): c.px(*p, 'bronze', 6)
    return c


@tex
def extractor_back():
    c = plain('copper')
    c.raised(3, 3, 12, 12, 'steel', 4)
    c.window(4, 4, 11, 11, 'steel'); c.rect(4, 4, 11, 11, 'void', 0)
    # suction funnel
    c.ring(3.6, 4.6, 'steel', 2, lit=-1); c.ring(2.6, 3.6, 'void', 3, lit=-1); c.ring(0, 2.6, 'void', 0, lit=0)
    for p in ((4, 4), (11, 4), (4, 11), (11, 11)): c.px(*p, 'steel', 5)
    c.pts('steel', 5, (7, 4), (8, 4)); c.pts('steel', 4, (4, 7), (4, 8), (11, 7), (11, 8), (7, 11), (8, 11))
    return c


@tex
def extractor_side():
    c = plain('copper')
    c.h_(3, 12, 5, 'bronze', 5); c.h_(3, 12, 6, 'bronze', 2); c.h_(3, 12, 10, 'bronze', 5); c.h_(3, 12, 11, 'bronze', 2)
    c.rect(3, 7, 12, 9, 'void', 1); c.h_(3, 12, 7, 'void', 0)
    for x in (4, 7, 10):                                   # arrows flowing up the tube
        c.pts('teal', 5, (x, 7)); c.pts('teal', 5, (x + 1, 8)); c.pts('teal', 3, (x, 9))
        c.px(x, 8, 'teal', 4)
    return c


@tex
def vault_front():
    c = casing('steel')
    c.raised(2, 2, 13, 13, 'steel', 4)
    c.ring(5.0, 6.0, 'steel', 1, lit=0); c.ring(0, 5.0, 'steel', 4); c.ring(3.9, 5.0, 'steel', 5)
    # hand wheel
    c.ring(2.4, 3.5, 'bronze', 4)
    c.h_(4, 11, 7, 'bronze', 5); c.h_(4, 11, 8, 'bronze', 3); c.v_(7, 4, 11, 'bronze', 5); c.v_(8, 4, 11, 'bronze', 3)
    c.art(7, 7, ['64', '42'], 'red')
    for x, y in ((2, 2), (13, 2), (2, 13), (13, 13)): c.px(x, y, 'bronze', 5)
    c.pts('steel', 6, (13, 5), (13, 10)); c.pts('steel', 0, (13, 6), (13, 11))
    return c


@tex
def vault_side():
    c = casing('steel')
    for x in (3, 8):                                       # vertical strongbox ribs
        c.raised(x, 3, x + 4, 12, 'steel', 4)
        c.pts('bronze', 5, (x + 2, 5), (x + 2, 10)); c.pts('steel', 1, (x + 2, 6), (x + 2, 11))
    c.h_(3, 12, 7, 'steel', 2); c.h_(3, 12, 8, 'steel', 5)
    return c


@tex
def vault_top():
    c = casing('steel')
    c.rect(3, 3, 12, 12, 'steel', 3)
    # tread plate
    for y in range(3, 13):
        for x in range(3, 13):
            k = ((x - 3) % 4, (y - 3) % 4)
            if k in ((0, 1), (1, 0)): c.px(x, y, 'steel', 5)
            elif k in ((2, 2), (3, 3)): c.px(x, y, 'steel', 5)
            elif k in ((1, 1), (3, 2), (2, 3)): c.px(x, y, 'steel', 2) if k != (2, 3) else None
    c.h_(3, 12, 3, 'steel', 1); c.v_(3, 3, 12, 'steel', 1)
    return c


@tex
def ejector_top():
    c = plain('tuff')
    c.raised(2, 2, 13, 13, 'steel', 4)
    c.h_(3, 12, 12, 'steel', 1); c.h_(3, 12, 11, 'steel', 5)
    plate(c, 4, 4, 11, 9, 'steel')
    chevrons(c, 4, 4, 1, True, 'amber', 3); c.pts('amber', 3, (7, 8), (6, 9), (7, 9)); c.pts('amber', 2, (8, 8), (9, 9), (8, 9))
    c.pts('bronze', 6, (3, 3), (12, 3)); c.pts('bronze', 5, (4, 12), (7, 12), (8, 12), (11, 12))
    return c


@tex
def ejector_side():
    c = plain('tuff')
    c.window(3, 4, 12, 11, 'tuff')
    c.h_(3, 12, 4, 'steel', 6); c.h_(3, 12, 5, 'steel', 3)
    # zig-zag springs under the plate
    c.art(3, 6, ['55......55', '..55..55..', '....54....', '..44..44..', '44......33'], 'iron')
    c.art(3, 6, ['.6......6.', '...6..5...', '.....3....', '...3..3...', '.3......2.'], 'iron')
    c.h_(3, 12, 11, 'steel', 4)
    return c


# ------------------------------------------------------------------ fluids
@tex
def tank_top():
    c = plain('copper')
    c.raised(3, 3, 12, 12, 'copper', 4)
    c.ring(2.9, 4.1, 'bronze', 4); c.ring(0, 2.9, 'steel', 2, lit=-1); c.ring(0, 1.5, 'steel', 5, lit=0); c.px(8, 8, 'steel', 3)
    return c


@tex
def pump_side():
    c = plain('copper')
    c.window(4, 3, 11, 12, 'copper')
    c.rect(4, 3, 11, 12, 'blue', 0); c.h_(4, 11, 3, 'void', 0); c.v_(4, 3, 12, 'void', 1)
    c.art(4, 3, ['...55...', '..5554..', '.555443.', '55544433', '...54...', '...54...', '........', '...54...', '...43...', '........'], 'blue')
    return c


@tex
def pump_front():
    c = plain('copper')
    c.ring(4.7, 6.2, 'steel', 4); c.ring(4.0, 4.8, 'steel', 1, lit=-1); c.ring(0, 4.0, 'void', 1, lit=0)
    # impeller
    c.art(4, 4, ['..66....', '..665..5', '...65.55', '665..554', '655..433', '55.43...', '5..433..', '....33..'], 'copper')
    c.art(7, 7, ['64', '42'], 'bronze')
    return c
