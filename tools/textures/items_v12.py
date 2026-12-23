"""Version 1.2 item icons: tungsten and aluminium goods, parts, tools, armour, food and drinks."""
import math
import decor_v11
import blocks_v12
import items
import items_v11
from lib import C
from blocks_v11 import remap
from items_v11 import juice
from palette_v12 import pic

B = {}


def item(f):
    B[f.__name__] = lambda: f().outline()
    return f


def raw(f):
    B[f.__name__] = f
    return f


# ------------------------------------------------------------------ metals
@item
def raw_tungsten():
    c = C()
    # blocky slanted crystals, unlike the round tin lump
    c.art(1, 1, ['.......55.....',
                 '..66..6543....',
                 '.65436543322..',
                 '.654355433 22.'.replace(' ', '2'),
                 '6543255433.665'.replace('.', '1'),
                 '54432554326543',
                 '54331543265432',
                 '.4321432654321',
                 '..321..6543321',
                 '.665..65433 1.'.replace(' ', '2').replace('..', '21'),
                 '.654321543321.',
                 '..5432..32 1..'.replace(' ', '2').replace('..3', '213'),
                 '...32.........'], 'tungsten')
    return c


def bar(r):
    c = C(); c.art(1, 2, items.BAR, r); return c


@item
def tungsten_ingot():
    c = bar('tungsten'); c.pts('tungsten', 6, (8, 5), (7, 6), (9, 5), (6, 6)); c.pts('tungsten', 4, (11, 7), (12, 6)); return c


@item
def aluminium_ingot():
    c = bar('aluminium')
    for x, y in ((5, 7), (6, 7), (8, 6), (9, 6), (11, 5), (12, 5), (7, 8), (4, 9)): c.px(x, y, 'aluminium', 4)
    c.pts('aluminium', 6, (7, 6), (8, 5), (9, 5), (10, 4)); return c


@item
def tungsten_nugget(): return items.nugget('tungsten', ['.566.', '56543', '55432', '4432.', '.21..'], 5, 5)


@item
def aluminium_nugget(): return items.nugget('aluminium', ['..56.', '.5655', '56543', '4543.', '.32..'], 5, 6)


@item
def tungsten_sheet():
    c = items.plate('tungsten')
    c.pts('tungsten', 6, (6, 6), (7, 5), (8, 5), (7, 7), (8, 7)); c.pts('bronze', 5, (3, 7), (8, 4), (13, 6), (8, 10)); c.pts('bronze', 2, (4, 8), (12, 7)); return c


@item
def aluminium_sheet():
    c = items.plate('aluminium')
    for x, y in ((5, 6), (6, 6), (7, 6), (8, 7), (9, 7), (10, 7), (8, 4), (9, 4), (10, 5), (11, 5), (12, 6), (4, 7), (5, 8), (6, 8), (7, 9)): c.px(x, y, 'aluminium', 4)
    c.pts('aluminium', 6, (5, 5), (6, 5), (7, 5), (6, 7), (7, 7), (9, 6), (10, 6)); return c


@item
def tungsten_rod():
    return remap(items.steel_rod(), {'steel': 'tungsten', 'bronze': 'silver'})


@raw
def tungsten_gear():
    c = remap(items.B['steel_gear'](), {'steel': 'tungsten', 'bronze': 'steel'})
    for a in range(4):
        x, y = ((7, 3), (12, 7), (8, 12), (3, 8))[a]
        c.px(x, y, 'bronze', 5)
    return c


@raw
def crushed_tungsten():
    return items.chunks('tungsten', [('K', 6, 2), ('S', 12, 5), ('M', 3, 5), ('L', 8, 6), ('N', 1, 9), ('X', 13, 11), ('K', 5, 9), ('S', 11, 11)])


HEAP = ['......55......',
        '.....6554.....',
        '....655543....',
        '...65655443...',
        '..5655545433..',
        '..5555544443..',
        '.565554454333.',
        '65555445443332',
        '.4444333333222'[:14]]


def heap(r, glints=()):
    c = C(); c.art(1, 4, HEAP, r)
    for x, y, i in glints: c.px(x, y, r, i)
    return c


@item
def alumina():
    c = heap('white', ((4, 9, 6), (8, 8, 6), (10, 10, 3), (6, 10, 3), (7, 7, 4)))
    c.pts('bauxite', 5, (11, 11), (4, 11)); return c


@item
def quartz_dust():
    c = heap('cream', ((9, 9, 3), (5, 10, 3)))
    # needle crystals still sticking out
    c.art(4, 2, ['6..', '65.', '.54', '.43'], 'white'); c.art(9, 4, ['.6', '65', '53', '4.'], 'white'); c.pts('pink', 6, (7, 8), (11, 10), (3, 11)); return c


@item
def stone_dust():
    c = heap('stone', ((4, 9, 6), (8, 9, 3), (6, 8, 2), (10, 11, 2), (5, 11, 1)))
    t = C(); t.art(10, 10, ['.55.', '5443', '4332'], 'stone'); t.outline(); c.paste(t)
    return c


# ------------------------------------------------------------------ parts
@item
def aluminium_can():
    c = C()
    c.art(4, 1, ['..5555..', '.544443.'], 'aluminium'); c.art(4, 1, ['  66 6  '.replace(' ', '.')], 'aluminium'); c.pts('steel', 2, (8, 1), (9, 1))
    for y in range(3, 14): c.art(4, y, ['65543322' if y not in (3, 13) else '55443321'], 'aluminium')
    c.h_(4, 11, 5, 'aluminium', 2); c.h_(4, 11, 12, 'aluminium', 2)
    c.pts('aluminium', 6, (5, 6), (5, 7), (5, 8), (5, 9)); c.h_(5, 10, 14, 'aluminium', 2)
    return c


