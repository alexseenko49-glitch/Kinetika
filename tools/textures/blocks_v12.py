"""Version 1.2 blocks: new metals, functional blocks, colour families and decoration."""
import math
import blocks_base
import blocks_machines
import blocks_parts
import blocks_v11
import decor_v11
from lib import C, R
from casings import gear
from blocks_base import strokes, glass, ORE
from blocks_machines import chevrons, plate
from blocks_v11 import remap, rivet
from machines_v12 import louvre
from palette_v11 import PAINT
from palette_v12 import cas, pic

B = {}


def tex(f):
    B[f.__name__] = f
    return f


def pair(f):
    B[f.__name__] = lambda: f(False)
    B[f.__name__ + '_on'] = lambda: f(True)
    return f


def swap(c, a, b, other=None):
    """Recolour material a as b; optionally b's old pixels as `other`."""
    t = {a: '#'}
    if other: t[b] = other
    return remap(remap(c, t), {'#': b})


# ------------------------------------------------------------------ new metals
def ore(bg, edge):
    # violet wolframite blades: long slanted crystals instead of the round tin nuggets
    c = bg
    O = ['................',
         '...56......56...',
         '..5442....5432..',
         '..432....5431...',
         '..21......21....',
         '................',
         '......56....5...',
         '.....5443..543..',
         '....54432...21..',
         '.....321........',
         '.56.......56....',
         '5432.....5443...',
         '.431....54432...',
         '..1......321....',
         '.....56.........',
         '.....42.........']
    for y in range(16):
        for x in range(16):
            if O[y][x] != '.':
                for dx, dy in ((1, 0), (0, 1), (-1, 0)):
                    X, Y = (x + dx) % 16, (y + dy) % 16
                    if O[Y][X] == '.': c.px(X, Y, c.p[Y][X][0], edge)
    c.art(0, 0, O, 'tungsten')
    return c


@tex
def tungsten_ore(): return ore(blocks_base.stone(), 1)


@tex
def deepslate_tungsten_ore(): return ore(blocks_base.deepslate(), 0)


@tex
def raw_tungsten_block():
    c = remap(blocks_base.raw_tin_block(), {'tin': 'tungsten'})
    for x, y in ((3, 1), (9, 6), (14, 12), (2, 10), (15, 6), (9, 14)): c.px(x, y, 'tungsten', 6)
    return c


@tex
def tungsten_block():
    # one forged plate per block: chamfered octagon field with a pressed diamond
    c = C(16, fill=('tungsten', 3))
    c.raised(0, 0, 15, 15, 'tungsten', 3); c.h_(1, 14, 1, 'tungsten', 5); c.v_(1, 1, 14, 'tungsten', 4)
    c.h_(1, 14, 14, 'tungsten', 2); c.v_(14, 2, 14, 'tungsten', 2)
    for k in range(7):
        c.px(7 - k + 0, 2 + k, 'tungsten', 6 if k < 6 else 5); c.px(8 + k, 2 + k, 'tungsten', 5)
        c.px(1 + k, 8 + k, 'tungsten', 2) if k else None; c.px(14 - k, 8 + k, 'tungsten', 1) if k else None
    for y in range(4, 13):
        for x in range(2, 14):
            if abs(x - 7.5) + abs(y - 7.5) < 5.5: c.px(x, y, 'tungsten', 4)
    c.pts('tungsten', 5, (6, 6), (7, 5), (5, 7), (7, 6), (6, 7)); c.pts('tungsten', 3, (9, 9), (8, 10), (10, 8), (9, 10), (10, 9))
    rivet(c, 'tungsten', (1, 1), (13, 1), (1, 13), (13, 13))
    return c


def pebbles(c, r):
    P = [(1, 0, 4, 3), (7, 1, 3, 3), (12, 0, 3, 2), (0, 4, 3, 3), (5, 5, 5, 3), (11, 4, 4, 4), (2, 9, 4, 3), (8, 9, 3, 3), (13, 10, 4, 3), (0, 13, 3, 2), (5, 13, 4, 3), (11, 13, 3, 3)]
    for n, (x, y, w, h) in enumerate(P):
        i = (4, 3, 5, 4, 3, 4)[n % 6]
        for b in range(h):
            for a in range(w):
                if (a in (0, w - 1)) and (b in (0, h - 1)) and w > 3: continue
                k = i + (1 if b == 0 else 0) - (1 if b == h - 1 else 0) - (1 if a == w - 1 else 0)
                c.px((x + a) % 16, (y + b) % 16, r, k)
        c.px((x + 1) % 16, y % 16, r, min(6, i + 2))
        c.px((x + w - 1) % 16, (y + h) % 16, r, 1); c.px((x + 1) % 16, (y + h) % 16, r, 1)
    return c


@tex
def bauxite():
    c = C(16, fill=('bauxite', 2))
    pebbles(c, 'bauxite')
    c.pts('cream', 3, (6, 6), (13, 5), (9, 10)); c.pts('bauxite', 0, (4, 4), (10, 8), (7, 12), (15, 9))
    return c


@tex
def polished_bauxite():
    c = C(16, fill=('bauxite', 4))
    c.raised(0, 0, 15, 15, 'bauxite', 4); c.h_(1, 14, 14, 'bauxite', 3); c.v_(14, 1, 14, 'bauxite', 3)
    for x, y, w, h, i in ((2, 2, 3, 2, 5), (8, 3, 4, 2, 3), (4, 6, 4, 3, 3), (10, 7, 3, 3, 5), (2, 10, 3, 3, 5), (7, 11, 4, 2, 5), (12, 12, 2, 1, 3)):
        c.rect(x, y, x + w - 1, y + h - 1, 'bauxite', i); c.px(x + w - 1, y + h - 1, 'bauxite', 4)
    c.pts('bauxite', 6, (2, 2), (10, 7), (7, 11)); c.pts('bauxite', 2, (7, 8), (11, 4))
    return c


@tex
def bauxite_bricks():
    c = C(16, fill=('bauxite', 1))
    for y0, off, t in ((0, 0, (4, 3)), (8, 4, (3, 4))):
        for k in (0, 1):
            x0 = off + k * 8
            i = t[k]
            for y in range(7):
                for x in range(7):
                    s = i + (1 if y == 0 or x == 0 else 0) - (1 if y == 6 or x == 6 else 0)
                    c.px((x0 + x) % 16, y0 + y, 'bauxite', s)
            c.px(x0 % 16, y0, 'bauxite', 6); c.pts('bauxite', i + 1, ((x0 + 3) % 16, y0 + 2), ((x0 + 4) % 16, y0 + 2)); c.pts('bauxite', i - 1, ((x0 + 2) % 16, y0 + 4), ((x0 + 5) % 16, y0 + 3))
    return c


@tex
def aluminium_block():
    # brushed billet: thin horizontal lines between bright chamfers
    c = C(16, fill=('aluminium', 4))
    for y in range(16): c.h_(0, 15, y, 'aluminium', (4, 5, 4, 4, 3, 4, 5, 4)[y % 8])
    strokes(c, 'aluminium', [(3, 3, 5, 5), (4, 9, 4, 4), (7, 2, 4, 3), (9, 7, 6, 6), (11, 3, 5, 5), (12, 10, 3, 4), (13, 4, 4, 3)])
    c.h_(0, 15, 0, 'aluminium', 6); c.v_(0, 0, 15, 'aluminium', 6); c.h_(0, 15, 15, 'aluminium', 2); c.v_(15, 0, 15, 'aluminium', 2)
    c.h_(1, 14, 14, 'aluminium', 3); c.v_(14, 1, 14, 'aluminium', 3); c.pts('aluminium', 4, (15, 0), (0, 15))
    return c


