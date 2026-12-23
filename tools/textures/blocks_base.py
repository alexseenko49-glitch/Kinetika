"""Tileable materials, casings, decor blocks and logistics belts."""
from lib import C
from casings import casing, plain, port, lamp, gear

B = {}


def tex(f):
    B[f.__name__] = f
    return f


# ------------------------------------------------------------------ natural blocks
def strokes(c, r, lst):
    for y, x, n, i in lst:
        for k in range(n):
            c.px((x + k) % 16, y % 16, r, i)


def stone():
    c = C(16, fill=('stone', 4))
    strokes(c, 'stone', [
        (0, 1, 4, 3), (0, 9, 3, 5), (1, 5, 3, 5), (1, 11, 5, 3), (2, 0, 3, 3), (2, 7, 2, 2), (2, 9, 3, 3), (3, 3, 4, 5),
        (3, 12, 3, 5), (4, 6, 5, 3), (4, 14, 4, 3), (5, 2, 3, 2), (5, 5, 2, 3), (5, 10, 4, 5), (6, 0, 2, 5), (6, 13, 3, 3),
        (7, 4, 5, 3), (7, 10, 2, 2), (8, 1, 4, 5), (8, 8, 2, 5), (8, 12, 3, 3), (9, 5, 3, 3), (9, 14, 4, 3), (10, 2, 2, 3),
        (10, 9, 5, 5), (11, 4, 4, 3), (11, 12, 2, 2), (11, 14, 2, 3), (12, 0, 3, 5), (12, 8, 3, 3), (13, 3, 4, 3), (13, 7, 2, 2),
        (13, 12, 4, 5), (14, 0, 2, 3), (14, 6, 3, 5), (14, 10, 3, 3), (15, 3, 3, 5), (15, 13, 4, 3)])
    return c


def deepslate():
    c = C(16, fill=('deep', 3))
    strokes(c, 'deep', [
        (0, 0, 3, 2), (0, 5, 4, 4), (0, 11, 3, 1), (1, 2, 4, 1), (1, 8, 2, 4), (1, 12, 4, 2), (2, 0, 2, 4), (2, 5, 3, 2),
        (2, 10, 3, 5), (3, 1, 3, 5), (3, 7, 4, 1), (3, 13, 3, 4), (4, 3, 3, 4), (4, 9, 3, 2), (4, 15, 3, 2), (5, 0, 4, 2),
        (5, 6, 3, 4), (5, 12, 3, 1), (6, 3, 3, 1), (6, 8, 4, 5), (6, 14, 3, 4), (7, 1, 3, 4), (7, 6, 2, 2), (7, 11, 3, 2),
        (8, 0, 2, 1), (8, 4, 3, 5), (8, 9, 3, 1), (8, 13, 3, 4), (9, 2, 3, 2), (9, 7, 3, 4), (9, 12, 2, 2), (10, 5, 4, 1),
        (10, 10, 4, 4), (10, 15, 2, 4), (11, 1, 4, 4), (11, 8, 2, 2), (11, 13, 4, 1), (12, 3, 3, 2), (12, 7, 3, 5),
        (12, 11, 2, 4), (13, 0, 3, 5), (13, 5, 3, 1), (13, 10, 4, 2), (14, 2, 3, 4), (14, 8, 3, 4), (14, 13, 3, 4),
        (15, 0, 2, 1), (15, 4, 4, 2), (15, 10, 3, 1), (15, 14, 2, 2)])
    return c


ORE = [  # tin grows as slanted shiny lumps
    '................',
    '....454.........',
    '...46651....232.',
    '...35542...3551.',
    '....211....2431.',
    '.........3..11..',
    '.343.....542....',
    '.25542...3541...',
    '..13551...11....',
    '....111......33.',
    '...........24551',
    '..23......356642',
    '.35541....14432.',
    '.24432.....111..',
    '..111...343.....',
    '.........21.....',
]


