"""Version 1.1 item icons: fluids, electronics, drinks, food, doors."""
import math
import palette_v11                                       # noqa: F401  (registers the new ramps)
import decor_v11
from lib import C

B = {}


def item(f):
    B[f.__name__] = lambda: f().outline()
    return f


def raw(f):
    B[f.__name__] = f
    return f


# ------------------------------------------------------------------ buckets and cans
def bucket(fluid, shine, extra=()):
    c = C()
    # tapered steel pail, seen slightly from above; the fluid fills the mouth
    c.art(2, 2, ['...666555...',
                 '.6533333344.',
                 '653333333344',
                 '553333333343',
                 '455333333433',
                 '465444444332',
                 '465544443332',
                 '.4654444332.',
                 '.4654444332.',
                 '.4655444322.',
                 '..465443322.',
                 '..46544332..'], 'iron')
    F = ['..eeffee..', '.effeeeedd', 'eeeddeeedd', '.ddeedddc.', '..cddcc...']
    for j, row in enumerate(['..555555..', '.55666544.', '4565544443', '.44554433.', '..333332..']):
        for i, ch in enumerate(row):
            if ch != '.': c.px(3 + i, 3 + j - (0), fluid, int(ch) + shine)
    for r, i, x, y in extra: c.px(x, y, r, i)
    # a run over the lip
    c.pts(fluid, 4 + shine, (10, 7), (10, 8)); c.px(10, 9, fluid, 3 + shine); c.px(10, 10, fluid, 5 + shine)
    return c


@item
def crude_oil_bucket():
    return bucket('oil', -2, [('oil', 5, 6, 4), ('oil', 5, 7, 4), ('teal', 3, 8, 5), ('teal', 4, 9, 5), ('oil', 6, 5, 5), ('oil', 4, 6, 6)])


@item
def refined_oil_bucket():
    return bucket('refined', -1, [('refined', 6, 6, 4), ('refined', 5, 7, 4), ('refined', 5, 5, 5)])


@item
def diesel_bucket():
    return bucket('diesel', 0, [('diesel', 6, 6, 4), ('diesel', 6, 7, 4)])


def jerrycan():
    c = C()
    # pressed jerry can: triple handle on top, spout at the left shoulder, X embossing
    c.art(2, 1, ['....655554..',
                 '....5.43.4..',
                 '..665555544.',
                 '.65555555443',
                 '655555555443',
                 '653445544343',
                 '655344433443',
                 '655534355443',
                 '655533555443',
                 '655345345443',
                 '653455534343',
                 '654444444433',
                 '.4333333332.'], 'red')
    return c


@item
def canister():
    c = jerrycan()
    # open spout and the cap lying next to the can
    c.art(2, 1, ['.555', '.001'], 'steel'); c.px(3, 2, 'void', 0); c.px(4, 2, 'void', 0); c.px(3, 3, 'steel', 4); c.px(4, 3, 'steel', 3)
    t = C(); t.art(11, 12, ['.65.', '6543', '.32.'], 'steel'); t.outline(); c.paste(t)
    return c


@item
def diesel_canister():
    c = jerrycan()
    c.art(3, 1, ['65', '43'], 'steel'); c.px(3, 3, 'steel', 3); c.px(4, 3, 'steel', 2)
    # amber level window on the left edge and a big drop
    c.v_(3, 6, 11, 'void', 1); c.v_(4, 6, 11, 'void', 1)
    c.v_(3, 7, 11, 'diesel', 5); c.v_(4, 7, 11, 'diesel', 3); c.px(3, 7, 'diesel', 6); c.px(3, 6, 'steel', 2); c.px(4, 6, 'steel', 1)
    c.rect(6, 5, 12, 12, 'red', 4); c.v_(12, 4, 12, 'red', 3); c.v_(13, 4, 12, 'red', 2); c.h_(6, 12, 12, 'red', 3)
    t = C(); t.art(7, 5, ['..6.', '.65.', '.554', '6554', '5543', '.43.'], 'diesel'); t.px(7, 8, 'diesel', 6)
    for y in range(16):
        for x in range(16):
            if t.p[y][x] and c.p[y + 1][x + 1]: c.px(x + 1, y + 1, 'red', 1)
    c.paste(t)
    return c


@raw
def blueprint_guide():
    c = C()
    # unrolled sheet between two curls
    c.rect(2, 3, 13, 12, 'blue', 2)
    for y in range(3, 13):                               # drawing grid
        for x in range(2, 14):
            if x in (3, 12) or y in (4, 11): c.px(x, y, 'blue', 3)
    # upper and lower roll
    c.h_(1, 14, 1, 'blue', 5); c.h_(1, 14, 2, 'blue', 3); c.h_(2, 13, 3, 'blue', 1)
    c.h_(1, 14, 13, 'blue', 5); c.h_(1, 14, 14, 'blue', 3)
    c.pts('blue', 6, (3, 1), (4, 1), (5, 1), (3, 13), (4, 13))
    c.pts('white', 5, (1, 1), (14, 1), (1, 13), (14, 13)); c.pts('white', 2, (1, 2), (14, 2), (1, 14), (14, 14))
    # white gear drawing: eight teeth, round bore
    c.rect(4, 4, 11, 11, 'blue', 2)
    G = ['..6..6..',
         '.666666.',
         '66666665',
         '.66..65.',
         '.66..55.',
         '66665555',
         '.655555.',
         '..5..5..']
    c.art(4, 4, G, 'white')
    # dimension line
    c.v_(13, 5, 10, 'blue', 5); c.pts('blue', 6, (13, 5), (13, 10)); c.v_(2, 5, 10, 'blue', 1)
    return _dark_outline(c, 'blue')


