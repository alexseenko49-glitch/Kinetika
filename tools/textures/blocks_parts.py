"""Moving parts, generators, fluid parts and other non-casing block textures."""
from lib import C
from casings import casing, plain, port, lamp, gear
from blocks_base import strokes

B = {}


def tex(f):
    B[f.__name__] = f
    return f


# ------------------------------------------------------------------ rods and wheels
@tex
def shaft():
    c = C(16)
    # four 4px rods side by side; 6..9 is the visible one and carries the key-way
    for x0 in (2, 6, 10, 14):
        for dx, i in enumerate((4, 5, 4, 2)):
            c.v_((x0 + dx) % 16, 0, 15, 'steel', i)
    for x0 in (6, 14):
        c.v_((x0 + 1) % 16, 0, 15, 'steel', 6)
        c.v_((x0 + 2) % 16, 0, 15, 'steel', 1)          # key-way groove
        for y in (3, 4, 11, 12):                         # brass keys sitting in the groove
            c.px((x0 + 2) % 16, y, 'bronze', 5 if y in (3, 11) else 3)
        c.pts('steel', 4, *[((x0 + 1) % 16, y) for y in (0, 7, 8, 15)])
    for x0 in (2, 10):
        for y in (1, 9):
            c.pts('steel', 3, (x0, y), (x0 + 1, y), (x0 + 1, y + 1), (x0 + 2, y + 1), (x0 + 2, y + 2), (x0 + 3, y + 2))
        c.pts('steel', 6, (x0 + 1, 5), (x0 + 1, 6), (x0 + 1, 13), (x0 + 1, 14))
    return c


@tex
def shaft_end():
    c = C(16)
    for by in range(4):
        for bx in range(4):
            c.art((bx * 4 + 2) % 16 if bx < 3 else 14, by * 4 + 2 if by < 3 else 14, ['5554', '5113', '5114', '4332'], 'steel')
    for y in range(16):
        for x in range(16):
            u, v = (x - 6) % 4, (y - 6) % 4
            c.art(x, y, [['5654', '6143', '5412', '4321'][v][u]], 'steel')
    c.art(6, 6, ['6554', '51a3'.replace('a', '3'), '5312', '4322'], 'steel')
    c.px(7, 7, 'bronze', 5); c.px(8, 8, 'bronze', 3); c.px(8, 7, 'steel', 0); c.px(7, 8, 'steel', 0)
    return c


@tex
def cogwheel_face():
    c = C(16, fill=('wood', 1))
    # outside of the disc: end grain of the teeth
    for y in range(16):
        for x in range(16):
            if (x + y) % 4 == 0: c.px(x, y, 'wood', 2)
    # hand drawn 12x12 octagonal wheel (wood = digits, bronze = letters, gaps = A/B); 4 spokes
    W = ['...666666...',
         '..65555554..',
         '.65AA65BB53.',
         '65AAgffeAB54',
         '65AgfeedcB54',
         '655fe..dc554',
         '654fe..cb434',
         '64AeddccbB34',
         '64ABdccbBB43',
         '.54BB43BB43.',
         '..54443443..',
         '...433443...']
    c.art(2, 2, W, 'wood', 'bronze', 'void')
    c.art(7, 7, ['15', '51'], 'steel')
    # pegs in the felloe: one of them red-brown bronze, so that the spin is visible
    c.px(7, 3, 'bronze', 6); c.px(12, 8, 'wood', 1); c.px(3, 7, 'wood', 1); c.px(8, 12, 'wood', 1)
    return c


@tex
def cogwheel_teeth():
    c = C(16)
    # wooden cog blocks 4px wide with bright chamfer, bronze pin in every other one
    for bx in range(4):
        for by in range(4):
            x, y = bx * 4, by * 4
            i = 4 if (bx + by) % 2 else 3
            c.rect(x, y, x + 3, y + 3, 'wood', i)
            c.h_(x, x + 3, y, 'wood', 6 if i == 4 else 5); c.v_(x, y, y + 3, 'wood', 5)
            c.h_(x, x + 3, y + 3, 'wood', 2); c.v_(x + 3, y + 1, y + 3, 'wood', 2)
            if i == 4: c.px(x + 1, y + 1, 'bronze', 5); c.px(x + 2, y + 2, 'bronze', 3)
    return c


