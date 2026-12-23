"""Palette ramps and a small indexed pixel-art canvas.

Every pixel is stored as (ramp, shade) so that outlines, bevels and "lit" variants always stay on the
material's own hue-shifted ramp.  Shades run 0 (darkest, cool) .. 6 (lightest, warm).
"""
import math
from PIL import Image


def _ramp(s):
    return [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for h in s.split()]


R = {
    # structural metals
    'tuff':   _ramp('2b2e33 41463f 585d50 6f7463 878b75 a3a58a c6c4a3'),
    'tin':    _ramp('38405c 566483 7a8caa 9db1c8 c0d2df dcebee f8fdf6'),
    'bronze': _ramp('38191c 5a2d1d 824a20 a86a27 ca8a35 e8b052 fbdc8e'),
    'copper': _ramp('4d2230 74352f 97493a b8604a d67a59 ee9a74 ffc79c'),
    'steel':  _ramp('151725 23283a 343c50 49556a 647287 8a9aaa bccace'),
    'iron':   _ramp('2f2f3a 50505a 77777d 9c9c9d bebebb dcdcd6 fafaf2'),
    'gold':   _ramp('5a2c14 8f4d12 c17a16 e6a823 f8cf3f ffe975 fffbc6'),
    # organic / misc
    'wood':   _ramp('1c1015 301c1a 472c1f 5f3f26 79552f 95703e b59058'),
    'rawiron':_ramp('4a2f2a 6f4a3a 966a50 b98a6c d8ae90 edcdb2 fff0de'),
    'wet':    _ramp('18171d 292522 3e3529 554834 6e5f42 8a7a55 aca077'),
    'canvas': _ramp('645a5c 8b7f76 b0a48f cbc1a8 dfd8c0 eee9d5 fbf9ea'),
    'granite':_ramp('41292d 603d3b 7c524a 95685a ab7f6c c09a84 d8b9a0'),
    'brick':  _ramp('2c1a20 47262a 663433 82453a 9b5845 b37057 cd9074'),
    'rubber': _ramp('0f0f16 191a22 24262d 30333a 40444a 565a5e 74787a'),
    'coal':   _ramp('0b0a12 16151f 23222d 33323d 484752 64636c 8d8c92'),
    'flour':  _ramp('7d6a5a a8967c cbbb9c e2d6ba f0e8d2 faf5e6 ffffff'),
    'dough':  _ramp('6b4528 96683a bf9152 dab274 eccd96 f7e3b8 fff6dc'),
    'void':   _ramp('08080e 0f1018 171923 20232f 2b2f3c 393e4b 4a505c'),
    # accents
    'red':    _ramp('3a0d1c 5f1420 8b1d22 b72e27 d94c35 f07a52 ffb487'),
    'teal':   _ramp('0e2a3a 14434f 1b6167 26837f 3fa796 72cbae b4ecce'),
    'blue':   _ramp('141b4a 1f3378 2b55a6 3a80cd 55afe8 8cdaf8 d8fbff'),
    'amber':  _ramp('6b1f12 a63a12 d9620f f58c1b ffb53a ffdc6e fff7c4'),
    'purple': _ramp('1d0f3a 34195c 532684 7a38ab a552cc cf7ee6 f4bcfa'),
    'green':  _ramp('142a1e 1f4526 2f662f 4a8a3b 74ad4e a3cc6a d3ea9a'),
    'yellow': _ramp('4a2f16 7d541a b3821c dcaa24 f3c93a fbe068 fff4ae'),
    # natural stone tones (match vanilla values, drawn from scratch)
    'stone':  _ramp('4c4c50 5c5c5f 686868 747474 7f7f7f 8f8f8f a4a4a4'),
    'deep':   _ramp('24242b 2f2f37 3d3d43 515151 646464 797979 8e8e8e'),
}


def rgba(p):
    if p is None:
        return (0, 0, 0, 0)
    if len(p) == 4:
        return p
    return R[p[0]][max(0, min(6, p[1]))] + (255,)


SETS = ['0123456', 'abcdefg', 'ABCDEFG', 'hijklmn', 'HIJKLMN']