def _dark_outline(c, r):
    c.outline()
    for y in range(16):
        for x in range(16):
            q = c.p[y][x]
            if q and q[0] == 'white' and q[1] < 2: c.px(x, y, r, q[1])
    return c


# ------------------------------------------------------------------ electronics and parts
@item
def silicon():
    c = C()
    # broken crystal: two leaning prisms with sharp facets and mirror-bright edges
    c.art(1, 1, ['........66....',
                 '.......65443..',
                 '......655443..',
                 '..66..655443..',
                 '.6554.6554433.',
                 '.655436554433.',
                 '65544365544332',
                 '65544325544332',
                 '65443325543322',
                 '55443325543322',
                 '.4433224433221',
                 '..332224433221',
                 '...3322333211.',
                 '....22.2221...'], 'steel')
    c.pts('blue', 5, (8, 5), (8, 6), (3, 7)); c.pts('blue', 4, (8, 7), (3, 8), (8, 8)); c.pts('blue', 6, (9, 2), (3, 5), (8, 4))
    return c


@item
def solar_cell():
    c = C()
    # square wafer with chamfered corners, two silver bus bars and fine fingers
    for y in range(2, 14):
        for x in range(2, 14):
            if min(x - 2, 13 - x) + min(y - 2, 13 - y) < 2: continue
            k = x + y
            i = 3 if y % 2 else 2
            if 11 <= k <= 14: i += 2
            elif k in (16, 17): i += 1
            c.px(x, y, 'solar', i)
    for x in (5, 10):
        c.v_(x, 2, 13, 'silver', 5); c.px(x, 13, 'silver', 3); c.pts('silver', 6, (x, 5), (x, 6))
    for x in range(4, 12):
        if x not in (5, 10): c.px(x, 2, 'solar', 5); c.px(x, 13, 'solar', 1)
    for y in range(4, 12): c.px(2, y, 'solar', 5); c.px(13, y, 'solar', 1)
    c.pts('solar', 6, (7, 4), (8, 4), (4, 7), (6, 6), (7, 6))
    # solder tabs
    for x in (5, 10): c.px(x, 14, 'silver', 3); c.px(x, 1, 'silver', 5)
    return c


@item
def circuit_board():
    c = C()
    c.art(1, 2, ['66555555555544'] + ['5' + '4' * 12 + '3'] * 10 + ['43333333333322'], 'pcb')
    c.rect(2, 3, 13, 12, 'pcb', 3)
    # central chip with silver legs
    c.rect(5, 5, 9, 9, 'coal', 2); c.h_(5, 9, 5, 'coal', 4); c.v_(5, 5, 9, 'coal', 3); c.px(6, 6, 'silver', 4); c.h_(6, 9, 9, 'coal', 1)
    for k in (5, 7, 9):
        c.px(4, k, 'silver', 5); c.px(10, k, 'silver', 3); c.px(k, 4, 'silver', 5); c.px(k, 10, 'silver', 3)
    # gold traces, resistor, pilot light
    c.pts('gold', 4, (3, 5), (2, 5), (3, 7), (3, 8), (3, 9), (3, 10), (11, 5), (12, 5), (12, 4), (11, 9), (12, 9), (12, 10), (12, 11), (7, 11), (6, 11), (5, 11), (5, 3), (4, 3), (3, 3))
    c.pts('gold', 5, (2, 11), (12, 3), (9, 3), (10, 3)); c.pts('gold', 6, (3, 3), (2, 12))
    c.h_(4, 10, 14, 'gold', 4); c.pts('pcb', 1, (5, 14), (7, 14), (9, 14)); c.h_(4, 10, 13, 'pcb', 2)
    c.pts('red', 4, (11, 7), (12, 7)); c.px(11, 7, 'red', 5); c.px(9, 11, 'cream', 4); c.px(10, 11, 'copper', 4); c.px(9, 12, 'pcb', 2)
    return c


@item
def copper_coil():
    c = C()
    # upright bobbin: steel flanges, close copper winding, one loose end
    c.art(2, 1, ['..66655544..',
                 '.6655111443.',
                 '655551115443',
                 '455555544433',
                 '.3344433322.'], 'steel')
    for k, y in enumerate(range(6, 11)):
        c.art(3, y, ['1656554432' if k % 2 == 0 else '1433332211'], 'copper')
    c.art(2, 11, ['655555544443', '544444443332', '.3333322222.'], 'steel')
    c.art(3, 6, ['2656654432', '2433332211', '2666554432', '2433332211', '2656554432'], 'copper')
    c.pts('bronze', 5, (7, 2), (8, 2)); c.pts('bronze', 3, (7, 3), (8, 3))
    c.pts('copper', 5, (13, 10), (14, 9)); c.px(14, 8, 'copper', 6)
    return c


