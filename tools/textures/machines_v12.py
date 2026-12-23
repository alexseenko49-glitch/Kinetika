"""Version 1.2 machines: front / front_on / side / top. Every front is a 10x10 picture behind a bezel."""
import math
from lib import C
from casings import gear
from blocks_v11 import enamel, rivet, porthole
from palette_v12 import cas, pic, spec

B = {}


def machine(name, metal, rows, pal, on='', rows_on=None):
    """on = legend entries that replace the unlit ones; rows_on = optional second picture."""
    def draw(lit):
        c = cas(metal, 3)
        c.window(3, 3, 12, 12, metal)
        p = spec(pal)
        if lit: p.update(spec(on))
        return pic(c, 3, 3, rows_on if lit and rows_on else rows, p)
    B[name + '_front'] = lambda: draw(False)
    B[name + '_front_on'] = lambda: draw(True)


def side(f):
    B[f.__name__[1:]] = f
    return f


# ------------------------------------------------------------------ fronts
machine('lathe', 'steel',
        ['TT......TT', 'Tt......tT', 'Tt,,,,,,tT', 'Ttaaaaaatt', 'Ttbbybbbtt', 'Ttccxccctt', 'Tt..Kk..tT', 'tt.xKkx.tt', '.x..Kk.x..', 'rRrrRrrRrr'],
        'T iron5 t iron3 a bronze6 b bronze4 c bronze2 y bronze4 x bronze2 K steel5 k steel3 r steel3 R steel5',
        'y amber6 x amber5 a amber6 b bronze5')
machine('polisher', 'aluminium',
        ['....65....', '....63....', '...6543...', '.pppppppq.', 'pPPpppppqq', '.qqqqqqqr.', 'gGwGGgggwg', 'gGGgggwggh', 'hggghggghh', 'hhhhhhhhhh'],
        'P red5 p red4 q red2 r red1 G blue4 g blue3 h blue1 w blue5',
        'P red6 p red5 q red3 G blue5 g blue4 h blue2 w white6')
machine('compactor', 'tungsten',
        ['JJ......JJ', 'Jjj....JJj', 'Jjjj..JJjj', 'SSjCCCCJSS', 'ssjCddeJss', 'ssjCddeJss', 'SSjeeeeJSS', 'Jjjj..JJjj', 'Jjj....JJj', 'jj......jj'],
        'J tungsten6 j tungsten4 S iron5 s iron3 C bauxite4 d bauxite3 e bauxite1',
        'C amber6 d amber4 e amber2')
machine('sifter', 'bronze',
        ['..gG..g...', '.gGgGGgGg.', 'FFFFFFFFFF', 'mnmnmnmnmn', 'n,n,n,n,n,', 'ffffffffff', '.x..y..x..', '...x..y..x', '.y..x..y..', 'hGghGhgGhg'],
        'g yellow3 G yellow5 F wood6 f wood3 m iron4 n iron2 x void2 y void2 h yellow2',
        'x yellow5 y yellow6 m iron6 n iron4 G yellow6 g yellow4 h yellow3')
machine('crystallizer', 'aluminium',
        ['cccccccccc', '|........|', '|...P....|', '|..pPq.W.|', '|..pPq.Ww|', '|P.pPqwWw|', '|PqpPqwWw|', '|PqpPqwWw|', '|PqpPqwWw|', 'dddddddddd'],
        'c silver3 | cyan1 P purple4 p purple3 q purple1 W silver4 w silver2 d steel2',
        'P purple6 p purple5 q purple3 W white6 w cyan4 | cyan4 . purple0 c cyan5')
machine('molding_press', 'steel',
        ['...6543...', '...6543...', 'TTTTTTTTTT', 'tttttttttt', 'gggggggggg', 'MMMMMMMMMM', 'MnnnMMnnnM', 'MbbcMMbbcM', 'MbccMMbccM', 'mmmmmmmmmm'],
        'T steel6 t steel3 g void0 M bronze5 m bronze2 n void0 b brick3 c brick2',
        'g amber3 n amber2 b amber5 c amber4')
machine('mechanical_loom', 'bronze',
        ['WWWWWWWWWW', 'wwwwwwwwww', 't.t.t.t.t.', 't.t.t.t.t.', 't.t.t.t.t.', 'SSHHHhSSSs', 'rrrrrrrrrr', 'rcCcrrcCcr', 'CCCCCCCCCC', 'qqqqqqqqqq'],
        'W wood6 w wood3 t canvas3 S iron4 s iron2 H wood5 h wood3 r red3 c cream3 C cream4 q red2',
        't cream6 H amber6 h amber4 r red4 c cream6 C cream6 q red3')
