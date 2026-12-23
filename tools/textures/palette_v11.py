"""Extra material ramps of version 1.1 (registered into lib.R; the 1.0 ramps stay untouched)."""
import casings
from lib import R, _ramp

R.update({
    # fluids
    'oil':     _ramp('07060d 0f0d19 1a1629 29213f 41346a 6f62a6 b5bfe6'),
    'refined': _ramp('1d0c0c 32150d 4c2311 6d3514 94501a c47a2b eeb158'),
    'diesel':  _ramp('6b300b 9c530e c97a14 e69f20 f6c03a fdda68 fff4b5'),
    'cola':    _ramp('16090d 2a1012 431b17 62301d 8b4a29 bc7440 ebb27c'),
    # energy / electronics
    'solar':   _ramp('080c26 0f1840 182a63 20418c 2a66b8 45a6e0 b4eefa'),
    'silver':  _ramp('3c4560 66738f 93a1b8 b9c5d3 d5dfe6 ebf2f4 ffffff'),
    'pcb':     _ramp('08231f 0e3a2c 145339 1e7046 35925a 67b97a b0e0a4'),
    # enamels
    'cream':   _ramp('6d5a58 9a8576 c4b096 ddcfb0 eee4ca f8f2e0 ffffff'),
    'ice':     _ramp('3d5178 6484ab 94b3d1 bcd5e6 d9eaf3 eef7fa ffffff'),
    'cyan':    _ramp('0b2c4a 12557a 1a87a9 34b7cf 72e0e6 b8f7f0 f4ffff'),
    # sweets and food
    'pink':    _ramp('541938 8a2b57 bb4678 e06b9a f498b9 fdc4d5 ffecef'),
    'syrup':   _ramp('43081f 751130 a81c3a d4364a ef6462 fc9a8c ffd8c8'),
    'choc':    _ramp('21100f 38201a 502e20 6d4230 8b5b41 ae7e5d d3a988'),
    'bread':   _ramp('55260f 813f16 ab6324 cd8b3a e4b159 f3d284 fdedbd'),
    'cheese':  _ramp('83420f b36a16 da951f f1b833 fad457 ffe88b fff7c6'),
    'caramel': _ramp('491a10 75300f a24f13 c97420 e79a39 f8c365 ffe8ac'),
    'orange':  _ramp('66200f 9b3b0e cd5b0e ee7f1e fca340 ffc777 ffeab8'),
    'berry':   _ramp('290b38 48134f 701f69 9c2f82 c74f9c e688ba f9c4de'),
    'lime':    _ramp('17301c 2a5220 467a22 6da52a 9acb3d c8e768 eefaae'),
    'beet':    _ramp('2f1418 4d1f1c 6c2f25 8b4531 a96143 c78561 e4b48e'),
    'bglass':  _ramp('4d6f9e 6f98c1 98bedb bcd9eb d8ebf6 effaff ffffff'),
    'white':   _ramp('5c6178 868ca0 b0b6c4 d3d8df e9ecef f7f8f7 ffffff'),
    # ground materials
    'burlap':  _ramp('412d23 64482f 87673f a68453 c0a16d d7bf8e ecdcb5'),
    'asphalt': _ramp('17181f 1f2028 272930 2e3037 373a40 43474c 565b5f'),
    'concrete':_ramp('55565f 6f7077 8a8b8d 9d9e9b aeaea8 c0bfb6 d6d4c8'),
    'soot':    _ramp('14121a 201c24 2c262d 3a3136 4a3e40 5c4d4b 75635c'),
    'glaze':   _ramp('15141d 1f1d28 292733 353340 484755 686a77 a5abb5'),
})

# 16 enamel colours: each ramp is mixed by hand (cool shadow, warm highlight, vanilla dye hue in the middle)
PAINT = {
    'white':      '6d7089 9b9fb4 c2c6d2 dde0e4 eef0ef fafaf6 ffffff',
    'orange':     '6a1f10 a03c0c cf5b0a ee7714 fb9331 ffb863 ffe0a6',
    'magenta':    '471248 742070 9d3595 bd4bb0 d56bc5 ea98d8 fbd0ee',
    'light_blue': '14365c 1c5f8c 2788b6 38acd6 62c8e5 9ae2ef d8f8f8',
    'yellow':     '75400d b07110 dba01b f5c62e fedb51 ffeb88 fff9cb',
    'lime':       '20431a 37691a 53911a 74b521 95cd3f bfe36f e8f8ae',
    'pink':       '6e2748 a24468 cf6787 eb86a0 f6a5b5 fdc6cb ffe9e4',
    'gray':       '1b1e29 292e39 373e47 465056 58646a 73807f 9ca79f',
    'light_gray': '464954 666974 838688 9c9d97 b0b0a7 c7c6b9 e2e0d0',
    'cyan':       '0c2c42 104d62 146f7e 1a9195 37acaa 6dcac0 b2e8d8',
    'purple':     '25103f 43195f 632584 8135a9 9c50c0 bc7fd6 dfb9ec',
    'blue':       '161540 21246a 2d348b 3b47a8 5264bf 788fd6 b0c6ec',
    'brown':      '2f1718 4c271d 683824 80502f 98683f b68a5a d6b689',
    'green':      '1c2a1a 2f421a 455a18 5c7519 779030 9bb04e c8d387',
    'red':        '430d1d 6d1622 911e22 b12e26 cb4a37 e47a5b f8b596',
    'black':      '0a0a11 12121a 1a1a22 24242c 32333b 4a4d56 747a80',
}
for _n, _v in PAINT.items():
    R['paint_' + _n] = _ramp(_v)

# casings that only exist since 1.1
casings.PANEL['tin'] = ['44444444', '44555444', '44444444', '44444444', '44444554', '44444444', '45444444', '44444444']
casings.PANEL['ice'] = ['44444444', '44444444', '45544444', '44444444', '44444444', '44444554', '44444444', '44444444']
casings.PANEL['cream'] = ['44444444', '44554444', '44444444', '44444444', '44444444', '44444544', '44444444', '44444444']