@item
def fuel_injector():
    c = C()
    # diagonal: plug at the top right, bronze union nut, long nozzle, one drop of diesel
    c.art(1, 1, ['.........55...',
                 '........6554..',
                 '.......655443.',
                 '........544332',
                 '.........4332.',
                 '..........32..'], 'steel')
    c.art(1, 3, ['......65......',
                 '.....6554.....',
                 '....655543....',
                 '....5555443...',
                 '.....444332...',
                 '......4322....',
                 '.......22.....'], 'bronze')
    c.art(1, 6, ['...65...',
                 '..6554..',
                 '..5543..',
                 '.65432..',
                 '.543....',
                 '.42.....'], 'steel')
    c.art(10, 7, ['.65', '654', '43.'], 'red')
    c.pts('diesel', 6, (1, 13)); c.pts('diesel', 5, (2, 13), (1, 12)); c.pts('diesel', 4, (1, 14), (2, 14))
    return c


@item
def rubber():
    c = C()
    c.art(1, 3, ['.......555....',
                 '.....5544455..',
                 '...55444444455',
                 '.6544444444443',
                 '56654444444332',
                 '34566544443322',
                 '33344665433222',
                 '22333346322221',
                 '.1223334222211',
                 '...12233221...',
                 '.....122......'], 'rubber')
    # tread stripes and soft shine
    for x, y in ((8, 5), (9, 5), (10, 6), (11, 6), (5, 6), (6, 6), (7, 7), (8, 7)): c.px(x, y, 'rubber', 3)
    c.pts('rubber', 6, (4, 5), (5, 5), (6, 4)); c.pts('rubber', 5, (7, 5), (9, 6))
    return c


@item
def plastic():
    c = C()
    # milky sheet with loose granules in front
    c.art(1, 2, ['.......455....',
                 '.....4555554..',
                 '...45545555554',
                 '.4555455554544',
                 '65554555545442',
                 '16655555554421',
                 '.116655544421.',
                 '...116644211..',
                 '.....11421....',
                 '.......1......'], 'ice')
    c.pts('ice', 6, (6, 6), (7, 5), (8, 5), (9, 4), (7, 7), (8, 7), (5, 6))
    t = C()
    for x, y in ((1, 10), (4, 11), (8, 12), (12, 10), (10, 10)): t.art(x, y, ['65', '43'], 'white')
    t.outline(); c.paste(t)
    return c


# ------------------------------------------------------------------ drinks
def soda(liquid, label, cap, art=None, art_r=(), bubbles=()):
    """Tall crown-cap bottle."""
    c = C()
    c.art(4, 1, ['..6554..',
                 '..5343..'], cap)
    c.art(4, 3, ['...54...',
                 '...54...'], 'bglass')
    c.art(4, 5, ['..6543..',
                 '.654443.',
                 '.644443.',
                 '.644443.',
                 '.644443.',
                 '.644443.',
                 '.644443.',
                 '.644443.',
                 '.543332.'], liquid)
    c.pts('bglass', 6, (5, 6), (5, 7)); c.px(5, 12, 'bglass', 5); c.px(10, 7, 'bglass', 3); c.px(10, 12, 'bglass', 2)
    c.rect(5, 8, 10, 11, label, 4); c.v_(5, 8, 11, label, 5); c.v_(10, 8, 11, label, 2); c.h_(6, 9, 8, label, 5)
    if art: c.art(6, 8, art, *art_r)
    for x, y in bubbles: c.px(x, y, liquid, 6)
    return c


def juice(liquid, fruit, ramps):
    """Wide-shouldered juice bottle: glass neck, wooden stopper, paper tag with the fruit."""
    c = C()
    c.art(5, 1, ['.6543.', '.5432.'], 'wood')
    c.art(3, 3, ['...6555...',
                 '...5443...',
                 '..655443..',
                 '.65444443.',
                 '6544444433',
                 '6444444433',
                 '6444444433',
                 '6444444433',
                 '6444444432',
                 '5444444332',
                 '.43333332'], liquid)
    c.art(6, 3, ['6...'], 'bglass'); c.h_(6, 9, 3, 'bglass', 4); c.px(6, 3, 'bglass', 6); c.px(9, 3, 'bglass', 2); c.h_(6, 9, 4, 'bglass', 3); c.px(6, 4, 'bglass', 5); c.px(9, 4, 'bglass', 2)
    c.pts('bglass', 6, (4, 6), (3, 7), (3, 8)); c.pts('bglass', 4, (3, 9), (3, 11)); c.pts('bglass', 2, (12, 11), (12, 10), (11, 12))
    c.pts(liquid, 6, (5, 6)); c.pts(liquid, 5, (4, 7))
    c.art(5, 7, ['555555', '555555', '555555', '555555', '555555', '444443'], 'cream')
    c.v_(10, 7, 12, 'cream', 3)
    c.art(5, 7, fruit, *ramps)
    return c