machine('painting_machine', 'aluminium',
        ['...6554...', '...6544...', '....53....', '...y..y...', '..y.yy.y..', 'RRRrrRRRrr', 'rrrrrrrrrr', 'YYYyyYYYyy', 'yyBBBbBBBb'.replace('y', 'z'), 'bbbbbbbbbb'],
        'y void2 R red3 r red2 Y yellow3 z yellow2 B blue2 b blue1'.replace('y void2', 'y void2'),
        'y yellow5 R red5 r red4 Y yellow5 z yellow4 B blue4 b blue3')
machine('assembler', 'tungsten',
        ['YYy.......', 'YYYy...L..', '.YYYy.....', '..YYYyyy..', '...YYYYYy.', '......YYy.', '.....6554.', '.....5..3.', 'gg4.sss.4g', 'GgKKKKKkGg'],
        'Y amber3 y amber1 L red1 s void1 g pcb3 G pcb5 K coal4 k coal2',
        'Y amber5 y amber3 L red5 s cyan6 g pcb4 G pcb6')
machine('fermenter', 'bronze',
        ['.wWWWWWw..'.replace('..', 'v.'), 'wWWWWWWwwv', 'hhhhhhhhHH', 'wbbabbabbv', 'wbabbbbbav', 'wbbbbabbbv', 'hhhhhhhhHH', 'wWWfeefwwv', 'wWWerkewwv'.replace('e', 'f'), '.wWffffwv.'],
        'W wood6 w wood5 v wood2 h iron5 H iron2 b lime0 a lime1 f cream4 e cream6 r red4 k coal2',
        'b lime3 a lime6 r green4')
machine('brewing_machine', 'copper',
        ['..Gg....v.', '.GGgh..v..', 'gggghh..v.', 'GGgggh.v..', 'GGggghKK..', 'GgggghhhT.', 'ggghhh..d.', '.ggh..CtdC', 'gggghhCCCC', 'xxxxxxxCCx'],
        'G gold5 g gold3 h gold1 T gold2 K red4 d void2 v void1 C cream4 t tea1 x bronze2',
        'd tea5 v white4 t tea4 G gold6 g gold4 C cream6')
machine('deep_fryer', 'steel',
        ['65........', '.665......', '...6555554', '..5f5f5f53', 'oo5F5F5F5o', 'OoF5F5F5Fo', 'oO5555555O', 'pppppppppp', '4333333332', 'zyzyyzyzyz'],
        'f cheese2 F cheese3 o caramel2 O caramel3 p caramel1 y coal1 z coal3',
        'f cheese5 F cheese6 o diesel4 O diesel6 p diesel2 y amber4 z amber6')
machine('cobble_generator', 'steel',
        ['WWw....lLL', 'wWW....LLl', 'WwW,,,,LlL', 'WWwCCcClLL', 'wWcCccCdLl', 'wwCccdcCdl', 'wccCdCCccd', 'cCcccCcdcC', 'dccdCccCcc', 'dddddddddd'],
        'W blue2 w blue1 L amber2 l amber1 C stone5 c stone3 d stone0',
        'W blue5 w blue3 L amber6 l amber4')
machine('milking_machine', 'aluminium',
        ['h........h', 'hh..DD..hh', '.hh.dd.hh.', '..hTTTTh..', '...6554...', '..665543..', '.65wW5433.', '.6wWWw433.'.replace('5', '5'), '.6wWWw433.', '.54443322.'],
        'h pink3 D iron3 d iron2 T silver3 w bglass1 W bglass2',
        'h pink5 D white6 d white5 w bglass4 W white6')
machine('shearing_machine', 'steel',
        ['.RRr......', 'R..r...TTT', '.RRrTTTTt.', '...yYtt...', '...Yytt...', '.RRrttttt.', 'R..r...ttu', 'wrrwwWWwww', 'WWwwWwwwWW', 'wwWWwwWWww'],
        'R red3 r red2 T iron4 t iron3 u iron2 y bronze4 Y bronze5 w wool2 W wool3',
        'R red5 r red4 T white6 t iron5 u iron4 Y amber6 y amber5 w wool4 W wool6')