@tex
def aluminium_plating():
    # vertical sheets with a folded seam and small screws
    c = C(16)
    for x0 in (0, 8):
        for d, i in enumerate((6, 5, 4, 4, 4, 4, 3, 2)): c.v_(x0 + d, 0, 15, 'aluminium', i)
    strokes(c, 'aluminium', [(3, 2, 4, 5), (4, 3, 3, 5), (9, 10, 4, 5), (10, 11, 3, 5), (12, 2, 3, 3), (6, 10, 3, 3)])
    for x0, y in ((0, 0), (8, 8)):
        c.h_(x0, x0 + 6, y, 'aluminium', 6); c.h_(x0, x0 + 7, (y + 15) % 16, 'aluminium', 2)
        for x in (x0 + 2, x0 + 5):
            c.px(x, y + 1, 'steel', 4); c.px(x, (y + 14) % 16, 'steel', 4); c.px(x + 1, y + 1, 'aluminium', 6)
    return c


@tex
def tungsten_plating():
    # pinwheel of four riveted armour plates around a square boss
    c = C(16, fill=('tungsten', 1))
    for x0, y0, x1, y1, i in ((0, 0, 9, 5, 3), (10, 0, 15, 9, 4), (6, 10, 15, 15, 3), (0, 6, 5, 15, 4), (6, 6, 9, 9, 2)):
        c.rect(x0, y0, x1, y1, 'tungsten', i)
        c.h_(x0, x1, y0, 'tungsten', i + 2); c.v_(x0, y0, y1, 'tungsten', i + 1)
        c.h_(x0, x1, y1, 'tungsten', 1); c.v_(x1, y0, y1, 'tungsten', 1)
        if i > 2:
            for x, y in ((x0 + 1, y0 + 1), (x1 - 1, y0 + 1), (x0 + 1, y1 - 1), (x1 - 1, y1 - 1)): c.px(x, y, 'tungsten', 6)
    strokes(c, 'tungsten', [(2, 3, 4, 4), (3, 4, 3, 2), (4, 11, 3, 5), (6, 12, 2, 3), (12, 9, 4, 4), (13, 8, 3, 2), (10, 1, 3, 5), (12, 2, 2, 3)])
    c.art(7, 7, ['64', '42'], 'bronze')
    return c


@tex
def aluminium_casing(): return cas('aluminium')


@tex
def tungsten_casing(): return cas('tungsten')


def port(r, metal):
    p = remap(__import__('casings').port('steel'), {'steel': r, 'bronze': metal})
    return p


@tex
def aluminium_port(): return port('aluminium', 'steel')


@tex
def tungsten_port(): return port('tungsten', 'bronze')


# ------------------------------------------------------------------ functional blocks
@tex
def treadmill_belt():
    c = C(16, fill=('rubber', 3))
    for y in range(16):
        k = y % 4
        c.h_(1, 14, y, 'rubber', (5, 3, 3, 1)[k]); c.px(0, y, 'aluminium', (5, 4, 4, 2)[k]); c.px(15, y, 'aluminium', (4, 3, 3, 1)[k])
    # worn runner's track and foot marks
    for y in range(16):
        if y % 4 in (1, 2): c.px(1, y, 'yellow', 4); c.px(14, y, 'yellow', 3)
    for x0, y0 in ((4, 1), (9, 9)):
        pic(c, x0, y0, [' ab', 'aab', 'abb', ' b ', ' ab', ' b '], 'a rubber6 b rubber5')
    return c


@tex
def treadmill_side():
    c = blocks_base.belt_side('aluminium', 'bronze')
    c.h_(0, 15, 3, 'yellow', 4); c.h_(0, 15, 12, 'aluminium', 2)
    return c


@tex
def tesla_coil_side():
    c = C(16)
    for y in range(16):
        s = y % 3
        for x in range(16):
            if y >= 15: c.px(x, y, 'coal', 1); continue
            i = (5, 4, 1)[s] + (1 if x in (3, 4, 5) and s == 0 else 0) - (1 if x > 10 else 0) - (1 if x > 13 else 0)
            c.px(x, y, 'copper' if s < 2 else 'coal', max(0, i))
        c.px((y // 3 * 5 + 2) % 16, y, 'coal', 2) if s == 2 else None
    return c


@tex
def tesla_coil_top():
    c = C(16, fill=('copper', 2))
    c.raised(0, 0, 15, 15, 'copper', 3)
    c.ring(6.3, 7.4, 'copper', 5); c.ring(5.6, 6.3, 'coal', 1, lit=0)
    c.ring(0, 5.6, 'silver', 2); c.ring(0, 4.9, 'silver', 3, cx=7, cy=7); c.ring(0, 3.6, 'silver', 4, lit=0, cx=6.3, cy=6.3); c.ring(0, 1.9, 'silver', 6, lit=0, cx=5.7, cy=5.7)
    c.pts('purple', 5, (10, 10), (11, 8)); c.pts('purple', 4, (9, 11), (11, 9))
    return c


@pair
def growth_lamp(on):
    c = cas('aluminium', 3)
    c.window(3, 3, 12, 12, 'steel')
    # magenta diffuser with a grid of diodes and the leaf sign in front
    c.rect(3, 3, 12, 12, 'pink', 3 if on else 0)
    c.ring(0, 5.4, 'pink', 4 if on else 0, lit=0); c.ring(0, 3.6, 'pink', 5 if on else 1, lit=0)
    for x in (4, 7, 8, 11):
        for y in (4, 11): c.px(x, y, *(('white', 6) if on else ('pink', 2)))
        c.px(4 if x < 8 else 11, x, *(('white', 6) if on else ('pink', 2)))
    pic(c, 5, 5, ['    gg', '  gggG', ' gggGG', ' ggGG ', 'gGGG  ', 'v     '], 'g lime5 G green4 v green3' if on else 'g green3 G green2 v green1')
    return c


@tex
def elevator_top():
    c = cas('aluminium', 3)
    c.ring(0, 6.4, 'steel', 1, lit=0); c.ring(5.2, 6.2, 'yellow', 4); c.ring(0, 5.2, 'steel', 3, lit=0)
    pic(c, 5, 3, ['  Aa  ', ' AAaa ', 'AAAaaa', '      ', '      ', '      ', '      ', 'BBBbbb', ' BBbb ', '  Bb  '], 'A cyan5 a cyan3 B amber5 b amber3')
    c.h_(4, 11, 7, 'silver', 5); c.h_(4, 11, 8, 'silver', 2)
    return c


@tex
def elevator_side():
    c = cas('aluminium', 3)
    c.window(4, 3, 11, 12, 'aluminium')
    # scissor lift
    for k in range(8):
        for dy, i in ((0, 5), (1, 3)):
            c.px(4 + k, 4 + k + dy - (0 if k < 7 else 0), 'steel', i)
    for k in range(8):
        for dy, i in ((0, 6), (1, 4)): c.px(11 - k, 4 + k + dy, 'steel', i)
    c.art(7, 7, ['65', '53'], 'bronze'); c.h_(4, 11, 3, 'yellow', 5); c.h_(4, 11, 12, 'yellow', 3)
    return c


@tex
def launch_pad_top():
    c = cas('steel', 3)
    c.raised(2, 2, 13, 13, 'aluminium', 4)
    plate(c, 4, 4, 11, 11, 'aluminium')
    chevrons(c, 4, 4, 2, True, 'red', 4)
    for x, y in ((2, 2), (12, 2), (2, 12), (12, 12)): c.art(x, y, ['65', '42'], 'yellow')
    return c


@tex
def launch_pad_side():
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'steel')
    return pic(c, 3, 3, ['rrwwrrwwrr', '5555555553', '.6......6.', '..5....5..', '...4..4...', '...6..6...', '..5....5..', '.4......4.', '..6....6..', 'ssSSSSSSss'], 'r red4 w white5 S steel5 s steel4')


@pair
def siren_side(on):
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'steel')
    p = 'R red6 r red5 q red4 k red3 w amber6 H iron5 h iron3 . red1' if on else 'R red3 r red2 q red1 k red0 w red4 H iron5 h iron3'
    return pic(c, 3, 3, ['...rrrr...', '..rRRRrq..', '.rRwwRrqq.', '.rRwwRrqk.', '.rRRRrqqk.', 'SSSSSSssss', '...Hhh....', '..HHhhh...', '.HHhhhhh..', 'HHHhhhhhhh'], p + ' S steel6 s steel3')