@item
def carbonated_water():
    c = C()
    # classic round flask, clear water, rising bubbles
    c.art(6, 1, ['6554', '4332'], 'steel')
    c.art(3, 3, ['...5443...'], 'bglass')
    c.art(3, 4, ['....53....',
                 '...5343...',
                 '..533333..',
                 '.53333343.',
                 '5333333334',
                 '5333333333',
                 '5333333333',
                 '5333333332',
                 '.33333332.',
                 '..332222..'], 'blue')
    for y in range(4, 14):
        for x in range(16):
            q = c.p[y][x]
            if q and q[0] == 'blue': c.px(x, y, 'bglass', q[1] - 1 if y < 7 else q[1])
    c.rect(5, 8, 10, 12, 'blue', 4); c.pts('blue', 4, (4, 9), (4, 10), (4, 11), (11, 9), (11, 10), (11, 11)); c.h_(5, 10, 7, 'blue', 5)
    c.h_(6, 9, 13, 'blue', 3); c.v_(11, 9, 11, 'blue', 3)
    c.pts('white', 6, (6, 9), (9, 8), (7, 11), (10, 10), (8, 6), (5, 11), (7, 5)); c.pts('blue', 5, (6, 8), (9, 11), (8, 10))
    c.pts('bglass', 6, (4, 8), (3, 9), (3, 10), (5, 7))
    return c


@item
def sweet_soda():
    c = soda('cola', 'red', 'red', None, (), ((7, 7), (8, 12), (9, 6)))
    c.pts('cream', 6, (5, 10), (6, 10), (7, 9), (8, 9), (9, 9), (10, 8)); c.pts('red', 2, (7, 10), (8, 10), (9, 10))
    return c


@item
def berry_soda():
    c = soda('berry', 'cream', 'cyan', ['.b..', '45..', '3.45', '..34'], ('red', 'green'), ((7, 7), (9, 12), (8, 6), (6, 12)))
    c.pts('blue', 3, (8, 10)); c.pts('blue', 4, (9, 10)); c.pts('blue', 2, (8, 11), (9, 11))
    return c


@item
def honey_soda():
    c = soda('orange', 'yellow', 'bronze', None, (), ((7, 7), (8, 12), (9, 6), (6, 12)))
    c.art(6, 8, ['1661', '6116', '6116', '1661'], 'caramel')
    c.pts('caramel', 4, (7, 9), (8, 9), (7, 10), (8, 10))
    return c


@item
def energy_drink():
    c = C()
    # slim can: silver shoulders, black body, lime lightning
    c.art(4, 1, ['..6554..', '.655443.', '.544332.'], 'silver')
    c.art(4, 4, ['.433321.'] * 9, 'glaze')
    c.art(4, 13, ['.543321.'], 'silver')
    c.px(7, 1, 'steel', 2); c.px(8, 1, 'steel', 1)
    c.art(5, 4, ['...66.', '..66..', '.665..', '.66655', '..555.', '..55..', '.55...', '.4....'], 'lime')
    c.h_(5, 10, 12, 'lime', 3)
    return c


@item
def apple_juice():
    return juice('bread', ['...c..', '..bcd.', '.4444.', '.6544.', '.5443.', '..33..'], ('red', 'green'))


@item
def berry_juice():
    return juice('berry', ['...c..', '.45c..', '.3454.', '...343', '.45.3.', '.33...'], ('blue', 'green'))


@item
def melon_juice():
    return juice('red', ['......', 'c4444c', 'd4143c', 'dc34cd', '.dccd.', '......'], ('red', 'green'))


@item
def carrot_juice():
    return juice('orange', ['...d.e', '...ed.', '..54d.', '.543..', '.43...', '3.....'], ('orange', 'green'))


@item
def cocoa():
    c = C()
    # tall enamel mug, big handle, a marshmallow on the cocoa
    c.art(1, 3, ['.6655554.',
                 '6.......3',
                 '66.....43',
                 '666665543',
                 '655555543',
                 '655555543',
                 '655555543',
                 '655555543',
                 '655555543',
                 '655555442',
                 '.5554443.'], 'cream')
    c.art(2, 4, ['2333332', '3444443', '.45554.'], 'choc'); c.px(1, 5, 'cream', 6)
    c.art(10, 5, ['655.', '..54', '...4', '...3', '..43', '432.'], 'cream')
    c.art(6, 3, ['65', '54'], 'white'); c.px(3, 5, 'white', 5)
    c.h_(1, 9, 9, 'teal', 4); c.h_(1, 3, 9, 'teal', 5); c.pts('teal', 3, (8, 9), (9, 9))
    c.h_(1, 9, 10, 'teal', 3); c.h_(1, 3, 10, 'teal', 4); c.pts('teal', 2, (8, 10), (9, 10))
    return c


