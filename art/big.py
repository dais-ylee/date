"""The big pieces: the stone arch with its shelves, the old tree, and the leaves."""
import math
from pix import sprite, Img

# ---------------------------------------------------------------- books on a shelf
def shelf_books(im, x, base, spec):
    """spec: a gap in pixels, or (width, height, colour, shade, band). Books stand with their feet on row `base`."""
    for b in spec:
        if isinstance(b, int): x += b; continue
        w, h, main, shade, band = b
        for i in range(w): im.vline(x + i, base - h + 1, base, shade if (i == w - 1 and w > 1) else main)
        if band:
            im.hline(x, x + w - 1, base - h + 3, band)
            if h >= 10: im.hline(x, x + w - 1, base - 2, band)
        x += w

LEANING = """
...cc
..ccb
..cb.
.ccb.
.cb..
ccb..
cb...
"""
PLANT = """
..E.D..
.EDED.E
E.DCDED
.EDCD..
..DCD..
.bcccb.
..bcb..
..bbb..
"""
VINE = """
.DE.
DEC.
.DC.
..CD
.DCE
.EC.
..C.
.DC.
DEC.
.DC.
..CD
..CE
..C.
.DC.
..D.
"""
VINE2 = """
.D.
DCE
.C.
ECD
.C.
.CD
DC.
.E.
"""

