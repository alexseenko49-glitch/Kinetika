"""Extra material ramps of version 1.2 and the ASCII picture helper used by its machines."""
import casings
import palette_v11                                       # noqa: F401  (registers its ramps)
from lib import C, R, _ramp

R.update({
    'aluminium': _ramp('434a5e 6b7489 98a1b2 c2c9d2 dfe4e9 f1f4f6 ffffff'),
    'tungsten':  _ramp('15111d 231d2d 342c40 493f56 645971 8d809d cdc1e3'),
    'bauxite':   _ramp('43191d 6c2a21 954225 b95b2d d27b43 e7a067 f8cda3'),
    'wool':      _ramp('6a6470 928c94 b9b4b4 d6d2cc e8e5dc f5f3ea ffffff'),
    'darkoak':   _ramp('150c10 23151a 352019 4a2e1f 5f3e28 785235 98704a'),
    'coffee':    _ramp('1a0d0d 2e1714 46241a 623523 855035 b07a55 dcb48a'),
    'tea':       _ramp('4a1409 7a2509 a8420f cf6a1c e89438 f7c06a ffe7b0'),
    'beetroot':  _ramp('2c0618 520a24 80112f a81c3a c93a4c e4727a f8b9b4'),
})
casings.PANEL['aluminium'] = ['33333333', '44444444', '33333333', '33333333', '44444433', '33333333', '33444444', '33333333']
casings.PANEL['tungsten'] = ['33333333', '34433333', '33333333', '33333343', '33333333', '43333333', '33333443', '33333333']


def spec(s):
    """'a bronze5 b wood3' -> {'a': ('bronze', 5), 'b': ('wood', 3)}"""
    t = s.split()
    return {k: (v[:-1], int(v[-1])) for k, v in zip(t[::2], t[1::2])}


BASE = {str(i): ('iron', i) for i in range(7)}
BASE.update({'.': ('void', 1), ',': ('void', 0)})


def pic(c, x, y, rows, pal=''):
    """ASCII picture with a free legend. Blank = leave as is; digits are iron shades; '.'/',' dark background."""
    m = dict(BASE); m.update(spec(pal) if isinstance(pal, str) else pal)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '_': c.px(x + i, y + j, None)
            elif ch != ' ': c.px(x + i, y + j, *m[ch])
    return c


def cas(r, i=None):
    """Any of the seven casings; the two new metals use the rivet pattern of the steel casing. i = smooth panel shade."""
    from blocks_v11 import remap
    if r in ('aluminium', 'tungsten'):
        c = remap(casings.casing('steel'), {'steel': r})
        c.art(4, 4, casings.PANEL[r], r)
    else:
        c = casings.casing(r)
    if i is not None: c.rect(4, 4, 11, 11, r, i)
    return c