def ore(bg, edge):
    c = bg
    for y, row in enumerate(ORE):
        for x, ch in enumerate(row):
            if ch != '.':
                for dx, dy in ((1, 0), (0, 1), (-1, 0)):
                    X, Y = (x + dx) % 16, (y + dy) % 16
                    if ORE[Y][X] == '.':
                        q = c.p[Y][X]
                        c.px(X, Y, q[0], edge)
    c.art(0, 0, ORE, 'tin')
    return c


@tex
def tin_ore(): return ore(stone(), 1)


@tex
def deepslate_tin_ore(): return ore(deepslate(), 0)


@tex
def raw_tin_block():
    c = C(16, fill=('tin', 2))
    # five interlocking nuggets, wrapping round the edges
    N = ['..4554..', '.455555.', '45665543', '45655543', '44555433', '34444332', '.333322.', '..1111..']
    S = ['.4554.', '456543', '455433', '344332', '.2221.']
    def put(rows, X, Y, d=0):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    c.px((X + i) % 16, (Y + j) % 16, 'tin', int(ch) - d)
    for y in range(16):
        for x in range(16):
            c.px(x, y, 'tin', 1 if (x * 3 + y * 5) % 7 else 0)
    put(N, 0, 0); put(S, 8, 1, 1); put(S, 13, 5); put(N, 6, 5); put(S, 1, 9, 1); put(N, 12, 10, 1); put(S, 6, 13)
    put(S, 4, 7, 1)
    return c


def metal_block(r, rows):
    c = C(16, fill=(r, 4))
    c.art(0, 0, rows, r)
    return c


@tex
def tin_block():
    # brushed plate with bevel and two soft diagonal reflections
    c = C(16, fill=('tin', 4))
    for y in range(2, 14):
        for x in range(2, 14):
            d = (x + y) % 16
            c.px(x, y, 'tin', 5 if d in (6, 7, 8, 11) else 4)
    c.pts('tin', 3, (12, 9), (11, 10), (4, 11), (3, 12), (12, 12), (11, 13), (12, 13))
    c.h_(0, 15, 0, 'tin', 5); c.v_(0, 0, 15, 'tin', 5)
    c.h_(1, 14, 1, 'tin', 6); c.v_(1, 1, 14, 'tin', 6)
    c.h_(1, 14, 14, 'tin', 3); c.v_(14, 1, 14, 'tin', 3)
    c.h_(0, 15, 15, 'tin', 2); c.v_(15, 0, 15, 'tin', 2)
    c.pts('tin', 4, (15, 0), (0, 15)); c.pts('tin', 4, (14, 1), (1, 14))
    return c


@tex
def bronze_block():
    # stacked cast bars: three courses with a lit top edge
    c = C(16, fill=('bronze', 4))
    for y0, seam in ((0, 11), (5, 4), (10, 9)):
        h = 5 if y0 < 10 else 6
        c.rect(0, y0, 15, y0 + h - 1, 'bronze', 4)
        c.h_(0, 15, y0, 'bronze', 5)
        c.h_(0, 15, y0 + h - 1, 'bronze', 2)
        c.h_(0, 15, y0 + h - 2, 'bronze', 3)
        c.v_(seam, y0, y0 + h - 1, 'bronze', 2)
        c.px(seam + 1, y0, 'bronze', 6); c.px(seam + 2, y0, 'bronze', 6); c.v_(seam + 1, y0 + 1, y0 + h - 2, 'bronze', 5)
        c.px(seam - 1, y0 + 1, 'bronze', 3); c.px(seam - 1, y0 + 2, 'bronze', 3)
    strokes(c, 'bronze', [(1, 2, 4, 5), (2, 6, 3, 3), (6, 8, 5, 5), (7, 0, 3, 3), (11, 1, 4, 5), (12, 11, 4, 5), (13, 3, 3, 3)])
    return c


