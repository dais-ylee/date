"""The map: where every drawing sits."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import props, big, tokens
from pix import SPRITES, rgb
from PIL import Image

W, H = 384, 416
BOUNDS = (10, 132, 374, 404)
LECTERN, GRAMOPHONE, START, HER_START, MAILBOX = (192, 156), (316, 332), (192, 398), (218, 366), (236, 374)
PAGE_SPOTS = [(170, 366), (64, 246), (148, 138), (238, 138), (322, 248), (290, 340)]       # same order as the pages in content.js
WAYPOINTS = [(224, 300), (166, 256), (110, 190), (260, 196), (300, 280), (66, 328), (200, 210), (60, 272), (330, 204), (240, 360), (150, 346)]
GROUND, OBJ, TOP = 'g', 'o', 't'
FOOT = {'trunk': (-40, -14, 40, -1), 'lectern': (-9, -5, 9, 0), 'arch': (-26, -7, 26, 0), 'arch_broken': (-26, -7, 26, 0), 'books1': (-7, -3, 7, 0), 'books2': (-6, -3, 6, 0),
        'block1': (-7, -4, 7, 0), 'block2': (-5, -3, 5, 0), 'bush': (-11, -5, 11, 0), 'bush_sml': (-7, -4, 7, 0), 'stump': (-9, -5, 9, 0),
        'tea_table': (-10, -6, 10, 0), 'stool': (-3, -2, 3, 0), 'well': (-13, -9, 13, 0), 'mailbox': (-3, -2, 3, 0), 'map_table': (-12, -5, 12, 0), 'bench': (-13, -5, 13, 0),
        'pot1': (-4, -3, 4, 0), 'pot2': (-4, -3, 4, 0), 'lamp': (-2, -2, 2, 0), 'ladder': (-5, -2, 5, 0), 'crate': (-8, -4, 8, 0), 'basket': (-4, -2, 4, 0), 'sign': (-3, -2, 3, 0),
        'tree_small': (-3, -3, 3, 0), 'pond': (-18, -19, 18, -4), 'swing': (-7, -2, 7, 0)}
ROOMY = ('pond', 'blanket', 'bench', 'tea_table', 'well', 'map_table', 'crate', 'tree_small')        # scattered flowers and grass keep off these
M = []
def put(name, x, y, layer=OBJ, **extra): M.append(dict(s=name, x=x, y=y, l=layer, **extra))

put('trunk', 192, 122, shadow=[44, 7])
put('lectern', 192, 156, shadow=[11, 3])
put('arch', 100, 142, shadow=[27, 4]); put('arch_broken', 286, 142, shadow=[27, 4]); put('arch', 40, 226, shadow=[27, 4]); put('arch', 346, 230, shadow=[27, 4])
# leaves: three dark rows packed tight at the back, brighter clumps in front, small ones hanging at the edge
for y, x0 in ((26, 10), (42, 27), (56, 10)):
    for x in range(x0, W + 30, 34): put('leaves_big_back', x, y + (x // 34) % 2 * 2, TOP)
for x, y in ((60, 36), (130, 34), (196, 38), (262, 34), (330, 36), (96, 52), (164, 54), (230, 52), (298, 54), (24, 52), (366, 52)): put('leaves_big', x, y, TOP)
for x, y in ((40, 68), (118, 68), (152, 70), (200, 66), (240, 70), (272, 68), (350, 68), (80, 64), (312, 66)): put('leaves_med', x, y, TOP)
for x, y in ((76, 78), (136, 80), (180, 76), (222, 80), (256, 78), (306, 80), (14, 74), (372, 76), (104, 74), (286, 76)): put('leaves_sml', x, y, TOP)
for x, y in ((150, 100), (240, 106), (64, 98), (320, 98)): put('lantern_hang', x, y, TOP, light=1)
# the path, stone by stone, from the gap in the hedge up to the lectern
for n, x, y in ((1, 192, 172), (2, 204, 180), (3, 186, 186), (1, 198, 197), (4, 183, 201), (2, 189, 211), (3, 201, 218), (1, 188, 228), (2, 200, 238), (3, 185, 244), (1, 195, 255),
                (4, 206, 262), (2, 187, 266), (3, 198, 277), (1, 187, 289), (2, 200, 297), (3, 190, 307), (1, 199, 319), (2, 186, 328), (2, 174, 163), (3, 210, 165),
                (1, 191, 340), (2, 202, 349), (3, 187, 357), (1, 197, 369), (4, 207, 377), (2, 188, 381), (3, 198, 393), (1, 189, 405), (2, 201, 413), (4, 152, 378), (4, 176, 384)):
    put('stone%d' % n, x, y, GROUND)
# books, fallen stones, lanterns
put('books1', 136, 148, shadow=[8, 2]); put('books2', 68, 150, shadow=[6, 2]); put('openbook', 150, 178, GROUND); put('books2', 254, 152, shadow=[6, 2])
put('block1', 262, 166, shadow=[8, 2]); put('block2', 244, 158, shadow=[6, 2]); put('block2', 312, 170, shadow=[6, 2]); put('block1', 226, 150, shadow=[8, 2])
put('lantern', 226, 151, lift=9, light=1)
put('books1', 76, 234, shadow=[8, 2]); put('block2', 14, 252, shadow=[6, 2]); put('books2', 312, 238, shadow=[6, 2]); put('books1', 370, 246, shadow=[8, 2]); put('openbook', 88, 246, GROUND)
put('block1', 146, 374, shadow=[8, 2]); put('block2', 160, 384, shadow=[6, 2]); put('block2', 134, 386, shadow=[6, 2]); put('block1', 228, 388, shadow=[8, 2]); put('lantern', 228, 389, lift=9, light=1)
put('stump', 316, 332, shadow=[11, 3]); put('gramophone', 316, 333, lift=9)
put('books2', 296, 326, shadow=[6, 2])
# bushes: under the tree, and all along the edges, with a gap where the path comes in
for name, x, y in (('bush', 58, 128), ('bush_sml', 134, 118), ('bush', 362, 134), ('bush_sml', 246, 120), ('bush', 8, 170), ('bush_sml', 6, 198), ('bush', 10, 292), ('bush_sml', 6, 322),
                   ('bush', 12, 354), ('bush_sml', 6, 386), ('bush', 376, 172), ('bush_sml', 378, 202), ('bush', 374, 292), ('bush_sml', 378, 324), ('bush', 372, 358), ('bush_sml', 378, 390),
                   ('bush', 20, 414), ('bush', 52, 412), ('bush', 84, 414), ('bush', 116, 412), ('bush', 146, 414), ('bush', 240, 414), ('bush', 270, 412), ('bush', 302, 414), ('bush', 334, 412), ('bush', 366, 414)):
    put(name, x, y, shadow=[13, 3] if name == 'bush' else [8, 2])
for name, x, y in (('shroom', 150, 128), ('shroom2', 157, 131), ('shroom2', 238, 127), ('shroom', 74, 156), ('shroom2', 22, 240), ('shroom', 358, 244), ('shroom2', 300, 336), ('shroom2', 140, 392)): put(name, x, y)
# ---- things to sit at, look at and walk around
put('pond', 104, 322, GROUND); put('bench', 104, 294, shadow=[14, 3]); put('pot2', 84, 296, shadow=[5, 2]); put('pot1', 124, 296, shadow=[5, 2]); put('bird_red', 98, 295, lift=10)
put('tea_table', 128, 248, shadow=[12, 3]); put('stool', 110, 247, shadow=[4, 1]); put('stool', 146, 247, shadow=[4, 1])
put('map_table', 268, 240, shadow=[13, 3]); put('pot1', 288, 241, shadow=[5, 2]); put('books2', 250, 242, shadow=[6, 2])
put('well', 46, 376, shadow=[15, 4]); put('pot2', 68, 378, shadow=[5, 2]); put('bird_gold', 46, 377, lift=27)
put('tree_small', 32, 322, shadow=[8, 3]); put('tree_small', 356, 360, shadow=[8, 3])
put('swing', 330, 148, shadow=[8, 2])
put('ladder', 162, 126)
put('sign', 168, 402, shadow=[5, 2]); put('mailbox', *MAILBOX, shadow=[5, 2]); put('bird_blue', 168, 403, lift=12)
for x, y in ((172, 232), (214, 290), (172, 338)): put('lamp', x, y, shadow=[4, 1], light=1, lh=23)
put('blanket', 258, 314, GROUND); put('basket', 268, 307, shadow=[5, 2]); put('cushion', 248, 316); put('cushion2', 274, 320)
put('crate', 346, 320, shadow=[9, 2]); put('bird_blue', 262, 167, lift=9)
put('candle', 88, 237, light=1, lh=5); put('candle', 126, 151, light=1, lh=5); put('candle', 304, 329, light=1, lh=5)
for x, y in ((124, 144), (264, 146), (70, 232), (318, 236), (372, 238), (20, 160), (182, 128), (206, 128), (30, 402), (352, 404), (136, 300), (300, 250)): put('fern', x, y)
for name, x, y in (('shroom', 40, 326), ('shroom2', 26, 328), ('shroom2', 362, 364), ('shroom', 78, 300), ('shroom2', 280, 244), ('shroom', 338, 324)): put(name, x, y)
put('books1', 232, 318, shadow=[8, 2]); put('books2', 22, 300, shadow=[6, 2]); put('block2', 352, 276, shadow=[6, 2])
put('garland1', 92, 80, TOP); put('garland2', 240, 80, TOP); put('garland3', 172, 86, TOP)
# flowers: each starts as a bud and opens when the garden blooms
for kind, x, y in (('daisy', 120, 168), ('daisy', 128, 174), ('daisy', 114, 178), ('tulip', 84, 176), ('tulip', 76, 184), ('poppy', 92, 196), ('tulip', 160, 196), ('tulip', 152, 202), ('poppy', 132, 206),
                   ('daisy', 108, 214), ('daisy', 116, 222), ('poppy', 222, 184), ('poppy', 230, 190), ('daisy', 236, 178), ('daisy', 216, 200), ('daisy', 250, 208), ('daisy', 224, 216), ('tulip', 240, 226),
                   ('tulip', 66, 204), ('daisy', 62, 168), ('bell', 30, 262), ('bell', 84, 258), ('daisy', 96, 268), ('daisy', 104, 276), ('poppy', 70, 284), ('daisy', 300, 196), ('daisy', 308, 204),
                   ('tulip', 328, 190), ('poppy', 290, 222), ('bell', 356, 262), ('daisy', 340, 280), ('daisy', 348, 288), ('tulip', 300, 270), ('daisy', 60, 330), ('daisy', 68, 338), ('daisy', 52, 342),
                   ('tulip', 100, 316), ('poppy', 128, 330), ('poppy', 136, 338), ('bell', 90, 368), ('daisy', 110, 390), ('tulip', 50, 380), ('tulip', 236, 296), ('tulip', 284, 300), ('daisy', 236, 330),
                   ('daisy', 270, 370), ('daisy', 278, 378), ('poppy', 340, 372), ('poppy', 350, 364), ('daisy', 300, 392), ('tulip', 238, 392), ('daisy', 150, 262), ('daisy', 158, 270), ('poppy', 228, 262),
                   ('tulip', 170, 300), ('daisy', 214, 300), ('bell', 170, 146), ('bell', 214, 148)):
    put(kind, x, y, flower=1)
rnd = random.Random(11)
def clear(x, y, rx=9, ry=7):
    for m in M:
        if m['l'] == TOP: continue
        if abs(x - m['x']) <= rx and abs(y - m['y']) <= ry: return False
        if m['s'] in ROOMY:
            sp, (ax, ay) = SPRITES[m['s']]
            if m['x'] - ax - 4 <= x <= m['x'] - ax + sp.w + 4 and m['y'] - ay - 2 <= y <= m['y'] + 8: return False
    return True
for _ in range(400):                       # more flowers that only come up when the garden blooms
    x, y = rnd.randrange(14, W - 14), rnd.randrange(150, H - 14)
    if sum(1 for m in M if m.get('late')) < 56 and clear(x, y): put(rnd.choice(('daisy', 'daisy', 'tulip', 'poppy', 'bell')), x, y, flower=1, late=1)
for _ in range(400):
    x, y = rnd.randrange(12, W - 12), rnd.randrange(146, H - 10)
    if sum(1 for m in M if m['s'].startswith('tuft')) < 46 and clear(x, y): put('tuft%d' % rnd.choice((1, 2, 2, 3)), x, y)
for x, y in ((134, 188), (212, 208), (90, 222), (260, 250), (60, 300), (320, 300), (180, 350), (110, 350), (250, 380)): put('clover', x, y, GROUND)
for _ in range(900):                       # faint marks that give the grass its grain
    x, y = rnd.randrange(6, W - 6), rnd.randrange(84, H - 4)
    if sum(1 for m in M if m['s'].startswith('mark')) < 330 and clear(x, y, 8, 6): put('mark%d' % rnd.choice((1, 1, 2, 3)), x, y, GROUND)
BLOSSOMS = []                              # blossom on the tree and the bushes, for the bloom
for _ in range(120): BLOSSOMS.append(('blossom%d' % rnd.choice((1, 1, 2, 3)), rnd.randrange(4, W - 4), rnd.randrange(6, 74)))
for m in [m for m in M if m['s'].startswith('bush')]:
    for _ in range(3 if m['s'] == 'bush' else 2): BLOSSOMS.append(('blossom%d' % rnd.choice((1, 2)), m['x'] + rnd.randrange(-9, 10), m['y'] - rnd.randrange(5, 15)))

def blit(im, m, bloom=True):
    name = m['s'] + ('_bud' if (m.get('flower') and not bloom) else '')
    sp, (ax, ay) = SPRITES[name]
    im.alpha_composite(sp.image(), (m['x'] - ax, m['y'] - ay - m.get('lift', 0)))
def ground():
    im = Image.new('RGBA', (W, H), rgb('G')); px = im.load()
    def ell(cx, cy, rx, ry, ch):
        for y in range(int(cy - ry), int(cy + ry) + 1):
            for x in range(int(cx - rx), int(cx + rx) + 1):
                if 0 <= x < W and 0 <= y < H and ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1: px[x, y] = rgb(ch)
    for y in range(0, 140):                # the shade under the tree, with patches of sun falling through the leaves
        for x in range(W): px[x, y] = rgb('B') if y < 46 else rgb('H')
    for i, x in enumerate(range(-6, W + 12, 13)): ell(x, 137 + (i * 5) % 7, 9, 5 + i % 3, 'H')
    for cx, cy, rx, ry in ((150, 136, 5, 2), (238, 132, 6, 2), (126, 124, 4, 2), (262, 138, 5, 2), (176, 146, 3, 1), (74, 132, 5, 2), (318, 134, 5, 2), (210, 140, 4, 1), (228, 118, 3, 1),
                           (140, 108, 4, 2), (250, 104, 4, 2), (20, 120, 5, 2), (362, 118, 5, 2)): ell(cx, cy, rx, ry, 'G')
    for m in M:
        if m['l'] == GROUND: blit(im, m)
    for m in M:
        if m.get('light') and m['l'] == OBJ: ell(m['x'], m['y'], 11, 5, 'I')
        if m.get('shadow'): ell(m['x'], m['y'], m['shadow'][0], m['shadow'][1], 'J')
    return im
def top():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for m in M:
        if m['l'] == TOP: blit(im, m)
    return im
def full(bloom=True):
    im = ground()
    for m in sorted((m for m in M if m['l'] == OBJ and (bloom or not m.get('late'))), key=lambda m: m['y']): blit(im, m, bloom)
    im.alpha_composite(top())
    if bloom:
        for name, x, y in BLOSSOMS:
            sp, (ax, ay) = SPRITES[name]; im.alpha_composite(sp.image(), (x - ax, y - ay))
    return im