@item
def lens():
    c = C()
    c.ring(0, 6.4, 'bronze', 4); c.ring(4.4, 5.3, 'bronze', 2, lit=-1); c.ring(0, 4.5, 'bglass', 2); c.ring(0, 3.4, 'bglass', 4, lit=-1)
    c.pts('white', 6, (5, 6), (6, 5), (5, 5), (7, 4), (4, 7)); c.pts('bglass', 6, (10, 9), (9, 10)); c.pts('blue', 4, (8, 8), (9, 7), (7, 9))
    for x, y in ((7, 1), (13, 7), (8, 13), (2, 8)): c.px(x, y, 'bronze', 6)
    return c


@item
def bearing():
    c = C()
    c.ring(4.6, 6.4, 'steel', 5); c.ring(5.4, 5.9, 'steel', 3, lit=-1); c.ring(3.2, 4.7, 'void', 1, lit=0); c.ring(1.7, 3.2, 'steel', 4)
    for a in range(8):                                   # balls in the race
        t = math.radians(45 * a + 22)
        x, y = round(7.5 + math.cos(t) * 4), round(7.5 + math.sin(t) * 4)
        c.px(x, y, 'iron', 6); c.px(x + (1 if x < 8 else -1), y, 'iron', 3) if c.p[y][x + (1 if x < 8 else -1)][0] == 'void' else None
    for y in range(16):
        for x in range(16):
            if math.hypot(x - 7.5, y - 7.5) < 1.7: c.px(x, y, None)
    return c


@item
def processor_chip():
    c = C()
    c.rect(3, 3, 12, 12, 'coal', 2); c.h_(3, 12, 3, 'coal', 4); c.v_(3, 3, 12, 'coal', 4); c.h_(4, 12, 12, 'coal', 1); c.v_(12, 4, 12, 'coal', 1)
    for k in (4, 6, 9, 11):                              # gold pins on all sides
        c.v_(k, 1, 2, 'gold', 5); c.px(k, 2, 'gold', 3); c.v_(k, 13, 14, 'gold', 3); c.px(k, 14, 'gold', 4)
        c.h_(1, 2, k, 'gold', 5); c.px(2, k, 'gold', 3); c.h_(13, 14, k, 'gold', 3); c.px(14, k, 'gold', 4)
    c.raised(5, 5, 10, 10, 'tungsten', 4)
    c.art(6, 6, ['65.4', '5.4.', '.4.3', '4.33'], 'cyan'); c.px(4, 4, 'cream', 4)
    return c


@item
def heating_element():
    c = C()
    # glowing stove coil: three turns, two terminals
    c.ring(0, 6.0, 'coal', 1, lit=0, cy=6.5)
    c.ring(4.7, 6.1, 'amber', 4, cy=6.5); c.ring(2.5, 3.8, 'amber', 5, cy=6.5); c.ring(0, 1.3, 'amber', 6, lit=0, cy=6.5)
    c.pts('amber', 6, (4, 3), (3, 4), (5, 2), (5, 5), (6, 4)); c.pts('amber', 2, (12, 9), (11, 10), (10, 11))
    c.pts('amber', 4, (8, 8), (9, 9), (12, 6)); c.pts('coal', 1, (12, 7), (13, 7))
    for x in (5, 9): c.art(x, 12, ['65', '54', '43'], 'cream')
    return c


@item
def ceramic_plate():
    c = items.plate('cream')
    for x, y in ((5, 7), (6, 6), (7, 5), (8, 5), (9, 6), (10, 7), (9, 8), (8, 9), (7, 9), (6, 8)): c.px(x, y, 'teal', 4 if y < 7 else 3)
    c.pts('teal', 4, (7, 7), (8, 7)); c.pts('cream', 6, (4, 6), (5, 6), (8, 4), (9, 4)); return c


@raw
def cable():
    c = remap(items.B['copper_wire'](), {'copper': 'rubber', 'canvas': 'cyan'})
    for y in range(16):
        for x in range(16):
            q = c.p[y][x]
            if q and q[0] == 'cyan': c.px(x, y, 'rubber', 4)
            if q and q[0] == 'rubber' and 2 < q[1] < 6: c.px(x, y, 'rubber', q[1] - 1)
    # cyan tracer along the windings, bare copper end
    for x, y in ((3, 4), (4, 3), (11, 3), (12, 4), (4, 10), (12, 9), (8, 11)):
        if c.p[y][x]: c.px(x, y, 'cyan', 4)
    c.pts('copper', 6, (10, 12)); c.pts('copper', 4, (11, 13), (10, 13)); c.pts('copper', 1, (11, 12), (9, 12))
    return c


@item
def biomass():
    c = C()
    # pressed green briquette with straw bits
    pic(c, 1, 3, ['.....gGGg.....'.replace('.', ' '),
                  '   GGGgGGGg   ',
                  ' gGGgGGGGgGGg ',
                  'GGgGGGgGGGGggd',
                  'gdGGGGGGGggddd',
                  'gggdGGGggddded',
                  'dgggggdddddedd',
                  'ddggdgddededdd',
                  ' ddggddddddde ',
                  '   dddededd   ',
                  '     dded     '], 'G lime3 g green4 d green2 e green1')
    c.pts('yellow', 5, (5, 5), (6, 5), (10, 6), (4, 10), (10, 10)); c.pts('yellow', 3, (7, 6), (11, 6), (5, 11), (11, 9), (3, 8)); c.pts('lime', 5, (7, 4), (8, 5), (3, 6))
    return c


@item
def drive_unit():
    c = C()
    # finned motor body with a shaft on the right and copper end bell
    for x in range(3, 11):
        for y in range(4, 12):
            i = (6, 5, 4, 4, 3, 3, 2, 1)[y - 4]
            c.px(x, y, 'aluminium', i if x % 2 else max(0, i - 2))
    c.art(1, 5, ['.5', '65', '54', '43', '32', '.2'], 'copper'); c.art(11, 5, ['65', '54', '54', '43', '43', '32'], 'steel')
    c.h_(13, 14, 7, 'iron', 6); c.h_(13, 14, 8, 'iron', 3)
    c.art(5, 2, ['6554', '4332'], 'red'); c.h_(3, 5, 12, 'steel', 4); c.h_(8, 10, 12, 'steel', 3); c.h_(2, 6, 13, 'steel', 3); c.h_(7, 11, 13, 'steel', 2)
    return c