@tex
def large_cogwheel_face():
    import math
    c = C(32, fill=('wood', 2))
    for y in range(32):
        for x in range(32):
            if (x + y) % 4 == 0: c.px(x, y, 'wood', 3)
    q = 15.5
    c.ring(12.6, 14.2, 'wood', 4, metric='8')
    c.ring(13.4, 14.2, 'wood', 5, metric='8')
    c.ring(11.6, 12.6, 'wood', 3, metric='8')
    c.ring(10.6, 11.6, 'bronze', 4, metric='8')
    c.ring(0, 10.6, 'void', 1, lit=0, metric='8')
    c.ring(9.6, 10.6, 'void', 0, lit=0, metric='8')
    # 8 spokes, 2px wide, light/dark side
    for k in range(3, 11):
        for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a = [(15 if sx < 0 else 16) + sx * (k - 1), (15 if sy < 0 else 16) + sy * (k - 1)]
            if sx:
                c.px(a[0], 15, 'wood', 6); c.px(a[0], 16, 'wood', 3); c.px(a[0], 14, 'wood', 4) if k < 5 else None
            else:
                c.px(15, a[1], 'wood', 6); c.px(16, a[1], 'wood', 3)
    for k in range(2, 10):
        for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
            x = (15 if sx < 0 else 16) + sx * (k - 1); y = (15 if sy < 0 else 16) + sy * (k - 1)
            if max(abs(x - q), abs(y - q), (abs(x - q) + abs(y - q)) * .7071) < 10.9:
                c.px(x, y, 'wood', 5); c.px(x + sx, y, 'wood', 3) if k < 8 else None
                c.px(x, y + sy, 'wood', 2) if k < 8 else None
    # hub
    c.ring(0, 5.2, 'bronze', 4); c.ring(4.3, 5.2, 'bronze', 2)
    c.ring(3.2, 4.3, 'bronze', 5); c.ring(0, 3.2, 'bronze', 3, lit=-1)
    for x, y in ((12, 12), (19, 12), (12, 19), (19, 19)):
        c.px(x, y, 'steel', 6); c.px(x + (0), y + 1, 'steel', 2) if y == 19 else None
    c.rect(14, 14, 17, 17, 'steel', 1); c.h_(14, 17, 14, 'steel', 0)
    # felloe joints with pegs on the rim
    for a in range(8):
        t = math.radians(22.5 + 45 * a)
        r = 13.3
        x, y = round(q + math.cos(t) * r), round(q + math.sin(t) * r)
        c.px(x, y, 'steel', 6 if a else 1); c.px(x + 1, y, 'wood', 2)
    c.pts('red', 4, (15, 3), (16, 3)); c.pts('red', 2, (15, 4), (16, 4))
    return c


@tex
def flywheel_face():
    import math
    c = C(32, fill=('steel', 1))
    for y in range(32):
        for x in range(32):
            if (x - y) % 4 == 0: c.px(x, y, 'steel', 2)
    c.ring(10.4, 15.6, 'steel', 3)
    c.ring(14.6, 15.8, 'steel', 5)
    c.ring(13.4, 14.6, 'steel', 2, lit=-1)
    c.ring(10.6, 13.4, 'steel', 4)
    c.ring(9.8, 10.8, 'steel', 1, lit=-1)
    c.ring(0, 9.8, 'void', 1, lit=0)
    # six heavy spokes drawn as tapered bars
    for a in range(6):
        t = math.radians(30 + 60 * a)
        dx, dy = math.cos(t), math.sin(t)
        for y in range(32):
            for x in range(32):
                u, v = x - 15.5, y - 15.5
                al, ac = u * dx + v * dy, -u * dy + v * dx
                if 2 < al < 10.2 and abs(ac) < 1.9 - al * .05:
                    lit = (-dy * -1 + dx * -1) * ac       # which flank faces the light
                    c.px(x, y, 'steel', 4 + (1 if lit > .6 else -2 if lit < -.8 else 0))
    c.ring(0, 5.4, 'bronze', 4); c.ring(4.5, 5.4, 'bronze', 2); c.ring(3.4, 4.5, 'bronze', 5)
    c.ring(0, 3.4, 'bronze', 3, lit=-1)
    c.rect(14, 14, 17, 17, 'steel', 1); c.h_(14, 17, 14, 'steel', 0)
    # balance bolts + one red mark
    for a in range(6):
        t = math.radians(60 * a)
        x, y = round(15 + math.cos(t) * 12), round(15 + math.sin(t) * 12)
        c.art(x, y, ['65', '51'], 'bronze' if a else 'red')
    return c