machine('animal_feeder', 'bronze',
        ['.y..y..y..', 'yYy.Yy.Yy.', '.Yy.yY.yYy', 'yY..Yy.Yy.', '.gY.g.Yg..', '.g..g..g..', 'TTTTTTTTTT', 'TyYyYYyYyt', '.wwwwwwwu.', '..wu..wu..'],
        'y yellow2 Y yellow3 g green2 T wood6 t wood3 w wood4 u wood2',
        'y yellow4 Y yellow6 g green4')
machine('xp_collector', 'tungsten',
        ['...TTTt...', '.TTccccTt.', '.TcccccCt.', 'TccgGGgcct', 'TcgGwGGgct', 'TcgGGGggct', 'Tccgggocct', '.TcccccCt.', '.TtcccCtt.', '...tttt...'],
        'T silver4 t silver2 c teal0 C teal1 g green2 G green3 w lime4 o green1',
        'c green1 C green2 g lime4 G lime5 w white6 o lime3 T lime5 t lime3')
machine('healing_station', 'aluminium',
        ['wwwRRRrwww', 'wwwRRRrwww', 'wRRRRRRRrw', 'wRRRRRRRrw', 'wrrRRRrrrw', 'wwwRRRrwww', 'vvvrrrrvvv', ',,,,,,,,,,', 'll,L,l,Lll', ',,l,,,l,,,'],
        'w cream4 v cream2 R red3 r red2 l teal2 L teal2',
        'w white5 R red5 r red4 l lime5 L lime6')
machine('music_box', 'bronze',
        ['....NNNN..', '....NNNN..', '....N..N..', '....N..N..', '.nNNN.NNN.'.replace('n', '.'), '.NNn..Nn..', 'DDDDDDDDDD', 'ddpddpddpd', 'dpddpdpddp', 'eeeeeeeeee'],
        'N cream2 n cream1 D gold5 d gold3 e gold1 p steel1',
        'N cyan5 n cyan3 p white6 D gold6')
machine('biofuel_generator', 'copper',
        ['......LLl.', '....LLLvl.', '...LLLvll.', '..LLLvlll.', '..LLvlll..', '..Lvlll...', '..v.......', '.ex.yy.xe.', 'exyyzzyyxe'.replace('e', 'x'), 'yyzzzzzzyy'],
        'L green4 l green3 v green1 e void1 x void1 y coal1 z coal3',
        'L lime5 l lime4 v green3 e amber1 x amber3 y amber4 z amber6')
machine('lightning_dynamo', 'tungsten',
        ['Tt555533Tt', 'Cc|..YY|Cc', 'cC|.YYy|cC', 'Cc|.YY.|Cc', 'cC|YYYY|cC', 'Cc|yyYY|Cc', 'cC|.YY.|cC', 'Cc|YYy.|Cc', 'cC|YY..|cC', 'Tt443322Tt'],
        'T tungsten6 t tungsten4 C copper4 c copper3 | bglass0 Y steel4 y steel3',
        'Y yellow6 y yellow5 | cyan3 . purple1')
machine('spring_accumulator', 'bronze',
        ['PSs.Ss.Ssp', 'P.Ss.Ss.Sp', 'P.Ss.Ss.Sp', 'Ps.Ss.Ss.p', 'Ps.Ss.Ss.p', 'PSs.Ss.Ssp', '4444444444', ',,,,,,,,,,', ',aabbccdd,', ',,,,,,,,,,'],
        'P wood6 p wood3 S iron6 s iron3 a red2 b void2 c void2 d void2',
        'S cyan5 s cyan3 a red4 b amber4 c yellow5 d lime5')


# ------------------------------------------------------------------ shared side and top motifs
def louvre(c, r, y0=5, n=3, x0=4, x1=11):
    for k in range(n):
        y = y0 + k * 2
        c.h_(x0, x1, y, 'void', 0); c.h_(x0, x1, y + 1, r, 6); c.px(x0, y, r, 1)


def pipes(c, r, xs, y0=3, y1=12):
    for x in xs:
        c.v_(x - 1, y0, y1, 'void', 1)
        for d, i in enumerate((5, 4, 2)): c.v_(x + d, y0, y1, r, i)
        for y in (y0 + 1, y1 - 2):
            c.h_(x - 1, x + 2, y, 'steel', 5); c.h_(x - 1, x + 2, y + 1, 'steel', 1)