@raw
def aluminium_door():
    c = items_v11.door_icon('aluminium', 'steel').outline()
    c.rect(5, 3, 8, 8, 'aluminium', 2)
    for y in range(3, 8):
        for x in range(5, 8):
            if y != 5: c.px(x, y, None)
            else: c.px(x, y, 'aluminium', 5)
    c.v_(8, 3, 8, 'aluminium', 6); c.h_(5, 8, 8, 'aluminium', 6)
    c.rect(5, 10, 9, 13, 'cyan', 2); c.h_(5, 9, 10, 'aluminium', 2); c.pts('cyan', 4, (7, 11), (6, 12)); c.h_(5, 9, 13, 'aluminium', 5)
    return c


# ------------------------------------------------------------------ tools (vanilla silhouettes)
TOOL = 'H darkoak6 h darkoak4 k darkoak0 0 tungsten0 1 tungsten1 2 tungsten2 3 tungsten3 4 tungsten4 5 tungsten5 6 tungsten6 B bronze5 b bronze3'


@raw
def tungsten_pickaxe():
    return pic(C(), 0, 0, ['',
                           '     11111',
                           '    166665111',
                           '     1115554Bb',
                           '        000bBBb',
                           '          hHb50',
                           '         hHk0540',
                           '        hHk  0540'[:16],
                           '       hHk   0540'[:16],
                           '      hHk    0430'[:16],
                           '     hHk     0430'[:16],
                           '    hHk       00',
                           '   hHk',
                           '  hHk',
                           '  kk'], TOOL.replace('h darkoak4', 'h darkoak3'))


@raw
def tungsten_axe():
    return pic(C(), 0, 0, ['',
                           '         11',
                           '        1661',
                           '       166541',
                           '      16554Bb1',
                           '      0553BbH0',
                           '       00bhH431',
                           '        kHk0320',
                           '       kHk 000',
                           '      khk',
                           '     kHk',
                           '    kHk',
                           '   kHk',
                           '  kHk',
                           '  kk'], TOOL)


@raw
def tungsten_shovel():
    return pic(C(), 0, 0, ['', '',
                           '           111',
                           '          16651',
                           '         1655540',
                           '        16554430',
                           '         0b4430',
                           '        kBb320',
                           '       kHk000',
                           '      khk',
                           '     kHk',
                           '    khk',
                           '   kHk',
                           '  kHk',
                           '  kk'], TOOL)


@raw
def tungsten_sword():
    return pic(C(), 0, 0, ['             111',
                           '            1661',
                           '           16541',
                           '          16540',
                           '         16540',
                           '        16540',
                           '  11   16540',
                           '  1b1 16540',
                           '   1B165 40'.replace(' 40', '40'),
                           '   1bB540',
                           '    1bb0',
                           '   kHkBb0',
                           '  kHk 0bb0',
                           '1bhk   000',
                           '1Bb0',
                           '000'], TOOL)


@raw
def tungsten_hoe():
    return pic(C(), 0, 0, ['', '',
                           '       1111',
                           '      16651Bb',
                           '       000BBb',
                           '         0b530',
                           '         kHb430',
                           '        kHk 00',
                           '       khk',
                           '      kHk',
                           '     khk',
                           '    kHk',
                           '   kHk',
                           '  kHk',
                           '  kk'], TOOL)


# ------------------------------------------------------------------ armour icons
@raw
def tungsten_helmet():
    return pic(C(), 0, 0, ['', '', '',
                           '     000000',
                           '    06654430',
                           '   0665544330',
                           '   0B544433b0',
                           '   0650000320',
                           '   050    030',
                           '   0540  0320',
                           '   0430  0220',
                           '    00    00'], TOOL)


@raw
def tungsten_chestplate():
    return pic(C(), 0, 0, ['', '',
                           ' 00000    00000',
                           ' 06540    05430',
                           ' 0B5430005432b0',
                           ' 05543665433220',
                           ' 04306654433020',
                           ' 00005544332000',
                           '   01111111100',
                           '   0B55443 2b0'.replace('3 2', '32').replace('b0', 'b0'),
                           '   05444333220',
                           '   01111111100',
                           '    044433220',
                           '    043332220',
                           '     0000000'], TOOL)


@raw
def tungsten_leggings():
    return pic(C(), 0, 0, ['', '',
                           '    00000000',
                           '   0BbBbBbBb0',
                           '   0665543320',
                           '   0654433220',
                           '   0540000320',
                           '   0530  0320',
                           '   0B40  03b0',
                           '   0110  0110',
                           '   0540  0420',
                           '   0530  0320',
                           '   0430  0320',
                           '   0000  0000'], TOOL)


@raw
def tungsten_boots():
    return pic(C(), 0, 0, ['', '', '',
                           '    000  000',
                           '   0650  0540',
                           '   0540  0430',
                           '   0B30  03b0',
                           '   0110  0110',
                           '   0540  0430',
                           '  06540  05430',
                           ' 065430  054320',
                           ' 054320  043220',
                           ' 0000    0000'.replace('0000    0000', '000000  000000')], TOOL)


@item
def clockwork_chainsaw():
    c = C()
    # built along the diagonal: wooden grip, bronze clockwork body, long bar with a running chain
    for y in range(1, 15):
        for x in range(1, 15):
            al, ac = items.along(x, y, 1.5, 13.5)
            a = abs(ac)
            if al < 3.4 and a <= 1.5: c.px(x, y, 'darkoak', 6 if ac < 0 else 4)
            elif 3.4 <= al < 9 and a <= 3.6:
                c.px(x, y, 'bronze', 6 if -3 < ac < -1.9 else 5 if ac < 0 else 4 if ac < 1.8 else 2)
                if al > 8.2: c.px(x, y, 'steel', 4 if ac < 0 else 2)
            elif al >= 9 and a <= 1.2: c.px(x, y, 'steel', 6 if ac < 0 else 4)
            elif al >= 9 and a <= 2.3: c.px(x, y, 'iron', 6 if int(al * .72) % 2 else 2)
    c.art(5, 7, ['65', '54'], 'cyan')
    # front hand guard and wind-up key
    pic(c, 9, 9, [' r ', 'Rr ', ' Rr'], 'R red5 r red4')
    pic(c, 2, 4, ['65 ', '5 4', ' 43'], '')
    return c