@tex
def siren_top():
    c = cas('steel', 3)
    c.ring(4.6, 5.8, 'steel', 5); c.ring(0, 4.6, 'red', 2, lit=0); c.ring(0, 4.0, 'red', 3); c.ring(0, 2.2, 'red', 4)
    c.pts('red', 6, (6, 6), (6, 5)); c.px(5, 6, 'red', 5)
    return c


@tex
def lift_chute_side():
    c = remap(blocks_machines.chute(), {'steel': 'aluminium'})
    c.window(5, 3, 10, 12, 'steel')
    pic(c, 5, 3, ['..Aa..', '.AAaa.', 'AAAaaa', '..Aa..', '..Aa..', '......', '..Bb..', '.BBbb.', 'BB..bb', '......'], 'A lime5 a green4 B green3 b green2')
    return c


@tex
def steel_vault_front():
    c = cas('tungsten')
    c.raised(2, 2, 13, 13, 'steel', 4)
    c.ring(5.0, 6.0, 'steel', 1, lit=0); c.ring(0, 5.0, 'tungsten', 3); c.ring(4.0, 5.0, 'tungsten', 4)
    # four-spoke locking wheel
    c.h_(4, 11, 7, 'silver', 5); c.h_(4, 11, 8, 'silver', 2); c.v_(7, 4, 11, 'silver', 5); c.v_(8, 4, 11, 'silver', 2)
    c.pts('silver', 6, (4, 7), (7, 4)); c.pts('silver', 4, (11, 7), (7, 11)); c.art(6, 6, ['.55.', '5643', '5432', '.32.'], 'bronze')
    rivet(c, 'steel', (2, 2), (12, 2), (2, 12), (12, 12))
    return c


@tex
def steel_vault_side():
    c = cas('tungsten')
    for x in (3, 8):
        c.raised(x, 3, x + 4, 12, 'steel', 4)
        c.pts('tungsten', 6, (x + 2, 5), (x + 2, 10)); c.pts('steel', 1, (x + 2, 6), (x + 2, 11))
    c.h_(2, 13, 7, 'tungsten', 5); c.h_(2, 13, 8, 'tungsten', 1)
    return c


@tex
def steel_vault_top():
    c = cas('tungsten')
    t = remap(blocks_machines.vault_top(), {})
    for y in range(3, 13):
        for x in range(3, 13): c.p[y][x] = t.p[y][x]
    return c


def _fast(c):
    c = remap(c, {'copper': 'tungsten', 'teal': 'amber', 'bronze': 'red'})
    return c


@tex
def fast_extractor_front():
    c = _fast(blocks_machines.extractor_front())
    c.pts('amber', 5, (4, 4), (11, 4), (4, 11), (11, 11))
    return c


@tex
def fast_extractor_back():
    c = _fast(blocks_machines.extractor_back())
    c.h_(4, 11, 3, 'red', 5); c.v_(3, 4, 11, 'red', 5); c.h_(4, 11, 12, 'red', 3); c.v_(12, 4, 11, 'red', 3)
    return c


@tex
def fast_extractor_side():
    c = _fast(blocks_machines.extractor_side())
    for x in (4, 7, 10): c.pts('amber', 6, (x + 1, 8))
    return c


@tex
def bronze_tank_side():
    c = swap(blocks_v11.steel_tank_side(), 'steel', 'bronze')
    c = remap(c, {'amber': 'teal'})
    rivet(c, 'steel', (0, 0), (14, 0), (0, 14), (14, 14))
    return c


@tex
def bronze_tank_top():
    c = swap(blocks_v11.steel_tank_top(), 'steel', 'bronze', 'steel')
    return c


@tex
def glass_pipe():
    c = C(16)
    glass(c, 0, 0, 15, 15, (165, 205, 220, 60), [(4, y) for y in range(3, 13)] + [(5, 5), (5, 6), (11, 9), (11, 10), (11, 11)])
    for y in range(16):                                  # darker walls of the tube
        for x in (0, 1, 14, 15): c.px(x, y, (120, 165, 190, 120 if x in (0, 15) else 90))
    for y0 in (0, 7, 14):                                # copper rings; 14/15 + 0/1 form one flange across the joint
        h = 2
        for x in range(16):
            i = (3, 4, 5, 6, 6, 5, 5, 4, 4, 4, 3, 3, 3, 2, 2, 1)[x]
            c.px(x, y0, 'copper', i); c.px(x, y0 + 1, 'copper', max(0, i - 2))
    for x in (3, 11): c.px(x, 0, 'bronze', 6); c.px(x, 14, 'bronze', 6)
    return c


@tex
def glass_pipe_end():
    c = C(16, fill=('copper', 3))
    c.raised(0, 0, 15, 15, 'copper', 3); c.raised(2, 2, 13, 13, 'copper', 4)
    c.ring(3.9, 5.2, 'bglass', 4); c.ring(3.2, 3.9, 'bglass', 1, lit=-1)
    for y in range(16):
        for x in range(16):
            if math.hypot(x - 7.5, y - 7.5) <= 3.2: c.px(x, y, (165, 205, 220, 70))
    c.px(6, 6, (240, 250, 252, 170)); c.px(7, 5, (240, 250, 252, 170))
    for x, y in ((1, 1), (13, 1), (1, 13), (13, 13)): c.art(x, y, ['64', '41'], 'bronze')
    return c


@tex
def rain_collector_top():
    c = cas('copper', 3); c.window(3, 3, 12, 12, 'copper')
    for k, i in enumerate((2, 3)):                       # sloping funnel
        c.h_(3 + k, 12 - k, 3 + k, 'copper', i); c.v_(3 + k, 3 + k, 12 - k, 'copper', i); c.v_(12 - k, 3 + k, 12 - k, 'copper', i + 2); c.h_(3 + k, 12 - k, 12 - k, 'copper', i + 2)
    c.rect(5, 5, 10, 10, 'blue', 2); c.h_(5, 10, 5, 'blue', 0)
    for x in (6, 9): c.v_(x, 5, 10, 'steel', 5)          # leaf grate
    for y in (7, 9): c.h_(5, 10, y, 'steel', 4)
    c.pts('blue', 5, (7, 6), (5, 8), (10, 10), (8, 8)); c.pts('blue', 6, (8, 6), (10, 8)); c.pts('blue', 4, (4, 5), (5, 11), (11, 6)); c.pts('blue', 5, (4, 4), (11, 10))
    return c


@tex
def rain_collector_side():
    c = cas('copper', 3)
    c.window(4, 3, 11, 12, 'copper'); c.rect(4, 3, 11, 12, 'blue', 0)
    return pic(c, 4, 3, ['.d....D.', '......d.', '..D.....', '..d..D..', '.....d..', '........', 'WwWWwwWw', 'wWwwWwww', 'wwwwwwwv', 'vvvvvvvv'], '. blue0 D blue6 d blue4 W blue5 w blue3 v blue2')


@pair
def pulse_generator_front(on):
    c = cas('steel', 3)
    c.ring(5.0, 6.4, 'bronze', 4); c.ring(4.5, 5.0, 'bronze', 1, lit=-1); c.ring(0, 4.6, 'cream', 5, lit=0)
    for x, y in ((7, 3), (8, 3), (12, 7), (12, 8), (7, 12), (8, 12), (3, 7), (3, 8)): c.px(x, y, 'coal', 2)
    r = 5 if on else 2
    for x, y in ((7, 7), (8, 6), (9, 5), (10, 4), (7, 8), (8, 8), (8, 7)): c.px(x, y, 'red', r)
    c.pts('red', 6 if on else 3, (10, 4), (9, 5)); c.pts('red', 1, (8, 8))
    for x, y in ((6, 9), (5, 10)): c.px(x, y, 'coal', 2)
    for x, y in ((4, 5), (11, 10), (5, 11), (10, 11), (5, 4)): c.px(x, y, 'cream', 3)
    if on:
        for x, y in ((9, 4), (10, 5), (11, 4), (11, 5), (9, 3)): c.px(x, y, 'red', 5) if c.p[y][x][0] == 'cream' else None
    return c