def emblem(c, rows, pal, r='cream', trim=None):
    """Enamel plate with an 8x8 pictogram."""
    enamel(c, 3, 3, 12, 12, r, trim)
    return pic(c, 4, 4, rows, pal)


def hatch(c, r, rings=(5.6, 4.6)):
    c.ring(rings[1], rings[0], r, 4); c.ring(rings[1] - .7, rings[1], r, 1, lit=-1); c.ring(0, rings[1] - .7, 'void', 0, lit=0)


def pool(c, metal, liquid, base, rad=5.6):
    """Round vat opening with a liquid surface."""
    c.ring(rad - 1.3, rad, metal, 4); c.ring(rad - 2, rad - 1.3, metal, 1, lit=-1); c.ring(0, rad - 1.9, liquid, base, lit=-1)
    c.pts(liquid, base + 2, (6, 6), (7, 6), (6, 7), (9, 9)); c.pts(liquid, base + 1, (8, 6), (6, 8), (9, 8), (8, 9))


def hopper(c, r):
    """Square funnel, seen from above."""
    c.window(3, 3, 12, 12, r)
    for k, i in enumerate((3, 4, 5)):
        c.h_(3 + k, 12 - k, 3 + k, r, 2); c.v_(3 + k, 3 + k, 12 - k, r, 3); c.v_(12 - k, 3 + k, 12 - k, r, 4); c.h_(3 + k, 12 - k, 12 - k, r, 5)
    c.rect(6, 6, 9, 9, 'void', 0)
    c.pts(r, 1, (3, 3), (4, 4), (5, 5), (12, 3), (11, 4), (10, 5), (3, 12), (4, 11), (5, 10))


def corner_bolts(c, r):
    rivet(c, r, (3, 3), (11, 3), (3, 11), (11, 11))


# ------------------------------------------------------------------ sides and tops
@side
def _lathe_side():
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'steel')
    gear(c, 3, 3, 'bronze', 7); gear(c, 8, 7, 'steel', 5)
    c.px(6, 6, 'steel', 6)
    return c


@side
def _lathe_top():
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'steel')
    return pic(c, 3, 3, ['..........', 'TT......Tt', 'Taaaaaaatt', 'Tbbbbbbbtt', 'tt......tt', '....KKk...', 'RRRRKKkRRR', 'rrrrKkkrrr', '..........', 'RRRRRRRRRR'],
               'T iron5 t iron3 a bronze6 b bronze3 K red4 k red2 R steel5 r steel3')


@side
def _polisher_side():
    c = cas('aluminium', 3)
    return emblem(c, ['...66...', '...66...', '..6666..', '66655555', '66655555', '..5555..', '...55...', '...55...'], '6 cyan4 5 cyan2 . blue1', 'aluminium')


@side
def _polisher_top():
    c = cas('aluminium', 3)
    c.ring(0, 5.8, 'steel', 1, lit=0); c.ring(0, 5.2, 'red', 4); c.ring(2.8, 3.6, 'red', 3, lit=-1); c.ring(0, 1.8, 'iron', 5)
    c.px(8, 8, 'iron', 2); corner_bolts(c, 'steel')
    return c


@side
def _compactor_side():
    c = cas('tungsten', 3); c.window(3, 4, 12, 11, 'tungsten')
    # hydraulic ram
    for y, i in ((5, 6), (6, 5), (7, 5), (8, 4), (9, 3), (10, 2)): c.h_(3, 8, y, 'iron', i)
    c.v_(6, 5, 10, 'iron', 2); c.v_(7, 5, 10, 'iron', 6)
    c.rect(9, 4, 10, 11, 'tungsten', 4); c.v_(9, 4, 11, 'tungsten', 6); c.v_(11, 4, 11, 'tungsten', 2)
    for x in range(3, 13): c.px(x, 13, *(('yellow', 4) if x % 4 < 2 else ('coal', 1)))
    return c


@side
def _compactor_top():
    c = cas('tungsten', 3); hopper(c, 'tungsten')
    for x in range(3, 13): c.px(x, 2, *(('yellow', 4) if x % 4 < 2 else ('coal', 1))); c.px(x, 13, *(('yellow', 3) if x % 4 < 2 else ('coal', 1)))
    return c