@tex
def flywheel_rim():
    c = C(16, fill=('steel', 4))
    for y, i in enumerate((5, 3, 1, 3, 4, 5, 4, 4, 4, 4, 3, 3, 1, 5, 3, 1)):
        c.h_(0, 15, y, 'steel', i)
    for x in (2, 10):
        c.art(x, 6, ['.65.', '6542', '5431', '.21.'], 'bronze')
    strokes(c, 'steel', [(6, 7, 2, 5), (8, 14, 3, 3), (9, 6, 2, 3), (7, 15, 2, 5)])
    c.v_(7, 13, 14, 'steel', 2); c.v_(15, 0, 1, 'steel', 2)
    return c


@tex
def chain():
    c = C(16)
    for y in (0, 8):
        # flat link (seen from the front) then link on edge
        c.art(6, y, ['5654', '6..3', '5..3', '5..2', '4321', '.53.', '.53.', '.42.'], 'steel')
    return c


@tex
def windmill_sail():
    c = C(16, fill=('canvas', 5))
    # cloth folds
    for y in range(16):
        for x in range(16):
            k = (x + (1 if 4 <= y % 8 < 7 else 0)) % 5
            c.px(x, y, 'canvas', (5, 5, 4, 5, 6)[k])
    strokes(c, 'canvas', [(4, 3, 4, 3), (5, 6, 5, 3), (12, 4, 5, 3), (13, 8, 4, 3), (2, 9, 3, 6), (10, 4, 3, 6), (15, 10, 3, 4), (3, 11, 2, 4)])
    # lattice: two stiles, two rungs
    for y0 in (0, 8):
        c.h_(0, 15, y0, 'wood', 5); c.h_(0, 15, y0 + 1, 'wood', 3)
        c.h_(3, 12, y0 + 2, 'canvas', 2)
    for x0 in (1, 13):
        c.v_(x0, 0, 15, 'wood', 5); c.v_(x0 + 1, 0, 15, 'wood', 3); c.v_(x0 - 1, 0, 15, 'canvas', 3); c.v_(x0 + 2, 0, 15, 'canvas' if x0 == 1 else 'canvas', 2)
        c.pts('wood', 6, (x0, 4), (x0, 5), (x0, 12)); c.pts('wood', 2, (x0 + 1, 5), (x0 + 1, 13), (x0 + 1, 14))
        for y0 in (0, 8):                       # rope lashing
            c.art(x0, y0, ['64', '42'], 'canvas')
    return c


@tex
def windmill_hub():
    c = C(16, fill=('wood', 2))
    # end grain octagon with iron band
    c.ring(0, 20, 'wood', 1, lit=0)
    c.ring(6.9, 7.9, 'steel', 4, metric='8'); c.ring(6, 6.9, 'steel', 2, metric='8', lit=-1)
    c.ring(0, 6, 'wood', 4, lit=0, metric='8'); c.ring(4.2, 5, 'wood', 3, lit=0); c.ring(5, 6, 'wood', 5, metric='8')
    c.ring(0, 3.7, 'bronze', 4); c.ring(2.9, 3.7, 'bronze', 5)
    c.ring(0, 1.5, 'steel', 1, lit=0)
    for x, y in ((3, 7), (12, 8), (7, 3), (8, 12)):
        c.px(x, y, 'steel', 6)
        c.px(x, y + 1, 'steel', 1)
    for x, y in ((4, 4), (11, 4), (4, 11), (11, 11)):
        c.px(x, y, 'wood', 2)
    for x, y in ((0, 0), (15, 0), (0, 15), (15, 15)):
        c.px(x, y, 'wood', 0)
    return c