@item
def milkshake():
    c = C()
    # flared glass, whipped cream, cherry, striped straw
    c.art(3, 7, ['5555555544',
                 '.65555444.',
                 '.65555443.',
                 '..655544..',
                 '..655443..',
                 '..655443..'], 'pink')
    c.pts('bglass', 6, (4, 8), (4, 9), (5, 10)); c.pts('bglass', 5, (3, 7)); c.pts('bglass', 3, (12, 7), (11, 8), (11, 9), (10, 10))
    c.art(3, 13, ['..655543..', '.54444332.'], 'bglass')
    c.art(3, 4, ['..666554..', '.66655554.', '6665555544'], 'white')
    c.pts('white', 3, (6, 6), (9, 6), (8, 5)); c.pts('pink', 5, (5, 6), (10, 6))
    for x, y, r, i in ((12, 1, 'red', 5), (12, 2, 'white', 6), (11, 2, 'white', 6), (11, 3, 'red', 4), (11, 4, 'white', 5), (10, 4, 'white', 6), (10, 5, 'red', 4)): c.px(x, y, r, i)
    c.art(6, 2, ['65', '54', '43'], 'red'); c.px(7, 1, 'green', 3)
    return c


# ------------------------------------------------------------------ sweets
def block3d(x, y, r, top=6, left=4, right=3):
    """Isometric soft cube, 8 wide, crisp faces."""
    t = C()
    for j, row in enumerate(['...TT...', '.TTTTTT.', 'TTTTTTTT', 'LLTTTTRR', 'LLLLRRRR', 'LLLLRRRR', '.LLLRRR.', '...LR...']):
        for i, ch in enumerate(row):
            if ch != '.': t.px(x + i, y + j, r, {'T': top, 'L': left, 'R': right}[ch])
    t.pts(r, top - 1, (x + 5, y + 2), (x + 6, y + 2), (x + 4, y + 3), (x + 5, y + 3), (x + 5, y + 1))
    t.v_(x + 3, y + 5, y + 6, r, left + 1); t.px(x, y + 3, r, left + 1); t.px(x + 1, y + 4, r, left + 1) if left < 5 else None
    t.pts(r, right - 1, (x + 7, y + 4), (x + 7, y + 5), (x + 6, y + 6), (x + 4, y + 7))
    return t.outline()


@item
def gelatin():
    c = C()
    # one clear pale-gold cube: bright top and rims, light collecting in the lower corner
    G = ['.....66.....',
         '...665566...',
         '.6655555566.',
         '665555555566',
         '466655556663',
         '344666666332',
         '434446633323',
         '443444633222',
         '443344632222',
         '444344632223',
         '544445633234',
         '.4445563344.',
         '...45634....',
         '.....63.....']
    c.art(2, 1, G, 'cheese')
    c.pts('white', 6, (4, 4), (5, 3), (3, 7), (3, 8)); c.pts('white', 5, (8, 4))
    return c


@item
def jelly():
    c = C()
    # fluted red dome, flat top
    c.art(2, 3, ['...666655...',
                 '..66555544..',
                 '..54444433..',
                 '.6535453432.',
                 '.6535453432.',
                 '.6535453432.',
                 '655354534322',
                 '654354534322',
                 '543343433221'], 'syrup')
    c.pts('white', 6, (4, 5), (5, 4)); c.pts('syrup', 6, (4, 6), (3, 8))
    # plate
    c.h_(1, 14, 12, 'white', 5); c.h_(2, 5, 12, 'white', 6); c.h_(11, 14, 12, 'white', 3); c.h_(3, 12, 13, 'white', 3); c.h_(10, 12, 13, 'white', 2)
    c.pts('syrup', 2, (4, 12), (5, 12), (6, 12), (7, 12), (8, 12), (9, 12)); c.pts('syrup', 3, (3, 12), (10, 12))
    return c


@item
def caramel():
    c = C()
    for x, y in ((1, 6), (7, 6), (4, 1)):
        t = block3d(x, y, 'caramel', 5, 4, 2)
        t.pts('caramel', 6, (x + 1, y + 2), (x + 2, y + 1), (x + 2, y + 2))
        c.paste(t)
    return c


@item
def cocoa_powder():
    c = C()
    # heap in an enamel bowl
    c.art(2, 2, ['.....55.....', '....5544....', '..55454443..', '.5545444343.', '554544434332', '345443433322'], 'choc')
    c.pts('choc', 6, (6, 3), (5, 5), (8, 4)); c.pts('choc', 2, (9, 5), (7, 6), (11, 6), (4, 6))
    c.art(1, 7, ['65__________43',
                 '66666555554443',
                 '.655555544433.',
                 '.655555544433.',
                 '..5555444433..',
                 '...54443332...'], 'cream')
    c.art(3, 7, ['3454434332'], 'choc')
    c.h_(2, 13, 10, 'teal', 4); c.pts('teal', 5, (3, 10), (4, 10), (2, 10)); c.pts('teal', 3, (12, 10), (13, 10), (11, 10))
    return c