@side
def _sifter_side():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'bronze')
    return pic(c, 3, 3, ['..........', 'WWWWWWWWWW', 'wwwwwwwwww', '.6.....6..', '..5...5...', '.4.....4..', '..5...5...', '.3.....3..', 'gGgGGgGGgg', 'hhhghhghhh'],
               'W wood6 w wood3 g yellow4 G yellow5 h yellow2')


@side
def _sifter_top():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'wood')
    for y in range(3, 13):
        for x in range(3, 13): c.px(x, y, *(('iron', 5 if (x + y) % 4 == 0 else 3) if (x + y) % 2 == 0 else ('void', 0)))
    for x, y in ((5, 5), (6, 6), (6, 5), (9, 8), (8, 9), (9, 9), (5, 10), (10, 4)): c.px(x, y, 'yellow', 5 if (x + y) % 2 else 3)
    return c


@side
def _crystallizer_side():
    c = cas('aluminium', 3); c.window(3, 3, 12, 12, 'aluminium')
    return pic(c, 3, 3, ['cccccccccc', '..........', '....P.....', '...PPq....', '...PpqP...', '.P.PpqPq..', '.PqPpqPq..', '.PqPpqPq..', 'mmmmmmmmmm', 'nnnnnnnnnn'],
               'c silver3 P purple5 p purple4 q purple2 m copper4 n copper2')


@side
def _crystallizer_top():
    c = cas('aluminium', 3)
    c.ring(4.6, 5.8, 'silver', 4); c.ring(0, 4.6, 'purple', 1, lit=0)
    pic(c, 4, 4, ['...PP...', '.P.PqP..', '.PqPqPq.', 'PPqpqpqP', '.qPPpqqq', '.PpqPq..', '..q.Pq..', '...qq...'], 'P purple6 p purple4 q purple3 . purple1')
    return c


@side
def _molding_press_side():
    c = cas('steel', 3)
    pipes(c, 'iron', (4, 10), 3, 9)
    c.rect(7, 4, 8, 9, 'steel', 2)
    c.h_(3, 12, 10, 'steel', 6); c.rect(3, 11, 12, 12, 'steel', 4); c.h_(3, 12, 12, 'steel', 2)
    pic(c, 4, 11, ['bbbccbbc'], 'b brick4 c brick2')
    return c


@side
def _molding_press_top():
    c = cas('steel', 3); c.raised(3, 3, 12, 12, 'steel', 4)
    c.ring(2.6, 3.7, 'iron', 4); c.ring(0, 2.6, 'iron', 5); c.ring(0, 1.0, 'steel', 1, lit=0); corner_bolts(c, 'bronze')
    return c


@side
def _mechanical_loom_side():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'bronze')
    # two yarn bobbins on wooden pegs
    for x0, r in ((3, 'red'), (8, 'cream')):
        pic(c, x0, 3, [' WWw ', ' wwx ', 'RRRrr', 'rrrqq', 'RRRrr', 'rrrqq', 'RRRrr', 'rrrqq', ' WWw ', ' wxx '],
            f'W wood6 w wood4 x wood2 R {r}5 r {r}4 q {r}2')
    return c


@side
def _mechanical_loom_top():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'wood')
    for x in range(3, 13):
        c.v_(x, 3, 12, *(('cream', 5) if x % 2 else ('void', 1)))
    for y, r in ((5, 'wood'), (10, 'wood')): c.h_(3, 12, y, r, 6); c.h_(3, 12, y + 1, r, 2)
    pic(c, 5, 7, ['RRRRRr', 'rrrrrq'], 'R red5 r red3 q red2')
    return c


@side
def _painting_machine_side():
    c = cas('aluminium', 3); c.window(3, 3, 12, 12, 'aluminium')
    # three paint cartridges
    for x0, r in ((3, 'red'), (7, 'yellow'), (10, 'blue')):
        w = 3
        for d, i in enumerate((5, 4, 2)): c.v_(x0 + d, 5, 11, r, i)
        c.px(x0, 5, r, 6); c.h_(x0, x0 + 2, 4, 'iron', 5); c.px(x0 + 1, 3, 'iron', 4); c.h_(x0, x0 + 2, 12, 'steel', 2)
    c.v_(6, 3, 12, 'void', 0)
    return c


