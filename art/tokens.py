"""The two characters: a pale tan sprout (him) and a white daisy with round glasses (her)."""
from pix import sprite, Img

BODY = """
.....KKKKKK.....
...KKbbbbbbKK...
..KbbbbbbbbbbK..
.KbbbbbbbbbbbbK.
.KbbbbbbbbbbbbK.
KbbbbbbbbbbbbbsK
KbbbbbbbbbbbbbsK
KbbbbbbbbbbbbssK
KbbbbbbbbbbbbssK
.KbbbbbbbbbbssK.
.KsbbbbbbbbsssK.
..KKssssssssKK..
....KKKKKKKK....
"""
TOP = {'him': ("""
..KK.KK..
.KDEKDEK.
.KCDKCDK.
..KKCKK..
....K....
""", 4), 'her': ("""
..KKK..
.KWWWK.
KWWeWWK
.KWWWK.
..KCK..
""", 5)}
FEET = [(3, 10), (4, 9), (3, 10), (2, 11)]          # where the two feet sit in each walk frame
def token(who, facing, frame, happy=False, arm=0):
    tone = {'him': {'b': 'p', 's': 'q'}, 'her': {'b': 'W', 's': 'X'}}[who]
    top, tx = TOP[who]
    im = Img(16, 21)
    bob = 1 if frame % 2 else 0
    im.stamp(top, tx, bob)
    im.stamp(BODY, 0, 5 + bob, tone)
    fl, fr = FEET[frame % 4] if frame >= 0 else (3, 10)
    for fx in (fl, fr):
        im.box(fx, 18 + (0 if fx in (3, 10) else -1), fx + 2, 19 + (0 if fx in (3, 10) else -1), 'K')
    y = 10 + bob
    if facing == 'front':
        for ex in (4, 10):
            if happy: im.put(ex - 1, y + 1, 'K'); im.put(ex, y, 'K'); im.put(ex + 1, y + 1, 'K')
            else: im.put(ex, y, 'K'); im.put(ex, y + 1, 'K')
        im.put(3, y + 3, 'h'); im.put(11, y + 3, 'h')
    elif facing in ('left', 'right'):
        ex = 3 if facing == 'left' else 11
        im.put(ex, y, 'K'); im.put(ex, y + 1, 'K'); im.put(ex + (1 if facing == 'left' else -1), y + 3, 'h')
    if who == 'her':                                   # her round glasses, drawn around the eyes
        def lens(cx):
            for dx in (-1, 0, 1): im.put(cx + dx, y - 1, 'K'); im.put(cx + dx, y + 2, 'K')
            for dy in (0, 1):
                im.put(cx - 2, y + dy, 'K'); im.put(cx + 2, y + dy, 'K')
                for dx in (-1, 0, 1):
                    if im.get(cx + dx, y + dy) != 'K': im.put(cx + dx, y + dy, 'Y')
        if facing == 'front': lens(4); lens(10); im.put(7, y, 'K')
        elif facing == 'left': lens(3); im.hline(6, 9, y, 'K')
        elif facing == 'right': lens(11); im.hline(5, 8, y, 'K')
        else: im.put(0, y, 'K'); im.put(15, y, 'K')
    if arm:                                            # a raised hand, for waving and cheering
        im.put(15, 8 + bob - arm, 'K'); im.put(14, 9 + bob - arm, tone['b']); im.put(15, 9 + bob - arm, 'K')
    return im
for who in ('him', 'her'):
    for facing in ('front', 'back', 'left', 'right'):
        for i in range(2): sprite(f'{who}_{facing}_idle_{i}', token(who, facing, -1 - i), (8, 20))
        for i in range(4): sprite(f'{who}_{facing}_walk_{i}', token(who, facing, i), (8, 20))
    for i in range(2):
        sprite(f'{who}_cheer_{i}', token(who, 'front', -1 - i, happy=True, arm=1 + i), (8, 20))
        sprite(f'{who}_wave_{i}', token(who, 'front', -1, happy=True, arm=1 + i), (8, 20))