@tex
def pulse_generator_side():
    c = cas('steel', 3); plate(c, 3, 3, 12, 12, 'steel')
    # square wave
    return pic(c, 3, 3, ['          ', '          ', ' RRRR  RRR', ' R  R  R  ', ' R  R  R  ', ' r  r  r  ', ' r  r  r  ', 'rr  rrrr  ', '          ', '66 55 44 3'], 'R red5 r red3')


@tex
def bronze_cogwheel_face():
    c = swap(blocks_v11.steel_cogwheel_face(), 'steel', 'bronze', 'steel')
    return c


@tex
def bronze_cogwheel_teeth(): return swap(blocks_v11.steel_cogwheel_teeth(), 'steel', 'bronze', 'steel')


@tex
def large_bronze_cogwheel_face(): return swap(blocks_v11.large_steel_cogwheel_face(), 'steel', 'bronze', 'steel')


@tex
def steel_flywheel_face(): return remap(blocks_parts.flywheel_face(), {'steel': 'tungsten', 'bronze': 'steel'})


@tex
def steel_flywheel_rim(): return remap(blocks_parts.flywheel_rim(), {'steel': 'tungsten', 'bronze': 'steel'})


def quad(metal, r, up, base):
    c = cas(metal, 3)
    plate(c, 3, 3, 12, 12, metal)
    # four chevrons in a 2x2 block: "x4" next to the two wide ones of the simple gearbox
    rows = ['  A  ', ' AAa ', 'AA aa', 'A   a']
    for x0 in (3, 8):
        for n, y0 in enumerate((3, 8)):
            i = base - (n if up else 1 - n)
            pic(c, x0, y0, rows if up else rows[::-1], {'A': (r, i + 1), 'a': (r, i - 1)})
    return c


@tex
def quad_overdrive_side(): return quad('tungsten', 'amber', True, 5)


@tex
def quad_reducer_side(): return quad('aluminium', 'cyan', False, 5)


def quad_end(metal, bearing, accent):
    c = port(metal, bearing)
    # four coloured pips around the bearing
    for x, y in ((3, 3), (11, 3), (3, 11), (11, 11)): c.art(x, y, ['65', '43'], accent)
    return c


@tex
def quad_overdrive_end(): return quad_end('tungsten', 'steel', 'amber')


@tex
def quad_reducer_end(): return quad_end('aluminium', 'steel', 'cyan')


@pair
def inverted_clutch_side(on):
    # same discs as the clutch, bronze lining, joined instead of apart; the lamp burns green-white when unpowered
    c = blocks_machines.B['clutch_side']()
    c = remap(c, {'teal': 'orange'})
    c.rect(6, 7, 9, 11, 'void', 1)
    c.v_(6, 7, 11, 'orange', 3); c.v_(7, 7, 11, 'orange', 5); c.v_(8, 7, 11, 'orange', 4); c.v_(9, 7, 11, 'orange', 2)
    c.v_(5, 7, 11, 'void', 1); c.v_(10, 7, 11, 'void', 1)
    c.h_(3, 5, 8, 'iron', 6); c.h_(3, 5, 9, 'iron', 4); c.h_(3, 5, 10, 'iron', 2); c.h_(10, 12, 8, 'iron', 5); c.h_(10, 12, 9, 'iron', 4); c.h_(10, 12, 10, 'iron', 2)
    c.art(6, 3, ['1221', '1110'] if on else ['5665', '4554'], 'red')
    c.pts('void' if on else 'red', 1 if on else 2, (5, 3), (5, 4), (10, 3), (10, 4))
    return c


@tex
def wooden_casing():
    c = C(16)
    for y0, i in ((0, 4), (4, 3), (8, 4), (12, 3)):
        c.rect(0, y0, 15, y0 + 3, 'darkoak', i); c.h_(0, 15, y0, 'darkoak', i + 1); c.h_(0, 15, y0 + 3, 'darkoak', 1)
    strokes(c, 'darkoak', [(5, 5, 4, 2), (6, 8, 4, 4), (9, 5, 4, 5), (10, 4, 3, 3), (6, 3, 2, 2)])
    # square wooden frame with thin iron corner angles
    c.rect(0, 0, 15, 2, 'darkoak', 5); c.rect(0, 13, 15, 15, 'darkoak', 4); c.rect(0, 0, 2, 15, 'darkoak', 5); c.rect(13, 0, 15, 15, 'darkoak', 4)
    c.h_(0, 15, 0, 'darkoak', 6); c.v_(0, 0, 15, 'darkoak', 6); c.h_(0, 15, 15, 'darkoak', 1); c.v_(15, 0, 15, 'darkoak', 1)
    c.h_(3, 12, 2, 'darkoak', 2); c.v_(2, 3, 12, 'darkoak', 2); c.h_(3, 12, 3, 'darkoak', 1); c.v_(3, 3, 12, 'darkoak', 1); c.h_(3, 12, 13, 'darkoak', 5); c.v_(13, 3, 12, 'darkoak', 5)
    c.pts('darkoak', 3, (6, 1), (7, 1), (10, 1), (1, 6), (1, 9), (6, 14), (9, 14), (14, 7), (14, 10))
    for x, y in ((0, 0), (12, 0), (0, 12), (12, 12)):
        X, Y = x == 0, y == 0
        for k in range(4):
            c.px(x + k, 0 if Y else 15, 'steel', 5 if Y else 1); c.px(x + k, 1 if Y else 14, 'steel', 4 if Y else 3)
            c.px(0 if X else 15, y + k, 'steel', 5 if X else 1); c.px(1 if X else 14, y + k, 'steel', 4 if X else 3)
        c.px(1 if X else 14, 1 if Y else 14, 'steel', 6)
    return c


@tex
def wooden_port():
    c = wooden_casing(); p = __import__('casings').port('steel')
    for y in range(16):
        for x in range(16):
            if math.hypot(x - 7.5, y - 7.5) <= 5.25: c.p[y][x] = p.p[y][x]
    return c


@tex
def tunnel_borer_front():
    c = cas('tungsten', 3)
    # bearing race of the cutter head, muck chutes in the corners
    c.ring(0, 6.6, 'tungsten', 1, lit=0); c.ring(5.0, 6.4, 'yellow', 4); c.ring(4.2, 5.0, 'tungsten', 1, lit=-1); c.ring(0, 4.2, 'tungsten', 3)
    for a in range(12):
        t = math.radians(30 * a)
        if a % 2: c.px(round(7.5 + math.cos(t) * 5.7), round(7.5 + math.sin(t) * 5.7), 'coal', 1)
    c.ring(2.4, 3.4, 'bronze', 4); c.rect(6, 6, 9, 9, 'void', 0); c.h_(6, 9, 9, 'void', 3)
    return c


@tex
def tunnel_borer_side():
    c = cas('tungsten', 3)
    c.rect(2, 9, 13, 12, 'coal', 1)
    for x in range(2, 14):                               # hazard skirt
        for y in (10, 11): c.px(x, y, *(('yellow', 4 if y == 10 else 3) if (x + y) % 4 < 2 else ('coal', 1)))
    c.window(4, 4, 11, 6, 'tungsten')
    return pic(c, 4, 4, ['66666553', 'RR......', '44444332'], 'R red4')


@tex
def tunnel_borer_back():
    c = cas('tungsten', 3)
    louvre(c, 'tungsten', 7, 3)
    for x0, r in ((4, 'amber'), (9, 'red')):
        c.rect(x0, 3, x0 + 2, 5, 'void', 1); c.art(x0, 3, ['565', '454'], r)
    return c