@side
def _painting_machine_top():
    c = cas('aluminium', 3)
    c.ring(0, 5.6, 'steel', 1, lit=0)
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5
            d = math.hypot(dx, dy)
            if 1.6 < d < 5:
                a = (math.degrees(math.atan2(dy, dx)) + 270) % 360
                if a % 120 > 9: c.px(x, y, ('red', 'blue', 'yellow')[int(a // 120)], 5 if d > 4 and dx + dy < 0 else 4 if dx + dy < 3 else 3)
    c.ring(0, 1.7, 'iron', 5); c.px(8, 8, 'iron', 3)
    return c


@side
def _assembler_side():
    c = cas('tungsten', 3)
    return emblem(c, ['gGgggGgg', 'g4K4K4gG', 'GKKKKK5g', 'g4KkkK3g', 'gKKkkK5G', 'G4KKKK3g', 'gg4G4g4g', 'gGggggGg'], 'g pcb3 G gold4 K coal3 k coal1', 'tungsten')


@side
def _assembler_top():
    c = cas('tungsten', 3); c.raised(3, 3, 12, 12, 'tungsten', 4)
    c.ring(0, 4.6, 'tungsten', 1, lit=0); c.ring(0, 3.4, 'amber', 3); c.ring(0, 1.8, 'iron', 5)
    pic(c, 8, 8, ['Yy  ', 'yYy ', ' yYy', '  yy'], 'Y amber5 y amber3')
    return c


@side
def _fermenter_side():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'bronze')
    for x in range(3, 13):
        c.v_(x, 3, 12, 'wood', (5, 6, 5, 4, 2, 5, 4, 4, 3, 2)[x - 3])
    for y in (4, 10): c.h_(3, 12, y, 'iron', 5); c.h_(3, 12, y + 1, 'iron', 2)
    pic(c, 6, 6, [' 55 ', '5443', ' 32 '], '5 bronze6 4 bronze4 3 bronze3 2 bronze1')
    return c


@side
def _fermenter_top():
    c = cas('bronze', 3); pool(c, 'wood', 'lime', 2)
    c.pts('lime', 6, (5, 8), (9, 6)); c.pts('white', 5, (7, 9), (10, 8))
    return c


@side
def _brewing_machine_side():
    c = cas('copper', 3)
    return emblem(c, ['..s..s..', '.s..s...', '..s..s..', 'CCCCCCcc', 'CttttTc.'.replace('.', 'c'), 'CCCCCcwc', '.CCCccc.', 'dddddddd'],
                  '. cream4 s wool1 C red4 c red3 t tea2 T tea1 w cream4 d red1')


@side
def _brewing_machine_top():
    c = cas('copper', 3); pool(c, 'gold', 'tea', 2); corner_bolts(c, 'bronze')
    return c


@side
def _deep_fryer_side():
    c = cas('steel', 3); louvre(c, 'steel', 8, 2)
    c.rect(3, 3, 12, 6, 'steel', 4); c.h_(3, 12, 3, 'steel', 6); c.h_(3, 12, 6, 'steel', 2)
    pic(c, 4, 4, ['RrK66K..', 'rrK64K..'], 'R red5 r red3 K coal1 . steel4')
    return c


@side
def _deep_fryer_top():
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'iron')
    c.rect(3, 3, 12, 12, 'diesel', 3); c.h_(3, 12, 3, 'diesel', 1); c.v_(3, 3, 12, 'diesel', 1)
    for y in range(5, 11):
        for x in range(4, 11):
            if x in (4, 10) or y in (5, 10): c.px(x, y, 'iron', 6 if x == 4 or y == 5 else 3)
            elif (x + y) % 2 == 0: c.px(x, y, 'iron', 4)
    c.pts('cheese', 5, (6, 7), (7, 8), (8, 7), (6, 9)); c.pts('diesel', 6, (11, 5), (12, 9), (11, 11), (5, 12), (8, 4)); c.h_(11, 13, 7, 'iron', 5); c.h_(11, 13, 8, 'iron', 2)
    return c


@side
def _cobble_generator_side():
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'steel')
    return pic(c, 3, 3, ['dCCcdCCCcd', 'cCccdCccdd', 'cccddccddC', 'ddddCdddCC', 'CCcdCCcdcc', 'Cccdccccdc', 'dddCCcdddd', 'CcdCcccdCC', 'ccdccccdcc', 'dddddddddd'],
               'C stone5 c stone3 d stone1')


