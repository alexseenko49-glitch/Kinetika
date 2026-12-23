"""The four machine casings, ports and shared mechanical motifs."""
from lib import C

PANEL = {
    # 8x8 hand-placed surface wear for the inner panel (shades of the casing ramp)
    'tuff':   ['33333233', '34433333', '33333344', '23333333', '33344333', '33333332', '44333333', '33323343'],
    'copper': ['44443333', '44433333', '44333333', '43333334', '33333344', '33333444', '33334443', '33344433'],
    'bronze': ['33333333', '34444333', '33333333', '33333333', '33334443', '33333333', '34333333', '33333333'],
    'steel':  ['33333333', '33344444', '33333333', '22222222', '44444444', '33333333', '44333333', '33333333'],
    'purple': ['33333333', '33433333', '34443333', '33433323', '33333333', '33233343', '33333333', '33333333'],
}


def casing(r):
    c = C(16, fill=(r, 3))
    # 1px frame
    c.rect(0, 0, 15, 15, r, 1)
    c.h_(0, 15, 0, r, 2); c.v_(0, 0, 15, r, 2)
    c.pts(r, 1, (15, 0), (0, 15))
    # raised 2px border
    c.rect(1, 1, 14, 14, r, 4)
    c.h_(1, 14, 1, r, 5); c.v_(1, 1, 14, r, 5)
    c.h_(1, 14, 14, r, 2); c.v_(14, 1, 14, r, 2)
    c.h_(2, 13, 13, r, 3); c.v_(13, 2, 13, r, 3)
    # recessed panel 3..12
    c.rect(3, 3, 12, 12, r, 3)
    c.h_(3, 12, 3, r, 1); c.v_(3, 3, 12, r, 1)
    c.h_(4, 12, 12, r, 4); c.v_(12, 4, 12, r, 4)
    c.pts(r, 5, (12, 12))
    c.art(4, 4, PANEL[r], r)
    # material specific frame work
    if r == 'tuff':            # chiselled notches in the middle of each side
        for x in (7, 8):
            c.px(x, 1, r, 2); c.px(x, 2, r, 5); c.px(x, 13, r, 1); c.px(x, 14, r, 4)
            c.px(1, x, r, 2); c.px(2, x, r, 5); c.px(13, x, r, 1); c.px(14, x, r, 4)
    elif r == 'copper':        # mitred corners
        c.pts(r, 2, (3, 3), (12, 3), (3, 12))
        c.pts(r, 3, (5, 2), (10, 2), (2, 5), (2, 10)); c.pts(r, 2, (5, 13), (10, 13), (13, 5), (13, 10))
        c.pts(r, 6, (6, 1), (7, 1), (1, 6))
    elif r == 'bronze':        # raised L brackets on the corners
        for x in range(6, 10):
            c.px(x, 1, r, 3); c.px(x, 2, r, 3); c.px(x, 13, r, 2); c.px(x, 14, r, 1)
            c.px(1, x, r, 3); c.px(2, x, r, 3); c.px(13, x, r, 2); c.px(14, x, r, 1)
        for k in (5,):
            c.pts(r, 2, (k + 1, 1), (k + 1, 2), (1, k + 1), (2, k + 1), (k + 1, 13), (13, k + 1))
        c.pts(r, 6, (3, 1), (4, 1), (1, 3), (1, 4), (11, 1), (1, 11))
    elif r == 'steel':         # extra rivets on the long edges
        for a, b in ((7, 1), (1, 7), (7, 13), (13, 7)):
            c.px(a, b, r, 6)
            c.px(a + 1, b + 1, r, 1)
    # corner rivets
    hi = 6
    for x, y in ((1, 1), (13, 1), (1, 13), (13, 13)):
        c.px(x, y, r, hi); c.px(x + 1, y, r, 4); c.px(x, y + 1, r, 4); c.px(x + 1, y + 1, r, 1)
    return c


def plain(r, i=3):
    """Casing with a smooth panel, used as background for busy motifs."""
    c = casing(r)
    c.rect(4, 4, 11, 11, r, i)
    return c


BEARING = {'tuff': 'steel', 'copper': 'bronze', 'bronze': 'steel', 'steel': 'bronze'}


def port(r):
    c = casing(r)
    c.rect(4, 4, 11, 11, r, 3)
    b = BEARING[r]
    c.ring(3.6, 5.2, b, 4)                      # bearing race 10x10
    c.ring(3.0, 3.7, b, 2, lit=-1)              # inner lip
    c.pts(b, 6, (5, 4), (4, 5)); c.pts(b, 1, (11, 10), (10, 11), (9, 12), (12, 9))
    # 6x6 round hole
    c.rect(5, 5, 10, 10, 'void', 1)
    c.h_(5, 10, 5, 'void', 0); c.v_(5, 5, 10, 'void', 0)
    c.h_(6, 10, 10, 'void', 3); c.v_(10, 6, 10, 'void', 3)
    c.px(5, 5, b, 1); c.px(10, 5, b, 2); c.px(5, 10, b, 2); c.px(10, 10, b, 4)
    return c


def lamp(c, x, y, on, r='red'):
    """3x3 jewel lamp with dark bezel, lit or unlit."""
    c.rect(x - 1, y - 1, x + 3, y + 3, 'void', 2)
    c.pts('void', 4, (x + 3, y + 3), (x + 2, y + 3), (x + 1, y + 3), (x, y + 3), (x + 3, y), (x + 3, y + 1), (x + 3, y + 2))
    if on:
        c.art(x, y, ['565', '654', '443'], r)
    else:
        c.art(x, y, ['321', '211', '110'], r)


GEARS = {
    5: ['.6.5.', '65554', '.5.4.', '54433', '.4.3.'],
    7: ['...6...', '.66554.', '.6...4.', '55...43', '.5...3.', '.54433.', '...3...'],
    8: ['...65...', '.665544.', '.65..44.', '55....43', '54....33', '.54..33.', '.443332.', '...32...'],
    10: ['....66....', '.66.55.44.', '.66555544.', '..55..44..', '665....443', '555....433',
         '..54..33..', '.55444332.', '.44.33.22.', '....32....'],
}


def gear(c, x, y, r, size=7, dim=0):
    """Small relief gear with a dark axle hole."""
    g = GEARS[size]
    for j, row in enumerate(g):          # cast shadow first
        for i, ch in enumerate(row):
            if ch != '.' and c.w > x + i + 1 and c.h > y + j + 1 and c.p[y + j + 1][x + i + 1]:
                q = c.p[y + j + 1][x + i + 1]
                if len(q) == 2 and (j + 1 >= size or i + 1 >= size or g[j + 1][i + 1] == '.'):
                    c.px(x + i + 1, y + j + 1, q[0], max(1, q[1] - 1))
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            if ch != '.':
                c.px(x + i, y + j, r, int(ch) - dim)
