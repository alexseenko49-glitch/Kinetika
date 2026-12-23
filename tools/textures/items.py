"""Item icons.  Interiors are hand-placed on 16x16; the 1px outline is derived from the material itself."""
import math
from lib import C

B = {}


def item(f):
    B[f.__name__] = lambda: f().outline()
    return f


def raw(f):
    """Item that takes care of its own outline."""
    B[f.__name__] = f
    return f


# ------------------------------------------------------------------ ores and lumps
@item
def raw_tin():
    c = C()
    c.art(1, 2, ['....4554......',
                 '..45566543....',
                 '.4556655443...',
                 '.4555544433...',
                 '34544333432...',
                 '3443323443255.',
                 '.3332245543554',
                 '..223455433543',
                 '...2445543.432',
                 '...34443322.2.',
                 '....33322.....'], 'tin')
    c.pts('stone', 2, (3, 7), (4, 8), (12, 10)); c.pts('stone', 4, (2, 6), (3, 6))
    c.pts('tin', 1, (7, 8), (6, 9), (11, 8), (11, 9), (5, 10))
    return c


def chunks(r, places, extra=()):
    """Crushed ore: a heap of angular splinters, each with a lit, a front and a shaded facet."""
    sh = {
        'L': ['..565', '.6555', '65543', '44432', '.332.'],
        'K': ['565..', '55554', '45543', '.4332', '..32.'],
        'M': ['.665', '5554', '4433', '.32.'],
        'N': ['565.', '4554', '3443', '.332'],
        'S': ['56.', '554', '.32'],
        'X': ['65', '43'],
    }
    c = C()
    for k, x, y in places:
        t = C(); t.art(x, y, sh[k], r); t.outline()
        c.paste(t)
    for rr, i, x, y in extra:
        c.px(x, y, rr, i)
    return c


@raw
def crushed_iron():
    return chunks('rawiron', [('M', 6, 2), ('K', 3, 5), ('L', 8, 5), ('S', 1, 10), ('N', 11, 10), ('L', 5, 9)],
                  [('stone', 4, 6, 7), ('stone', 3, 12, 8), ('stone', 4, 8, 12)])


@raw
def crushed_gold():
    return chunks('gold', [('S', 5, 2), ('K', 8, 3), ('L', 2, 5), ('N', 7, 8), ('X', 1, 12), ('M', 11, 10), ('S', 4, 11)])


@raw
def crushed_copper():
    return chunks('copper', [('X', 5, 2), ('N', 8, 3), ('M', 4, 5), ('S', 12, 7), ('K', 7, 8), ('L', 1, 9), ('S', 12, 11)],
                  [('teal', 4, 6, 6), ('teal', 3, 6, 7), ('teal', 4, 10, 10), ('teal', 3, 11, 10), ('teal', 5, 10, 4), ('teal', 3, 4, 11), ('teal', 4, 3, 11)])


@raw
def crushed_tin():
    return chunks('tin', [('L', 6, 2), ('X', 4, 5), ('S', 11, 5), ('N', 9, 7), ('M', 2, 8), ('X', 13, 12), ('K', 5, 9)])


@item
def coal_dust():
    c = C()
    c.art(1, 4, ['......55......',
                 '.....4543.....',
                 '....534432....',
                 '...43454323...',
                 '..4534334323..',
                 '..3443543232..',
                 '.543343432322.',
                 '43532434323212',
                 '.3322322212121'[:14]], 'coal')
    c.pts('coal', 6, (7, 4), (5, 8), (3, 10)); c.pts('coal', 5, (9, 8), (8, 10), (11, 10))
    c.pts('coal', 4, (13, 8), (2, 8))
    return c


@item
def bronze_blend():
    c = C()
    c.art(1, 4, ['......65......',
                 '.....5565.....',
                 '....455g5f....',
                 '...55454gef...',
                 '..4554e5fefe..',
                 '..5445gefdee..',
                 '.45454fefeedd.',
                 '444343edeeddcd',
                 '.33232dcddccc.'], 'copper', 'tin')
    c.pts('bronze', 5, (7, 6), (9, 9), (8, 8), (5, 9)); c.pts('bronze', 6, (8, 5))
    return c