@tex
def crank_handle():
    c = C(16)
    for x in range(16):                         # wooden grip, vertical grain
        c.v_(x, 0, 15, 'wood', (4, 5, 4, 3, 4, 3, 2, 3)[x % 8])
    for x, y, n, i in ((1, 5, 3, 6), (4, 8, 4, 5), (6, 4, 3, 1), (9, 7, 3, 6), (12, 4, 4, 5), (14, 8, 3, 1), (2, 9, 2, 3), (10, 10, 2, 3)):
        c.v_(x, y, y + n - 1, 'wood', i)
    for y0 in (0, 12):
        c.h_(0, 15, y0, 'steel', 6); c.h_(0, 15, y0 + 1, 'steel', 4); c.h_(0, 15, y0 + 2, 'steel', 3); c.h_(0, 15, y0 + 3, 'steel', 1)
        for x in (2, 7, 10, 15):
            c.px(x, y0 + 1, 'bronze', 6); c.px(x, y0 + 2, 'bronze', 3)
    return c


@tex
def water_wheel_planks():
    c = C(16)
    for n, y0 in enumerate((0, 4, 8, 12)):
        i = (3, 4, 3, 4)[n]
        c.rect(0, y0, 15, y0 + 3, 'wet', i)
        c.h_(0, 15, y0, 'wet', i + 1); c.h_(0, 15, y0 + 3, 'wet', 0)
        s = (9, 5, 11, 7)[n]
        c.v_(s, y0, y0 + 2, 'wet', 1); c.px(s + 1, y0, 'wet', 6)
    strokes(c, 'wet', [(1, 5, 3, 2), (2, 10, 2, 5), (5, 6, 4, 3), (6, 4, 2, 5), (9, 4, 4, 2), (10, 9, 2, 5), (13, 9, 2, 3), (14, 5, 3, 5), (13, 4, 2, 6)])
    # damp moss creeping from the joints
    for x, y in ((4, 3), (5, 3), (5, 2), (10, 11), (11, 11)):
        c.px(x, y, 'green', 2 if y % 4 == 3 else 3)
    for x0 in (1, 13):                          # iron straps
        c.v_(x0, 0, 15, 'steel', 5); c.v_(x0 + 1, 0, 15, 'steel', 3); c.v_(x0 + 2 if x0 == 1 else x0 - 1, 0, 15, 'wet', 0 if x0 == 1 else 2)
        for y in (1, 5, 9, 13):
            c.px(x0, y, 'steel', 6); c.px(x0 + 1, y + 1, 'steel', 1)
        c.pts('copper', 2, (x0 + 1, 7), (x0 + 1, 8), (x0, 15))
    return c


@tex
def water_wheel_paddle():
    c = C(16)
    for n, x0 in enumerate((0, 4, 8, 12)):
        i = (4, 3, 4, 3)[n]
        c.rect(x0, 0, x0 + 3, 15, 'wet', i)
        c.v_(x0, 0, 15, 'wet', i + 1); c.v_(x0 + 3, 0, 15, 'wet', 0)
    for x, y, n, i in ((1, 1, 4, 5), (2, 8, 3, 2), (5, 5, 4, 4), (6, 9, 3, 2), (9, 6, 3, 6), (10, 2, 3, 3), (13, 7, 4, 4), (14, 9, 2, 2)):
        c.v_(x, y, y + n - 1, 'wet', i)
    # two iron battens
    for y0 in (2, 12):
        c.h_(0, 15, y0, 'steel', 5); c.h_(0, 15, y0 + 1, 'steel', 3); c.h_(0, 15, y0 + 2, 'wet', 0)
        for x in (1, 5, 9, 13):
            c.px(x, y0, 'steel', 6); c.px(x + 1, y0 + 1, 'steel', 1)
    for x, y in ((3, 10), (3, 11), (4, 11), (11, 11)):
        c.px(x, y, 'green', 3 if y < 11 else 2)
    return c