@tex
def borer_head():
    c = C(16)
    # eight hard-metal teeth, all leaning the same way
    T = [(6, 0, ['66', '65', '54']), (11, 1, [' 65', '654', '54 ']), (13, 6, ['665', '543']), (12, 11, ['55 ', '554', ' 43']),
         (8, 13, ['54', '54', '43']), (2, 12, [' 55', '554', '43 ']), (0, 8, ['665', '554']), (1, 2, ['66 ', '655', ' 54'])]
    c.ring(0, 6.3, 'tungsten', 4); c.ring(5.4, 6.3, 'tungsten', 3)
    c.ring(2.6, 4.7, 'void', 0, lit=0)
    for x, y, a in T: pic(c, x, y, a)
    for k in (3, 4, 5, 10, 11, 12):                      # spokes
        c.px(7, k, 'steel', 6); c.px(8, k, 'steel', 4); c.px(k, 7, 'steel', 6); c.px(k, 8, 'steel', 3)
    c.ring(0, 2.9, 'yellow', 4); c.art(7, 7, ['63', '31'], 'steel')
    for x, y in ((3, 4), (11, 3), (12, 11), (4, 12)): c.px(x, y, 'tungsten', 6)
    return c


# ------------------------------------------------------------------ colour families
def colored_bricks(r):
    # four courses, 7x3 bricks in running bond, light mortar shared by all sixteen colours
    c = C(16, fill=('concrete', 3))
    tone = (4, 3, 3, 4, 4, 4, 3, 5)
    for n in range(4):
        y0, off = n * 4, (0, 4)[n % 2]
        for k in (0, 1):
            i, x0 = tone[n * 2 + k], off + k * 8
            for x in range(7):
                X = (x0 + x) % 16
                c.px(X, y0, r, min(6, i + 1)); c.px(X, y0 + 1, r, i); c.px(X, y0 + 2, r, i - 1)
            c.px(x0 % 16, y0 + 1, r, min(6, i + 1)); c.px((x0 + 6) % 16, y0 + 1, r, i - 1); c.px((x0 + 6) % 16, y0 + 2, r, i - 2)
            c.px((x0 + 2 + n) % 16, y0 + 1, r, i - 1)
            c.px((x0 + 7) % 16, y0, 'concrete', 2)
        c.h_(0, 15, y0 + 3, 'concrete', 3)
        for x in range(off, off + 16, 8): c.px((x + 3) % 16, y0 + 3, 'concrete', 4)
    return c


def neon_lamp(r):
    c = C(16, fill=('void', 1))
    pale = tuple(int(v * .35 + 255 * .65) for v in R[r][5]) + (255,)
    core = tuple(int(v * .12 + 255 * .88) for v in R[r][5]) + (255,)
    dark = r == 'paint_black'
    def ink(i): return R[r][i] + (255,)
    if dark: pale, core = (96, 98, 122, 255), (140, 142, 170, 255)
    for y in range(16):
        for x in range(16):
            e = min(x, y, 15 - x, 15 - y)
            if e == 0: c.px(x, y, r, 1 if x + y < 15 else 0)
            elif e == 1: c.px(x, y, ink(4))
            elif e == 2: c.px(x, y, ink(6))
            elif e == 3: c.px(x, y, ink(5))
            elif e == 4: c.px(x, y, ink(4))
            else:
                m = max(abs(x - 7.5), abs(y - 7.5))
                c.px(x, y, core if m < 2 else pale)
    # rounded tube corners and the two electrodes
    for x, y in ((1, 1), (14, 1), (1, 14), (14, 14)): c.px(x, y, r, 1)
    for x, y in ((4, 4), (11, 4), (4, 11), (11, 11)): c.px(x, y, ink(5))
    for x in (7, 8): c.px(x, 14, 'steel', 5); c.px(x, 13, 'steel', 3); c.px(x, 15, 'steel', 1)
    return c


def tinted_glass(r):
    c = blocks_base.industrial_glass()
    body = R[r][4] if r != 'paint_black' else R[r][3]
    hi = tuple(int(v * .4 + 255 * .6) for v in R[r][6])
    for y in range(16):
        for x in range(16):
            q = c.p[y][x]
            if len(q) == 4: c.px(x, y, (hi + (185,)) if q[3] > 100 else body + (118,))
    for k in range(1, 15):                               # deeper colour under the frame
        for x, y in ((k, 1), (1, k)):
            if len(c.p[y][x]) == 4: c.px(x, y, R[r][2] + (140,))
    return c


def corrugated(r):
    c = C(16)
    for x in range(16): c.v_(x, 0, 15, r, (4, 5, 4, 3, 2, 1, 2, 3)[x % 8])
    # overlap of two sheets once per block, washed-out streaks on the crests
    for x in range(16):
        i = c.p[8][x][1]
        c.px(x, 15, r, max(0, i - 1)); c.px(x, 0, r, min(6, i + 1))
    for x, y, n in ((1, 3, 4), (9, 7, 3), (1, 11, 2), (9, 12, 2)): c.v_(x, y, y + n - 1, r, 6)
    for x, y, n in ((3, 6, 3), (11, 2, 3), (4, 11, 2), (12, 9, 3)): c.v_(x, y, y + n - 1, r, 2)
    return c


for _n in PAINT:
    B['colored_bricks_' + _n] = lambda r='paint_' + _n: colored_bricks(r)
    B['neon_lamp_' + _n] = lambda r='paint_' + _n: neon_lamp(r)
    B['industrial_glass_' + _n] = lambda r='paint_' + _n: tinted_glass(r)
    B['corrugated_metal_' + _n] = lambda r='paint_' + _n: corrugated(r)


# ------------------------------------------------------------------ aluminium set and railings
def aluminium_door():
    r = 'aluminium'
    c = decor_v11.door_frame(r, 'steel')
    for y in (3, 4, 26, 27): c.px(0, y, 'steel', 4 if y in (3, 26) else 1); c.px(1, y, 'steel', 3)
    # one tall offset pane, lower leaf with three pressed ribs
    c.rect(3, 2, 9, 13, r, 2); c.h_(3, 9, 13, r, 6); c.v_(9, 3, 13, r, 6)
    for y in range(3, 13):
        for x in range(4, 9): c.px(x, y, None)
    c.h_(4, 8, 7, r, 5); c.h_(4, 8, 8, r, 2)
    for y in range(18, 29): c.h_(3, 12, y, r, 3 if y % 2 else 4)
    c.rect(2, 17, 13, 29, r, 4); c.h_(2, 13, 17, r, 2); c.v_(2, 17, 29, r, 2); c.h_(3, 13, 29, r, 6); c.v_(13, 18, 29, r, 6)
    for y in (19, 22, 25):
        c.h_(4, 11, y, r, 6); c.h_(4, 11, y + 1, r, 3); c.h_(5, 11, y + 2, r, 2) if y == 25 else c.px(11, y + 1, r, 2)
    c.h_(2, 13, 28, 'steel', 4)
    c.rect(11, 13, 14, 16, r, 2); c.art(11, 13, ['5554', '5...', '3221'], 'steel'); c.px(12, 14, r, 3)
    return c


@tex
def aluminium_door_top(): return decor_v11.split(aluminium_door(), True)


@tex
def aluminium_door_bottom(): return decor_v11.split(aluminium_door(), False)


@tex
def aluminium_trapdoor():
    r = 'aluminium'
    c = decor_v11.hatch_frame(r)
    c.rect(2, 2, 13, 13, r, 2); c.h_(2, 13, 13, r, 6); c.v_(13, 3, 13, r, 6)
    for y in range(3, 13):                               # slanted slats
        for x in range(3, 13):
            k = (x + y) % 5
            c.px(x, y, *((r, 5) if k == 0 else (r, 3) if k == 1 else (None,)))
    c.rect(6, 6, 9, 9, r, 4); c.art(6, 6, ['5554', '5643', '5432', '4321'], 'steel')
    rivet(c, 'steel', (0, 0), (14, 0), (0, 14), (14, 14))
    return c


def _metal(name, r):
    return remap(blocks_base.B[name](), {'steel': r, 'bronze': 'steel'})


@tex
def aluminium_grate(): return _metal('steel_grate', 'aluminium')


@tex
def aluminium_catwalk(): return _metal('steel_catwalk', 'aluminium')