@side
def _cobble_generator_top():
    c = cas('steel', 3); c.window(3, 3, 6, 12, 'steel'); c.window(9, 3, 12, 12, 'steel')
    pic(c, 3, 3, ['wwww', 'wWww', 'WwwW', 'wwWw', 'wWWw', 'Wwww', 'wwWW', 'wWww', 'wwwW', 'vvvv'], 'W blue5 w blue3 v blue2')
    pic(c, 9, 3, ['llll', 'lLlo', 'oLLl', 'lloL', 'lLll', 'oloL', 'LLll', 'lloo', 'lLlL', 'oooo'], 'L amber6 l amber4 o amber2')
    return c


@side
def _milking_machine_side():
    c = cas('aluminium', 3)
    # cow hide enamel with a pink udder
    return emblem(c, ['KKwwwwKK', 'KKKwwwwK', '.KwwwwKK', 'wwwwKKww', 'wppppKww', 'pPppppww', '.p.pp.pw'.replace('.', 'w'), 'wq.qq.qw'.replace('.', 'w')],
                  'K coal2 w white5 . white4 p pink4 P pink5 q pink2')


@side
def _milking_machine_top():
    c = cas('aluminium', 3); pool(c, 'silver', 'white', 4)
    c.pts('white', 3, (9, 9), (8, 10), (10, 8))
    return c


@side
def _shearing_machine_side():
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'steel')
    # wool behind a wire window
    pic(c, 3, 3, ['wWWwwWWWww', 'WWwwWWwwvW', 'wwvWWwwvWW', 'vwWWwwvwWw', 'wWWwvwWWww', 'WWwvwWWwwv', 'wwvwWWwvwW', 'vwWWWwvwWW', 'wWWwwvwWWw', 'vvvvvvvvvv'], 'W wool6 w wool4 v wool2')
    for k in (5, 10): c.v_(k, 3, 12, 'steel', 4); c.h_(3, 12, k, 'steel', 4)
    for a in (5, 10):
        for b in (5, 10): c.px(a, b, 'steel', 6)
    return c


@side
def _shearing_machine_top():
    c = cas('steel', 3); c.window(3, 3, 12, 12, 'steel')
    return pic(c, 3, 3, ['..........', '66666666..', '3636363636', '3333333333', '..........', '..........', 'TTTTTTTTTT', '5353535353', '..55555555', '..........'], '3 iron2 5 iron4 T iron5')


@side
def _animal_feeder_side():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'bronze')
    # hay bale tied with red string
    for x in range(3, 13): c.v_(x, 3, 12, 'yellow', (4, 5, 3, 4, 2, 4, 5, 3, 4, 2)[x - 3])
    c.pts('yellow', 6, (4, 5), (9, 4), (7, 9), (11, 11)); c.pts('yellow', 1, (6, 6), (10, 8), (3, 11), (8, 12))
    for y in (5, 10): c.h_(3, 12, y, 'red', 4); c.h_(3, 12, y + 1, 'red', 1)
    return c


@side
def _animal_feeder_top():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'wood')
    pic(c, 3, 3, ['hhhhhhhhhh', 'hyYhyyYhyh', 'yYyyYhyYyy', 'hyhYyyYyhY', 'YyyyhYyyYy', 'yhYyYyhYyh', 'hYyhyyYyyY', 'yyYyYhyyYy', 'YhyYyyYhyh', 'hyyhyYyyYy'], 'h yellow1 y yellow3 Y yellow5')
    return c


@side
def _xp_collector_side():
    c = cas('tungsten', 3)
    # inscribed glyphs, faintly green
    c.rect(4, 4, 11, 11, 'tungsten', 2); c.h_(4, 11, 4, 'tungsten', 1)
    return pic(c, 4, 4, ['g.GG.g.g', 'g..g.GGG', 'GG.g...g', '........', '.GGg.G.g', '.g.g.gGg', '.g.G.g.g', '........'], 'g green3 G lime4 . tungsten1')


@side
def _xp_collector_top():
    c = cas('tungsten', 3); c.ring(4.4, 5.7, 'silver', 4); c.ring(0, 4.4, 'green', 1, lit=0); c.ring(0, 3.2, 'lime', 3); c.ring(0, 1.8, 'lime', 5, lit=0)
    c.px(6, 6, 'white', 6)
    return c


