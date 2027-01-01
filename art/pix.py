"""Tiny pixel-drawing toolkit. Every sprite is a grid of palette letters; '.' is empty."""
from PIL import Image

PALETTE = {
    'K': '#2a1c22',                                                    # near-black, for character outlines
    'A': '#2d3a24', 'B': '#435429', 'C': '#5f7430', 'D': '#829a3a', 'E': '#a7b94c', 'F': '#cdd774',   # leaves
    'G': '#b9b45c', 'H': '#a39f4b', 'I': '#d0c978', 'J': '#8b8a43',    # sunlit grass: base, shade, light, shadow
    'L': '#3b2521', 'M': '#5b3a2a', 'N': '#7c5233', 'O': '#9e6e3e', 'P': '#c0904f', 'Q': '#dcb271',   # wood
    'R': '#4d433f', 'S': '#776a60', 'T': '#9f9182', 'U': '#c1b3a0', 'V': '#ddd2bb',                   # stone
    'W': '#f6edd6', 'X': '#e2d0a6', 'Y': '#fffaea',                    # paper
    'a': '#7e2f2e', 'b': '#b14a3a', 'c': '#d97b52',                    # reds
    'd': '#c98a2e', 'e': '#efbf4e', 'f': '#f9e38c',                    # golds
    'g': '#c96b7b', 'h': '#eea2a4',                                    # pinks
    'i': '#2c5f5a', 'j': '#4a9083', 'k': '#86c3aa',                    # teals
    'l': '#4f5a78', 'm': '#8490aa',                                    # slate
    'n': '#5b4468', 'o': '#8c6a96',                                    # plum
    'p': '#e8cf9f', 'q': '#d1ad77',                                    # the main character: pale tan, and its shade
}
def rgb(ch):
    h = PALETTE[ch].lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

class Img:
    def __init__(s, w, h, fill='.'):
        s.w, s.h = w, h; s.g = [[fill] * w for _ in range(h)]
    @staticmethod
    def of(text):
        rows = [r for r in text.strip('\n').split('\n')]
        w = max(len(r) for r in rows); im = Img(w, len(rows))
        for y, r in enumerate(rows):
            for x, c in enumerate(r):
                if c != ' ': im.g[y][x] = c
        return im
    def copy(s):
        im = Img(s.w, s.h); im.g = [r[:] for r in s.g]; return im
    def get(s, x, y): return s.g[y][x] if 0 <= x < s.w and 0 <= y < s.h else '.'
    def put(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h and c != ' ': s.g[y][x] = c
    def hline(s, x0, x1, y, c):
        for x in range(min(x0, x1), max(x0, x1) + 1): s.put(x, y, c)
    def vline(s, x, y0, y1, c):
        for y in range(min(y0, y1), max(y0, y1) + 1): s.put(x, y, c)
    def box(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1): s.hline(x0, x1, y, c)
    def line(s, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0); sx = 1 if x0 < x1 else -1; sy = 1 if y0 < y1 else -1; e = dx + dy
        while True:
            s.put(x0, y0, c)
            if x0 == x1 and y0 == y1: break
            e2 = 2 * e
            if e2 >= dy: e += dy; x0 += sx
            if e2 <= dx: e += dx; y0 += sy
    def path(s, pts, c):
        for (a, b), (p, q) in zip(pts, pts[1:]): s.line(a, b, p, q, c)
    def poly(s, pts, c):                     # filled polygon, by scanline
        for y in range(s.h):
            xs = []
            for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
                if (y0 <= y < y1) or (y1 <= y < y0): xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]): s.hline(round(a), round(b), y, c)
    def stamp(s, other, x, y, remap=None):
        o = other if isinstance(other, Img) else Img.of(other)
        for j in range(o.h):
            for i in range(o.w):
                c = o.g[j][i]
                if c != '.': s.put(x + i, y + j, (remap or {}).get(c, c))
    def edge(s, c, into='.', diag=False, only=None):      # paint an outline on the empty pixels that touch the shape
        hits = []
        nb = [(1, 0), (-1, 0), (0, 1), (0, -1)] + ([(1, 1), (-1, 1), (1, -1), (-1, -1)] if diag else [])
        for y in range(s.h):
            for x in range(s.w):
                if s.g[y][x] != into: continue
                for dx, dy in nb:
                    n = s.get(x + dx, y + dy)
                    if n not in (into, '.') or (into != '.' and n == '.' and False):
                        if only is None or only(x, y, dx, dy): hits.append((x, y)); break
        for x, y in hits: s.g[y][x] = c
    def rim(s, c, inside=None):               # recolour the shape's own outermost pixels
        hits = [(x, y) for y in range(s.h) for x in range(s.w) if s.g[y][x] != '.' and (inside is None or s.g[y][x] in inside)
                and any(s.get(x + dx, y + dy) == '.' for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
        for x, y in hits: s.g[y][x] = c
    def swap(s, mapping):
        for y in range(s.h):
            for x in range(s.w): s.g[y][x] = mapping.get(s.g[y][x], s.g[y][x])
    def flip(s):
        im = Img(s.w, s.h); im.g = [r[::-1] for r in s.g]; return im
    def crop(s, x0, y0, x1, y1):
        im = Img(x1 - x0, y1 - y0); im.g = [r[x0:x1] for r in s.g[y0:y1]]; return im
    def trim(s):
        ys = [y for y in range(s.h) if any(c != '.' for c in s.g[y])]; xs = [x for x in range(s.w) if any(s.g[y][x] != '.' for y in range(s.h))]
        return s.crop(min(xs), min(ys), max(xs) + 1, max(ys) + 1)
    def text(s): return '\n'.join(''.join(r) for r in s.g)
    def image(s):
        im = Image.new('RGBA', (s.w, s.h), (0, 0, 0, 0)); px = im.load()
        for y in range(s.h):
            for x in range(s.w):
                if s.g[y][x] != '.': px[x, y] = rgb(s.g[y][x])
        return im

SPRITES = {}          # name -> (Img, anchor x, anchor y). The anchor is the point that sits on the ground.
def sprite(name, img, anchor=None):
    img = img if isinstance(img, Img) else Img.of(img)
    SPRITES[name] = (img, anchor if anchor else (img.w // 2, img.h - 1))
    return img