@tex
def gauge_needle():
    c = C(16)
    for x in range(16):
        c.v_(x, 0, 15, 'red', (5, 4, 4, 3)[x % 4])
    c.h_(0, 15, 0, 'red', 5); c.h_(0, 15, 15, 'red', 2)
    for y in range(3, 16, 4): c.pts('red', 5, *[(x, y) for x in range(1, 16, 4)])
    return c


# ------------------------------------------------------------------ working tools
@tex
def millstone_stone():
    c = C(16, fill=('granite', 3))
    strokes(c, 'granite', [(0, 2, 3, 4), (2, 9, 4, 2), (3, 0, 3, 4), (5, 6, 3, 4), (6, 12, 3, 2), (8, 3, 4, 2), (9, 10, 3, 4), (11, 1, 3, 4), (12, 7, 4, 2), (14, 12, 3, 4), (15, 4, 3, 2)])
    # dressed furrows: diagonal, period 8 so that it tiles both ways
    for y in range(16):
        for k in (0, 8):
            c.px((k + y) % 16, y, 'granite', 1)
            c.px((k + y + 1) % 16, y, 'granite', 5)
            c.px((k + y + 15) % 16, y, 'granite', 2)
    for y in range(0, 16):
        for k in (4, 12):
            if y % 8 in (1, 2, 3, 4): c.px((k + y) % 16, y, 'granite', 2); c.px((k + y + 1) % 16, y, 'granite', 4)
    return c


@tex
def crusher_roller():
    c = C(16)
    # staggered pyramid spikes 4x4 on a dark drum
    for by in range(4):
        for bx in range(4):
            x0, y0 = bx * 4 + (2 if by % 2 else 0), by * 4
            for j, row in enumerate(['1221', '2653', '2531', '1310']):
                for i, ch in enumerate(row):
                    c.px((x0 + i) % 16, y0 + j, 'steel', int(ch))
    return c


@tex
def press_head():
    c = C(16, fill=('steel', 4))
    c.raised(0, 0, 15, 15, 'steel', 3)
    c.h_(1, 14, 1, 'steel', 4); c.v_(1, 1, 14, 'steel', 4)
    c.raised(2, 2, 13, 13, 'steel', 4)
    # machined concentric recess
    c.ring(4.0, 5.0, 'steel', 2, lit=-1); c.ring(0, 4.0, 'steel', 5, lit=1)
    c.ring(1.6, 2.5, 'steel', 3, lit=-1)
    for x, y in ((3, 3), (12, 3), (3, 12), (12, 12)):
        c.px(x, y, 'bronze', 5)
        c.px(x, y + 1, 'steel', 2) if y == 3 else c.px(x, y - 1, 'steel', 5)
    # dents and wear on the working edge
    c.pts('steel', 1, (6, 14), (9, 14), (1, 8), (14, 5)); c.pts('steel', 6, (4, 2), (5, 2), (2, 6), (10, 2))
    return c


@tex
def mixer_whisk():
    c = C(16)
    for x0 in (0, 4, 8, 12):
        for dx, i in enumerate((4, 6, 4, 2)):
            c.v_(x0 + dx, 0, 15, 'iron', i - (0 if x0 % 8 == 0 else 0))
        c.pts('iron', 5, (x0 + 1, 5), (x0 + 1, 6)); c.pts('iron', 3, (x0 + 2, 9), (x0 + 2, 10)); c.pts('iron', 3, (x0, 13), (x0, 2))
    for y0 in (0, 14):
        c.h_(0, 15, y0, 'bronze', 5); c.h_(0, 15, y0 + 1, 'bronze', 2)
        for x0 in (1, 5, 9, 13): c.px(x0, y0, 'bronze', 6)
    return c