@tex
def steel_block():
    # four riveted armour plates
    c = C(16, fill=('steel', 4))
    for x0 in (0, 8):
        for y0 in (0, 8):
            c.rect(x0, y0, x0 + 7, y0 + 7, 'steel', 4)
            c.h_(x0, x0 + 7, y0, 'steel', 6); c.v_(x0, y0, y0 + 7, 'steel', 5)
            c.h_(x0, x0 + 7, y0 + 7, 'steel', 2); c.v_(x0 + 7, y0, y0 + 7, 'steel', 2)
            c.px(x0 + 7, y0, 'steel', 4); c.px(x0, y0 + 7, 'steel', 3)
    for x0, y0 in ((0, 0), (8, 0), (0, 8), (8, 8)):
        c.pts('steel', 5, (x0 + 4, y0 + 2), (x0 + 3, y0 + 3), (x0 + 2, y0 + 4))
        c.pts('steel', 3, (x0 + 5, y0 + 5), (x0 + 6, y0 + 4), (x0 + 4, y0 + 6), (x0 + 5, y0 + 6), (x0 + 6, y0 + 5), (x0 + 6, y0 + 6))
        c.px(x0 + 1, y0 + 1, 'steel', 6)
    return c


@tex
def tuff_alloy_block():
    # offset stone-metal bricks, one large + two small
    c = C(16, fill=('tuff', 3))
    def brick(x0, y0, x1, y1, i=3):
        c.rect(x0, y0, x1, y1, 'tuff', i)
        c.h_(x0, x1, y0, 'tuff', i + 2); c.v_(x0, y0, y1, 'tuff', i + 1)
        c.h_(x0, x1, y1, 'tuff', i - 2); c.v_(x1, y0, y1, 'tuff', i - 1)
        c.px(x1, y1, 'tuff', 1)
    brick(0, 0, 9, 7); brick(10, 0, 15, 7, 4)
    brick(0, 8, 5, 15, 4); brick(6, 8, 15, 15)
    strokes(c, 'tuff', [(2, 2, 3, 4), (4, 5, 3, 2), (5, 1, 2, 4), (3, 12, 2, 5), (5, 11, 2, 3), (10, 9, 4, 4), (12, 7, 2, 2),
                        (13, 11, 3, 4), (11, 2, 2, 3), (13, 1, 2, 5)])
    return c


# ------------------------------------------------------------------ casings
for _r in ('tuff', 'copper', 'bronze', 'steel'):
    B[_r + '_casing'] = lambda r=_r: casing(r)
    B[_r + '_port'] = lambda r=_r: port(r)


# ------------------------------------------------------------------ decor
def lamp_face(on):
    c = casing('bronze')
    c.window(4, 4, 11, 11, 'bronze')
    if on:
        c.art(4, 4, ['34555543', '45666654', '56666665', '56666665', '56666665', '56666655', '45666554', '34555443'], 'amber')
    else:
        c.art(4, 4, ['00111100', '01222210', '1244322.', '12433321', '12333321', '12333221', '01222210', '00111100'], 'bronze')
        c.px(11, 6, 'bronze', 1)
        c.pts('canvas', 5, (6, 6)); c.pts('canvas', 3, (7, 6), (6, 7)); c.pts('amber', 1, (9, 9), (8, 9), (9, 8))
    r = 'bronze'
    c.px(4, 4, r, 5); c.px(11, 4, r, 4); c.px(4, 11, r, 4); c.px(11, 11, r, 2)
    return c


@tex
def kinetic_lamp(): return lamp_face(False)


@tex
def kinetic_lamp_on(): return lamp_face(True)


