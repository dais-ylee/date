"""Turns the drawings into the files the game loads."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import props, big, tokens, picture, scene
from pix import SPRITES, PALETTE
from PIL import Image

OUT = os.path.join(ROOT, 'assets'); LOOK = os.path.join(HERE, 'out'); os.makedirs(OUT + '/ui', exist_ok=True); os.makedirs(LOOK, exist_ok=True)
# one sheet holding every sprite
names = sorted(SPRITES, key=lambda n: (-SPRITES[n][0].h, n)); SW = 256; x = y = rowh = 0; atlas = {}
for n in names:
    im, (ax, ay) = SPRITES[n]
    if x + im.w + 1 > SW: x = 0; y += rowh + 1; rowh = 0
    atlas[n] = [x, y, im.w, im.h, ax, ay]; x += im.w + 1; rowh = max(rowh, im.h)
sheet = Image.new('RGBA', (SW, y + rowh + 1), (0, 0, 0, 0))
for n in names: sheet.alpha_composite(SPRITES[n][0].image(), tuple(atlas[n][:2]))
sheet.save(OUT + '/sprites.png')
scene.ground().save(OUT + '/ground.png'); scene.top().save(OUT + '/top.png')
picture.PICTURE.image().save(OUT + '/puzzle.png')
for n in SPRITES:
    if n.startswith('ui_'): SPRITES[n][0].image().save(f'{OUT}/ui/{n[3:]}.png')
for n in ('heart', 'page'): SPRITES[n][0].image().save(f'{OUT}/ui/{n}_small.png')
M = scene.M
objects = [[m['s'], m['x'], m['y'], m.get('lift', 0)] for m in M if m['l'] == scene.OBJ and not m.get('flower')]
flowers = [[m['s'], m['x'], m['y'], 1 if m.get('late') else 0] for m in M if m.get('flower')]
solids = [[m['x'] + scene.FOOT[m['s']][0], m['y'] + scene.FOOT[m['s']][1], m['x'] + scene.FOOT[m['s']][2], m['y'] + scene.FOOT[m['s']][3]] for m in M if m['s'] in scene.FOOT and m['l'] != scene.TOP]
lights = [[m['x'], m['y'] - m.get('lift', 0) - m.get('lh', 4)] for m in M if m.get('light')]
data = dict(WORLD=dict(w=scene.W, h=scene.H, bounds=scene.BOUNDS, lectern=scene.LECTERN, gramophone=scene.GRAMOPHONE, start=scene.START, herStart=scene.HER_START, mailbox=scene.MAILBOX),
            PAGE_SPOTS=scene.PAGE_SPOTS, WAYPOINTS=scene.WAYPOINTS, ATLAS=atlas, OBJECTS=objects, FLOWERS=flowers, BLOSSOMS=scene.BLOSSOMS, SOLIDS=solids, LIGHTS=lights, PALETTE=PALETTE)
with open(os.path.join(ROOT, 'js', 'data.js'), 'w') as f:
    f.write('// Made by art/build.py from the drawings and the map. Do not edit by hand.\n')
    for k, v in data.items(): f.write(f'export const {k} = {json.dumps(v, separators=(",", ":"))};\n')
for bloom in (False, True):
    im = scene.full(bloom); im.resize((im.width * 2, im.height * 2), Image.NEAREST).convert('RGB').save(os.path.join(LOOK, 'map_%s.png' % ('bloom' if bloom else 'buds')))
pz = picture.PICTURE.image(); pz.resize((pz.width * 6, pz.height * 6), Image.NEAREST).save(os.path.join(LOOK, 'puzzle_big.png'))
print('sheet', sheet.size, 'sprites', len(names), 'objects', len(objects), 'flowers', len(flowers), 'solids', len(solids))
