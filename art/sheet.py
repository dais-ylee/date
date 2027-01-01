"""Shows sprites side by side, enlarged, so they can be looked at."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from pix import SPRITES, rgb
def contact(names, path, scale=6, bg='G', pad=3, cols=10):
    ims = [(n, SPRITES[n][0].image()) for n in names]
    rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    W = max(sum(im.width + pad for _, im in r) for r in rows) + pad; H = sum(max(im.height for _, im in r) + pad for r in rows) + pad
    out = Image.new('RGBA', (W, H), rgb(bg)); y = pad
    for r in rows:
        x = pad; h = max(im.height for _, im in r)
        for _, im in r: out.alpha_composite(im, (x, y + h - im.height)); x += im.width + pad
        y += h + pad
    out.resize((W * scale, H * scale), Image.NEAREST).convert('RGB').save(path)
    print(path, out.size)
if __name__ == '__main__':
    import props
    contact(list(SPRITES), 'out/props.png', 6, cols=12)