def arch(broken=False):
    W, H = 52, 68
    cx, cy = 25.5, 23.5
    im = Img(W, H)
    gone = lambda x, y: broken and y < 24 and 17 + (x % 3) < math.degrees(math.atan2(cy - y, x - cx)) < 84 - (y % 3)
    stone = lambda x, y: ((y < 24 and 14 <= math.hypot(x - cx, y - cy) < 24 and not gone(x, y))
                          or (24 <= y <= 61 and (2 <= x <= 11 or 40 <= x <= 49)) or (62 <= y <= 66 and (x <= 13 or x >= 38)))
    inner = lambda x, y: (y < 24 and math.hypot(x - cx, y - cy) < 14) or (24 <= y <= 66 and 12 <= x <= 39)

    # the shelves inside: dark back wall, planks, then the books
    for y in range(H):
        for x in range(W):
            if inner(x, y): im.put(x, y, 'L' if (y < 15 or x == 12) else 'M')
    def plank(y):
        for x in range(W):
            if inner(x, y): im.put(x, y, 'P'); im.put(x, y + 1, 'N')
            if inner(x, y + 2) and y + 2 < 63: im.put(x, y + 2, 'L')
    for y in (19, 33, 47, 61): plank(y)
    for y in range(63, 67): im.hline(12, 39, y, 'M' if y < 66 else 'L')
    im.hline(14, 37, 64, 'N')
    # top nook: two books lying flat, a little plant, three short books
    im.hline(16, 21, 15, 'j'); im.hline(16, 21, 16, 'W'); im.put(16, 16, 'i'); im.put(21, 16, 'i')
    im.hline(15, 22, 17, 'b'); im.hline(15, 22, 18, 'W'); im.put(15, 18, 'a'); im.put(22, 18, 'a')
    im.stamp(PLANT, 23, 11)
    shelf_books(im, 31, 18, [(2, 7, 'l', 'n', None), (2, 6, 'e', 'd', None), (2, 4, 'g', 'a', None)])
    shelf_books(im, 13, 32, [(3, 10, 'b', 'a', 'e'), (2, 8, 'j', 'i', None), (3, 11, 'l', 'n', 'm'), (2, 9, 'W', 'X', 'b'), (2, 7, 'd', 'N', None), 1,
                             (3, 10, 'i', 'A', 'k'), (2, 9, 'c', 'b', 'W'), (3, 11, 'n', 'L', 'o'), (2, 8, 'e', 'd', None), (3, 10, 'a', 'L', 'e')])
    shelf_books(im, 13, 46, [(2, 9, 'm', 'l', None), (3, 11, 'a', 'L', 'e'), (2, 8, 'k', 'j', None), (3, 10, 'd', 'N', 'W'), 6,
                             (3, 10, 'j', 'i', 'f'), (2, 7, 'g', 'a', None), (3, 11, 'l', 'n', 'm'), (2, 9, 'b', 'a', None)])
    im.stamp(LEANING, 23, 40)
    shelf_books(im, 13, 60, [(3, 11, 'n', 'L', 'o'), (3, 9, 'c', 'b', None), (2, 10, 'i', 'A', 'k'), (2, 8, 'W', 'X', 'a'), (3, 10, 'b', 'a', 'e'), (2, 7, 'm', 'l', None), 1,
                             (3, 10, 'e', 'd', 'a'), (2, 9, 'l', 'n', None), (3, 11, 'a', 'L', 'W'), (2, 8, 'j', 'i', None)])

    # the stones, with a few chips knocked out of the edges
    chips = {(2, 36), (2, 37), (3, 37), (49, 44), (49, 45), (48, 45), (49, 46), (2, 52), (11, 61), (40, 30), (2, 24), (49, 24), (49, 25),
             (0, 62), (51, 62), (51, 63), (13, 62), (16, 2), (15, 3), (16, 3), (36, 2), (8, 12), (7, 13), (44, 14), (45, 14), (45, 15)}
    st = Img(W, H)
    for y in range(H):
        for x in range(W):
            if stone(x, y) and (x, y) not in chips: st.put(x, y, 'U')
    for deg in (20, 40, 60, 80, 100, 120, 140, 160):                      # the joints between the arch stones
        a = math.radians(deg)
        for i in range(28, 49):
            x, y = round(cx + i / 2 * math.cos(a)), round(cy - i / 2 * math.sin(a))
            if st.get(x, y) == 'U': st.put(x, y, 'S')
    for y in (24, 32, 40, 48, 56):                                        # the courses of the pillars
        for x in list(range(2, 12)) + list(range(40, 50)):
            if st.get(x, y) == 'U': st.put(x, y, 'S')
    for x, y0, y1 in ((7, 25, 31), (6, 41, 47), (8, 57, 61), (45, 33, 39), (44, 49, 55), (46, 25, 31)): st.vline(x, y0, y1, 'S')
    st.hline(1, 12, 62, 'S'); st.hline(39, 50, 62, 'S')
    if broken:                                                            # a crack running down the right pillar
        st.path([(44, 26), (45, 29), (44, 31)], 'S')
    st.rim('R', inside='US')
    for y in range(H):                                                    # light from the upper left
        for x in range(W):
            if st.get(x, y) != 'U': continue
            up, dn, lf, rt = st.get(x, y - 1), st.get(x, y + 1), st.get(x - 1, y), st.get(x + 1, y)
            if up in 'RS': st.put(x, y, 'V')
            elif dn in 'RS' or rt in 'RS': st.put(x, y, 'T')
    for x, y in ((5, 28), (4, 35), (9, 44), (5, 51), (43, 28), (47, 36), (42, 44), (47, 52), (22, 5), (31, 6), (12, 9), (41, 11)):     # worn spots
        if st.get(x, y) == 'U': st.put(x, y, 'T'); st.put(x + 1, y, 'T') if st.get(x + 1, y) == 'U' else None
    for x in range(40, 50):                                               # the right pillar sits a little in shade
        for y in range(25, 62):
            if st.get(x, y) == 'V' and x > 44: st.put(x, y, 'U')
    im.stamp(st, 0, 0)
    for x in range(12, 40):                                               # the arch throws a shadow line onto the shelves
        for y in range(2, 26):
            if im.get(x, y) in 'ML' and st.get(x, y - 1) == 'R' and inner(x, y): im.put(x, y, 'L')

    # moss along the top, and ivy hanging down the left side
    for deg, depth in ((96, 1), (100, 2), (104, 2), (108, 3), (112, 2), (116, 3), (120, 4), (124, 3), (128, 2), (132, 3), (136, 4), (140, 3), (144, 2), (148, 2), (152, 1), (156, 2), (160, 1)):
        a = math.radians(deg)
        for k in range(depth + 1):
            x, y = round(cx + (23.4 - k) * math.cos(a)), round(cy - (23.4 - k) * math.sin(a))
            if st.get(x, y) != '.': im.put(x, y, 'B' if k == 0 else ('E' if k == 1 else 'D'))
    im.stamp(VINE, 3, 14); im.stamp(VINE2, 8, 22); im.stamp(VINE2, 0, 27)
    if not broken: im.stamp(VINE2, 44, 12)
    for x, y, c in ((4, 63, 'D'), (5, 63, 'E'), (3, 64, 'C'), (46, 63, 'D'), (47, 64, 'C'), (10, 62, 'D')): im.put(x, y, c)
    return im

sprite('arch', arch(), (26, 66))
sprite('arch_broken', arch(True), (26, 66))