@item
def chocolate_bar():
    c = C()
    # tilted bar: bare squares upper right, wrapped lower left
    A = [(k, j) for k in range(8) for j in range(6)]
    c.art(1, 1, ['........55....',
                 '.......55444..',
                 '......5444554.',
                 '.....55454443.',
                 '....5445544332',
                 '....4554443322',
                 '.....444332221',
                 '......4322211.'], 'choc')
    # foil edge
    c.art(1, 5, ['...66.........',
                 '..6556........',
                 '...45566......',
                 '....45556.....',
                 '......4554....',
                 '........433...'], 'silver')
    c.art(1, 6, ['..5...........',
                 '.555..........',
                 '55555.........',
                 '4555555.......',
                 '.44555554.....',
                 '..344554443...',
                 '....344433....',
                 '......32......'], 'red')
    c.pts('gold', 4, (4, 9), (5, 9), (5, 10), (6, 10), (7, 11), (8, 11)); c.pts('gold', 5, (4, 8), (5, 8))
    return c


@item
def marshmallow():
    c = C()
    # soft cylinders: flat bright top, straight sides, pink blush
    def puff(x, y):
        t = C(); t.art(x, y, ['..6666..', '66666666', '36666663', '53333332', '55555443', '55555443', '55555443', '.444433.'], 'white')
        t.pts('pink', 6, (x + 5, y + 5), (x + 4, y + 6), (x + 5, y + 6), (x + 6, y + 5)); t.outline(); c.paste(t)
    puff(6, 1); puff(1, 6)
    return c


def cone(c):
    c.art(4, 8, ['65655454',
                 '.545343.',
                 '.654543.',
                 '..5434..',
                 '..6543..',
                 '...53...',
                 '...42...'], 'bread')
    return c


@item
def ice_cream():
    c = cone(C())
    # soft-serve swirl
    c.art(3, 1, ['.....65...',
                 '....665...',
                 '...66554..',
                 '..5445543.',
                 '..6666544.',
                 '.654455443',
                 '.666665543',
                 '6655555443'], 'cream')
    c.pts('cream', 3, (5, 4), (6, 4), (5, 6), (6, 6), (11, 6)); c.pts('caramel', 4, (8, 3), (9, 5), (6, 7), (5, 7), (10, 7)); c.px(9, 6, 'caramel', 3)
    return c


@item
def chocolate_ice_cream():
    c = cone(C())
    # two scoops with a wafer stick
    c.art(10, 1, ['..65', '.654', '654.', '54..'], 'bread')
    t = C(); t.art(5, 1, ['.5554.', '565543', '555443', '.4433.'], 'choc'); t.outline(); c.paste(t)
    c.art(3, 5, ['.55655544.', '5665555443', '5555554433', '4554443332', '.4..43..2.'], 'choc')
    c.pts('white', 5, (7, 2), (5, 6)); c.pts('red', 4, (8, 3), (10, 7)); c.pts('yellow', 4, (6, 3), (6, 7)); c.pts('cyan', 4, (8, 6))
    return c


@item
def berry_ice_cream():
    c = cone(C())
    # one big scoop, ripple of berry sauce, raspberry on top
    c.art(3, 3, ['...5665...', '..666555..', '.66655554.', '6665555544', '6555555443', '5555544433', '.5.544.33.', '...5......'], 'pink')
    c.pts('berry', 4, (4, 6), (5, 7), (6, 7), (7, 6), (8, 6), (9, 7), (10, 7), (11, 6)); c.pts('berry', 3, (7, 9), (8, 9)); c.pts('white', 6, (5, 5))
    t = C(); t.art(6, 1, ['.54.', '6543', '5432', '.32.'], 'berry'); t.pts('berry', 2, (7, 2), (8, 3), (6, 3)); t.outline(); c.paste(t)
    c.pts('green', 4, (7, 1), (9, 1)); c.px(8, 1, 'green', 3)
    return c


@item
def donut():
    c = C()
    c.art(1, 3, ['....555554....',
                 '..5555555544..',
                 '.555544444443.',
                 '55554....44443',
                 '5554......4433',
                 '5554......4433',
                 '55444....44333',
                 '.544444444433.',
                 '..4444433333..',
                 '....333332....'], 'bread')
    c.art(1, 2, ['....666655....',
                 '..6665555554..',
                 '.666555554444.',
                 '6655555555444'+'3',
                 '655544..444443',
                 '6554......4433',
                 '6554......4433',
                 '55555....44443',
                 '.5555544444433',
                 '..5.55544.43..',
                 '....5..4......'], 'pink')
    for r, i, pts in (('white', 6, ((4, 4), (10, 3), (2, 8), (12, 8))), ('cyan', 4, ((7, 3), (3, 6), (11, 10))), ('yellow', 4, ((5, 10), (12, 5), (3, 9))), ('red', 4, ((9, 5), (6, 4), (8, 10)))):
        c.pts(r, i, *pts)
    return c


@item
def croissant():
    c = C()
    # curved roll built from five overlapping segments
    c.art(1, 3, ['....5665......',
                 '..56655654....',
                 '.56553655654..',
                 '46553565536543',
                 '45535655365544',
                 '55325553365543',
                 '54423553355433',
                 '554.244.355433',
                 '4543.....35443',
                 '3443......3442',
                 '.332......332.'], 'bread')
    return c