@tex
def industrial_lamp():
    c = casing('steel')
    c.window(3, 3, 12, 12, 'steel')
    c.art(3, 3, ['2344444432', '3456666543', '4566666654', '4666666664', '4666666664',
                 '4666666664', '4666666654', '4566666554', '3455665543', '2344444432'], 'amber')
    for k in (5, 10):                       # cage
        c.v_(k, 3, 12, 'steel', 3); c.h_(3, 12, k, 'steel', 3)
        c.pts('amber', 3, *[(k + 1, y) for y in range(3, 13) if y not in (5, 10)])
    for k in (5, 10):
        c.v_(k, 3, 12, 'steel', 3); c.h_(3, 12, k, 'steel', 3)
        for q in (5, 10):
            c.px(k, q, 'steel', 6)
    return c


@tex
def steel_plating():
    c = C(16, fill=('steel', 3))
    # two long plates, second row offset
    for y0, seams in ((0, (15,)), (8, (7,))):
        c.rect(0, y0, 15, y0 + 7, 'steel', 3)
        c.h_(0, 15, y0, 'steel', 5); c.h_(0, 15, y0 + 7, 'steel', 1); c.h_(0, 15, y0 + 6, 'steel', 2)
        for s in seams:
            c.v_(s, y0, y0 + 7, 'steel', 1)
            c.v_((s + 1) % 16, y0 + 1, y0 + 6, 'steel', 4)
            for dx in (-2, 2):
                X = (s + dx) % 16
                for Y in (y0 + 2, y0 + 5):
                    c.px(X, Y, 'steel', 6); c.px((X + 1) % 16 if dx > 0 else X, Y + (0 if dx > 0 else 1), 'steel', 1 if dx > 0 else 2)
    strokes(c, 'steel', [(2, 5, 6, 4), (4, 7, 4, 2), (11, 0, 3, 4), (12, 11, 3, 4), (10, 12, 2, 4), (3, 4, 2, 4)])
    return c


@tex
def bronze_tiles():
    c = C(16, fill=('bronze', 1))
    for a in range(2):
        for b in range(2):
            x, y = a * 8, b * 8
            alt = (a + b) % 2
            i = 4 if not alt else 3
            c.rect(x, y, x + 6, y + 6, 'bronze', i)
            c.h_(x, x + 6, y, 'bronze', i + 1); c.v_(x, y, y + 6, 'bronze', i + 1)
            c.h_(x, x + 6, y + 6, 'bronze', i - 1); c.v_(x + 6, y, y + 6, 'bronze', i - 1)
            c.px(x, y, 'bronze', 6)
            if alt:                         # embossed diamond
                c.art(x + 1, y + 1, ['..5..', '.544.', '54.32', '.432.', '..2..'], 'bronze')
                c.px(x + 3, y + 3, 'bronze', 2)
            else:
                c.pts('bronze', 5, (x + 4, y + 2), (x + 3, y + 3), (x + 2, y + 4))
    return c


@tex
def factory_bricks():
    c = C(16, fill=('brick', 1))
    c.rect(0, 0, 15, 15, 'coal', 2)
    tone = [3, 4, 3, 3, 2, 4, 3, 4]
    n = 0
    for row in range(4):
        y = row * 4
        off = 0 if row % 2 == 0 else 4
        for k in range(2):
            x0 = off + k * 8
            t = tone[n]; n += 1
            for x in range(7):
                X = (x0 + x) % 16
                c.px(X, y, 'brick', t + 1); c.px(X, y + 1, 'brick', t); c.px(X, y + 2, 'brick', t - 1)
            c.px(x0 % 16, y + 1, 'brick', t + 1); c.px((x0 + 6) % 16, y, 'brick', t)
            c.px((x0 + 6) % 16, y + 1, 'brick', t - 1)
            a = (x0 + 2 + n % 3) % 16
            c.px(a, y + 1, 'brick', t + 1 if n % 2 else t - 1); c.px((a + 1) % 16, y + 1, 'brick', t + 1 if n % 2 else t - 1)
    # soot-black iron clamps
    for x, y in ((3, 3), (11, 11)):
        c.px(x, y - 1, 'steel', 4); c.px(x, y, 'steel', 5); c.px(x, y + 1, 'steel', 3)
    return c