@raw
def item_magnet():
    c = C()
    # upright horseshoe: slim arms, wide gap, square lilac poles, field spark
    pic(c, 1, 2, ['LLl      LLl', 'Lll      Lll', 'vvv      vvv', 'RRr      Rrq', 'RRr      Rrq', 'RRr      Rrq', 'RRr      Rrq', 'RRRr    Rrrq', 'rRRRRrrrrrqq', ' rRRRRrrrqq ', '  rrrrrqqq  '],
        'L tungsten6 l tungsten4 v tungsten1 R red5 r red4 q red2')
    c.pts('red', 6, (1, 5), (1, 6), (1, 7), (2, 9), (3, 10)); c = c.outline()
    c.pts('purple', 5, (5, 2), (6, 3), (7, 2), (8, 3)); c.pts('purple', 6, (6, 5), (7, 4))
    return c


# ------------------------------------------------------------------ hot drinks and dairy
def cup(body, liquid, band=None, top=5, x0=2, w=9, h=8):
    """Low cup seen slightly from above, on a saucer."""
    c = C()
    pic(c, 2, top, [' 6666555 ', '6lllllll4', '66LLLLL44', '666665543', '655555433', ' 6555443 ', '  55443  '],
        f'6 {body}6 5 {body}5 4 {body}4 3 {body}3 l {liquid}3 L {liquid}4')
    pic(c, 11, top + 2, ['55 ', ' 54', ' 43', '43 '], f'5 {body}5 4 {body}4 3 {body}3')
    pic(c, 1, top + 7, ['66666555544', ' 4444433332 '[:11]], f'6 {body}6 5 {body}5 4 {body}4 3 {body}3 2 {body}2')
    if band: c.h_(2, 10, top + 4, band, 4); c.px(10, top + 4, band, 2); c.px(2, top + 4, band, 5)
    return c


@item
def tea():
    # white porcelain cup and saucer, clear amber tea, tag of the tea bag on the rim
    c = C()
    pic(c, 2, 4, ['  666655  ', '6lLLllll54', '6llllllk54', '6666655544', '6665555443', '6555555443', ' 65555443 ', '  555443  '],
        '6 white6 5 white5 4 white4 3 white3 l tea3 L tea5 k tea2')
    pic(c, 12, 6, ['55 ', ' 4 ', ' 4 ', '3  '], '5 white5 4 white4 3 white3')
    pic(c, 1, 12, ['66666555555444', '  4444433333  '], '6 white6 5 white5 4 white4 3 white3')
    c.v_(5, 7, 8, 'cream', 2); c.art(4, 9, ['65', '54'], 'lime'); c.h_(7, 10, 10, 'green', 4)
    return c


@item
def berry_tea():
    # glass tumbler in a bronze holder, magenta tea, floating berries
    c = C()
    pic(c, 3, 1, ['gGGGGGGgg', 'gRrrrrrqg', 'gRBbrrrqg', 'gRbbrBbqg', 'gRrrrbbqg', 'gRrrrrrqg', 'ZZZZYYYYy', 'zrRzyRrzy'.replace('z', 'Y').replace('y', 'z'), 'ZYYYYYYzy', 'zzzzzzyyy', ' zzzyyyy '],
        'g bglass2 G bglass6 R berry5 r berry4 q berry2 B blue5 b blue3 Z bronze6 Y bronze5 z bronze4 y bronze2')
    pic(c, 12, 6, ['55 ', ' 4 ', ' 4 ', '33 '], '5 bronze5 4 bronze4 3 bronze3')
    c.h_(2, 12, 12, 'white', 6); c.h_(9, 12, 12, 'white', 4); c.h_(4, 11, 13, 'white', 3); c.pts('green', 4, (5, 3), (9, 4))
    return c


@item
def grain_coffee():
    # short brown stoneware mug
    c = C()
    pic(c, 1, 3, [' 6655554 ', '6lllllll3', '65LLLLL43', '655555443', '655555443', '64s4s4s43', '65555554 3'.replace(' ', ''), '64s4s4s43', '655554433', '555444433', ' 4443332 '],
        '6 beet6 5 beet5 4 beet4 3 beet3 2 beet2 s cream5 l coffee1 L coffee3')
    pic(c, 10, 5, ['655 ', '  54', '   4', '   3', '  43', '332 '], '6 beet6 5 beet5 4 beet4 3 beet3 2 beet2')
    c.pts('coffee', 5, (4, 4), (5, 4)); c.pts('coffee', 4, (7, 4)); return c


@item
def latte():
    # tall layered glass with foam and cinnamon
    c = C()
    pic(c, 4, 1, [' 66ww65 ', '6wwcww54', '6wwwwww4', 'gmmmmmMh', 'gmmmmmMh', 'gLLLLLlh', 'gLLLLLlh', 'glllllkh', 'gCCCCCch', ' CCCCcc ', ' CCCCcc ', '  gGGh  ', ' gGGGgh '],
        '6 white6 w white5 5 white4 4 white3 c caramel3 g bglass5 h bglass2 G bglass6 m cream4 M cream3 L tea4 l coffee5 k coffee4 C coffee3 c coffee2')
    c.pts('coffee', 4, (7, 2), (6, 3), (9, 3)); return c