@tex
def basin_inside():
    c = C(16)
    # rolled copper sheets darkening downwards
    for y in range(16):
        c.h_(0, 15, y, 'copper', 3 if y < 5 else 2)
    c.h_(0, 15, 0, 'copper', 5); c.h_(0, 15, 1, 'copper', 4)
    for x in range(16):
        for y in range(2, 16):
            if x % 8 == 7: c.px(x, y, 'copper', 1)
            if x % 8 == 0: c.px(x, y, 'copper', 4 if y < 8 else 3)
    c.h_(0, 15, 15, 'copper', 0); c.h_(0, 15, 14, 'copper', 1)
    c.h_(0, 15, 9, 'copper', 1)                   # fluid stain line
    for x in (2, 3, 4, 10, 11, 14): c.px(x, 8, 'copper', 3)
    for x, y in ((3, 4), (11, 4), (3, 12), (11, 12)):
        c.px(x, y, 'copper', 5 if y == 4 else 4); c.px(x + 1, y + 1, 'copper', 0)
    for x, y in ((5, 10), (13, 10), (13, 11)):
        c.px(x, y, 'teal', 2)
    return c


@tex
def saw_blade():
    import items                                 # the item icon already is a full 16px disc
    return items.B['saw_blade']()


@tex
def drill_bit():
    c = C(16)
    # right-hand helix: bright cutting land, dark flute; period 8 tiles both ways
    pat = (6, 5, 4, 4, 3, 2, 1, 1)
    for y in range(16):
        for x in range(16):
            c.px(x, y, 'steel', pat[(x + y) % 8])
    for x, y in ((3, 1), (10, 2), (6, 6), (13, 7), (1, 11), (9, 11), (5, 15), (12, 12)):
        k = (x + y) % 8
        c.px(x, y, 'steel', max(1, pat[k] - 1))
    return c


@tex
def fan_grate():
    c = C(16)
    r = 'steel'
    c.h_(0, 15, 0, r, 5); c.v_(0, 0, 15, r, 4); c.h_(0, 15, 15, r, 1); c.v_(15, 0, 15, r, 2)
    c.ring(6.5, 7.5, r, 3, metric='8'); c.ring(7.4, 11, r, 3, lit=0, metric='8')
    c.ring(4.3, 5.1, r, 4, metric='8')
    c.h_(0, 15, 0, r, 5); c.v_(0, 0, 15, r, 4); c.h_(0, 15, 15, r, 1); c.v_(15, 0, 15, r, 2)
    for k in range(1, 15):
        if not 6 <= k <= 9:
            c.px(k, 7, r, 5); c.px(k, 8, r, 2); c.px(7, k, r, 5); c.px(8, k, r, 2)
    for x, y in ((0, 0), (13, 0), (0, 13), (13, 13)):
        c.rect(x, y, x + 2, y + 2, r, 3)
        c.px(x + 1, y + 1, r, 6); c.px(x + 2, y + 2, r, 1); c.h_(x, x + 2, y, r, 5) if y == 0 else c.h_(x, x + 2, y + 2, r, 1)
    c.art(6, 6, ['6554', '5653', '5432', '3221'], 'bronze')
    return c


@tex
def fan_blades():
    c = C(16)
    b = C(16)
    b.art(5, 0, ['..66655.', '.6555544', '.6544443', '.554443.', '.55443..', '.5432...', '..32....'], 'iron')
    for k, d in enumerate((0, -1, -1, 0)):       # four pitched blades, relit after rotation
        q = b.copy()
        for _ in range(k): q = q.rot90()
        q.shade(0, 0, 15, 15, d)
        c.paste(q)
    c.art(6, 6, ['6554', '5653', '5432', '3221'], 'bronze')
    return c