@tex
def hazard_block():
    c = C(16)
    for y in range(16):
        for x in range(16):
            k = (x + y) % 16
            if k < 8:
                i = 5 if k in (0, 1) else 4 if k < 7 else 3
                c.px(x, y, 'yellow', i)
            else:
                c.px(x, y, 'coal', 2 if k < 15 else 1)
    for y in range(16):                      # soft plate edge
        for x in range(16):
            r, i = c.p[y][x]
            if y == 0 or x == 0: c.px(x, y, r, i + 1)
            if y == 15 or x == 15: c.px(x, y, r, i - 1 if r == 'coal' else i - 2)
    # scratches: bare steel showing through
    for x, y in ((3, 4), (4, 4), (5, 3), (11, 9), (12, 9), (10, 10), (2, 12), (7, 14), (8, 14), (13, 2), (12, 13)):
        c.px(x, y, 'steel', 5 if c.p[y][x][0] == 'yellow' else 4)
    for x, y in ((4, 5), (5, 4), (12, 10), (8, 15), (3, 12), (13, 3)):
        r, i = c.p[y][x]
        c.px(x, y, r, i - 1)
    return c


@tex
def gear_panel():
    c = C(16, fill=('steel', 2))
    c.rect(0, 0, 15, 15, 'steel', 1); c.h_(0, 15, 0, 'steel', 4); c.v_(0, 0, 15, 'steel', 3)
    c.rect(1, 1, 14, 14, 'steel', 1); c.h_(1, 14, 1, 'steel', 0); c.v_(1, 1, 14, 'steel', 1)
    c.h_(2, 14, 14, 'steel', 3); c.v_(14, 2, 14, 'steel', 3)
    gear(c, 1, 1, 'bronze', 10)
    gear(c, 7, 7, 'steel', 8)
    gear(c, 2, 10, 'copper', 5, 1)
    c.pts('bronze', 6, (5, 5)); c.pts('bronze', 3, (6, 6), (5, 6), (6, 5))
    c.px(4, 12, 'copper', 6)
    c.pts('steel', 5, (13, 2)); c.pts('steel', 1, (13, 3))
    return c


@tex
def steel_grate():
    c = C(16, fill=('steel', 4))
    for by in range(4):
        for bx in range(4):
            x, y = bx * 4, by * 4
            c.h_(x, x + 3, y, 'steel', 5); c.v_(x, y, y + 3, 'steel', 4)
            c.px(x, y, 'steel', 6)
            for i in range(1, 4):
                for j in range(1, 4):
                    c.px(x + i, y + j, None)
            c.px(x + 1, y + 1, 'steel', 1); c.px(x + 2, y + 1, 'steel', 1); c.px(x + 3, y + 1, 'steel', 2)
            c.px(x + 1, y + 2, 'steel', 2); c.px(x + 1, y + 3, 'steel', 2)
    c.h_(0, 15, 15, 'steel', 2); c.v_(15, 0, 15, 'steel', 2)
    c.h_(0, 15, 0, 'steel', 5); c.v_(0, 0, 15, 'steel', 5)
    for x, y in ((0, 0), (15, 0), (0, 15), (15, 15)):
        c.px(x, y, 'steel', 3)
    return c