@item
def yogurt():
    # tapered pot with a berry label, thick swirl on top, spoon
    c = C()
    pic(c, 11, 1, [' ss', ' sS', 'sS ', 'S  '], 's silver6 S silver3')
    pic(c, 2, 3, ['    wwWw    ', '  wwwWWWWw  ', ' PPwwWWWWvv ', 'ssssssssssSS', 'sSSSSSSSSSSv', ' WWWWWWWwwv ', ' PPBPPPPppq ', ' PbBPBPPppq '.replace('B', 'b'), ' PPPPBbPppq ', '  WWWWWwwv  ', '  wwwwwvvv  '],
        'W white6 w white5 v white3 s silver6 S silver4 P pink4 p pink3 q pink2 B berry2 b berry3')
    c.art(4, 3, ['65', '43'], 'red'); c.px(4, 2, 'green', 4)
    return c


@item
def kefir():
    # old wide-mouth milk bottle with green foil cap
    c = C()
    pic(c, 5, 1, ['GGggGg', 'GggggG', ' wwww ', ' Wwwv '], 'G lime4 g green4 w bglass5 W bglass6 v bglass3')
    pic(c, 4, 5, [' WWwwv  '[:8], 'WWwwwwwv', 'WwwwwwwV'.replace('V', 'v'), 'WGGGGGgv', 'WGwGwGgv', 'WGGGGGgv', 'WwwwwwVv'.replace('V', 'v'), 'WwwwwwVv'.replace('V', 'v'), 'wwwwwvvv', ' vvvvvv '],
        'W white6 w white5 v white3 G green4 g green3')
    return c


@item
def kvass():
    # brown bottle, swing stopper, cream label with an ear of grain, foam in the neck
    c = C()
    pic(c, 6, 1, ['6554', '3333', ' ff ', ' Bb ', ' Bb '], 'f cream5 B beet4 b beet2 6 white6 5 white5 4 white4 3 steel4')
    pic(c, 4, 6, [' BBbbbc ', 'BBbbbbcc', 'BllllllL', 'Bllyylll'.replace('lll', 'llL')[:8], 'BlyllylL', 'BllyyllL', 'BLLLLLLL', 'Bbbbbbcc', ' bbbccc '],
        'B beet5 b beet3 c beet1 l cream5 L cream3 y yellow3')
    c.pts('beet', 6, (5, 7), (4, 8)); return c


@item
def butter():
    # block on its paper, one pat cut off
    c = C()
    pic(c, 1, 3, ['      TTTT    ', '    TTTTTTTT  ', '  TTTTTTTTTTT ', ' TTTTTTTTTTTRR', 'LTTTTTTTTTRRRR', 'LLLTTTTTRRRRRR', 'LLLLLTRRRRRRR ', 'LLLLLRRRRRR   ', ' LLLLRRRR     ', '   LLRR       '],
        'T cheese5 L cheese4 R cheese3')
    c.pts('cheese', 6, (6, 4), (7, 3), (5, 5), (3, 6), (4, 6)); c.pts('cheese', 2, (14, 8), (13, 9), (11, 10), (8, 12))
    # score mark of the knife + wrapper
    for x, y in ((9, 7), (8, 6), (7, 5), (10, 8), (10, 9), (10, 10)): c.px(x, y, 'cheese', 2 if y > 7 else 4)
    pic(c, 1, 10, ['ww          ww', 'wWw       wWv ', ' wWWw   wWWv  ', '   wWWWWWv    '], 'W white5 w white4 v white3'); return c


@item
def ketchup():
    c = C()
    pic(c, 5, 1, ['  ww  ', '  Wv  ', ' WWvv ', ' WWvv '], 'w white6 W white5 v white3')
    pic(c, 4, 5, [' RRrrrq ', 'RRrrrrqq', 'RcccccCq', 'RccggcCq', 'RcRRrrCq'.replace('C', 'c')[:8], 'RcRrrrCq', 'RccrrcCq', 'RcccccCq', 'rrrrrqqq', ' rrqqqq '],
        'R red5 r red4 q red2 c cream5 C cream3 g green4')
    return c


# ------------------------------------------------------------------ dry goods
@item
def tea_leaves():
    c = C()
    # sprig: two leaves and a bud
    pic(c, 1, 1, ['       L      ', '      Ll      ', ' LLL  Lld     ', ' LLlLlLld LLL ', '  LlllLldLLlld', '  lLLlldLLlldd', '   lllLdlllld ', '    ddlslldd  ', '      dsddd   ', ' LLl   s      ', 'LLllldss      ', 'lllldd s      ', ' ddd   ss     ', '        s     '],
        'L lime3 l green4 d green2 s green1')
    c.pts('lime', 5, (3, 3), (4, 4), (12, 4), (11, 5), (8, 2), (2, 11)); c.pts('green', 1, (6, 7), (10, 7)); return c


@item
def roasted_grain():
    c = C()
    # five big dark kernels with a crease
    K = [['  Aaa ', ' Aaabb', 'Aakkbb', 'akabbc', 'abbbc ', ' bcc  '], [' aaA  ', 'abaaA ', 'abkkaA', 'cbbaka', ' cbbba', '  ccb ']]
    for n, (x, y) in enumerate(((5, 1), (1, 4), (9, 4), (3, 8), (8, 9))):
        t = pic(C(), x, y, K[n % 2], 'A caramel5 a caramel3 b coffee3 c coffee1 k coffee0'); t.outline(); c.paste(t)
    return c


# ------------------------------------------------------------------ bread and jam
TOAST = ['  CCC  CCC  ', ' CTTTCCTTTc ', 'CTTTTTTTTTTc', 'CTTTTTTTTTtc', ' CTTTTTTTtc ', ' CTTTTTTTtc ', ' CTTTTTTTtc ', ' CTTTTTTTtc ', ' CTTTTTTttc ', ' CTTTTTtttc ', ' CttttttttC '.replace('C ', 'c '), ' cccccccccc ']