# ---------------------------------------------------------------- the old tree
KNOT = """
..MMMM..
.MLLLLM.
MLLLLLLN
MLLLLLLN
.MLLLLN.
..MLLN..
...NN...
"""
GROOVES = [  # x, y, length, lean. Short broken strokes of bark, placed one by one.
    (36, 4, 8, 1), (41, 9, 6, -1), (47, 3, 9, 1), (53, 7, 7, -1), (58, 2, 8, 1), (62, 12, 6, 1),
    (34, 18, 6, -1), (39, 20, 9, 1), (45, 17, 6, 1), (50, 22, 8, -1), (56, 19, 9, 1), (61, 24, 7, -1),
    (36, 31, 7, 1), (42, 34, 5, -1), (53, 33, 8, 1), (58, 35, 6, -1), (62, 38, 7, 1),
    (34, 44, 8, -1), (39, 47, 7, 1), (44, 50, 9, -1), (50, 47, 6, 1), (55, 46, 9, 1), (60, 50, 7, -1),
    (33, 58, 7, -1), (38, 60, 8, -1), (47, 61, 6, 1), (52, 59, 8, 1), (58, 61, 7, 1), (63, 62, 6, 1),
]
def trunk():
    W, H = 96, 100
    left = [(30, 0), (31, 18), (32, 36), (31, 50), (28, 62), (23, 72), (15, 80), (6, 86), (1, 91)]
    bottom = [(2, 93), (10, 94), (18, 91), (24, 93), (28, 96), (34, 96), (39, 92), (44, 94), (50, 97), (56, 94), (60, 92), (66, 95), (72, 95), (78, 92), (86, 95), (92, 95), (94, 92)]
    right = [(86, 86), (76, 79), (70, 70), (66, 60), (64, 48), (63, 34), (64, 18), (66, 0)]
    im = Img(W, H); im.poly(left + bottom + right, 'O')
    creases = [[(31, 64), (27, 76), (20, 84), (14, 90), (12, 94)], [(40, 66), (39, 80), (37, 90), (36, 97)],     # the folds between the roots
               [(56, 66), (56, 80), (57, 90), (58, 95)], [(65, 64), (69, 76), (76, 84), (82, 90), (84, 96)]]
    def at(line, y):
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            if y0 <= y <= y1: return round(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
        return None
    for y in range(H):
        xs = [x for x in range(W) if im.g[y][x] != '.']
        if not xs: continue
        cuts = sorted(c for c in (at(l, y) for l in creases) if c is not None and xs[0] < c < xs[-1]) if y >= 64 else []
        runs, x0 = [], xs[0]
        for c in cuts: runs.append((x0, c - 1)); x0 = c + 1
        runs.append((x0, xs[-1])); wob = (y // 3 + y // 7) % 2
        for k, (a0, a1) in enumerate(runs):
            n = a1 - a0 + 1
            for i in range(n):
                dl, dr, u = i, n - 1 - i, i / max(1, n)
                n0 = xs[-1] - xs[0] + 1; gl, gr = a0 + i - xs[0], xs[-1] - a0 - i
                c = 'P' if gl < 2 else 'Q' if gl < 5 + wob else 'P' if gl < 9 + 2 * wob else 'M' if gr < 3 else 'N' if gr < 8 + wob else 'O'
                near = min([abs(a0 + i - q) for q in cuts] or [99])
                if cuts and near <= (y - 64) * 0.9:                      # the folds open out as the roots spread
                    ramp = 'QPPOON' if k < len(runs) - 1 else 'POONNM'
                    if k == 0: ramp = 'PQQPOO'
                    c = ramp[min(5, int(u * 6))]
                im.g[y][a0 + i] = c
        for c in cuts: im.g[y][c] = 'N' if y < 68 else 'M' if y < 74 else 'L'
    deeper = {'Q': 'P', 'P': 'O', 'O': 'N', 'N': 'M', 'M': 'L', 'L': 'L'}
    for x, y, n, lean in GROOVES:
        for i in range(n):
            xx = x + (lean if i >= n // 2 else 0)
            if im.get(xx, y + i) != '.':
                im.g[y + i][xx] = deeper[im.g[y + i][xx]]
                if i in (1, 2) and im.get(xx + 1, y + i) in 'ON': im.g[y + i][xx + 1] = 'P' if im.g[y + i][xx + 1] == 'O' else 'O'
    for x, y, n in ((22, 78, 5), (12, 86, 4), (31, 80, 6), (29, 88, 4), (46, 78, 6), (50, 86, 5), (45, 88, 4), (62, 78, 5), (66, 86, 5), (76, 84, 3), (84, 89, 3), (72, 80, 4)):   # bark on the roots
        for i in range(n):
            if im.get(x, y + i) not in '.L': im.g[y + i][x] = deeper[im.g[y + i][x]]
    im.stamp(KNOT, 43, 36)
    im.rim('L')
    for x, y, c in ((5, 85, 'E'), (6, 85, 'D'), (7, 84, 'E'), (8, 84, 'D'), (9, 85, 'C'), (14, 79, 'E'), (15, 79, 'D'), (16, 78, 'E'), (17, 78, 'D'), (18, 79, 'C'),
                    (79, 80, 'D'), (80, 81, 'C'), (81, 81, 'D'), (88, 87, 'C'), (89, 88, 'D'), (72, 72, 'D'), (73, 73, 'C'), (27, 64, 'D'), (28, 63, 'E'), (28, 65, 'C'), (29, 64, 'D')):
        if im.get(x, y) != '.': im.put(x, y, c)
    return im
sprite('trunk', trunk(), (48, 95))

# ---------------------------------------------------------------- leaves: little rounded tufts, stacked into clumps
TUFT_A = """
....DDDDD....
..DDEEEEEDD..
.DEEEFFEEEDD.
DEEFFEEEEDDDC
DEEFEEEEDDDCC
DEEEEEDDDDCCC
.DEEDDDDDCCC.
..DDDDCCCCC..
....CCCCC....
"""
TUFT_B = """
..DDDDD..
.DEEEEDD.
DEEFEEDDC
DEFEEDDCC
DEEEDDDCC
.DDDDCCC.
..CCCCC..
"""
TUFT_C = """
.DDDD.
DEEEDC
DEFEDC
DEEDCC
.DDCC.
"""
TONE = {'light': {}, 'mid': {'F': 'E', 'E': 'D', 'D': 'C', 'C': 'B'}, 'dark': {'F': 'C', 'E': 'C', 'D': 'B', 'C': 'B'}}
def clump(w, h, parts, rim='A'):
    im = Img(w + 2, h + 2)
    for st, x, y, tone in parts: im.stamp(st, x + 1, y + 1, TONE[tone])
    im.edge(rim)
    return im
BIG = [(TUFT_A, 12, 10, 'dark'), (TUFT_A, 26, 12, 'dark'), (TUFT_B, 2, 13, 'dark'), (TUFT_A, 18, 16, 'dark'),
       (TUFT_A, 4, 6, 'mid'), (TUFT_A, 24, 5, 'mid'), (TUFT_B, 33, 11, 'mid'), (TUFT_A, 14, 11, 'mid'),
       (TUFT_A, 14, 0, 'light'), (TUFT_B, 3, 4, 'light'), (TUFT_B, 27, 3, 'light'), (TUFT_C, 10, 10, 'light'), (TUFT_B, 21, 9, 'light'), (TUFT_C, 34, 9, 'light')]
MED = [(TUFT_A, 6, 8, 'dark'), (TUFT_B, 16, 10, 'dark'), (TUFT_B, 0, 9, 'mid'), (TUFT_A, 10, 5, 'mid'),
       (TUFT_A, 3, 0, 'light'), (TUFT_B, 15, 3, 'light'), (TUFT_C, 9, 8, 'light')]
SML = [(TUFT_B, 4, 5, 'dark'), (TUFT_B, 0, 2, 'mid'), (TUFT_B, 6, 0, 'light'), (TUFT_C, 2, 5, 'light')]
def shaded(parts, d):      # the same clump one step darker, for leaves further back
    step = {'light': 'mid', 'mid': 'dark', 'dark': 'dark'}
    return [(s, x, y, step[t]) for s, x, y, t in parts] if d else parts
sprite('leaves_big', clump(42, 26, BIG)); sprite('leaves_big_back', clump(42, 26, shaded(BIG, 1)))
sprite('leaves_med', clump(26, 18, MED)); sprite('leaves_med_back', clump(26, 18, shaded(MED, 1)))
sprite('leaves_sml', clump(16, 13, SML)); sprite('leaves_sml_back', clump(16, 13, shaded(SML, 1)))
sprite('bush', clump(26, 18, MED)); sprite('bush_sml', clump(16, 13, SML))

# ---------------------------------------------------------------- a young tree, and strings of flags
def small_tree():
    im = Img(32, 38)
    im.stamp("""
.LLLLL.
.LPONL.
.LPONL.
.LPONL.
.LPPNL.
.LPONL.
.LPONL.
.LPONL.
.LPPNL.
.LPONL.
.LPONL.
LLPONLL
LPPONNL
LLLLLLL
""", 12, 24)
    im.stamp(clump(30, 22, MED), 1, 3)
    return im
sprite('tree_small', small_tree(), (15, 37))
def garland(w, drop, sag):
    im = Img(w, drop + sag + 5); tones = 'bejhWc'
    for x in range(w):
        u = x / (w - 1); y = round(drop * u + sag * 4 * u * (1 - u))
        im.put(x, y, 'L')
        if x % 6 == 3:
            c = tones[(x // 6) % len(tones)]
            im.hline(x - 1, x + 1, y + 1, c); im.hline(x - 1, x + 1, y + 2, c); im.put(x, y + 3, c)
    return im
sprite('garland1', garland(52, 8, 5), (0, 0)); sprite('garland2', garland(52, 8, 5).flip(), (0, 0)); sprite('garland3', garland(40, 0, 6), (0, 0))