@item
def wheat_flour():
    c = C()
    # small open sack
    c.art(2, 6, ['cdeeeeeddccb',
                 '.cbbbbbbbba.',
                 '.deeeedddcb.',
                 'deffeeeddccb',
                 'dfeeeeeddccb',
                 'deeeeedddccb',
                 'cdeeedddccbb',
                 '.ccdddcccbb.'], 'flour', 'canvas')
    c.art(3, 2, ['....66....',
                 '..665655..',
                 '.65556554.',
                 '6556555544'], 'flour')
    c.h_(3, 12, 7, 'red', 3); c.pts('red', 5, (4, 7), (5, 7)); c.pts('red', 2, (11, 7), (12, 7))
    c.art(6, 9, ['5.5', '.4.', '545'], 'gold')
    c.pts('gold', 3, (7, 12))
    return c


@item
def dough():
    c = C()
    c.art(1, 4, ['....45554.....',
                 '..455665543...',
                 '.45666555443..',
                 '4566555544443.',
                 '45555555444433',
                 '45554444444332',
                 '34544444443322',
                 '.334444333322.',
                 '...33332222...'], 'dough')
    c.pts('dough', 3, (9, 6), (10, 7), (10, 8), (5, 9), (6, 10)); c.pts('dough', 5, (11, 8), (6, 9), (7, 10))
    c.pts('flour', 6, (4, 6), (5, 5), (12, 9))
    return c


# ------------------------------------------------------------------ bars


BAR = ['.........555..',
       '.......555555.',
       '.....55555555.',
       '...55556555544',
       '.5555655555443',
       '65555555544333',
       '46655555443332',
       '44466544333332',
       '44444633333322',
       '34444633333...',
       '.3344632......',
       '...3432.......']


def _bar(r):
    c = C()
    c.art(1, 2, BAR, r)
    return c


@item
def tin_ingot():
    c = _bar('tin'); return c


@item
def bronze_ingot():
    c = _bar('bronze')
    c.pts('bronze', 6, (7, 5), (8, 5), (9, 4)); return c


@item
def steel_ingot():
    c = _bar('steel')
    c.shade(0, 0, 15, 15, 0)
    c.pts('steel', 6, (8, 5), (7, 6), (9, 5)); return c


def nugget(r, rows, x, y):
    c = C(); c.art(x, y, rows, r); return c


@item
def tin_nugget(): return nugget('tin', ['..455.', '.45654', '455543', '34432.', '.22...'], 5, 6)


@item
def bronze_nugget(): return nugget('bronze', ['.4554..', '4566543', '3455432', '..3322.'], 4, 6)


@item
def steel_nugget(): return nugget('steel', ['.555.', '56654', '45543', '34432', '.332.'], 5, 5)


@item
def tuff_alloy():
    c = C()
    # rough sintered brick: speckled top, two flat sides, chipped corners
    c.art(1, 3, ['.......55.....',
                 '.....555455...',
                 '...55455545544',
                 '.6545554555545',
                 '55555455455542',
                 '46655545555322',
                 '34465555543221',
                 '33334665432312',
                 '34333444322221',
                 '.3343343322...',
                 '...33443......',
                 '.....33.......'], 'tuff')
    c.pts('steel', 5, (10, 5), (6, 7)); c.pts('bronze', 5, (8, 5), (11, 7)); c.pts('bronze', 3, (4, 10), (11, 11))
    c.pts('tuff', 1, (4, 12), (12, 9))
    return c


# ------------------------------------------------------------------ rolled stock
def plate(r):
    c = C()
    # thin plate lying at an angle, 1px thick edge underneath
    P = ['.......455....',
         '.....4555554..',
         '...45555555554',
         '.4555555555544',
         '65555555555442',
         '16655555554421',
         '.116655544421.',
         '...116644211..',
         '.....11421....',
         '.......1......']
    c.art(1, 3, P, r)
    return c


@item
def iron_sheet():
    c = plate('iron')
    c.pts('iron', 6, (6, 6), (7, 5), (8, 5), (9, 4), (7, 8), (8, 7), (9, 7)); return c


@item
def tin_sheet():
    c = plate('tin')                                    # corrugated
    for x, y in ((4, 6), (5, 6), (6, 7), (7, 8), (8, 8), (7, 5), (8, 5), (9, 6), (10, 7), (11, 7)): c.px(x, y, 'tin', 3)
    for x, y in ((4, 7), (5, 7), (6, 8), (7, 9), (7, 6), (8, 6), (9, 7), (10, 8), (10, 4), (11, 5), (12, 5)): c.px(x, y, 'tin', 6)
    return c