@tex
def harvester_blade():
    c = C(16, fill=('steel', 1))
    # clamp bar with riveted sickle teeth, tileable horizontally
    c.h_(0, 15, 0, 'steel', 6); c.h_(0, 15, 1, 'steel', 4); c.h_(0, 15, 2, 'steel', 4); c.h_(0, 15, 3, 'steel', 2)
    for x0 in (0, 4, 8, 12):
        c.px(x0 + 1, 1, 'bronze', 6); c.px(x0 + 1, 2, 'bronze', 3); c.px(x0 + 2, 2, 'bronze', 2)
        c.art(x0, 4, ['5653', '5653', '5643', '5643', '4643', '4643', '4641', '4641', '1641', '1641', '1631', '1311'], 'iron')
        for y in range(4, 16):
            for x in range(4):
                if c.p[y][x0 + x] == ('iron', 1): c.px(x0 + x, y, 'steel', 0)
    return c


@tex
def blade_rotor_blade():
    c = C(16)
    # flat blade: spine, fuller and a bright ground edge
    prof = (2, 3, 4, 4, 3, 3, 4, 4, 5, 5, 4, 4, 5, 6, 6, 6)
    for y in range(16):
        c.h_(0, 15, y, 'iron', prof[y])
    c.h_(0, 15, 0, 'steel', 1); c.h_(0, 15, 1, 'steel', 3); c.h_(0, 15, 4, 'steel', 3); c.h_(0, 15, 5, 'steel', 4)
    strokes(c, 'iron', [(2, 3, 3, 5), (3, 10, 3, 3), (6, 1, 3, 5), (7, 8, 4, 3), (8, 3, 4, 6), (9, 12, 3, 4), (10, 5, 3, 3), (11, 1, 2, 5), (11, 10, 3, 5)])
    for x in range(16):                          # serrated grind line
        if x % 4 < 2: c.px(x, 12, 'iron', 6)
        if x % 4 == 2: c.px(x, 13, 'iron', 4)
    c.pts('iron', 2, (5, 15), (13, 15), (12, 15)); c.pts('iron', 3, (5, 14), (13, 14))
    return c


@tex
def centrifuge_drum():
    c = C(16)
    c.rect(0, 0, 15, 15, 'iron', 4)
    for x in range(16): c.v_(x, 0, 15, 'iron', (4, 5, 5, 4, 4, 3, 3, 4)[x % 8])
    for y0 in (3, 6, 9, 12):
        off = 0 if y0 in (3, 9) else 2
        for x in range(off, 16 + off, 4):
            c.px((x + 1) % 16, y0, 'void', 1); c.px((x + 1) % 16, y0 + 1, 'iron', 6); c.px((x + 2) % 16, y0, 'iron', 2)
    for y0 in (0, 14):
        c.h_(0, 15, y0, 'bronze', 5); c.h_(0, 15, y0 + 1, 'bronze', 2)
        for x in range(1, 16, 4): c.px(x, y0, 'bronze', 6)
    c.v_(15, 2, 13, 'red', 3)
    return c


@tex
def rolling_mill_roller():
    c = C(16)
    for y in range(16):                          # polished: soft horizontal reflections with period 8
        c.h_(0, 15, y, 'iron', (3, 4, 5, 6, 5, 4, 3, 2)[y % 8])
    for x in (0, 15): c.v_(x, 0, 15, 'steel', 2)
    c.v_(1, 0, 15, 'steel', 4); c.v_(14, 0, 15, 'steel', 3)
    for y in range(0, 16, 8):                    # witness marks
        c.h_(4, 6, y + 1, 'iron', 2); c.px(5, y + 5, 'iron', 3); c.px(6, y + 5, 'iron', 3)
        c.h_(9, 11, y + 6, 'iron', 4); c.px(11, y + 2, 'iron', 4); c.px(12, y + 2, 'iron', 4)
        c.rect(2, y, 2, y + 1, 'red', 4)
    return c