@item
def toast():
    c = pic(C(), 2, 2, TOAST, 'C bread3 c bread1 T bread5 t bread4')
    for x, y in ((5, 5), (8, 5), (6, 6), (9, 7), (5, 8), (7, 9), (10, 9), (6, 11), (9, 11)): c.px(x, y, 'bread', 3)
    c.pts('bread', 6, (4, 4), (5, 4), (4, 6)); return c


@item
def jam_toast():
    c = pic(C(), 2, 2, TOAST, 'C bread3 c bread1 T bread5 t bread4')
    pic(c, 4, 4, [' RRrRRr ', 'RRRrrrrr', 'RrrrrrrQ', 'RrrRrrrQ', ' rrrrrQ ', ' rRrrQQ ', 'rrrrrQ  ', ' QQ rQ  ', '     Q  '], 'R syrup5 r syrup3 Q syrup1')
    c.pts('syrup', 6, (5, 5), (6, 4)); c.pts('berry', 2, (8, 6), (7, 9)); return c


@item
def berry_jam():
    # jar with a checkered cloth lid
    c = C()
    pic(c, 3, 1, [' RwRwRwRw ', 'RwRwRwRwRw', 'wRwRwRwRwr', 'ssssSSssss'], 'R red4 w white5 r red3 s cream3 S cream5')
    pic(c, 3, 5, ['GJJJjjjjjg', 'GJjjjjjjkg', 'GJwwwwwwkg', 'GJwBbgGwkg'.replace('gG', 'Lw'), 'GJwbBBbwkg', 'GJwwbbwwkg', 'GJwwwwwwkg', 'GjjjjjjkkG'.replace('G', 'g'), ' gggggggg '],
        'G bglass6 g bglass2 J berry5 j berry3 k berry1 w cream5 B blue4 b blue2 L green4')
    return c


@item
def fried_egg():
    c = C()
    pic(c, 1, 3, ['   wwww       ', '  wWWWWww ww  ', ' wWWWWWWWwWWw ', 'wWWWWYYYWWWWWv', 'wWWWYZYYyWWWWv', ' wWWYYYYyWWWv ', ' wWWYYYyyWWv  ', 'wWWWWyyyWWWv  ', 'wWWWWWWWWWWWv ', ' vWWWvvWWWWv  ', '  vvv  vvvv   '],
        'w white4 W white6 v white3 Y yellow4 Z white6 y amber3')
    c.pts('bread', 4, (1, 7), (13, 6), (4, 13), (11, 13), (2, 11)); return c


@item
def chicken_nuggets():
    c = C()
    N = (['  AAa  ', ' AaaAab', 'AaaaaabB'[:7], 'aaAaabb', ' abbbb '], ['  AAaa ', 'AAaaaab', 'aaaAabb', 'aabaabb', '  bbb  '])
    for n, (x, y) in enumerate(((5, 2), (1, 5), (8, 6), (4, 9))):
        t = pic(C(), x, y, N[n % 2], 'A bread5 a caramel4 b caramel2 B caramel1'); t.pts('bread', 6, (x + 2, y + 1)); t.pts('caramel', 2, (x + 4, y + 2)); t.outline(); c.paste(t)
    return c


@item
def potato_chips():
    # pillow bag, crimped ends, one chip in front
    c = C()
    pic(c, 3, 1, ['1515151515'.replace('1', '4'), ' RRRrrrrq ', ' RRrrrrrq ', 'RRYYYYYYrq', 'RYyYyyYYYq', 'RYYyYYyYYq', 'RRYYYYYYrq', 'RRrrrrrrqq', 'RrrrrrrrrQ', ' RrrrrrrQ ', ' rrrrrrqQ ', ' rrrrrqqQ ', '4545454545'],
        '5 silver6 4 silver3 R red6 r red4 q red3 Q red2 Y yellow5 y red4')
    t = pic(C(), 8, 9, ['  AAa ', ' AAaab', 'AAaaab', 'AaaabB', ' abB  '], 'A cheese6 a cheese4 b cheese3 B cheese2'); t.outline(); c.paste(t); return c


@item
def fish_sticks():
    c = C()
    # three breaded fingers standing in a fan, the middle one bitten: white fish
    F = [' AAa ', 'AAaab', 'Asaab', 'Aaasb', 'Aaaab', 'Asaab', 'Aaasb', 'Aaaab', 'Asaab', ' aabb']
    for x, y, r in ((1, 4, 0), (9, 3, 0), (5, 2, 1)):
        t = pic(C(), x, y, F, 'A bread5 a caramel4 b caramel2 s bread6')
        if r: pic(t, x, y - 1, ['_____', ' WWw_', 'WWwwv', 'Awvab'], 'W white6 w white5 v white3 A bread5 a caramel4 b caramel2')
        t.outline(); c.paste(t)
    t = pic(C(), 9, 10, ['LLLLll', 'LwLwLl', ' LwLl ', '  ll  '], 'L yellow5 l yellow3 w yellow6'); t.outline(); c.paste(t)
    return c


@item
def sausage():
    c = C()
    # a curved pair joined by the twisted casing
    t = pic(C(), 1, 7, ['Sr           '[:3], 'RSr          '[:3], 'RRSr      RS'.replace('S', 'S'), 'rRRSSSSSSSRr', ' rRRRRRRRRrq', '  rrrrrrrqq ', '   qqqqqq  '], 'S red6 R red5 r red3 q red2'); t.outline(); c.paste(t)
    t = pic(C(), 3, 1, ['Sr         ', 'RSr       R', 'RRSr    SRr', ' RRSSSSSRrq', '  RRRRRRrq ', '   rrrrqq  '], 'S red6 R red5 r red3 q red2'); t.outline(); c.paste(t)
    for x, y in ((7, 5), (9, 5), (6, 11), (8, 11), (10, 11)): c.px(x, y, 'red', 1)
    c.pts('beet', 5, (3, 6), (2, 6), (13, 1))
    return c