@item
def copper_sheet():
    c = plate('copper')                                 # one corner rolled up
    c.art(10, 3, ['.66...'[:5], '6554.', '65433', '.4322'], 'copper')
    c.pts('copper', 2, (10, 7), (11, 7), (9, 6)); c.pts('copper', 6, (5, 7), (6, 6), (7, 6))
    return c


@item
def gold_sheet():
    c = plate('gold')
    c.pts('gold', 6, (5, 6), (6, 5), (7, 5), (8, 4), (6, 8), (7, 7), (8, 7), (9, 6), (10, 6)); c.pts('gold', 4, (10, 8), (11, 7), (9, 9))
    return c


@item
def bronze_sheet():
    c = plate('bronze')                                 # punched rivet holes
    for x, y in ((8, 4), (12, 6), (4, 7), (8, 9)): c.px(x, y, 'bronze', 1); c.px(x, y + 1, 'bronze', 6)
    c.pts('bronze', 6, (7, 6), (8, 6)); return c


@item
def steel_sheet():
    c = C()                                             # stack of two armour plates
    b = plate('steel'); 
    for y in range(16):
        for x in range(16):
            if b.p[y][x] and y + 3 < 16: c.px(x, y + 2, 'steel', max(0, b.p[y][x][1] - 2))
    t = C(); t.paste(b, 0, -2)
    c.paste(t)
    c.pts('steel', 6, (6, 4), (7, 3), (8, 3), (7, 6), (8, 5)); return c


@item
def copper_wire():
    c = C()
    # tied coil of wire
    R = ['....455554....',
         '..4566666554..',
         '.455444445554.',
         '45543333344554',
         '5543......4454',
         '6543......3454',
         '5653......3544',
         '4565443334543.',
         '.445655555432.',
         '..33444443322.',
         '3...3333322...',
         '43.......5....',
         '.4333333332...']
    c.art(1, 1, R, 'copper')
    # individual strands follow the coil
    for x, y in ((6, 3), (9, 3), (10, 3), (4, 4), (11, 4), (3, 6), (3, 7), (3, 8), (12, 6), (12, 7), (4, 9), (5, 10), (9, 10), (10, 10), (12, 9)): c.px(x, y, 'copper', 2)
    c.art(7, 1, ['65', '54', '43'], 'canvas'); c.art(6, 8, ['65', '54', '43'], 'canvas')
    return c


@item
def steel_rod():
    c = C()
    for k in range(12):
        x, y = 2 + k, 13 - k
        c.px(x, y, 'steel', 5); c.px(x, y - 1, 'steel', 6); c.px(x + 1, y, 'steel', 3)
    c.pts('steel', 5, (2, 12), (5, 9), (8, 6)); c.pts('steel', 4, (13, 2)); c.pts('steel', 6, (13, 1))
    c.pts('steel', 2, (3, 13)); c.pts('bronze', 5, (4, 10), (11, 3)); c.pts('bronze', 4, (4, 11), (11, 4)); c.pts('bronze', 2, (5, 11), (12, 4))
    return c


# ------------------------------------------------------------------ gears
@item
def small_gear():
    c = C()
    c.relief(3, 3, ['...##.....'[:10], '.#.##..##.', '.########.', '..######..', '####..####'[:9] + '.',
                    '.###..####', '..######..', '.########.', '.##..##.#.', '.....##...'], 'tuff', 5)
    c.ring(1.2, 2.2, 'tuff', 3, lit=-1)
    return c


@item
def bronze_gear():
    c = C()
    H = ['.....####.....', '..#..####..#..', '.############.', '..##########..', '..##oo##oo##..', '####oo##oo####', '######oo######']
    c.relief(1, 1, H + H[::-1], 'bronze', 4)
    c.pts('bronze', 6, (5, 3), (6, 3)); c.pts('bronze', 5, (7, 3), (3, 5), (3, 6), (7, 6), (6, 7)); c.pts('bronze', 3, (9, 9), (12, 9), (9, 12))
    return c


@item
def steel_gear():
    c = C()
    H = ['.....####.....', '.##..####..##.', '.############.', '..##########..', '.############.', '##############', '##############']
    c.relief(1, 1, H + H[::-1], 'steel', 4)
    c.ring(4.3, 5.1, 'steel', 2, lit=-1)                    # machined groove
    c.ring(3.4, 4.3, 'steel', 5)
    c.ring(0, 3.4, 'bronze', 4); c.ring(0, 2.3, 'bronze', 1, lit=0)
    for y in range(6, 10):
        for x in range(6, 10): c.p[y][x] = None
    c.pts('bronze', 5, (6, 6), (9, 9))
    return c