@item
def pizza():
    c = C()
    # slice: crust on top, tip at the bottom, melted cheese
    c.art(1, 2, ['...55665554...',
                 '.555555544443.',
                 '65544444443332',
                 '44333333333322'], 'bread')
    c.art(1, 5, ['.545545545443.',
                 '.455455454543.',
                 '..5545545443..',
                 '..4554554543..',
                 '...55455443...',
                 '...4554544....',
                 '....554543....',
                 '....54543.....',
                 '.....543......',
                 '......4.......'], 'cheese')
    for x, y in ((4, 6), (9, 7), (6, 10)):
        c.art(x, y, ['.54.', '5443', '4432', '.32.'][:3] if y == 10 else ['.54.', '5443', '.32.'], 'red')
    c.pts('green', 4, (8, 6), (5, 9), (9, 10)); c.pts('green', 3, (9, 6), (10, 10)); c.pts('syrup', 3, (2, 5), (3, 5), (7, 5), (12, 5), (11, 5))
    return c


def bun_top(c, y):
    c.art(1, y, ['...56666554...',
                 '..5665555544..',
                 '.566555554443.',
                 '56655555544433',
                 '45555444443332'], 'bread')
    c.pts('flour', 5, (5, y + 2), (8, y + 1), (11, y + 2), (7, y + 3), (3, y + 3))


@item
def burger():
    c = C()
    bun_top(c, 1)
    c.art(1, 6, ['56455645564554'], 'green')
    c.art(1, 7, ['.5454454454454'], 'red')
    c.px(1, 7, 'green', 3); c.pts('green', 3, (4, 7), (9, 7), (14, 7))
    c.art(1, 8, ['55555555555544', '.5..555...54..'], 'cheese')
    c.art(1, 9, ['4.44...444..43', '33333333333332'], 'choc'); c.px(1, 9, 'choc', 4); c.px(3, 9, 'choc', 4)
    for x in range(1, 15):
        if c.p[9][x] is None: c.px(x, 9, 'choc', 4)
    c.art(1, 11, ['55555555544443', '4555554444433'+'2', '.443333333322.'], 'bread')
    return c


@item
def burger_bun():
    c = C()
    bun_top(c, 2)
    # cut faces, apart from each other
    c.art(1, 7, ['.544444444443.'], 'flour')
    t = C()
    t.art(1, 9, ['.665555555554.', '65555555544443', '55555544444333', '.443333333322.'], 'bread'); t.art(2, 9, ['655555555554'], 'flour'); c.paste(t)
    c.h_(2, 13, 8, 'bread', 1)
    return c


@item
def french_fries():
    c = C()
    # sticks of different length
    for k, (x, y) in enumerate(((3, 4), (5, 2), (7, 1), (9, 3), (11, 2), (4, 5), (8, 4), (10, 5), (6, 5))):
        t = C(); t.art(x, y, ['65', '54'] + ['54'] * (8 - y), 'cheese'); t.v_(x + 1, y + 1, 9, 'cheese', 3 if k < 5 else 4)
        for yy in range(y, 10):
            for xx in (x - 1, x + 2):
                if c.p[yy][xx] and c.p[yy][xx][0] == 'cheese': c.px(xx, yy, 'cheese', 1)
        c.paste(t)
    # red carton with a scooped front edge
    c.art(2, 7, ['65........43',
                 '655555554443',
                 '.5555555444.',
                 '.6555554443.',
                 '.5555554443.',
                 '..555554433.',
                 '..55555443..',
                 '..44444332..'], 'red')
    c.art(6, 10, ['.55.', '5665', '.55.'], 'gold')
    return c


@item
def pancakes():
    c = C()
    # stack of three, butter pat and running syrup
    for y in (10, 7, 4):
        t = C()
        t.art(1, y, ['..5566666555..', '56666655555554', '45555555544443', '.333333333332.'], 'bread')
        t.h_(2, 13, y + 3, 'bread', 2); t.pts('bread', 2, (1, y + 2), (14, y + 2)); t.pts('bread', 3, (2, y + 2), (13, y + 2))
        c.paste(t)
    c.art(3, 3, ['...444443.', '.445544444', '44444444433', '.334.44333.', '..3...3.33.', '..3...3..3.', '......2..3.', '.........3.', '.........2.'], 'caramel')
    t = C(); t.art(6, 1, ['.665.', '66554', '55443', '.433.'], 'cheese'); c.paste(t); c.pts('caramel', 2, (6, 5), (7, 5), (8, 5), (9, 5), (10, 4))
    c.h_(2, 13, 14, 'white', 4); c.pts('white', 5, (3, 14), (4, 14)); c.pts('white', 3, (12, 14), (13, 14))
    return c