@tex
def aluminium_bars(): return _metal('steel_bars', 'aluminium')


@tex
def aluminium_railing(): return remap(decor_v11.steel_railing(), {'steel': 'aluminium'})


@tex
def bronze_railing(): return remap(decor_v11.steel_railing(), {'steel': 'bronze'})


@tex
def bronze_ladder(): return swap(decor_v11.steel_ladder(), 'steel', 'bronze', 'steel')


# ------------------------------------------------------------------ storage and yard
@tex
def wooden_crate():
    c = C(16, fill=('wood', 4))
    for x0 in (2, 5, 8, 11):                             # inner boards
        c.v_(x0, 2, 13, 'wood', 5); c.v_(x0 + 1, 2, 13, 'wood', 4); c.v_(x0 + 2, 2, 13, 'wood', 1)
    c.h_(2, 13, 2, 'wood', 1)
    for k in range(2, 14):                               # diagonal brace
        c.px(k, 15 - k, 'wood', 6); c.px(k, 14 - k, 'wood', 5) if k < 13 else None; c.px(k, 16 - k, 'wood', 2) if k > 2 else None
    c.rect(0, 0, 15, 1, 'wood', 5); c.rect(0, 14, 15, 15, 'wood', 4); c.rect(0, 0, 1, 15, 'wood', 5); c.rect(14, 0, 15, 15, 'wood', 4)
    c.h_(0, 15, 0, 'wood', 6); c.v_(0, 0, 15, 'wood', 6); c.h_(0, 15, 15, 'wood', 2); c.v_(15, 0, 15, 'wood', 2); c.h_(2, 13, 1, 'wood', 4); c.v_(14, 2, 13, 'wood', 3)
    for x, y in ((1, 1), (13, 1), (1, 13), (13, 13)): c.px(x, y, 'steel', 6); c.px(x + 1, y + 1, 'steel', 1); c.px(x + 1, y, 'steel', 3); c.px(x, y + 1, 'steel', 3)
    return c


@tex
def pallet_top():
    c = C(16)
    for n, x0 in enumerate((0, 4, 8, 12)):               # four boards along y with open gaps, cross beams beneath
        for y in (1, 2, 7, 8, 13, 14): c.px(x0 + 3, y, 'wood', 2 if y in (2, 8, 14) else 3)
        i = (4, 5, 4, 5)[n]
        for d, k in enumerate((1, 0, -1)): c.v_(x0 + d, 0, 15, 'wood', i + k)
        for y in (1, 7, 13): c.px(x0 + 1, y, 'steel', 5); c.px(x0 + 1, y + 1, 'wood', 2)
        c.h_(x0, x0 + 2, 15, 'wood', 2)
    strokes(c, 'wood', [(4, 0, 2, 3), (10, 5, 2, 3), (5, 9, 2, 3), (11, 13, 2, 4)])
    return c


@tex
def pallet_side():
    c = C(16)
    for y0, i in ((0, 5), (13, 4)):
        c.rect(0, y0, 15, y0 + 2, 'wood', i); c.h_(0, 15, y0, 'wood', 6); c.h_(0, 15, y0 + 2, 'wood', 2)
        for x in (1, 7, 13): c.px(x + 0, y0 + 1, 'steel', 6)
    for x0 in (0, 6, 12):
        c.rect(x0, 3, x0 + 3, 12, 'wood', 3); c.v_(x0, 3, 12, 'wood', 5); c.v_(x0 + 3, 3, 12, 'wood', 1); c.h_(x0, x0 + 3, 3, 'wood', 1)
        c.pts('wood', 2, (x0 + 1, 6), (x0 + 2, 9)); c.px(x0 + 1, 10, 'wood', 4)
    return c


def drum_side(r):
    c = C(16)
    # curved sheet: light runs along the left third, two rolled hoops
    prof = (2, 3, 4, 5, 5, 4, 4, 4, 3, 3, 3, 3, 2, 2, 2, 1)
    for x in range(16): c.v_(x, 0, 15, r, prof[x])
    for y0 in (0, 5, 10, 14):
        for x in range(16): c.px(x, y0, r, min(6, prof[x] + 1)); c.px(x, y0 + 1, r, max(0, prof[x] - 2))
    return c


@tex
def steel_barrel_side():
    c = drum_side('steel')
    c.rect(4, 7, 9, 9, 'cream', 4); c.h_(4, 9, 9, 'cream', 2); c.h_(5, 8, 8, 'coal', 3); c.pts('steel', 6, (3, 3), (4, 12))
    return c


def drum_top(r, bung):
    c = C(16, fill=(r, 2))
    c.ring(0, 20, r, 1, lit=0); c.ring(6.6, 7.9, r, 5); c.ring(5.8, 6.6, r, 1, lit=-1); c.ring(0, 5.8, r, 3); c.ring(3.6, 4.3, r, 4, lit=-1)
    c.art(8, 4, ['.65.', '6543', '5432', '.32.'], bung); c.art(4, 9, ['65', '42'], bung); c.px(9, 5, bung, 2)
    return c


@tex
def steel_barrel_top(): return drum_top('steel', 'bronze')


@tex
def oil_drum_side():
    c = drum_side('red')
    # black oil drop on a cream diamond
    for y in range(16):
        for x in range(16):
            if abs(x - 7.5) + abs(y - 7.5) < 5.2: c.px(x, y, 'cream', 5 if x < 8 else 4)
    pic(c, 6, 4, [' ok ', ' kk ', 'okkk', 'kkkk', 'kpkk', ' kk '], 'o oil4 k oil1 p oil6')
    return c


@tex
def oil_drum_top(): return drum_top('red', 'steel')


@tex
def cable_spool_side():
    c = C(16)
    # black cable, wound turns of 3px, a cyan tracer now and then
    for y in range(16):
        k = y % 4
        for x in range(16): c.px(x, y, 'rubber', (4, 5, 3, 0)[k] + (1 if k == 1 and x in (3, 4, 5) else 0) - (1 if x > 12 and k < 3 else 0))
    for y0 in (1, 9): c.pts('cyan', 3, *[(x, y0) for x in range(1, 16, 5)]); c.pts('cyan', 2, *[(x + 1, y0) for x in range(1, 14, 5)])
    c.px(9, 3, 'rubber', 3); c.px(9, 7, 'rubber', 2)
    return c


@tex
def cable_spool_end():
    c = C(16, fill=('wood', 1))
    for x in range(16): c.v_(x, 0, 15, 'wood', (5, 4, 4, 2)[x % 4])
    # planks as a disc: dark corners, hub with cable hole, bolts
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            if d > 7.9: c.px(x, y, 'rubber', 1)
            elif d > 7.0: c.px(x, y, 'wood', 6 if x + y < 13 else 2 if x + y > 17 else 4)
    c.ring(2.6, 3.8, 'steel', 4); c.ring(0, 2.6, 'void', 0, lit=0); c.px(8, 9, 'void', 3)
    for x, y in ((7, 2), (12, 7), (8, 13), (2, 8)): c.px(x, y, 'steel', 6); c.px(x + 1, y + 1, 'wood', 1)
    return c


@tex
def radiator_front():
    c = C(16, fill=('white', 1))
    for x0 in (0, 4, 8, 12):                             # cast sections
        for d, i in enumerate((4, 6, 4, 1)): c.v_(x0 + d, 1, 14, 'white', i)
        c.px(x0, 1, 'white', 2); c.px(x0 + 2, 1, 'white', 2); c.px(x0, 14, 'white', 1); c.px(x0 + 2, 14, 'white', 1)
        c.pts('white', 2, (x0 + 1, 4), (x0 + 1, 11)); c.pts('white', 5, (x0 + 1, 5), (x0 + 1, 12))
    for y in (2, 12): c.h_(0, 15, y, 'white', 5); c.h_(0, 15, y + 1, 'white', 2)
    c.h_(0, 15, 0, 'void', 1); c.h_(0, 15, 15, 'void', 1)
    for x0 in (0, 4, 8, 12): c.px(x0 + 1, 0, 'white', 6); c.px(x0 + 1, 15, 'white', 3)
    return c