@tex
def steel_catwalk():
    c = C(16)
    # expanded-metal walkway: treads with staggered struts
    for n, y in enumerate((4, 7, 10, 13)):
        c.h_(1, 14, y, 'steel', 5); 
        for x in range(1, 15):
            if (x + n) % 2: c.px(x, y, 'steel', 6 if (x + n) % 4 == 1 else 4)
    for n, y in enumerate((2, 5, 8, 11)):
        for x in ((4, 11), (7, 8), (4, 11), (7, 8))[n]:
            c.px(x, y, 'steel', 3); c.px(x, y + 1, 'steel', 3)
        c.h_(1, 14, y, 'steel', 1) if n else None
    c.h_(0, 15, 0, 'steel', 5); c.v_(0, 0, 15, 'steel', 4)
    c.h_(1, 14, 1, 'steel', 3); c.v_(1, 1, 14, 'steel', 3)
    c.h_(0, 15, 15, 'steel', 1); c.v_(15, 0, 15, 'steel', 1)
    c.h_(1, 14, 14, 'steel', 4); c.v_(14, 1, 14, 'steel', 4)
    for x, y in ((0, 0), (14, 0), (0, 14), (14, 14)):
        c.px(x, y, 'bronze', 5); c.px(x + 1, y, 'bronze', 4); c.px(x, y + 1, 'bronze', 4); c.px(x + 1, y + 1, 'bronze', 2)
    return c


@tex
def steel_bars():
    c = C(16)
    for x in (1, 6, 11):
        c.v_(x, 0, 15, 'steel', 5); c.v_(x + 1, 0, 15, 'steel', 3)
        c.v_(x + 2, 0, 15, 'steel', 1)
        c.pts('steel', 6, (x, 4), (x, 5), (x, 11)); c.pts('steel', 4, (x, 8), (x, 14))
    for y in (2, 12):
        c.h_(0, 15, y, 'steel', 5); c.h_(0, 15, y + 1, 'steel', 2)
        for x in (1, 6, 11):
            c.px(x, y, 'bronze', 6); c.px(x + 1, y, 'bronze', 4); c.px(x, y + 1, 'bronze', 3); c.px(x + 1, y + 1, 'bronze', 2)
    return c


def glass(c, x0, y0, x1, y1, col, streaks):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            c.px(x, y, col)
    for x, y in streaks:
        c.px(x, y, (236, 250, 250, 170))


@tex
def industrial_glass():
    c = C(16)
    glass(c, 0, 0, 15, 15, (150, 190, 205, 48), [(3, 6), (4, 5), (5, 4), (6, 3), (3, 7), (4, 6), (5, 5), (6, 4), (7, 3), (9, 13), (10, 12), (11, 11), (12, 10), (13, 9)])
    c.h_(0, 15, 0, 'steel', 5); c.v_(0, 0, 15, 'steel', 4)
    c.h_(0, 15, 15, 'steel', 2); c.v_(15, 0, 15, 'steel', 2)
    for x, y, dx, dy in ((0, 0, 1, 1), (15, 0, -1, 1), (0, 15, 1, -1), (15, 15, -1, -1)):
        c.px(x, y, 'steel', 3); c.px(x + dx, y + dy, 'steel', 6)
        c.px(x + 2 * dx, y + dy, 'steel', 3); c.px(x + dx, y + 2 * dy, 'steel', 3)
    return c


@tex
def framed_bronze_glass():
    c = C(16)
    glass(c, 0, 0, 15, 15, (190, 205, 190, 48), [(3, 5), (4, 4), (5, 3), (3, 6), (4, 5), (5, 4), (6, 3), (10, 5), (11, 4), (12, 3), (3, 12), (4, 11), (5, 10), (11, 12), (12, 11)])
    r = 'bronze'
    c.h_(0, 15, 0, r, 5); c.v_(0, 0, 15, r, 5); c.h_(0, 15, 15, r, 1); c.v_(15, 0, 15, r, 1)
    c.h_(1, 14, 1, r, 3); c.v_(1, 1, 14, r, 3); c.h_(1, 14, 14, r, 4); c.v_(14, 1, 14, r, 3)
    c.v_(7, 2, 13, r, 5); c.v_(8, 2, 13, r, 2)
    c.h_(2, 13, 7, r, 5); c.h_(2, 13, 8, r, 2)
    c.art(6, 6, ['.55.', '5643', '5432', '.32.'], r)
    for x, y in ((0, 0), (14, 0), (0, 14), (14, 14)):
        c.px(x, y, r, 6); c.px(x + 1, y, r, 4); c.px(x, y + 1, r, 4); c.px(x + 1, y + 1, r, 2)
    return c