@item
def hot_dog():
    c = C()
    # bun diagonal, sausage sticking out, mustard zigzag
    pic(c, 1, 3, ['      TTTTTTT ', '   TTTTTTTTTTt', '  TTTTTTTTttt ', 'SSsssssssssssq', 'SssYssYssYsssq', 'ssYsYsYsYsYsqq', ' TTsYssYsstttt', ' TTTTTTTTttttu', '  TTTTTttttuu ', '    uuuuuu    '],
        'T bread5 t bread3 u bread2 S red6 s red4 q red2 Y yellow5')
    c.pts('bread', 6, (7, 4), (8, 4), (4, 9), (5, 10)); return c


@item
def sandwich():
    c = C()
    # triangular cut, layers visible on the front
    pic(c, 1, 2, ['          BB  ', '        BBBBB ', '      BBBBBBBB', '    BBBBBBBBBC', '  BBBBBBBBBBBC', 'BBBBBBBBBBBBBC', 'CCCCCCCCCCCCCC', 'GgGGgGgGGgGGgG', 'RRrRRRrRRRrRRr', 'YYYYYYYYYYYYYY', 'pPppPpppPppPpp', 'BBBBBBBBBBBBBC', 'CCCCCCCCCCCCCC'][:12],
        'B bread6 C bread3 G green5 g green3 R red4 r red5 Y cheese4 p pink3 P pink4')
    for x, y in ((9, 5), (6, 6), (12, 4), (3, 7), (11, 6)): c.px(x, y, 'bread', 5)
    return c


@item
def shawarma():
    c = C()
    # wrap standing in foil, filling at the top
    pic(c, 3, 1, ['  GmRwGm  ', ' mRwGmGRg ', 'TGmwRmwGmt', 'TTmGmRmttt', 'TTTTTTtttu', 'TTsTTTTttu', 'TTTTTstttu', 'FTTTTTtttf', 'FFfTTtfFff', 'FfFFfFFfFg', ' FfFFfFFg ', ' FFfFfFfg ', '  FfFFfg  ', '  ffffgg  '],
        'G lime4 g green3 m coffee4 R red4 w cream6 T bread6 t bread4 u bread3 s bread3 F silver5 f silver3')
    return c


@item
def sushi():
    c = C()
    # maki in front, salmon nigiri behind
    t = pic(C(), 4, 1, ['   OOOOOOO ', ' OOwOOwOOwO', 'OOwOOwOOwOo', 'oRRRRRRRRoo', ' RrRRrRRRr ', '  rrrrrrr  '], 'O orange5 o orange3 w orange6 R white6 r white3'); t.outline(); c.paste(t)
    t = pic(C(), 1, 7, ['  RRRR  ', ' RRgGRR ', ' RROORR ', 'nRRRRRRn'[:8], 'nNRRRRNk', 'nNNNNNNk', ' nNNNNk '], 'R white6 g lime4 G cream4 O orange4 n darkoak3 N green1 k green0'); t.outline(); c.paste(t)
    t = pic(C(), 9, 9, [' RR ', 'RgOR', 'nRRk', 'nNNk'], 'R white6 g lime3 O red4 n green2 N green1 k green0'); t.outline(); c.paste(t)
    return c


@item
def dumplings():
    c = C()
    # pleated half moons on a teal plate
    pic(c, 1, 11, ['TTTTTTTTTTtttt', ' tttttttttttu ', '   uuuuuuuu   '], 'T teal5 t teal4 u teal2')
    for x, y in ((4, 2), (1, 6), (7, 6)):
        t = pic(C(), x, y, ['  AAaa  ', ' AbAbab ', 'AAAaaaab', 'AAaaaabb', ' bbbbbb '][:5], 'A cream6 a cream5 b cream3'); t.outline(); c.paste(t)
    c.pts('lime', 4, (6, 5), (10, 9), (4, 9), (12, 10)); return c


@item
def borscht():
    c = C()
    pic(c, 1, 3, ['   vvvvvvvv   ', ' vRRRRrrrrrrv ', 'vRRwwwRRrrrrrv', 'WRrWWWwrrgRrrv', 'WrrrwwrrrrrrRv', 'WWrrrrrrrrrrvv', 'WWWWWWWWwwwwvv', 'cccccccccccccc', 'WWWWWWWWwwwwvv', ' WWWWWWWwwwvv ', '  wWWWWwwwvv  ', '    wwvvvv    '],
        'R beetroot4 r beetroot3 w white5 W white6 v white3 g lime4 c red4')
    c.pts('lime', 4, (5, 6), (8, 8), (10, 5)); c.pts('green', 4, (6, 6), (11, 6)); c.pts('orange', 4, (9, 5), (4, 8), (12, 7)); c.pts('beetroot', 5, (3, 5), (4, 4), (5, 4))
    return c


@item
def syrniki():
    c = C()
    # three thick curd pancakes, sour cream and a berry
    for x, y in ((1, 8), (7, 8), (4, 4)):
        t = pic(C(), x, y, [' AAAAAa ', 'AbaabaaB'.replace('B', 'c'), 'AAaaaacc', 'WWWwwwwv', ' cccccc '], 'A bread5 a caramel4 b caramel3 c caramel2 W cream5 w cream4 v cream3'); t.outline(); c.paste(t)
    pic(c, 5, 2, ['  WW  ', ' WWWw ', 'WWWWww', ' W  w '], 'W white6 w white4'); c.pts('red', 5, (7, 2), (8, 1)); c.pts('red', 3, (8, 2)); c.pts('green', 4, (9, 1)); return c


@item
def cupcake():
    c = C()
    pic(c, 2, 1, ['     Rr     ', '    PRrp    ', '   PPPppq   ', '  PPwPPppq  ', '  ppppqqqq  ', ' PPPPPPcppq ', 'PPyPPPPpppqq', 'qPPPcPPwppqq', ' qqqqqqqqqq '],
        'R red5 r red3 P pink6 p pink4 q pink3 w cyan4 y yellow4 c purple5')
    for y in range(10, 14): pic(c, 3 if y < 12 else 4, y, ['TtTTtTttut' if y < 12 else 'tTTtTttu'], 'T teal5 t teal3 u teal2')
    c.h_(3, 12, 10, 'teal', 2)
    return c