class C:
    def __init__(s, w=16, h=None, fill=None):
        s.w, s.h = w, h or w
        s.p = [[fill] * s.w for _ in range(s.h)]

    def copy(s):
        n = C(s.w, s.h)
        n.p = [r[:] for r in s.p]
        return n

    # ---- primitives
    def px(s, x, y, r, i=None):
        if 0 <= x < s.w and 0 <= y < s.h:
            s.p[y][x] = r if i is None else (r, max(0, min(6, i)))

    def pts(s, r, i, *xy):
        for x, y in xy:
            s.px(x, y, r, i)

    def rect(s, x0, y0, x1, y1, r, i):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                s.px(x, y, r, i)

    def h_(s, x0, x1, y, r, i):
        s.rect(x0, y, x1, y, r, i)

    def v_(s, x, y0, y1, r, i):
        s.rect(x, y0, x, y1, r, i)

    def raised(s, x0, y0, x1, y1, r, i):
        """Plate standing out: lit top/left edge, shaded bottom/right edge."""
        s.rect(x0, y0, x1, y1, r, i)
        s.h_(x0, x1, y1, r, i - 2)
        s.v_(x1, y0, y1, r, i - 2)
        s.h_(x0, x1 - 1, y0, r, i + 2)
        s.v_(x0, y0, y1 - 1, r, i + 1)

    def sunk(s, x0, y0, x1, y1, r, i):
        """Recess: shadow under the top/left edge, light on the bottom/right lip."""
        s.rect(x0, y0, x1, y1, r, i)
        s.h_(x0, x1, y0, r, i - 1)
        s.v_(x0, y0, y1, r, i - 1)

    def window(s, x0, y0, x1, y1, r):
        """Dark opening with a bezel of metal r around it."""
        s.h_(x0 - 1, x1 + 1, y0 - 1, r, 1)
        s.v_(x0 - 1, y0 - 1, y1 + 1, r, 1)
        s.h_(x0 - 1, x1 + 1, y1 + 1, r, 5)
        s.v_(x1 + 1, y0, y1 + 1, r, 4)
        s.rect(x0, y0, x1, y1, 'void', 1)
        s.h_(x0, x1, y0, 'void', 0)

    def art(s, x, y, rows, *ramps):
        """ASCII pixel map. 0-6 -> 1st ramp, a-g -> 2nd, A-G -> 3rd, h-n -> 4th, H-N -> 5th; '_' clears."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in '. ':
                    continue
                if ch == '_':
                    s.px(x + i, y + j, None)
                    continue
                for k, st in enumerate(SETS):
                    if ch in st:
                        s.px(x + i, y + j, ramps[k], st.index(ch))
                        break
                else:
                    raise ValueError(ch)

    def ring(s, r0, r1, r, i, cx=None, cy=None, lit=1, metric='o'):
        """Annulus r0 < d <= r1. lit>0 convex shading, lit<0 concave, 0 flat. metric: o round, 8 octagon."""
        cx = (s.w - 1) / 2 if cx is None else cx
        cy = (s.h - 1) / 2 if cy is None else cy
        for y in range(s.h):
            for x in range(s.w):
                dx, dy = x - cx, y - cy
                d = math.hypot(dx, dy) if metric == 'o' else max(abs(dx), abs(dy), (abs(dx) + abs(dy)) * .7071)
                if r0 < d <= r1:
                    e = math.hypot(dx, dy) or 1
                    dot = -(dx + dy) / e / 1.4142 * lit
                    s.px(x, y, r, i + (1 if dot > .55 else -1 if dot < -.55 else 0))

    def poly(s, pts, r, i):
        n = len(pts)
        for y in range(s.h):
            for x in range(s.w):
                px, py, inside = x + .5, y + .5, False
                for k in range(n):
                    (x1, y1), (x2, y2) = pts[k], pts[(k + 1) % n]
                    if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
                        inside = not inside
                if inside:
                    s.px(x, y, r, i)

    def shade(s, x0, y0, x1, y1, d):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if 0 <= x < s.w and 0 <= y < s.h and s.p[y][x] and len(s.p[y][x]) == 2:
                    r, i = s.p[y][x]
                    s.px(x, y, r, i + d)

    def paste(s, o, x=0, y=0):
        for j in range(o.h):
            for i in range(o.w):
                if o.p[j][i] is not None:
                    s.px(x + i, y + j, o.p[j][i])

    def outline(s):
        """Vanilla-like item outline taken from the neighbouring material: shade 1 on lit sides, 0 in shadow."""
        src = [r[:] for r in s.p]

        def at(x, y):
            return src[y][x] if 0 <= x < s.w and 0 <= y < s.h else None
        for y in range(s.h):
            for x in range(s.w):
                if src[y][x] is not None:
                    continue
                # pixel below/right of us is the material => we are its lit (upper-left) outline
                lit = at(x, y + 1) or at(x + 1, y)
                dark = at(x, y - 1) or at(x - 1, y)
                n = dark or lit
                if n:
                    s.px(x, y, n[0], 0 if dark else 1)
        return s

    def relief(s, x, y, rows, r, i=4):
        """Stamp a '#' mask with automatic top-left lighting along its own edges ('0'-'6' = fixed shade)."""
        H = len(rows)
        def on(a, b): return 0 <= b < H and 0 <= a < len(rows[b]) and rows[b][a] not in '. o'
        for b, row in enumerate(rows):
            for a, ch in enumerate(row):
                if ch in '. o': continue
                if ch != '#':
                    s.px(x + a, y + b, r, int(ch)); continue
                def e(p, q):                # edge weight: full on the silhouette, half around 'o' holes
                    if on(p, q): return 0
                    return .5 if 0 <= q < H and 0 <= p < len(rows[q]) and rows[q][p] == 'o' else 1
                k = e(a - 1, b) + e(a, b - 1) - e(a + 1, b) - e(a, b + 1)
                s.px(x + a, y + b, r, i + int(max(-2, min(2, k * 1.01))))

    def rot90(s):
        n = C(s.h, s.w)
        n.p = [list(r) for r in zip(*s.p[::-1])]
        return n

    def flipx(s):
        n = s.copy()
        n.p = [r[::-1] for r in s.p]
        return n

    def img(s):
        im = Image.new('RGBA', (s.w, s.h))
        im.putdata([rgba(p) for r in s.p for p in r])
        return im