# ------------------------------------------------------------------ belts
def belt(fast=False):
    c = C(16, fill=('rubber', 3))
    for y in range(16):
        k = y % 4
        c.h_(2, 13, y, 'rubber', {0: 4, 1: 3, 2: 3, 3: 2}[k])
    hi = 'bronze' if fast else 'canvas'
    if fast:
        for oy in (0, 8):                   # solid double chevrons
            for x in range(3, 13):
                d = int(abs(x - 7.5))
                c.px(x, (oy + d) % 16, hi, 5 if x < 8 else 4)
                c.px(x, (oy + d + 1) % 16, hi, 4 if x < 8 else 3)
                c.px(x, (oy + d + 2) % 16, 'rubber', 1)
                c.px(x, (oy + d + 4) % 16, 'red', 4 if x < 8 else 3)
                c.px(x, (oy + d + 5) % 16, 'rubber', 1)
    else:
        for oy in (0, 8):
            for x in range(4, 12):
                d = int(abs(x - 7.5))
                c.px(x, (oy + d) % 16, hi, 2 if x < 8 else 1)
                c.px(x, (oy + d + 1) % 16, hi, 1 if x < 8 else 0)
                c.px(x, (oy + d + 2) % 16, 'rubber', 1)
    # guide edges with cleats
    e = 'bronze' if fast else 'steel'
    for y in range(16):
        k = y % 4
        c.px(0, y, 'rubber', 1); c.px(15, y, 'rubber', 0)
        c.px(1, y, e, (5, 4, 4, 1)[k]); c.px(14, y, e, (4, 3, 3, 1)[k])
        c.px(2, y, 'rubber', 1); c.px(13, y, 'rubber', 4)
    return c


def strip(base, n, step):
    c = C(16, 16 * n)
    for f in range(n):
        for y in range(16):
            c.p[f * 16 + y] = base.p[(y + f * step) % 16][:]
    return c


@tex
def conveyor_belt(): return belt()


@tex
def conveyor_belt_moving(): return strip(belt(), 16, 1)


@tex
def fast_conveyor_belt(): return belt(True)


@tex
def fast_conveyor_belt_moving(): return strip(belt(True), 8, 2)


def belt_side(r, axle):
    c = casing(r)
    # belt edge above and below, roller row in the middle band (tileable horizontally)
    c.rect(0, 0, 15, 15, r, 3)
    c.h_(0, 15, 0, 'rubber', 4); c.h_(0, 15, 1, 'rubber', 2)
    c.h_(0, 15, 14, 'rubber', 3); c.h_(0, 15, 15, 'rubber', 1)
    c.h_(0, 15, 2, r, 1); c.h_(0, 15, 3, r, 5); c.h_(0, 15, 12, r, 2); c.h_(0, 15, 13, r, 1)
    c.h_(0, 15, 4, r, 4); c.h_(0, 15, 11, r, 3)
    for x0 in (1, 9):
        c.art(x0, 5, ['.1111.', '134431', '135421', '124321', '113211', '.1111.'], 'steel')
        c.art(x0 + 2, 7, ['64', '42'], axle)
    c.pts(r, 6, (7, 4), (15, 4)); c.pts(r, 1, (8, 5), (0, 5)); c.pts(r, 6, (7, 10), (15, 10)); c.pts(r, 1, (8, 11), (0, 11))
    c.v_(7, 6, 9, r, 2); c.v_(8, 6, 9, r, 5); c.v_(15, 6, 9, r, 2); c.v_(0, 6, 9, r, 5)
    return c


@tex
def conveyor_side(): return belt_side('tuff', 'bronze')


@tex
def fast_conveyor_side(): return belt_side('bronze', 'red')