# ------------------------------------------------------------------ worn armour, 64x32, vanilla UV layout
def _panel(c, x0, y0, w, h, i=4, rivets=(), seam=None):
    """Forged plate: lit upper/left lip, dark lower/right lip, faint brushed centre."""
    c.rect(x0, y0, x0 + w - 1, y0 + h - 1, 'tungsten', i)
    c.h_(x0, x0 + w - 1, y0, 'tungsten', i + 1); c.v_(x0, y0, y0 + h - 1, 'tungsten', i + (1 if w > 3 else 0))
    c.h_(x0, x0 + w - 1, y0 + h - 1, 'tungsten', i - 2); c.v_(x0 + w - 1, y0 + 1, y0 + h - 1, 'tungsten', i - 1)
    if seam is not None and h > 3:
        c.h_(x0, x0 + w - 1, y0 + seam, 'tungsten', 1); c.h_(x0, x0 + w - 1, y0 + seam + 1, 'tungsten', i + 1)
    for x, y in rivets: c.px(x0 + x, y0 + y, 'bronze', 5)


def armour_outer():
    c = C(64, 32)
    # helmet: crown, side/back walls, brow with nose guard
    _panel(c, 8, 0, 8, 8, 4, ((1, 1), (6, 1), (1, 6), (6, 6)))
    c.v_(11, 0, 7, 'tungsten', 6); c.v_(12, 0, 7, 'tungsten', 3)                 # comb
    _panel(c, 0, 8, 8, 5, 4, ((1, 1), (6, 1))); _panel(c, 16, 8, 8, 5, 3, ((1, 1), (6, 1))); _panel(c, 24, 8, 8, 6, 3, ((1, 1), (6, 1)), 3)
    c.h_(1, 6, 10, 'tungsten', 5); c.h_(17, 22, 10, 'tungsten', 4)
    c.h_(8, 15, 8, 'tungsten', 5); c.h_(8, 15, 9, 'tungsten', 4); c.h_(8, 15, 10, 'tungsten', 2); c.v_(11, 8, 12, 'tungsten', 6); c.v_(12, 8, 12, 'tungsten', 4); c.px(11, 12, 'tungsten', 3); c.px(12, 12, 'tungsten', 2)
    for x, i in ((8, 5), (15, 3)): c.v_(x, 10, 12, 'tungsten', i)
    c.pts('bronze', 5, (9, 9), (14, 9))
    # chestplate: shoulders, sides, breast with a keel, back
    _panel(c, 20, 16, 8, 4, 3); _panel(c, 16, 20, 4, 11, 3, (), 5); _panel(c, 28, 20, 4, 11, 3, (), 5)
    _panel(c, 20, 20, 8, 12, 4, ((1, 1), (6, 1)), 6); _panel(c, 32, 20, 8, 12, 3, ((1, 1), (6, 1), (1, 9), (6, 9)), 6)
    c.v_(23, 21, 25, 'tungsten', 6); c.v_(24, 21, 25, 'tungsten', 2); c.pts('tungsten', 5, (21, 22), (22, 23), (22, 22), (25, 22)); c.pts('tungsten', 2, (21, 25), (22, 25), (25, 25), (26, 25))
    c.h_(20, 27, 29, 'tungsten', 1); c.h_(20, 27, 30, 'tungsten', 4); c.pts('bronze', 5, (21, 28), (26, 28)); c.v_(35, 21, 25, 'tungsten', 5); c.v_(36, 21, 25, 'tungsten', 2)
    # sleeves: pauldron and vambrace
    _panel(c, 44, 16, 4, 4, 5, ((1, 1),)); _panel(c, 48, 16, 4, 4, 2)
    for x0, i in ((40, 4), (44, 4), (48, 3), (52, 3)):
        _panel(c, x0, 20, 4, 3, i + 1); _panel(c, x0, 23, 4, 4, i); c.px(x0 + 1, 21, 'bronze', 5); c.px(x0 + 2, 24, 'tungsten', 6 if i == 4 else 5)
    # boots: cuff, shaft, toe cap, sole
    for x0, i in ((0, 4), (4, 4), (8, 3), (12, 3)):
        _panel(c, x0, 26, 4, 2, i + 1); _panel(c, x0, 28, 4, 4, i); c.h_(x0, x0 + 3, 31, 'tungsten', 1)
    c.h_(4, 7, 29, 'tungsten', 6); c.pts('bronze', 5, (1, 27), (5, 27), (9, 27), (13, 27))
    _panel(c, 8, 16, 4, 4, 1)
    return c


def armour_legs():
    c = C(64, 32)
    # leggings: thigh plate, knee cop, shin; belt with bronze buckle
    _panel(c, 4, 16, 4, 4, 3)
    for x0, i in ((0, 4), (4, 4), (8, 3), (12, 3)):
        _panel(c, x0, 20, 4, 5, i); _panel(c, x0, 25, 4, 4, i); c.px(x0 + 1, 21, 'tungsten', 6 if i == 4 else 5)
    c.rect(4, 24, 7, 25, 'tungsten', 5); c.h_(4, 7, 24, 'tungsten', 6); c.h_(4, 7, 26, 'tungsten', 1); c.pts('bronze', 5, (4, 25), (7, 25), (1, 24), (13, 24))
    for x0, w, i in ((16, 4, 3), (20, 8, 4), (28, 4, 3), (32, 8, 3)):
        _panel(c, x0, 27, w, 5, i); c.h_(x0, x0 + w - 1, 28, 'tungsten', 1)
    for x in range(17, 40, 3): c.px(x, 27, 'bronze', 5)
    c.art(23, 27, ['66', '53', '42'], 'bronze')
    return c


ARMOUR = {'humanoid/tungsten': armour_outer, 'humanoid_leggings/tungsten': armour_legs}