@item
def waffle():
    c = C()
    # round waffle: raised lattice, sunken pockets
    c.ring(0, 7.0, 'bread', 4)
    for y in range(16):
        for x in range(16):
            if c.p[y][x]:
                u, v = (x - 2) % 4, (y - 2) % 4
                if math.hypot(x - 7.5, y - 7.5) < 6.0:
                    if u == 3 or v == 3: i = 5
                    elif u == 0 or v == 0: i = 2
                    else: i = 3
                    c.px(x, y, 'bread', i)
                else: c.px(x, y, 'bread', 5 if x + y < 13 else 4 if x + y < 18 else 3)
    c.pts('bread', 6, (5, 5), (5, 3), (3, 5), (5, 9), (9, 5), (9, 1), (1, 9))
    # butter pat with syrup in the pockets
    for x0, y0 in ((10, 6), (6, 10), (10, 10)): c.rect(x0, y0, x0 + 2, y0 + 2, 'caramel', 3); c.pts('caramel', 2, (x0, y0), (x0 + 1, y0), (x0 + 2, y0)); c.px(x0 + 1, y0 + 1, 'caramel', 5)
    t = C(); t.art(5, 5, ['6665', '6554', '6554', '5443'], 'cheese'); c.paste(t); c.h_(5, 9, 9, 'caramel', 2); c.v_(9, 6, 9, 'caramel', 2)
    return c


@item
def cheese():
    c = C()
    # wedge: bright top, deeper front with round holes
    c.art(1, 3, ['.........566..',
                 '......5666555.',
                 '...56665555554',
                 '.6666555555555',
                 '66555555555554',
                 '44444444444443',
                 '44444444444433',
                 '44444444444433',
                 '44444444444433',
                 '33333333333332'], 'cheese')
    c.h_(1, 14, 8, 'cheese', 5); c.pts('cheese', 6, (1, 8), (2, 8), (3, 8), (4, 8))
    c.art(3, 9, ['11.', '122', '.55'], 'cheese')
    c.art(8, 9, ['.11.', '1122', '1222', '.55.'], 'cheese')
    c.pts('cheese', 1, (13, 10), (6, 12)); c.pts('cheese', 2, (14, 10), (7, 12), (13, 11))
    c.pts('cheese', 2, (10, 5), (5, 6)); c.pts('cheese', 3, (11, 5), (6, 6))
    return c


@item
def lollipop():
    c = C()
    for k in range(6): c.px(9 + k - (1 if k == 5 else 0), 9 + k, 'white', 5) if k < 5 else None
    for k in range(5): c.px(10 + k, 9 + k, 'white', 3) if 10 + k < 15 else None
    # spiral candy
    for y in range(1, 12):
        for x in range(1, 12):
            dx, dy = x - 5.9, y - 5.9
            d = math.hypot(dx, dy)
            if d < 5.3:
                s = (math.atan2(dy, dx) / (2 * math.pi) + d / 3.6) % 1
                lit = -(dx + dy)
                if s < .5: c.px(x, y, 'red', 5 if lit > 3 else 4 if lit > -4 else 3)
                else: c.px(x, y, 'white', 6 if lit > 0 else 5 if lit > -4 else 3)
    return c


# ------------------------------------------------------------------ doors (small front views, like the vanilla icons)
def door_icon(r, trim):
    c = C()
    c.rect(4, 1, 11, 14, r, 4); c.h_(4, 11, 1, r, 6); c.v_(4, 1, 14, r, 5); c.v_(11, 2, 14, r, 2); c.h_(5, 11, 14, r, 2)
    for y in (3, 11): c.px(3, y, trim, 5); c.px(3, y + 1, trim, 2)
    c.px(10, 8, trim, 6); c.px(11, 8, trim, 4); c.px(10, 9, trim, 2)
    return c


def hollow(c, pts):
    for x, y in pts: c.px(x, y, None)


@raw
def steel_door():
    c = door_icon('steel', 'bronze').outline()
    for x0 in (5, 8):
        c.rect(x0, 3, x0 + 1, 6, 'steel', 1); hollow(c, [(x0, 3), (x0 + 1, 3), (x0, 4), (x0 + 1, 4), (x0, 6), (x0 + 1, 6)]); c.h_(x0, x0 + 1, 5, 'steel', 5)
        c.h_(x0, x0 + 1, 7, 'steel', 6)
    c.v_(7, 3, 6, 'steel', 5); c.v_(10, 3, 6, 'steel', 4)
    c.rect(5, 10, 10, 13, 'steel', 2); c.pts('steel', 5, (5, 10), (6, 10), (6, 11), (7, 11), (8, 12), (9, 12), (9, 13), (10, 13), (10, 10), (9, 10), (9, 11), (8, 11), (7, 12), (6, 12), (6, 13), (5, 13))
    return c


@raw
def bronze_door():
    c = door_icon('bronze', 'steel').outline()
    # round port-hole and two tall panels
    c.art(5, 2, ['.5554.', '5....3', '5....3', '4....3', '.4333.'], 'steel')
    hollow(c, [(x, y) for x in range(6, 10) for y in (3, 4, 5)])
    c.pts('steel', 2, (6, 3)); c.pts('steel', 4, (9, 5)); c.pts('steel', 3, (9, 3), (6, 5))
    for x0 in (5, 8): c.rect(x0, 10, x0 + 1, 13, 'bronze', 2); c.v_(x0 + 1, 10, 13, 'bronze', 3); c.h_(x0, x0 + 1, 13, 'bronze', 5)
    return c