@tex
def radiator_side():
    c = C(16, fill=('white', 4))
    c.raised(0, 0, 15, 15, 'white', 4); c.sunk(4, 3, 11, 12, 'white', 3); c.h_(4, 11, 12, 'white', 6)
    c.art(6, 6, ['.65.', '6543', '5432', '.32.'], 'bronze'); c.px(7, 7, 'void', 1); c.px(8, 7, 'void', 1)
    return c


@tex
def exhaust_vent():
    c = cas('steel', 3)
    # round flue mouth with cross bars, soot licking upwards
    c.ring(0, 5.9, 'steel', 2, lit=0); c.ring(4.7, 5.9, 'steel', 5); c.ring(4.0, 4.7, 'steel', 1, lit=-1); c.ring(0, 4.0, 'void', 0, lit=0)
    for y in (5, 7, 9): c.h_(5 if y != 7 else 4, 10 if y != 7 else 11, y, 'steel', 5); c.h_(5 if y != 7 else 4, 10 if y != 7 else 11, y + 1, 'steel', 1)
    c.pts('coal', 1, (6, 2), (7, 2), (8, 2), (9, 2), (7, 1), (8, 1), (6, 3), (9, 3)); c.pts('coal', 2, (5, 3), (10, 3), (7, 3), (8, 3), (6, 1)); c.px(4, 11, 'steel', 6)
    return c


@tex
def server_rack_front():
    c = cas('steel', 3); c.rect(2, 1, 13, 14, 'coal', 1)
    for n, y0 in enumerate((1, 4, 7, 10, 13)):
        if y0 > 12: c.h_(2, 13, 13, 'coal', 3); c.h_(2, 13, 14, 'coal', 0); break
        c.h_(2, 13, y0, 'coal', 4); c.h_(2, 13, y0 + 1, 'coal', 2); c.h_(2, 13, y0 + 2, 'void', 0)
        lights = ('lime', 'cyan', 'lime', 'amber', 'lime', 'cyan', 'red', 'lime')
        for k in range(3): c.px(3 + k, y0 + 1, lights[(n * 3 + k) % 8], 5 if (n + k) % 3 else 3)
        c.h_(8, 11, y0 + 1, 'coal', 4); c.pts('coal', 1, (9, y0 + 1), (11, y0 + 1)); c.px(12, y0 + 1, lights[(n + 5) % 8], 4); c.px(2, y0, 'steel', 5); c.px(13, y0, 'steel', 4)
    return c


@tex
def monitor_wall_front():
    c = C(16, fill=('steel', 1))
    for x0, y0 in ((0, 0), (8, 0), (0, 8), (8, 8)):
        c.raised(x0, y0, x0 + 7, y0 + 7, 'steel', 3); c.rect(x0 + 1, y0 + 1, x0 + 6, y0 + 6, 'teal', 0)
    pic(c, 1, 1, ['tttttt', '      ', '    G ', ' G GtG', 'G G tt', 'tttttt'], 't teal1 G lime4')
    pic(c, 9, 1, ['b    b', '   C  ', '  CcC ', '  CcCc', 'C ccCc', 'Cccccc'], 'C cyan4 c cyan2 b teal2')
    pic(c, 1, 9, [' CCc  ', 'C   c ', 'C w c ', 'C   c ', ' ccc  ', '     g'], 'C cyan4 c cyan3 w lime6 g lime4')
    pic(c, 9, 9, ['GGG gg', '      ', 'GG ggg', '      ', 'GGGG g', '    r '], 'G lime4 g green4 r red4')
    return c


@tex
def switchboard_front():
    c = cas('steel', 3); c.rect(2, 2, 13, 13, 'aluminium', 3); c.h_(2, 13, 2, 'aluminium', 5); c.v_(2, 2, 13, 'aluminium', 5); c.h_(2, 13, 13, 'aluminium', 1); c.v_(13, 2, 13, 'aluminium', 1)
    # big breaker levers: two up, one down
    for x0, up in ((3, 1), (7, 0), (11, 1)):
        c.rect(x0, 3, x0 + 1, 8, 'void', 1); c.px(x0 + 1, 8, 'void', 3)
        y = 3 if up else 6
        c.art(x0, y, ['65', '54', '43'], 'red' if up else 'green')
    # porcelain fuses
    for x0 in (3, 6, 9):
        c.art(x0, 10, ['565', '132', '454'], 'cream'); c.px(x0 + 1, 11, 'bronze', 5); c.px(x0, 11, 'bronze', 4); c.px(x0 + 2, 11, 'bronze', 2)
    c.art(12, 10, ['5', '3'], 'amber')
    return c


@tex
def tool_shelf_front():
    c = C(16, fill=('darkoak', 2))
    for x in range(1, 15): c.v_(x, 1, 14, 'darkoak', 1 if x in (5, 10) else 3)
    c.h_(0, 15, 0, 'wood', 6); c.v_(0, 0, 15, 'wood', 5); c.h_(0, 15, 15, 'wood', 2); c.v_(15, 0, 15, 'wood', 2); c.h_(1, 14, 1, 'darkoak', 1)
    # hammer, spanner, screwdriver on hooks
    pic(c, 1, 3, ['5665', '4553', ' W  ', ' w  ', ' W  ', ' w  ', ' R  ', ' r  '], 'W wood6 w wood5 R red4 r red3')
    pic(c, 6, 2, ['6  5', '65 5', '5544', ' 54 ', ' 54 ', ' 54 ', '6543', '5 43', '4  3'], '')
    pic(c, 12, 2, ['Yy', 'Yy', 'Yy', 'yv', '6 ', '5 ', '5 ', '5 ', '4 '], 'Y yellow5 y yellow3 v yellow1')
    # shelf with two small tins
    c.h_(1, 14, 12, 'wood', 6); c.h_(1, 14, 13, 'wood', 3); c.h_(1, 14, 14, 'darkoak', 0)
    c.art(9, 11, ['65'], 'teal'); c.art(12, 11, ['65'], 'red')
    return c


def bundle_side(r, mark):
    c = C(16)
    for x0, w in ((0, 5), (5, 6), (11, 5)):
        prof = (3, 5, 4, 3, 1) if w == 5 else (3, 5, 6, 4, 3, 1)
        for d, i in enumerate(prof): c.v_(x0 + d, 0, 15, r, i)
    for y0 in (3, 11):                                   # strap
        for x in range(16): c.px(x, y0, mark, 5 if x % 5 else 4); c.px(x, y0 + 1, mark, 2)
        c.pts('iron', 6, (5, y0), (10, y0)); c.pts('iron', 2, (5, y0 + 1), (10, y0 + 1))
    c.pts(r, 6, (1, 6), (12, 8), (7, 14)); c.h_(5, 10, 7, r, 2); c.h_(5, 10, 8, r, 5); c.px(10, 7, r, 1); c.px(10, 8, r, 2)
    return c


def bundle_end(r, mark):
    c = C(16, fill=('void', 0))
    for cx, cy in ((4, 4), (11, 4), (4, 11), (11, 11)):
        c.ring(0, 3.8, r, 4, cx=cx - .5 + .5, cy=cy); c.ring(0, 2.3, r, 1, lit=0, cx=cx, cy=cy); c.ring(0, 1.5, 'void', 1, lit=0, cx=cx, cy=cy)
        c.px(cx + 1, cy + 1, 'void', 3)
    c.art(6, 6, ['.65.', '6542', '5431', '.21.'], mark)
    c.h_(0, 15, 0, mark, 4); c.h_(0, 15, 15, mark, 2); c.v_(0, 0, 15, mark, 4); c.v_(15, 0, 15, mark, 2)
    return c


@tex
def pipe_bundle_side(): return bundle_side('steel', 'yellow')


@tex
def pipe_bundle_end(): return bundle_end('steel', 'yellow')


@tex
def copper_pipe_bundle_side(): return bundle_side('copper', 'steel')


