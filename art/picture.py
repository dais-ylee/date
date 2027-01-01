"""The drawing on the backs of the six pages: an evening under the old tree, set out for two."""
from pix import sprite, Img, SPRITES
import props, big

MOON = """
...YYYY..
..YYYfff.
.YYYf....
.YYf.....
.YYf.....
.YYYf....
..YYYfff.
...YYYY..
"""
CLOUD = """
......WWWW.......
...WWWWWWWWW.....
.WWWWWWWWWWWWWW..
WWWWhhWWWWWWhhWWW
.hhhhhhhhhhhhhh..
"""
CLOUD2 = """
...WWW....
.WWWWWWW..
WWWhhWWWWW
.hhhhhhh..
"""
TEAPOT = """
...ii....
..ikji...
iiijjjii.
i.ikjjjii
iiijjjji.
..ijjji..
...iii...
"""
CUP = """
aaaaa
aWWWa
.aaa.
"""
def picture():
    im = Img(64, 96)
    bands = [(0, 'n'), (14, 'o'), (26, 'g'), (36, 'h'), (45, 'f')]
    for y in range(58): im.hline(0, 63, y, [c for y0, c in bands if y >= y0][-1])
    im.stamp(MOON, 7, 4)
    for x, y, s in ((22, 5, 'spark2'), (3, 18, 'spark3'), (28, 15, 'spark3'), (19, 20, 'spark2'), (34, 4, 'spark3'), (12, 24, 'spark3'), (40, 9, 'spark2'), (26, 26, 'spark3')):
        im.stamp(SPRITES[s][0], x, y, {'f': 'Y', 'Y': 'Y'})
    im.stamp(CLOUD, 2, 31); im.stamp(CLOUD2, 24, 40)
    im.poly([(0, 58), (0, 51), (10, 47), (22, 50), (34, 53), (46, 48), (58, 51), (63, 49), (63, 58)], 'C')    # far hills
    for x in range(64):
        for y in range(44, 58):
            if im.g[y][x] == 'C' and im.g[y - 1][x] != 'C': im.g[y][x] = 'D'
    im.box(0, 58, 63, 95, 'G')
    for x in range(64):                                       # where the hills meet the meadow
        if x % 5 in (0, 1): im.put(x, 58, 'C')
        if x % 7 == 3: im.put(x, 59, 'H')
    # the tree, on the right
    trunk = Img(64, 96); trunk.poly([(43, 30), (54, 30), (55, 60), (58, 70), (62, 75), (36, 75), (40, 70), (42, 60)], 'O')
    for y in range(96):
        xs = [x for x in range(64) if trunk.g[y][x] == 'O']
        for i, x in enumerate(xs): trunk.g[y][x] = 'Q' if i < 2 else 'P' if i < 4 else 'N' if i >= len(xs) - 3 else 'O'
    for x, y0, y1 in ((47, 34, 44), (50, 40, 52), (46, 50, 60), (51, 58, 68), (48, 64, 72)): trunk.vline(x, y0, y1, 'N')
    trunk.rim('L'); im.stamp(trunk, 0, 0)
    im.stamp(SPRITES['heart_sml'][0], 47, 46)                 # a heart carved in the bark
    im.stamp(SPRITES['leaves_big_back'][0], 24, 2); im.stamp(SPRITES['leaves_big'][0], 30, 12); im.stamp(SPRITES['leaves_med'][0], 22, 22); im.stamp(SPRITES['leaves_sml'][0], 48, 30)
    im.stamp(SPRITES['lantern_hang'][0], 33, 32)
    for x, y in ((30, 56), (36, 58)): im.put(x, y, 'f')
    # the path up to it
    for n, x, y in ((2, 38, 80), (4, 50, 86), (3, 40, 90), (4, 34, 86)): im.stamp(SPRITES['stone%d' % n][0], x, y)
    # a blanket with tea for two
    for r in range(12):
        off = 6 - r // 2
        for x in range(24):
            im.put(2 + off + x, 66 + r, 'a' if (r in (0, 11) or x in (0, 23)) else ('b' if (x // 3 + r // 3) % 2 == 0 else 'W'))
    im.stamp(TEAPOT, 14, 64); im.stamp(CUP, 8, 72); im.stamp(CUP, 24, 73)
    im.stamp(SPRITES['books2'][0], 1, 56)
    for kind, x, y in (('daisy', 3, 84), ('tulip', 12, 86), ('daisy', 22, 84), ('poppy', 58, 84), ('daisy', 57, 66), ('tulip', 30, 64), ('poppy', 2, 64), ('daisy', 28, 88), ('tuft1', 44, 62), ('tuft2', 16, 90)):
        im.stamp(SPRITES[kind][0], x, y)
    im.stamp(SPRITES['heart'][0], 14, 50); im.stamp(SPRITES['heart_sml'][0], 24, 56)
    return im
PICTURE = picture()
