"""Version 1.3, chemistry: element jars with their symbols, compounds, laboratory machines, ores and gas lamps."""
import colorsys
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'))
import blocks_base
import items
import items_v12
import machines_v12
from blocks_v11 import remap, rivet
from casings import gear
from elements import TABLE
from lib import C, R
from machines_v12 import corner_bolts, emblem, hatch, hopper, louvre, pool
from palette_v12 import cas, pic, spec

B, ITEMS = {}, {}


def ramp(name, color):
    """Seven hue-shifted shades around one colour; shade 4 is the colour itself."""
    assert name not in R, name
    r, g, b = (int(color[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    out = []
    for k, (dv, ds) in enumerate(((.24, 1.25), (.4, 1.2), (.6, 1.12), (.8, 1.05), (1, 1), (1.14, .75), (1.3, .4))):
        shift = (k - 4) * .012 * (1 if .17 < h < .67 else -1)
        q = colorsys.hsv_to_rgb((h - shift) % 1, min(1, s * ds + (.06 if k < 3 else 0)), min(1, max(v, .22) * dv + (.1 if k > 4 else 0)))
        out.append(tuple(round(c * 255) for c in q))
    R[name] = out
    return name


for _e in TABLE: ramp(_e['id'], _e['color'])
for _n, _c in {'titanium': '9fb0c8', 'lead': '667086', 'superalloy': 'b4a48c', 'acid': 'd8e060', 'chloracid': 'a8e07c', 'nitracid': 'f0a040', 'lye': 'c8d8f4', 'ammonia': '88b0f0', 'co2': 'b8c4cc', 'methane': '6cc8e8',
               'peroxide': '8ce4f4', 'salt': 'f4e8e4', 'halite': 'e8a49c', 'fluorite': '8c6ce0', 'zincblende': '8c6c38', 'cinnabar': 'd83c34', 'ilmenite': '8494b4', 'lithia': 'd494cc', 'monazite': 'c87840',
               'uran': '7cdc3c', 'glow': 'a8ff8c', 'balloon': 'f0505c', 'laser': 'f49cc4'}.items(): ramp(_n, _c)

# ------------------------------------------------------------------ a 3x5 font for the chemical symbols
FONT = {k: v.split() for k, v in {
    'A': '.#. #.# ### #.# #.#', 'B': '##. #.# ##. #.# ##.', 'C': '.## #.. #.. #.. .##', 'D': '##. #.# #.# #.# ##.', 'E': '### #.. ##. #.. ###', 'F': '### #.. ##. #.. #..', 'G': '.## #.. #.# #.# .##', 'H': '#.# #.# ### #.# #.#',
    'I': '### .#. .#. .#. ###', 'K': '#.# #.# ##. #.# #.#', 'L': '#.. #.. #.. #.. ###', 'M': '#...# ##.## #.#.# #...# #...#', 'N': '#..# ##.# #.## #..# #..#', 'O': '.#. #.# #.# #.# .#.', 'P': '##. #.# ##. #.. #..', 'R': '##. #.# ##. #.# #.#',
    'S': '.## #.. .#. ..# ##.', 'T': '### .#. .#. .#. .#.', 'U': '#.# #.# #.# #.# ###', 'V': '#.# #.# #.# #.# .#.', 'W': '#...# #...# #.#.# ##.## #...#', 'X': '#.# #.# .#. #.# #.#', 'Y': '#.# #.# .#. .#. .#.', 'Z': '### ..# .#. #.. ###',
    'a': '... .## #.# #.# .##', 'b': '#.. #.. ##. #.# ##.', 'c': '... .## #.. #.. .##', 'd': '..# ..# .## #.# .##', 'e': '... .#. ### #.. .##', 'f': '.## #.. ##. #.. #..', 'g': '.## #.# .## ..# ##.', 'h': '#.. #.. ##. #.# #.#',
    'i': '.#. ... .#. .#. .#.', 'k': '#.. #.# ##. ##. #.#', 'l': '#.. #.. #.. #.. .#.', 'm': '..... ##.#. #.#.# #.#.# #.#.#', 'n': '... ##. #.# #.# #.#', 'o': '... .#. #.# #.# .#.', 'p': '... ##. #.# ##. #..', 'r': '... .## #.. #.. #..',
    's': '... .## ##. .## ##.', 't': '.#. ### .#. .#. .##', 'u': '... #.# #.# #.# .##', 'v': '... #.# #.# #.# .#.', 'y': '... #.# #.# .## ##.'}.items()}


def width(text): return sum(len(FONT[ch][0]) + 1 for ch in text) - 1


def symbol(c, text, y, ink):
    x0 = 8 - (width(text) + 1) // 2
    for ch in text:
        for j, row in enumerate(FONT[ch]):
            for i, q in enumerate(row):
                if q == '#': c.px(x0 + i, y + j, ink)
        x0 += len(FONT[ch][0]) + 1


def luma(q): return .3 * q[0] + .59 * q[1] + .11 * q[2]


GASES = {'H', 'He', 'N', 'O', 'F', 'Ne', 'Cl', 'Ar', 'Kr', 'Xe', 'Rn'}


def element(e):
    """Solids lie in a square jar, liquids in a flask, gases in a round bulb. A hazard-striped lid means radioactive."""
    c, r, n = C(), e['id'], e['n']
    if e['symbol'] in GASES:
        rows = [(4, 11), (3, 12), (2, 13), (1, 14), (1, 14), (1, 14), (1, 14), (1, 14), (1, 14), (2, 13), (3, 12), (4, 11)]
        top = 4
    elif e['symbol'] in ('Hg', 'Br'):
        rows = [(5, 10), (5, 10), (4, 11), (3, 12), (2, 13), (2, 13), (1, 14), (1, 14), (1, 14), (1, 14), (1, 14), (2, 13)]
        top = 4
    else:
        rows = [(2, 13)] + [(1, 14)] * 10 + [(2, 13)]
        top = 4
    for j, (a, b) in enumerate(rows):
        for x in range(a, b + 1):
            i = 4 - (1 if j > 8 else 0) + (1 if j < 2 else 0)
            if x == a or j == 0: i = 5
            if x == b or j == len(rows) - 1: i = 2
            c.px(x, top + j, r, i)
    # contents: metal glints, gas swirls or a liquid surface
    if e['symbol'] in GASES:
        c.pts(r, 6, (4, 6), (5, 5), (6, 5), (3, 7)); c.pts(r, 5, (11, 13), (10, 14)); c.pts(r, 3, (12, 6), (11, 5))
    elif n in (35, 80):
        c.h_(5, 10, 5, 'white', 4); c.pts(r, 6, (4, 8), (3, 9)); c.pts(r, 3, (12, 13), (11, 14))
    else:
        c.pts(r, 6, (3, 5), (4, 5), (2, 6), (9, 5), (12, 14)); c.pts(r, 3, (6, 5), (7, 5), (11, 5), (5, 14), (9, 14), (10, 13), (4, 13)); c.pts(r, 5, (6, 14), (7, 14), (11, 13))
    # symbol: dark on light contents, light on dark ones, with a quiet field behind it
    w = width(e['symbol'])
    x0 = 8 - (w + 1) // 2
    dark = luma(R[r][4]) > 118
    c.rect(x0 - 1, 7, x0 + w, 13, r, 5 if dark else 2)
    symbol(c, e['symbol'], 8, (22, 20, 34, 255) if dark else (255, 255, 250, 255))
    # lid
    if n in (43, 61) or n >= 84:
        for x in range(3, 13):
            c.px(x, 2, *(('yellow', 5) if x % 4 < 2 else ('coal', 2))); c.px(x, 3, *(('yellow', 3) if (x + 1) % 4 < 2 else ('coal', 1)))
    elif top == 4 and e['symbol'] in GASES:
        c.h_(6, 9, 1, 'copper', 5); c.h_(5, 10, 2, 'copper', 4); c.h_(6, 9, 3, 'copper', 2)
    else:
        a, b = (5, 10) if n in (35, 80) else (3, 12)
        c.h_(a, b, 2, 'iron', 5); c.h_(a, b, 3, 'iron', 3); c.px(b, 2, 'iron', 3); c.px(b, 3, 'iron', 2)
    return c.outline()


for _e in TABLE: ITEMS[_e['id']] = lambda e=_e: element(e)


def item(f):
    ITEMS[f.__name__] = f
    return f


# ------------------------------------------------------------------ compounds
FLASK = ['      CC      ', '     GggG     ', '      Gg      ', '      Gg      ', '     G  g     ', '    G    g    ', '   GLLLLLLg   ', '  GLLlllllmg  ', '  GLlllllmmg  ', ' GLLllllllmmg ', ' GLllllllmmmg ', '  Gmmmmmmmg   '.replace('  Gmmmmmmmg   ', '  Ggggggggg   ')]


def flask(r, bubbles=True):
    c = C()
    pic(c, 1, 2, FLASK, f'C wood5 G white6 g silver4 L {r}5 l {r}4 m {r}2')
    if bubbles: c.pts(r, 6, (5, 10), (8, 9), (10, 11), (6, 12))
    c.pts('white', 6, (4, 10))
    return c.outline()


def tank(r):
    c = C()
    pic(c, 4, 1, ['  kk  ', ' KKKk ', ' 5432 ', '665432', '654321', 'aaaaab', 'aaaaab', 'aaaaab', '654321', '654321', '654321', '654321', '543210', ' 4321 '], f'k red2 K red4 a {r}5 b {r}3 6 {r}6 5 {r}5 4 {r}4 3 {r}3 2 {r}2 1 {r}1 0 {r}0'.replace(f'a {r}5 b {r}3', 'a white5 b white2'))
    return c.outline()


for _n, _r in (('sulfuric_acid', 'acid'), ('hydrochloric_acid', 'chloracid'), ('nitric_acid', 'nitracid'), ('hydrogen_peroxide', 'peroxide')): ITEMS[_n] = lambda r=_r: flask(r)
for _n, _r in (('ammonia', 'ammonia'), ('carbon_dioxide', 'co2'), ('methane', 'methane')): ITEMS[_n] = lambda r=_r: tank(r)
for _n, _r in (('sodium_hydroxide', 'lye'), ('table_salt', 'salt')): ITEMS[_n] = lambda r=_r: items_v12.heap(r, ((4, 9, 6), (8, 8, 6), (10, 10, 3), (6, 10, 3), (7, 7, 5)))
for _n, _r in (('light_rare_earths', 'element_cerium'), ('heavy_rare_earths', 'element_erbium')):
    def _heap(r=_r):
        c = items_v12.heap(r, ((8, 8, 6), (6, 10, 2)))
        c.pts('element_europium', 4, (5, 9), (10, 11)); c.pts('element_neodymium', 5, (9, 9), (4, 11)); c.pts('element_terbium', 4, (7, 11), (11, 10)); return c
    ITEMS[_n] = _heap


@item
def titanium_ingot():
    c = items_v12.bar('titanium'); c.pts('titanium', 6, (8, 5), (7, 6), (9, 5)); return c


@item
def superalloy_ingot():
    c = items_v12.bar('superalloy'); c.pts('cyan', 4, (7, 7), (9, 6), (11, 5)); c.pts('superalloy', 6, (8, 5), (7, 6)); return c


@item
def element_capsule():
    c = C(); pic(c, 4, 1, ['  55  ', ' 5443 ', ' 4332 ', 'Ww  wg', 'W    g', 'Ww   g', 'Ww   g', 'W    g', 'W    g', 'W   wg', 'W  wwg', ' gggg ', ' 5443 ', ' 3321 '], 'W white6 w bglass5 g silver3'); return c.outline()


@item
def baking_soda():
    c = C(); pic(c, 3, 2, ['WWWWWWWWWw', 'OOOOOOOOOo', 'OwwwwwwwOo', 'OwBBBBBwOo', 'OwBwwwBwOo', 'OwBBBBBwOo', 'OwwwwwwwOo', 'OOOOOOOOOo', 'OOssssOOOo', 'OssssssOOo', 'OOOOOOOOOo', 'oooooooooo'], 'W white6 w white5 O orange4 o orange2 B blue3 s white4'.replace('orange', 'amber')); return c.outline()


@item
def catalyst():
    c = C()
    for y in range(3, 13):                                  # honeycomb block of a real converter
        for x in range(3, 13):
            hole = (x + (y // 2 % 2) * 2) % 4 < 2 and y % 2 == 1
            c.px(x, y, *(('coal', 1) if hole else ('gold', 5 if x + y < 13 else 4 if x + y < 18 else 3)))
    c.h_(3, 12, 2, 'iron', 6); c.h_(3, 12, 13, 'iron', 2); c.v_(2, 3, 12, 'iron', 5); c.v_(13, 3, 12, 'iron', 2)
    return c.outline()


@item
def semiconductor():
    c = C(); c.ring(0, 6.2, 'purple', 2, lit=0); c.ring(5.2, 6.4, 'silver', 4)
    for y in range(4, 12):
        for x in range(4, 12):
            if (x - 7.5) ** 2 + (y - 7.5) ** 2 < 25: c.px(x, y, *(('blue', 2) if x % 3 == 0 or y % 3 == 0 else ('cyan', 4 if x + y < 14 else 3) if (x // 3 + y // 3) % 2 else ('purple', 4)))
    return c.outline()


@item
def neodymium_magnet():
    c = C()
    for z, y0 in enumerate((8, 4)):
        r = ('blue', 'red')[z]
        for x in range(2, 14):
            d = abs(x - 7.5) / 6.5; q = round((1 - d * d) ** .5 * 2.4)
            for y in range(y0 - q, y0 + q + 1): c.px(x, y, 'silver', 5 if y < y0 + 1 else 4)
            for k in range(3): c.px(x, y0 + q + 1 + k, r, 5 if x < 6 else 4 if x < 10 else 2)
    c.pts('white', 6, (5, 3), (6, 3), (7, 2)); return c.outline()


@item
def lithium_battery():
    c = C(); pic(c, 4, 1, ['  665   ', '  554   ', 'KKKKKKKk', 'KkkkkkkL', 'GGYGGGGg', 'GYYGGGGg', 'GYYYYGGg', 'GGGYYGGg', 'GGGYGGGg', 'GGGGGGGg', 'GGGGGGGg', 'KkkkkkkL', 'kLLLLLLL'], 'K coal5 k coal3 L coal1 G lime4 g lime2 Y white6'); return c.outline()


@item
def superconductor():
    c = C()
    for x in range(3, 13):                                  # a black disc hovering over frost
        d = abs(x - 7.5) / 5.5; q = round(max(0, 1 - d * d) ** .5 * 2)
        for y in range(5 - q, 5 + q + 1): c.px(x, y, 'coal', 4 if x + y < 11 else 3)
        c.px(x, 6 + q, 'coal', 1)
    for x in range(2, 14):
        d = abs(x - 7.5) / 6.5; q = round((1 - d * d) ** .5 * 2)
        for y in range(11 - q, 11 + q + 1): c.px(x, y, 'cyan', 5 if y < 11 else 4)
        c.px(x, 12 + q, 'cyan', 2)
    c.pts('white', 6, (5, 10), (8, 11), (10, 10), (4, 11), (7, 9)); c.pts('coal', 6, (6, 4), (7, 3)); return c.outline()


@item
def laser_crystal():
    c = C()
    for k in range(9):
        for w in range(4):
            c.px(2 + k + w // 2, 12 - k + (w + 1) // 2, 'laser', (6, 5, 4, 2)[w])
    c.pts('white', 6, (4, 10), (7, 7), (9, 5)); c.pts('red', 5, (12, 3), (13, 2), (14, 1)); c.pts('red', 6, (13, 3), (12, 2)); return c.outline()


@item
def thermoelement():
    c = C(); c.raised(1, 3, 14, 5, 'white', 4); c.raised(1, 11, 14, 13, 'white', 3)
    for k, x in enumerate((2, 5, 8, 11)): c.rect(x, 6, x + 1, 10, ('red', 'blue')[k % 2], 4); c.v_(x + 1, 6, 10, ('red', 'blue')[k % 2], 2)
    return c.outline()


@item
def lead_box():
    c = C(); c.raised(1, 4, 14, 14, 'lead', 3); c.raised(1, 2, 14, 5, 'lead', 4); c.h_(2, 13, 6, 'lead', 0)
    c.rect(3, 7, 12, 13, 'yellow', 4); symbol(c, 'Pb', 8, (22, 20, 34, 255)); return c.outline()


def rod(r, a):
    c = C()
    for k in range(4):
        x = 3 + 3 * k
        c.v_(x, 3, 12, r, a); c.v_(x + 1, 3, 12, r, a - 2)
    for y in (2, 7, 13): c.h_(2, 13, y, 'titanium', 5); c.h_(2, 13, y + (1 if y < 13 else 0), 'titanium', 3)
    c.h_(5, 10, 1, 'titanium', 4); return c.outline()


ITEMS['fuel_rod'] = lambda: rod('uran', 5)
ITEMS['depleted_fuel_rod'] = lambda: rod('tuff', 2)


@item
def radioisotope_battery():
    c = C()
    for y in range(3, 14): c.h_(4, 11, y, 'lead', 4); c.v_(4, 3, 13, 'lead', 5); c.v_(11, 3, 13, 'lead', 2)
    for y in (4, 7, 10): c.h_(2, 13, y, 'lead', 5); c.h_(2, 13, y + 1, 'lead', 2)
    c.rect(6, 6, 9, 11, 'amber', 4); c.rect(7, 7, 8, 10, 'amber', 6); c.h_(6, 9, 2, 'copper', 5); return c.outline()


@item
def fertilizer():
    c = C(); pic(c, 2, 1, ['  WWWWWWWW  ', '  wWwWwWwW  ', ' WWWWWWWWWw ', 'WWWWWWWWWWWw', 'WWWWGWWGWWww', 'WWWGGWWGGWww', 'WWWWGGGGWWww', 'WWWWWGGWWWww', 'BBBBBGGBBBBb', 'BBBBBGGBBBBb', 'WWWWWWWWWWww', 'WWWWWWWWWWww', ' wwwwwwwwww '], 'W cream5 w cream3 G green4 B lime4 b lime2'); return c.outline()


@item
def soap():
    c = C(); pic(c, 1, 5, ['   PPPPPPPP   ', ' PPQQQQQQQQPp ', 'PPQQqQQqQQQPPp', 'PPPQQQQQQQPPpp', 'PPPPPPPPPPPppp', ' pppppppppppp '], 'P pink5 Q pink6 q pink4 p pink3')
    for x, y in ((11, 3), (4, 2), (13, 12)): c.pts('cyan', 6, (x, y)); c.pts('cyan', 5, (x + 1, y), (x, y + 1)); c.px(x + 1, y + 1, 'cyan', 4)
    return c.outline()


@item
def medicine():
    c = C(); pic(c, 3, 1, ['  WWWWWw  ', '  wwwwww  ', '  aaaaab  ', ' AaaaaaaB ', 'AAaaaaaaBB', 'WWWWRRWWWw', 'WWWWRRWWWw', 'WWRRRRRRWw', 'WWRRRRRRWw', 'WWWWRRWWWw', 'WWWWRRWWWw', 'AAaaaaaaBB', ' BBBBBBBB '], 'W white6 w white3 a amber4 b amber2 A amber5 B amber2 R red4'); return c.outline()


@item
def glow_stick():
    c = items_v12.heap('glow', ((4, 9, 6), (8, 8, 6), (7, 7, 6), (10, 10, 6), (6, 10, 5)))
    for x, y in ((3, 4), (12, 5), (8, 2)): c.px(x, y, 'glow', 6)
    return c


@item
def helium_balloon():
    c = C(); c.ring(0, 5.2, 'balloon', 4, cx=8, cy=5.4); c.ring(3.6, 5.2, 'balloon', 3, cx=8, cy=5.4); c.pts('balloon', 6, (6, 3), (6, 4), (7, 3), (5, 4)); c.h_(7, 9, 11, 'balloon', 2)
    c = c.outline(); c.pts('white', 4, (8, 12), (7, 13), (8, 14), (9, 15)); return c


@item
def geiger_counter():
    c = C(); c.raised(2, 4, 12, 14, 'yellow', 4); c.rect(4, 6, 10, 9, 'cream', 5); c.pts('coal', 2, (4, 7), (6, 6), (8, 6), (10, 7)); c.pts('red', 4, (7, 9), (8, 8), (9, 7)); c.rect(4, 11, 5, 12, 'red', 4); c.rect(8, 11, 10, 12, 'coal', 2)
    c.h_(4, 9, 2, 'coal', 4); c.v_(4, 2, 3, 'coal', 3); c.v_(9, 2, 3, 'coal', 2); c.v_(14, 2, 9, 'silver', 5); c.pts('coal', 3, (13, 10), (14, 10)); return c.outline()


# ------------------------------------------------------------------ machines: front, side, top
_machine = lambda *a: machines_v12.machine(*a)
_before = set(machines_v12.B)
_machine('chemical_reactor', 'aluminium',
         ['..CC..cc..', '..Gg..Gg..', '..Gg..Gg..', '.Gllg.Gg..', '.Glmg.Gg..', 'GllmmgGrrg', 'GlmmmgGrsg', 'GmmmmgGssg', '.gggg..gg.', 'KKKKKKKKKK'],
         'C wood5 c wood4 G bglass4 g bglass2 l lime2 m lime1 r red2 s red1 K steel2', 'l lime5 m lime4 r red5 s red4 G white6 K amber4')
_machine('electrolyzer', 'copper',
         ['.pp....nn.', '.PP....NN.', '|PP|..|NN|', '|PP|..|NN|', 'wPPwwwwNNw', 'wPPwbwwNNw', 'vPPvvvbNNv', 'vPPvvvvNNv', 'vvvbvvvvvv', 'xxxxxxxxxx'],
         'p red4 P coal5 n blue4 N iron4 | bglass2 w blue2 v blue1 b blue1 x copper2', 'w blue4 v blue3 b white6 p red6 n blue6 P coal6 N iron6')
_machine('element_separator', 'steel',
         ['.......Y..', 'Sss...Y.Rr', 'SSssYY..Rr', 'SSss.o....', 'SSssOO..Gg', 'SSss.o..Gg', 'SSssCC....', 'SSss..c.Bb', 'Sss....c.b', 'mmmmmmmmmm'],
         'S purple3 s purple1 Y void2 O void2 o void2 C void2 c void2 R red2 r red1 G green2 g green1 B blue2 b blue1 m steel2',
         'S purple6 s purple4 Y red5 O green5 o green4 C blue5 c blue5 R red6 r red4 G green6 g green4 B blue6 b blue4')
_machine('air_separator', 'aluminium',
         ['..WWWwww..', '.WaaaaaAw.', 'WaaWaaaaAw', 'WaWaaaaaAw', 'WWWWWwwwww', 'WbbbbbbbBw', 'WbbbbbbbBw', 'WWWWWwwwww', '.WccccccC.'.replace('C.', 'w.'), '..wwwwww..'],
         'W silver5 w silver2 a cyan1 A cyan0 b blue1 B blue0 c purple1', 'a cyan5 A cyan3 b blue4 B blue2 c purple4')
_machine('particle_accelerator', 'tungsten',
         ['..CCCCcc..', '.CbbbbbBc.', 'CbbKKKKbBc', 'CbKk..kKbc', 'CbK.oo.Kbc', 'CbK.oo.Kbc', 'CbKk..kKbc', 'CbbKKKKbBc', '.cBbbbbBc.', '..cccccc..'],
         'C copper5 c copper3 b blue1 B blue0 K tungsten5 k tungsten3 o void2', 'b cyan5 B cyan3 o white6 C copper6 . purple2')
_machine('nuclear_reactor', 'tungsten',
         ['TtTtTtTtTt', 'wRrwRrwRrw', 'wRrwRrwRrw', 'wUuwUuwUuw', 'vUuvUuvUuv', 'vUuvUuvUuv', 'vUuvUuvUuv', 'vUuvUuvUuv', 'xxxxxxxxxx', 'YKYKYKYKYK'],
         'T titanium5 t titanium3 w blue1 v blue0 R lead4 r lead2 U green1 u green0 x titanium2 Y yellow4 K coal1',
         'w cyan4 v cyan3 U uran6 u uran4')
_machine('radioisotope_generator', 'tungsten',
         ['LlLlLlLlLl', '..........', 'L.aabba.Ll'.replace('Ll', '.l'), 'L.abcca..l', 'L.accca..l', 'L.accba..l', 'L.abbaa..l', '..........', 'LlLlLlLlLl', 'YKYKYKYKYK'],
         'L lead5 l lead2 a amber0 b amber1 c amber2 Y yellow4 K coal1', 'a amber3 b amber5 c amber6')
for _n in set(machines_v12.B) - _before: B[_n] = machines_v12.B.pop(_n)


def tex(f):
    B[f.__name__] = f
    return f


@tex
def chemical_reactor_side(): return emblem(cas('aluminium', 3), ['..KKKK..', '...KK...', '...KK...', '..K..K..', '..K..K..', '.KGGGGK.', 'KGGGGGGK', 'KKKKKKKK'], 'K coal2 G lime4 . cream5', 'aluminium')


@tex
def chemical_reactor_top(): c = cas('aluminium', 3); corner_bolts(c, 'steel'); hatch(c, 'steel'); return c


@tex
def electrolyzer_side(): return emblem(cas('copper', 3), ['....YY..', '...YY...', '..YY....', '.YYYYYY.', '...YYYY.', '...YY...', '..YY....', '.YY.....'], 'Y yellow5 . coal2', 'copper', 'coal')


@tex
def electrolyzer_top(): c = cas('copper', 3); pool(c, 'copper', 'blue', 3); return c


@tex
def element_separator_side():
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'steel')
    for k, r in enumerate(('red', 'amber', 'yellow', 'green', 'blue')): c.rect(4 + k * 2 - (k > 2), 11 - (4, 7, 3, 6, 5)[k], 4 + k * 2 - (k > 2), 11, r, 4)
    return c


@tex
def element_separator_top(): c = cas('steel', 3); hopper(c, 'steel'); return c


@tex
def air_separator_side(): c = cas('aluminium', 3); louvre(c, 'aluminium', 4, 4); return c


@tex
def air_separator_top(): c = cas('aluminium', 3); hatch(c, 'steel'); c.ring(0, 3.6, 'cyan', 3, lit=-1); return c


@tex
def particle_accelerator_side():
    c = cas('tungsten', 3); c.window(3, 4, 12, 11, 'tungsten')
    for x in range(3, 13):
        for y in range(4, 12): c.px(x, y, 'copper', ((6, 5, 4, 4, 3, 3, 2, 1)[y - 4]) - (2 if x % 3 == 2 else 0))
    c.h_(3, 12, 7, 'cyan', 5); c.h_(3, 12, 8, 'cyan', 3); return c


@tex
def particle_accelerator_top(): c = cas('tungsten', 3); c.ring(4, 5.8, 'copper', 4); c.ring(3, 4, 'cyan', 4, lit=0); c.ring(0, 3, 'tungsten', 2, lit=-1); return c


def trefoil(c):
    c.rect(3, 3, 12, 12, 'yellow', 5); c.h_(3, 12, 12, 'yellow', 3); c.v_(12, 3, 12, 'yellow', 4)
    for y in range(3, 13):
        for x in range(3, 13):
            d, a = math.hypot(x - 7.5, y - 7.5), math.degrees(math.atan2(y - 7.5, x - 7.5)) % 360
            if d < 1 or 1.9 < d < 4.8 and any(abs((a - t + 180) % 360 - 180) <= 30 for t in (90, 210, 330)): c.px(x, y, 'coal', 1)
    return c


@tex
def nuclear_reactor_side(): return trefoil(cas('tungsten', 3))


@tex
def nuclear_reactor_top():
    c = cas('tungsten', 3); c.window(3, 3, 12, 12, 'titanium')
    for x in range(3, 13):
        for y in range(3, 13): c.px(x, y, *(('titanium', 4 if x + y < 15 else 3) if x % 3 == 0 or y % 3 == 0 else ('uran', 5)))
    return c


@tex
def radioisotope_generator_side():
    c = cas('tungsten', 3); c.window(3, 3, 12, 12, 'lead')
    for x in range(3, 13): c.v_(x, 3, 12, 'lead', (5, 3, 0)[x % 3])
    return c


@tex
def radioisotope_generator_top(): return trefoil(cas('tungsten', 3))


@tex
def periodic_table():
    c = C(16, fill=('wood', 4)); c.raised(0, 0, 15, 15, 'wood', 4); c.rect(1, 1, 14, 14, 'cream', 5)
    colors = {'a': ('red', 4), 'b': ('amber', 4), 't': ('blue', 4), 'p': ('teal', 4), 'm': ('yellow', 3), 'n': ('green', 4), 'g': ('purple', 4), 'l': ('pink', 3), 'c': ('red', 2)}
    for y, row in enumerate(['............g.', 'ab......pmnng.', 'ab......ppnng.', 'abttttttpmmng.', 'abttttttppmng.', 'abttttttpppmg.', 'abttttttppppg.', '..............', '..llllllllll..', '..cccccccccc..']):
        for x, ch in enumerate(row):
            if ch != '.': r, i = colors[ch]; c.px(x + 1, y + 3, r, i + (x + y) % 2)
    c.h_(3, 9, 2, 'coal', 3); c.px(2, 3, 'green', 4)
    return c


# ------------------------------------------------------------------ ores, lamps, building blocks
NUGGETS = ['................', '..55........5...', '.5443......543..', '.4432.55..54432.', '..32.5443..421..', '.....4432.......', '......32....55..', '.55........5443.', '5443..55...4432.', '4432.5443...32..', '.32..4432.......', '......32..55....', '...5.....5443...', '..543....4432...', '..432.....32....', '...1............']
CUBES = ['................', '.5555....555....', '.5443....543....', '.5432....432.55.', '.4321........43.', '................', '......5555......', '..55..5443...555', '..43..5432...543', '......4321...432', '................', '.555.....5555...', '.543.55..5443...', '.432.43..5432...', '.........4321...', '................']
SHARDS = ['................', '...5.......5....', '..554.....554...', '..543..5..543...', '..432.554.432...', '..421.543..2....', '......432.......', '.5....421....5..', '554.........554.', '543...5.....543.', '432..554....432.', '.2...543..5..2..', '.....432.554....', '......2..543....', '.........432....', '..........2.....']


def ore(rows, r, extra=None):
    c = blocks_base.stone()
    for y in range(16):
        for x in range(16):
            if rows[y][x] == '.' and any(rows[(y + b) % 16][(x + a) % 16] != '.' for a, b in ((-1, 0), (0, -1), (1, 0))): c.px(x, y, 'stone', 1)
    c.art(0, 0, rows, r)
    if extra:
        for y in range(16):
            for x in range(16):
                if rows[y][x] in '43' and (x * 5 + y * 3) % 7 < 2: c.px(x, y, extra, int(rows[y][x]) + 1)
    return c


for _n, _rows, _r, _x in (('sulfur_ore', NUGGETS, 'element_sulfur', None), ('fluorite_ore', CUBES, 'fluorite', 'teal'), ('sphalerite_ore', CUBES, 'zincblende', 'gold'), ('cinnabar_ore', SHARDS, 'cinnabar', None),
                          ('titanium_ore', NUGGETS, 'ilmenite', 'coal'), ('pegmatite_ore', SHARDS, 'lithia', 'white'), ('monazite_ore', NUGGETS, 'monazite', 'element_terbium'), ('platinum_ore', NUGGETS, 'element_platinum', None),
                          ('uranium_ore', SHARDS, 'uran', None)):
    B[_n] = lambda rows=_rows, r=_r, x=_x: ore(rows, r, x)


@tex
def rock_salt():
    c = remap(blocks_base.stone(), {'stone': 'halite'})
    for y in range(16):
        for x in range(16):
            q = c.p[y][x]
            band = (x + 2 * y + (y // 5) * 3) % 13
            c.px(x, y, 'halite', min(6, q[1] + (1 if band < 3 else 0) - (1 if band == 7 else 0)))
    c.pts('white', 6, (3, 2), (11, 5), (6, 9), (13, 12), (2, 13), (9, 14)); return c


def gas_lamp(e):
    c = C(16, fill=('void', 1)); r = 'element_' + e
    c.raised(0, 0, 15, 15, 'aluminium', 3); c.rect(2, 2, 13, 13, r, 1)
    for k in range(3):                                      # three glowing tubes behind the glass
        y = 3 + 4 * k
        c.h_(2, 13, y - 1 if k else 2, r, 2); c.h_(3, 12, y, r, 5); c.h_(3, 12, y + 1, (255, 255, 250, 255)) if False else [c.px(x, y + 1, tuple(int(v * .3 + 255 * .7) for v in R[r][5]) + (255,)) for x in range(3, 13)]
        c.h_(3, 12, y + 2 if k < 2 else 13, r, 4); c.px(2, y + 1, 'copper', 4); c.px(13, y + 1, 'copper', 3)
    return c


for _n, _e in (('helium_lamp', 'helium'), ('neon_gas_lamp', 'neon'), ('argon_lamp', 'argon'), ('krypton_lamp', 'krypton'), ('xenon_lamp', 'xenon')): B[_n] = lambda e=_e: gas_lamp(e)


@tex
def titanium_block():
    c = C(16, fill=('titanium', 4)); c.raised(0, 0, 15, 15, 'titanium', 4)
    for y in range(2, 14):
        for x in range(2, 14): c.px(x, y, 'titanium', 5 if (x + y) % 9 < 2 else 4 if (x + y) % 9 < 6 else 3)
    rivet(c, 'titanium', (1, 1), (13, 1), (1, 13), (13, 13)); return c


@tex
def titanium_plating(): return remap(blocks_base.steel_plating(), {'steel': ('titanium', 1)})


@tex
def lead_bricks():
    c = C(16, fill=('lead', 1))
    for k, y in enumerate((0, 4, 8, 12)):
        for x0 in ((0, 8) if k % 2 == 0 else (-4, 4, 12)):
            for x in range(x0, x0 + 7):
                for d, i in enumerate((5, 4, 3)): c.px(x % 16, y + d, 'lead', i - (1 if x == x0 + 6 else 0)) if 0 <= x < 16 or k % 2 else None
    return c


@tex
def lead_glass():
    c = C(16)
    for y in range(16):
        for x in range(16): c.px(x, y, (178, 196, 120, 70))
    for k in range(5): c.px(4 + k, 8 - k, (240, 250, 220, 170)); c.px(9 + k // 2, 12 - k // 2, (240, 250, 220, 130))
    for d, i in ((0, 4), (1, 2)): c.h_(d, 15 - d, d, 'lead', i + 1); c.h_(d, 15 - d, 15 - d, 'lead', i - 1); c.v_(d, d, 15 - d, 'lead', i); c.v_(15 - d, d, 15 - d, 'lead', i - 1)
    return c


@tex
def lab_tiles():
    c = C(16, fill=('white', 4))
    for a in (0, 8):
        for b in (0, 8):
            c.rect(a, b, a + 7, b + 7, 'white', 5); c.h_(a, a + 7, b, 'white', 6); c.v_(a, b, b + 7, 'white', 6); c.h_(a, a + 7, b + 7, 'silver', 3); c.v_(a + 7, b, b + 7, 'silver', 3)
    c.pts('cyan', 4, (7, 7), (8, 7), (7, 8), (8, 8)); return c