@tex
def copper_pipe_bundle_end(): return bundle_end('copper', 'steel')


@tex
def chimney_bricks():
    c = C(16, fill=('coal', 1))
    def brick(x0, y0, w, h, i):
        for y in range(h):
            for x in range(w):
                s = i + (1 if y == 0 or x == 0 else 0) - (1 if y == h - 1 or x == w - 1 else 0)
                c.px((x0 + x) % 16, y0 + y, 'brick', s)
    brick(0, 0, 7, 5, 3); brick(8, 0, 7, 5, 2); brick(4, 11, 7, 4, 3); brick(12, 11, 7, 4, 2)
    for x, y in ((1, 1), (2, 1), (2, 2), (9, 2), (10, 2), (10, 3), (13, 1), (6, 12), (7, 12), (14, 13), (13, 13), (4, 3), (5, 3)): c.px(x, y, 'soot', 2)
    # riveted band
    c.h_(0, 15, 6, 'steel', 6); c.h_(0, 15, 7, 'steel', 4); c.h_(0, 15, 8, 'steel', 3); c.h_(0, 15, 9, 'steel', 1); c.h_(0, 15, 5, 'coal', 0); c.h_(0, 15, 10, 'coal', 0)
    for x in (2, 7, 12): rivet(c, 'steel', (x, 7))
    return c


@tex
def aluminium_lantern():
    c = C(16)
    for y in range(16): c.h_(0, 15, y, 'aluminium', (4, 5, 4, 3)[y % 4])
    strokes(c, 'aluminium', [(1, 2, 4, 6), (5, 9, 5, 6), (9, 4, 4, 6), (13, 11, 4, 6), (3, 8, 4, 2), (7, 1, 3, 2), (11, 12, 4, 2), (15, 5, 4, 2)])
    return c


@tex
def aluminium_lantern_glow():
    return remap(decor_v11.bronze_lantern_glow(), {'amber': 'cyan'})


@tex
def tungsten_lamp():
    c = cas('tungsten', 3); c.window(3, 3, 12, 12, 'tungsten')
    c.rect(3, 3, 12, 12, 'amber', 3); c.ring(0, 5.2, 'amber', 4, lit=0); c.ring(0, 3.4, 'amber', 5, lit=0)
    pic(c, 4, 5, ['w  ww  w', 'w w  w w', 'w w  w w', 'ww    ww'], 'w amber6')
    for k in (3, 6, 9, 12):                              # grid in front of the filament
        c.v_(k, 3, 12, 'tungsten', 2); c.h_(3, 12, k, 'tungsten', 2)
    for a in (3, 6, 9, 12):
        for b in (3, 6, 9, 12): c.px(a, b, 'tungsten', 5)
    return c


@tex
def red_hazard_block():
    c = blocks_base.hazard_block()
    return remap(c, {'yellow': 'white', 'coal': ('red', 1)})


@tex
def reinforced_glass():
    c = C(16)
    glass(c, 0, 0, 15, 15, (165, 200, 205, 58), [])
    for y in range(16):                                  # diamond wire mesh, period 8
        for x in range(16):
            if (x + y) % 8 == 0 or (x - y) % 8 == 0: c.px(x, y, (74, 86, 104, 255) if (x + y) % 8 == 0 and (x - y) % 8 == 0 else (92, 106, 124, 215))
    for x, y in ((3, 6), (4, 5), (5, 4), (6, 3), (10, 13), (11, 12), (12, 11)):
        if len(c.p[y][x]) == 4 and c.p[y][x][3] < 100: c.px(x, y, (236, 250, 250, 165))
    c.h_(0, 15, 0, 'steel', 5); c.v_(0, 0, 15, 'steel', 4); c.h_(0, 15, 15, 'steel', 2); c.v_(15, 0, 15, 'steel', 2)
    return c


# ------------------------------------------------------------------ material blocks
@tex
def rubber_block():
    c = C(16, fill=('rubber', 3))
    c.raised(0, 0, 15, 15, 'rubber', 3)
    for y0 in range(1, 15, 4):                           # studded mat
        for x0 in range(1, 15, 4):
            if x0 < 14 and y0 < 14: pic(c, x0, y0, [' 5 ', '564', ' 41'], '5 rubber5 6 rubber6 4 rubber4 1 rubber1')
    return c


@tex
def plastic_block():
    c = C(16, fill=('ice', 5))
    c.raised(0, 0, 15, 15, 'ice', 4)
    for x0, y0 in ((2, 2), (9, 2), (2, 9), (9, 9)):      # moulded round studs
        pic(c, x0, y0, [' 665 ', '66555', '65554', '55543', ' 433 '], '6 white6 5 ice5 4 ice4 3 ice3')
        c.pts('ice', 3, (x0 + 5, y0 + 2), (x0 + 5, y0 + 3), (x0 + 2, y0 + 5), (x0 + 3, y0 + 5), (x0 + 4, y0 + 5))
    return c


@tex
def silicon_block():
    # polished wafer: dark mirror cut into dies, one wide glare across it
    c = C(16, fill=('steel', 2))
    for y in range(16):
        for x in range(16):
            k = (x + y) % 16
            c.px(x, y, 'steel', 4 if k in (3, 4, 5) else 3 if k in (2, 6, 7, 11) else 2)
    for p in (0, 5, 10): c.h_(0, 15, p, 'steel', 1); c.v_(p, 0, 15, 'steel', 1)
    for y in range(16):
        for x in range(16):
            k = (x + y) % 16
            if c.p[y][x][1] > 1 and k in (4, 5): c.px(x, y, 'steel', 5)
            if c.p[y][x][1] > 1 and k == 8: c.px(x, y, 'blue', 3)
            if c.p[y][x][1] > 1 and k == 9: c.px(x, y, 'purple', 2)
    c.raised(0, 0, 15, 15, 'steel', 2); 
    for y in range(1, 15):
        for x in range(1, 15):
            k = (x + y) % 16
            if x in (5, 10) or y in (5, 10): c.px(x, y, 'steel', 1)
            elif k in (3, 4, 5): c.px(x, y, 'steel', 6 if k == 4 else 4)
            elif k in (8, 9): c.px(x, y, 'blue', 3) if k == 8 else c.px(x, y, 'purple', 2)
    return c


@tex
def metro_tiles():
    c = C(16, fill=('white', 1))
    for y0, off in ((0, 0), (4, 4), (8, 0), (12, 4)):
        for k in (0, 8):
            for x in range(7):
                X = (off + k + x) % 16
                c.px(X, y0, 'white', 6); c.px(X, y0 + 1, 'white', 5 if x < 5 else 4); c.px(X, y0 + 2, 'white', 3)
            c.px((off + k) % 16, y0 + 1, 'white', 6); c.px((off + k + 6) % 16, y0 + 1, 'white', 3); c.px((off + k + 6) % 16, y0, 'white', 4)
            c.px((off + k + 7) % 16, y0 + 3, 'white', 0); c.px((off + k + 2) % 16, y0 + 1, 'white', 6)
    return c


@tex
def chocolate_block():
    c = C(16, fill=('choc', 1))
    for x0 in (0, 8):
        for y0 in (0, 8):
            c.rect(x0, y0, x0 + 7, y0 + 7, 'choc', 3)
            c.h_(x0, x0 + 6, y0, 'choc', 5); c.v_(x0, y0, y0 + 6, 'choc', 5); c.h_(x0, x0 + 7, y0 + 7, 'choc', 1); c.v_(x0 + 7, y0, y0 + 7, 'choc', 1)
            c.rect(x0 + 2, y0 + 2, x0 + 5, y0 + 5, 'choc', 4); c.h_(x0 + 2, x0 + 5, y0 + 5, 'choc', 2); c.v_(x0 + 5, y0 + 2, y0 + 5, 'choc', 2)
            c.px(x0, y0, 'choc', 6); c.pts('choc', 5, (x0 + 2, y0 + 2), (x0 + 3, y0 + 2), (x0 + 2, y0 + 3))
    return c