@tex
def sprinkler_head():
    c = C(16, fill=('copper', 3))
    c.raised(0, 0, 15, 15, 'copper', 3)
    c.ring(6.2, 7.4, 'copper', 4); c.ring(5.4, 6.2, 'copper', 1, lit=-1); c.ring(0, 5.4, 'copper', 4)
    for x, y in ((7, 3), (4, 5), (10, 5), (3, 8), (11, 9), (5, 11), (9, 11), (7, 7)):
        c.px(x, y, 'blue', 1); c.px(x + 1, y, 'blue', 3); c.px(x, y + 1, 'copper', 6); c.px(x + 1, y + 1, 'copper', 5)
    for x, y in ((1, 1), (14, 1), (1, 14), (14, 14)): c.px(x, y, 'copper', 6)
    return c


# ------------------------------------------------------------------ fluids
@tex
def fluid_pipe():
    c = C(16)
    prof = (2, 3, 4, 4, 5, 6, 5, 4, 4, 4, 3, 3, 2, 2, 1, 1)
    for x in range(16):
        c.v_(x, 0, 15, 'copper', prof[x])
    for x, y, n, i in ((3, 4, 3, 5), (9, 7, 4, 3), (6, 9, 3, 6), (4, 10, 2, 3), (11, 3, 3, 2)):
        c.v_(x, y, y + n - 1, 'copper', i)
    c.pts('teal', 3, (10, 11), (11, 11), (11, 12)); c.pts('teal', 4, (10, 12))
    for y0 in (0, 14):                          # flanges
        for x in range(16):
            c.px(x, y0, 'copper', max(1, prof[x] - 1)); c.px(x, y0 + 1, 'copper', max(0, prof[x] - 2))
        for x in (2, 6, 10, 14):
            c.px(x, y0, 'bronze', 5); c.px(x, y0 + 1, 'bronze', 2)
    c.h_(0, 15, 2, 'copper', 1); c.h_(0, 15, 13, 'copper', 2)
    return c


@tex
def fluid_pipe_end():
    c = C(16, fill=('copper', 3))
    c.raised(0, 0, 15, 15, 'copper', 3)
    c.raised(3, 3, 12, 12, 'copper', 4)
    c.ring(2.9, 4.3, 'copper', 2, lit=-1)
    c.ring(0, 3.3, 'void', 1, lit=0); c.pts('void', 3, (9, 9), (10, 8), (8, 10), (9, 10), (10, 9))
    for x, y in ((1, 1), (13, 1), (1, 13), (13, 13), (4, 4), (11, 4), (4, 11), (11, 11)):
        c.px(x, y, 'bronze', 6)
        if x in (1, 13): c.px(x + 1, y, 'bronze', 4); c.px(x, y + 1, 'bronze', 4); c.px(x + 1, y + 1, 'bronze', 1)
    return c


@tex
def tank_side():
    c = C(16)
    r = 'copper'
    for y in range(2, 14):
        for x in range(2, 14):
            c.px(x, y, (120, 190, 200, 56))
    for x, y in ((3, 6), (4, 5), (5, 4), (6, 3), (3, 7), (4, 6), (5, 5), (6, 4), (9, 12), (10, 11), (11, 10)):
        c.px(x, y, (225, 248, 246, 165))
    c.h_(0, 15, 0, r, 5); c.v_(0, 0, 15, r, 5); c.h_(0, 15, 15, r, 1); c.v_(15, 0, 15, r, 2)
    c.h_(1, 14, 1, r, 3); c.v_(1, 1, 14, r, 3); c.h_(1, 14, 14, r, 4); c.v_(14, 1, 14, r, 4)
    c.pts(r, 2, (1, 1)); c.pts(r, 6, (14, 14))
    for x, y in ((0, 0), (14, 0), (0, 14), (14, 14)):
        c.px(x, y, 'bronze', 6); c.px(x + 1, y, 'bronze', 4); c.px(x, y + 1, 'bronze', 4); c.px(x + 1, y + 1, 'bronze', 2)
    # level marks on the right
    for y, n in ((4, 3), (6, 2), (8, 3), (10, 2), (12, 3)):
        c.h_(14 - n, 13, y, 'canvas', 6 if n == 3 else 4)
    return c