@side
def _healing_station_side():
    c = cas('aluminium', 3); enamel(c, 3, 3, 12, 12, 'white', None)
    c.h_(3, 12, 7, 'red', 4); c.h_(3, 12, 8, 'red', 3); c.ring(0, 2.9, 'white', 5, lit=0); c.ring(2.4, 3.2, 'red', 3, lit=0)
    return pic(c, 6, 6, [' RR ', 'RRRR', 'RRRR', ' RR '], 'R red4')


@side
def _healing_station_top():
    c = cas('aluminium', 3)
    return emblem(c, ['wwwRRwww', 'wwwRRwww', 'wwwRRwww', 'RRRRRRRR', 'rrrRRrrr', 'wwwRRwww', 'wwwRRwww', 'wwwrrwww'], 'w white5 R red4 r red3', 'white')


@side
def _music_box_side():
    c = cas('bronze', 3)
    # wooden sound board with a rosette
    c.rect(3, 3, 12, 12, 'wood', 5); c.h_(3, 12, 3, 'wood', 6); c.v_(3, 3, 12, 'wood', 6); c.h_(3, 12, 12, 'wood', 2); c.v_(12, 3, 12, 'wood', 2)
    for y in (5, 8, 10): c.h_(4, 11, y, 'wood', 4)
    c.ring(2.6, 3.7, 'bronze', 5); c.ring(0, 2.6, 'void', 0, lit=0); c.h_(6, 9, 7, 'gold', 5); c.h_(6, 9, 9, 'gold', 3)
    return c


@side
def _music_box_top():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'wood')
    pic(c, 3, 3, ['6666666666', '5454545454', '4343434343', '..........', 'DDDDDDDDDD', 'dpddpddpdd', 'ddpdpddddp', 'pdddddpdpd', 'eeeeeeeeee', '..........'], 'D gold6 d gold4 e gold2 p steel1')
    return c


@side
def _biofuel_generator_side():
    c = cas('copper', 3); pipes(c, 'green', (4, 10)); c.h_(7, 8, 7, 'bronze', 5); c.h_(7, 8, 8, 'bronze', 2)
    return c


@side
def _biofuel_generator_top():
    c = cas('copper', 3); hopper(c, 'copper')
    pic(c, 5, 5, [' Ll L ', 'lLLlLl', 'LlvLLl', 'lLLlvL', 'vlLLlv', ' lvl l'], 'L lime4 l green3 v green1')
    return c


@side
def _lightning_dynamo_side():
    c = cas('tungsten', 3); c.window(3, 3, 12, 12, 'tungsten')
    for y in range(3, 13):
        for x in range(3, 13):
            c.px(x, y, 'copper', ((5, 4, 2)[(y - 3) % 3]) - (1 if x > 9 else 0) + (1 if x in (4, 5) and (y - 3) % 3 == 0 else 0))
    for x in (3, 12): c.v_(x, 3, 12, 'tungsten', 5 if x == 3 else 2)
    return c


@side
def _lightning_dynamo_top():
    c = cas('tungsten', 3); c.ring(3.6, 5.7, 'copper', 4); c.ring(4.3, 4.9, 'copper', 2, lit=-1); c.ring(0, 3.6, 'purple', 1, lit=0); c.ring(0, 2.4, 'silver', 4)
    c.px(6, 6, 'white', 6); corner_bolts(c, 'tungsten')
    return c


@side
def _spring_accumulator_side():
    c = cas('bronze', 3); c.window(3, 3, 12, 12, 'bronze')
    for y in range(3, 13):
        s = (y - 3) % 3
        for x in range(4, 12): c.px(x, y, *(('iron', (6, 5, 5, 4, 4, 3, 3, 2)[x - 4] - (0 if s == 0 else 2)) if s < 2 else ('void', 0)))
    c.v_(3, 3, 12, 'wood', 5); c.v_(12, 3, 12, 'wood', 3)
    return c


@side
def _spring_accumulator_top():
    c = cas('bronze', 3); c.ring(4.6, 5.8, 'steel', 4); c.ring(0, 4.6, 'void', 1, lit=0)
    for a in range(0, 640, 8):
        t = math.radians(a); d = .8 + a / 640 * 3.4
        x, y = round(7.5 + math.cos(t) * d), round(7.5 + math.sin(t) * d)
        c.px(x, y, 'iron', 5 if x + y < 15 else 3)
    c.art(7, 7, ['65', '53'], 'bronze')
    return c