# ------------------------------------------------------------------ springs and mechanisms
@item
def spring():
    c = C()
    # helical compression spring: bright front turns sweep down, darker back strands return behind them
    prof = (4, 5, 6, 6, 5, 5, 4, 4, 3, 3)
    for k in range(3):                                   # back strands (drawn first)
        for x in range(10):
            c.px(12 - x, 6 + k * 4 - 1 + x * 2 // 10 - (1 if x < 3 else 0), 'steel', 2)
    for k in range(4):
        for x in range(10):
            y = 1 + k * 4 + (x * 2) // 9 - (1 if k == 3 else 0)
            if y > 14: continue
            c.px(3 + x, y, 'iron', prof[x])
            if y + 1 < 15: c.px(3 + x, y + 1, 'iron', max(2, prof[x] - 2))
    return c


@item
def mainspring():
    c = C()
    c.ring(-1, 6.9, 'blue', 0, lit=0)
    # Archimedean spiral ribbon
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5
            d = math.hypot(dx, dy)
            t = (math.atan2(dy, dx) / (2 * math.pi)) % 1
            if d <= 6.9:
                k = ((d - .9 - t * 2.6) / 2.6) % 1
                dot = -(dx + dy) / (d or 1)
                if k < .58 or d > 6.1: c.px(x, y, 'steel', 5 + (1 if dot > .7 else -2 if dot < -.7 else 0))
    # stored energy glows in the arbor and creeps outwards
    c.art(5, 5, ['.34..', '35543', '45664', '.4654', '..43.'], 'blue')
    for x, y in ((3, 7), (3, 8), (4, 10), (11, 5), (12, 7), (9, 12), (7, 4), (8, 4)):
        c.px(x, y, 'blue', 4 if c.p[y][x][0] == 'steel' else 2)
    c.pts('steel', 5, (14, 13), (13, 14), (14, 14)); c.pts('steel', 6, (13, 13))      # outer hook
    return c


@item
def propeller():
    c = C()
    b = C()
    b.art(6, 1, ['.665.', '6655.', '6554.', '5554.', '.554.', '.544.', '..4..'], 'iron')
    c.paste(b)
    c.art(1, 8, ['....444.', '..45554.', '.555543.', '655443..', '55433...', '4433....', '.32.....'], 'iron')
    c.art(8, 8, ['444.....', '34444...', '.334443.', '..333443', '...33333', '....3332', '.....22.'], 'iron')
    c.art(6, 6, ['.55.', '5654', '5443', '.33.'], 'bronze')
    c.pts('red', 4, (7, 1), (8, 1)); c.pts('red', 3, (9, 1)); c.pts('red', 5, (6, 2)); c.pts('red', 4, (1, 11), (1, 12)); c.pts('red', 3, (1, 13), (2, 14)); c.pts('red', 3, (15, 11), (14, 13), (15, 12), (15, 13)); c.px(14, 14, 'red', 2); c.px(13, 14, 'red', 2)
    return c


@item
def saw_blade():
    c = C()
    H = ['...#..##..#...'[:14], '...########...', '.############.', '..##########..', '.############.', '##############', '.######..#####']
    T = [r[::-1] for r in H[::-1]]
    c.relief(1, 1, H + T, 'iron', 4)
    c.ring(3.6, 4.4, 'iron', 3, lit=-1); c.ring(0, 2.6, 'bronze', 4); c.rect(7, 7, 8, 8, 'steel', 1)
    c.pts('iron', 6, (5, 4), (4, 5), (4, 4), (5, 3), (3, 5)); c.pts('red', 4, (11, 4), (11, 5)); c.px(12, 5, 'red', 3)
    return c


def along(x, y, x0, y0):
    """Diagonal tool axis (to the upper right): distance along it and signed distance across (<0 = lit side)."""
    dx, dy = x - x0, y - y0
    return (dx - dy) * .7071, (dx + dy) * .7071


@item
def drill_head():
    c = C()
    # fluted cone, tip to the upper right, seated in a bronze collar
    for y in range(1, 15):
        for x in range(1, 15):
            al, ac = along(x, y, 4.6, 10.4)
            w = 4.9 * (1 - al / 14.5)
            if 0 <= al and abs(ac) <= w:
                i = 5 if ac < -w * .35 else 4 if ac < w * .3 else 3
                k = (al + ac * .75) % 3.6
                c.px(x, y, 'steel', i - 3 if k < 1 else i + 1 if k > 2.6 else i)
            elif -2.6 <= al < 0 and abs(ac) <= 5.2:
                c.px(x, y, 'bronze', (5 if ac < -1.5 else 4 if ac < 2 else 3) - (2 if al < -1.6 else 0))
            elif -5 <= al < -2.6 and abs(ac) <= 1.6:
                c.px(x, y, 'steel', 5 if ac < -.5 else 3)
    c.px(14, 1, 'steel', 6)
    return c


@item
def conveyor_belt():
    c = C()
    # rolled-up belt with loose tail
    c.ring(-1, 5.8, 'rubber', 3, cx=6.5, cy=6.5)
    c.ring(4.9, 5.9, 'rubber', 5, cx=6.5, cy=6.5)
    c.ring(3.9, 4.9, 'rubber', 1, cx=6.5, cy=6.5, lit=0)
    c.ring(2.9, 3.9, 'rubber', 4, cx=6.5, cy=6.5)
    c.ring(1.9, 2.9, 'rubber', 1, cx=6.5, cy=6.5, lit=0)
    c.ring(0, 1.9, 'bronze', 4, cx=6.5, cy=6.5); c.px(7, 7, 'steel', 1); c.px(6, 6, 'steel', 1); c.px(6, 7, 'steel', 1); c.px(7, 6, 'steel', 1)
    c.art(6, 11, ['.4444444.', '333333333', '222222222'], 'rubber')
    c.h_(5, 14, 12, 'rubber', 5); c.h_(4, 14, 13, 'rubber', 3); c.h_(6, 14, 14, 'rubber', 1)
    for x in (7, 10, 13): c.px(x, 12, 'amber', 4); c.px(x + 1, 12, 'amber', 3)
    c.pts('amber', 4, (3, 3), (9, 3), (3, 9)); c.pts('amber', 5, (4, 2), (8, 1)) ; c.pts('amber', 3, (12, 6))
    return c


@item
def precision_mechanism():
    c = C()
    # open movement: bronze plate, two wheels, balance with blue jewel
    c.ring(-1, 6.9, 'bronze', 3, lit=0); c.ring(5.7, 6.9, 'bronze', 5); c.ring(4.9, 5.7, 'bronze', 1, lit=-1)
    c.ring(0, 4.9, 'bronze', 2, lit=0)
    c.art(3, 3, ['..6.5..', '.65554.', '65...44', '.5.6.4.', '54...33', '.54433.', '..4.3..'], 'gold')
    c.px(6, 6, 'red', 4); c.pts('bronze', 1, (5, 5), (6, 5), (7, 5), (5, 6), (7, 6), (5, 7), (6, 7), (7, 7))
    c.art(7, 7, ['.665..', '6...4.', '6.H.4.', '5...3.', '.443..'], 'iron', 'blue', 'blue', 'blue', 'blue')
    c.px(9, 9, 'blue', 5); c.px(8, 8, 'bronze', 0); c.pts('bronze', 0, (9, 8), (10, 8), (8, 9), (10, 9), (8, 10), (9, 10), (10, 10))
    c.px(9, 8, 'iron', 4); c.px(9, 10, 'iron', 3)
    c.pts('steel', 6, (11, 4), (4, 11)); c.pts('steel', 2, (11, 5), (5, 11))
    return c


@item
def engine_piston():
    c = C()
    # piston crown with rings, connecting rod to the lower left
    c.art(5, 1, ['....555...',
                 '..5566655.',
                 '.556666654',
                 '.555555544',
                 '.123333211'.replace('0', '1'),
                 '.565555443',
                 '.123333211',
                 '.565555443',
                 '.465544432',
                 '..4433332.'], 'iron')
    c.art(1, 8, ['.....55...',
                 '....5654..',
                 '...5654...',
                 '..5654....',
                 '.f654.....',
                 'f.gd......'[:10],
                 'e..c......',
                 '.dc.......'][:7], 'steel', 'bronze')
    c.px(2, 14, 'bronze', 3); c.px(3, 14, 'bronze', 2); c.px(3, 12, 'bronze', 6); c.px(2, 12, 'bronze', 5)
    return c


@item
def item_filter():
    c = C()
    # framed sieve with a teal sorting gem
    c.relief(1, 1, ['##############'] * 3 + ['###........###'] * 8 + ['##############'] * 3, 'bronze', 4)
    c.rect(4, 4, 11, 11, 'bronze', 0)
    for y in range(4, 12):
        for x in range(4, 12):
            if x % 2 == 0: c.px(x, y, 'iron', 4 if y % 2 else 5)
            elif y % 2 == 0: c.px(x, y, 'iron', 2)
    c.h_(3, 12, 3, 'bronze', 2); c.v_(3, 3, 12, 'bronze', 2); c.h_(4, 12, 12, 'bronze', 6); c.v_(12, 4, 12, 'bronze', 5)
    for x, y in ((2, 2), (13, 2), (2, 13), (13, 13)): c.px(x, y, 'steel', 6); c.px(x + (1 if x == 2 else 0), y + 1 if y == 2 else y, *(('steel', 2) if x == 2 else ('steel', 6)))
    c.art(5, 5, ['..54..', '.5654.', '565543', '455433', '.4432.', '..32..'], 'teal')
    return c


@item
def machine_oil():
    c = C()
    # squat oil can, long spout to the right, pump lever on top
    c.art(1, 1, ['...........55.',
                 '..........54..',
                 '....fg...54...',
                 '..geed..54....',
                 '...fd..54.....',
                 '..5555544.....',
                 '.565555443....',
                 '56555554443...',
                 '56ABBBBBA43...',
                 '55BCDEDCB43...',
                 '54BBCDCBB32...',
                 '44ABBBBBA32...',
                 '3443333332....',
                 '.32222222.....'], 'copper', 'steel', 'coal')
    c.art(4, 9, ['.55..', '5665.', '.54..'], 'amber')
    c.px(14, 3, 'amber', 5); c.px(14, 4, 'amber', 4)
    return c


# ------------------------------------------------------------------ tools
@item
def wrench():
    c = C()
    c.art(1, 1, ['........565...',
                 '.......5664...',
                 '.......565....',
                 '......5663..56',
                 '......66555564',
                 '......55555553',
                 '......4555443.',
                 '.....fd4443...',
                 '....Ffeb......',
                 '...FGEcb......',
                 '..FGED........',
                 '.FGED.........',
                 'FFED..........',
                 '.DC...........'], 'steel', 'bronze', 'red')
    c.px(2, 13, 'void', 0); c.px(3, 12, 'red', 2)                 # hanging hole
    c.pts('steel', 3, (9, 6), (10, 6)); c.pts('steel', 6, (8, 6))
    return c


@item
def clockwork_drill():
    c = C()
    for y in range(1, 15):
        for x in range(1, 15):
            al, ac = along(x, y, 1.5, 13.5)
            a = abs(ac)
            if -1 <= al < 5.2 and a <= 1.5:                                   # wooden grip
                c.px(x, y, 'wood', 6 if ac < -.5 else 4 if ac < .5 else 3)
                if int(al) == 2: c.px(x, y, 'wood', 2)
            elif 4.6 <= al < 6.1 and a <= 2.2:                                 # ferrule
                c.px(x, y, 'steel', 5 if ac < 0 else 3)
            elif 6.1 <= al < 11.6 and a <= 3.6:                                # bronze spring barrel
                c.px(x, y, 'bronze', 6 if -2.6 < ac < -1.5 else 5 if ac < 0 else 4 if ac < 1.6 else 2)
                if 8 <= al < 9.5 and -.5 < ac < 2: c.px(x, y, 'blue', 6 if ac < 1 else 4)
            elif 11.6 <= al < 13.6 and a <= 2.2:                               # chuck
                c.px(x, y, 'steel', 6 if ac < -.5 else 4 if ac < 1 else 2)
            elif 13.6 <= al and a <= 1.1:                                      # twist bit
                c.px(x, y, 'iron', 6 if int(al * 1.42) % 2 else 3)
    # wind-up key on the upper left flank
    c.art(2, 1, ['..665.', '.6..5.', '56.64.', '5.554.', '454...', '......'], 'steel')
    c.pts('steel', 5, (5, 4), (6, 5)); c.px(5, 5, 'steel', 3)
    return c
