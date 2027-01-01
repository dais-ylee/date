"""Small things, each typed out pixel by pixel."""
from pix import sprite, Img

# ---------------------------------------------------------------- flowers: a bud, then the bloom it opens into
sprite('daisy', """
..WW..
.WWWW.
WWeeWW
WWedWW
.WXXW.
..C...
..CD..
.DC...
..C...
""", (2, 8))
sprite('daisy_bud', """
..W...
.DWD..
..DC..
..C...
..CD..
.DC...
..C...
""", (2, 6))
sprite('tulip', """
h.h.h
hhghh
hgggh
.ggg.
..C..
..CD.
.DC..
..C..
""", (2, 7))
sprite('tulip_bud', """
..h..
.DgD.
..C..
..CD.
.DC..
..C..
""", (2, 5))
sprite('poppy', """
.ccc.
ccecc
cbdbc
.bbb.
..C..
.DC..
..CD.
..C..
""", (2, 7))
sprite('poppy_bud', """
..c..
.DbD.
..C..
.DC..
..CD.
..C..
""", (2, 5))
sprite('bell', """
..C....
.CCC...
.C.oo..
.C.noo.
DC.n.o.
.CD....
.C.....
""", (1, 6))

# ---------------------------------------------------------------- grass
sprite('tuft1', """
.D...D...
.D..DC.D.
DC.DDC.DC
DCDDCCDDC
.CDCCBDC.
..CBCCB..
""", (4, 5))
sprite('tuft2', """
D..D.
DC.DC
DCDC.
.CBC.
""", (2, 3))
sprite('tuft3', """
..E...E
E.ED.ED
EDEDDED
.DDCDD.
""", (3, 3))
sprite('mark1', """
H..H.
H.HH.
..H..
""", (2, 2))
sprite('mark2', """
I...
I.I.
..I.
""", (1, 2))
sprite('mark3', """
.H.
H.H
""", (1, 1))
sprite('clover', """
.DD.DD.
DEEDEED
DEEDEED
.DDCDD.
.DEEDE.
..DDD..
""", (3, 5))

# ---------------------------------------------------------------- the flagstone path
sprite('stone1', """
...RRRRRRRR....
.RRVVVVVVVVRR..
RVVVVUUUUUUUUR.
RVVUUUUUUUUUUTR
RVUUUUUUUUUUTTR
RUUUUUUUUUTTTTR
RTUUUUUUTTTTTR.
RSTTTTTTTTTTSR.
.RSSSSSSSSSSR..
..RRRRRRRRRR...
""", (7, 7))
sprite('stone2', """
..RRRRRR...
.RVVVVVVRR.
RVVUUUUUUTR
RVUUUUUUTTR
RUUUUUTTTTR
RSTTTTTTSR.
.RSSSSSSR..
..RRRRRR...
""", (5, 5))
sprite('stone3', """
....RRRRRR...
..RRVVVVVVRR.
.RVVVUUUUUUTR
RVVUUUUUUUUTR
RVUUUUUUUTTTR
RUUUUUTTTTTR.
RSTTTTTTTSR..
.RSSSSSSSR...
..RRRRRRR....
""", (6, 6))
sprite('stone4', """
.RRRRR.
RVVVUTR
RVUUTTR
RSTTTSR
.RRRRR.
""", (3, 3))

# ---------------------------------------------------------------- a lost page, and the sparkles around it
sprite('page', """
.ddddddd.
dYYYYYYWd
dYXXXXYWd
dYYYYYYWd
dYXXXYYWd
dYYYYYWWd
dYXXXXWWd
dYYYWWWXd
dWWWWWXd.
.ddddd...
""", (4, 9))
sprite('spark1', """
..f..
..f..
ffYff
..f..
..f..
""", (2, 2))
sprite('spark2', """
.f.
fYf
.f.
""", (1, 1))
sprite('spark3', "f", (0, 0))

# ---------------------------------------------------------------- books
sprite('books1', """
..LLLLLLLLLL..
.LccccccccccL.
.LcbbbbbbbbbL.
.LbbbbbbbbbaL.
.LLLLLLLLLLLL.
.LXWWWWWWWWXL.
LLLLLLLLLLLLLL
LkjjjjjjjjjjiL
LXWWWWWWWWWWXL
LLLLLLLLLLLLLL
.LmllllllllnL.
.LXWWWWWWWWXL.
.LLLLLLLLLLLL.
""", (7, 11))
sprite('books2', """
...LLLLLLLL.
..LeeeeeeeeL
..LeddddddeL
..LLLLLLLLLL
..LXWWWWWWXL
.LLLLLLLLLL.
.LonnnnnnnL.
.LXWWWWWWXL.
.LLLLLLLLLL.
""", (6, 7))
sprite('openbook', """
..LLLL.LLLL..
.LWWWWLWWWWL.
LWWXXWLWXXWWL
LWWWWWLWWWWWL
LWXXXWLWXXXWL
LbWWWWLWWWWbL
.LbbbbLbbbbL.
..LLLLLLLLL..
""", (6, 6))

# ---------------------------------------------------------------- the lectern with the big book
sprite('lectern', """
....ddddddd..ddddddd....
..ddYYYYYYYddYYYYYYYdd..
.dYYYXXXXYYYdYYXXXXYYYd.
.dYYYYYYYYYYdYYYYYYYYYd.
.dYYXXXXXYYYdYYXXXXXYYd.
.dYYYYYYYYYYdYYYYYYYYYd.
.dYYXXXXYYYWdYYXXXYYYWd.
.dWWWWWWWWWWdWWWWWWWWWd.
..dddddddddddddddddddd..
..LbbbbbbbbbbbbbbbbbbL..
.RRRRRRRRRRRRRRRRRRRRRR.
.RVVVVVVVVVVVVVVVVVVVUR.
.RUUUUUUUUUUUUUUUUUUTTR.
..RRRRRRRRRRRRRRRRRRRR..
.......RUVVUUUTSR.......
.......RUVVUUUTSR.......
.......RUVUUUTTSR.......
.......RSSSSSSSSR.......
.......RUVVUUUTSR.......
.......RUVVUUUTSR.......
.......RUVUUUTTSR.......
.......RUVVUUUTSR.......
......RRUVVUUUTSRR......
.....RUVVVVUUUUTTSR.....
....RUVVVVUUUUUUTTSR....
....RUUUUUUUUTTTTSSR....
....RRRRRRRRRRRRRRRR....
""", (12, 25))

# ---------------------------------------------------------------- a lantern
sprite('lantern', """
...LL...
..LddL..
.LLLLLL.
.LfYYfL.
.LfYYeL.
.LffeeL.
.LfeedL.
.LLLLLL.
..LddL..
""", (4, 8))

# ---------------------------------------------------------------- fallen stones
sprite('block1', """
..RRRRRRRRRR..
.RVVVVVVVVVUR.
RVVUUUUUUUUUTR
RVUUUUUUUUUTTR
RUUUUUUUUUTTTR
RRRRRRRRRRRRRR
RTTTTTTTTTTSSR
RTTSTTTTTTSSSR
RSSSSSSSSSSSSR
.RRRRRRRRRRRR.
""", (7, 8))
sprite('block2', """
...RRRRRR.
.RRVVVVVUR
RVVUUUUUTR
RVUUUUUTTR
RRRRRRRRRR
RTTTTTTSSR
RSSSSSSSSR
.RRRRRRRR.
""", (5, 6))
sprite('moss1', """
.DED.
DEEDC
.DC..
""", (2, 2))
sprite('moss2', """
DD.
EDC
.C.
""", (1, 2))

# ---------------------------------------------------------------- mushrooms
sprite('shroom', """
..aaa..
.abbba.
abWbbba
abbbWba
.aaaaa.
..WXW..
..WXW..
""", (3, 6))
sprite('shroom2', """
.aa.
abWa
aaaa
.WX.
""", (1, 3))

sprite('lantern_hang', """
...L...
...L...
...L...
...L...
...L...
...L...
...L...
...L...
...L...
...L...
..LLL..
.LdddL.
.LfYfL.
.LfYeL.
.LfeeL.
.LdddL.
..LLL..
""", (3, 16))

# ---------------------------------------------------------------- the gramophone on its stump
sprite('stump', """
...LLLLLLLLLLLLLL...
..LQQPPPPPPPPPPPOL..
.LQPPOOPPPPOOPPPPOL.
.LPPOPPPOOPPPOPPPOL.
..LPPPPPPPPPPPPPOL..
.LLLLLLLLLLLLLLLLLL.
.LPOONOOONOOONOONML.
.LPOONOOONOOONOONML.
.LPOONOONNOOONOONML.
LLPOONOONNOONNOONMLL
LNNLLLLLLLLLLLLLLNNL
.LL..............LL.
""", (10, 10))
sprite('gramophone', """
.............ddddd......
...........ddeeeeedd....
..........deefffffeed...
.........deefffeeefeed..
.........deffeeddeefed..
.........deffedaadefed..
.........deefedaadeeed..
.........ddeeeddddeed...
..........ddeeeeeeedd...
...........ddddddddd....
............dedd........
...........ded..........
..........ded...........
....LLLLLLdedLLLLLL.....
...LQQQQQQQdQQQQQQQL....
...LPPLLLLLLLLLPPPPL....
...LPLLmLLLLLmLLPPPL....
...LPPLLLLLLLLLPPOOL....
...LLLLLLLLLLLLLLLLL....
...LOOOOOOOOOOOOONNL....
...LONNNNNNNNNNOONNL....
...LOOOOOOOOOOOOONNL....
...LLLLLLLLLLLLLLLLL....
""", (11, 22))

# ---------------------------------------------------------------- things that appear when the garden blooms
sprite('blossom1', """
.h.
hfh
.h.
""", (1, 1))
sprite('blossom2', """
.W.
WeW
.W.
""", (1, 1))
sprite('blossom3', """
hh
hg
""", (0, 0))
sprite('petal', """
h.
hg
""", (0, 0))
sprite('petal2', "W", (0, 0))
sprite('heart', """
.gg.gg.
ghhghhg
ghhhhhg
ghhhhhg
.ghhhg.
..ghg..
...g...
""", (3, 3))
sprite('heart_sml', """
g.g
ggg
.g.
""", (1, 1))
sprite('note', """
..ll.
..lml
..l.l
..l..
lll..
lll..
""", (2, 5))
sprite('fly1', """
g.g
hgh
.K.
""", (1, 1))
sprite('fly2', """
...
ggg
.K.
""", (1, 1))

# ---------------------------------------------------------------- little pictures used by the buttons and cards
sprite('ui_page', """
LLLLLLL.
LYYYYYLL
LYXXXYWL
LYYYYYWL
LYXXYYWL
LYYYYYWL
LYXXXYWL
LWWWWWWL
LLLLLLLL
""")
sprite('ui_page_empty', """
NNNNNNN.
N.....NN
N......N
N......N
N......N
N......N
N......N
N......N
NNNNNNNN
""")
sprite('ui_note', """
...LLLL
...LeeL
...LLeL
...L.LL
...L...
.LLL...
LeeL...
LeeL...
.LL....
""")
sprite('ui_heart', """
.LL...LL.
LggL.LggL
LghhLhhgL
LghhhhhgL
LghhhhhgL
.LghhhgL.
..LghgL..
...LgL...
....L....
""")
sprite('ui_spark', """
...e...
...e...
..efe..
eefYfee
..efe..
...e...
...e...
""")
sprite('ui_sprig', """
......C.......C......
.DD..CDC.....CDC..DD.
DEEDCDEDC.h.CDEDCDEED
DEEDC.CC.hfh.CC.CDEED
.DDC..C...h...C..CDD.
..CCCCC...C...CCCCC..
......CCCCCCCCC......
""")
sprite('ui_arrow', """
L....
LL...
LLL..
LLLL.
LLL..
LL...
L....
""")
sprite('bell_bud', """
..C..
.CC..
.C.o.
DC...
.CD..
.C...
""", (1, 5))

# ================================================================ more things to fill the garden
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
_t = Img.of("""
........................
........................
........................
........................
........................
........................
......LLLLLLLLLLLL......
...LLLWWWWWWWWWWWWLLL...
..LWWWWWWWWWWWWWWWWWWL..
.LWWWWWWWWWWWWWWWWWWWWL.
.LWWWWWWWWWWWWWWWWWWWXL.
.LXWWWWWWWWWWWWWWWWWXXL.
..LXXWWWWWWWWWWWWWXXXL..
..LhLXXXXXXXXXXXXXXLhL..
..LhhLLLLLLLLLLLLLLhhL..
...LhhhghhhghhhghhhhL...
....LLLLLLLLLLLLLLLL....
......LNL......LNL......
......LNL......LNL......
.....LLLL......LLLL.....
""")
_t.stamp(TEAPOT, 8, 3); _t.stamp(CUP, 3, 9); _t.stamp(CUP, 17, 10)
sprite('tea_table', _t, (12, 19))
sprite('stool', """
.LLLLL.
LPPPPOL
LPPPOOL
.LLLLL.
.LN.NL.
.LL.LL.
""", (3, 5))
sprite('well', """
........LLLLLLLLLL........
......LLccccccccccLL......
....LLccbccbccbccbccLL....
...LccbccbccbccbccbcccL...
..LbbabbabbabbabbabbabbL..
.LLLLLLLLLLLLLLLLLLLLLLLL.
....LNL............LNL....
....LNL.....dd.....LNL....
....LNLLLLLLddLLLLLLNL....
....LNL.....dd.....LNL....
....LNL.....dd.....LNL....
....LNL....LLLL....LNL....
....LNL....LPOL....LNL....
....LNL....LLLL....LNL....
..RRRRRRRRRRRRRRRRRRRRRR..
.RVVVVVVVVVVVVVVVVVVVVVUR.
RVVURRRRRRRRRRRRRRRRRRUTTR
RVURiijjkkjjjjjjkjjjiiRTUR
RUUURRRRRRRRRRRRRRRRRRTTUR
RSUUUUUUUUUUUUUUUUUUUTTTSR
RRRRRRRRRRRRRRRRRRRRRRRRRR
RVVSVVVVVSVVVVVSVVVVVSUUTR
RUUSUUUUUSUUUUUSUUUUUSTTTR
RSSSSSSSSSSSSSSSSSSSSSSSSR
RVVVVSVVVVVSVVVVVSVVVVUUTR
RUUUUSUUUUUSUUUUUSUUUUTTTR
.RRRRRRRRRRRRRRRRRRRRRRRR.
""", (13, 26))
sprite('mailbox', """
..LLLLLLLL...
.LccccccccL..
LcbbbbbbbbaLe
LbbWWWWbbbaLe
LbbWhhWbbbaLL
LbbWWWWbbbaL.
LLLLLLLLLLLL.
....LNOL.....
....LNOL.....
....LNOL.....
....LNOL.....
....LNOL.....
...LLLLLL....
""", (5, 12))
_m = Img.of("""
........................
........................
........................
.LLLLLLLLLLLLLLLLLLLLLL.
LQQQQQQQQQQQQQQQQQQQQQPL
LPWWWWWWWWWWWWWPPPPPPPOL
LPWkkWWWWbWWWWWPPPPPPPOL
LPWkkkWWWWbbWWXPPPPPPPOL
LPWWkWWeWWWWdWXPPPPPPPOL
LPXXXXXXXXXXXXXPPPPPPOOL
LOOOOOOOOOOOOOOOOOOOOONL
LLLLLLLLLLLLLLLLLLLLLLLL
.LNL................LNL.
.LNL................LNL.
.LLL................LLL.
""")
_m.stamp("""
..jjj..
.jkDjj.
jDDkjji
jkDDjji
.jjjji.
..iii..
...L...
..LLL..
""", 15, 0)
sprite('map_table', _m, (12, 14))
sprite('bench', """
LLLLLLLLLLLLLLLLLLLLLLLLLL
LQQQQQQQQQQQQQQQQQQQQQQQPL
LOOOOOOOOOOOOOOOOOOOOOOONL
LLLLLLLLLLLLLLLLLLLLLLLLLL
.LPL..................LPL.
LLLLLLLLLLLLLLLLLLLLLLLLLL
LQQQQQQQQQQQQQQQQQQQQQQQPL
LPPPPPPPPPPPPPPPPPPPPPPPOL
LLLLLLLLLLLLLLLLLLLLLLLLLL
.LNL..................LNL.
.LNL..................LNL.
.LLL..................LLL.
""", (13, 11))
sprite('pot1', """
....D..E....
..E.DE.D.E..
.ED.DDED.DE.
.DCEDCDEDCD.
..DCDCCDCD..
...DCCCCD...
..LLLLLLLL..
..LcccccbL..
...LccbbL...
...LcbbbL...
....LLLL....
""", (6, 10))
sprite('pot2', """
..h...h...
.hgh.hgh..
..h.D.h.E.
.E.DCD.ED.
..DCCCDD..
.LLLLLLLL.
.LcccccbL.
..LccbbL..
..LLLLLL..
""", (5, 8))
sprite('lamp', """
...LLLL...
..LddddL..
.LLLLLLLL.
.LfYYYfeL.
.LfYYffeL.
.LffYfeeL.
.LfffeeeL.
.LLLLLLLL.
...LddL...
....RR....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
....RS....
...RRRR...
..RSSSTR..
..RRRRRR..
""", (5, 28))
sprite('ladder', """
LNL....LNL
LNL....LNL
LNLLLLLLNL
LNLPPPPLNL
LNLLLLLLNL
LNL....LNL
LNL....LNL
LNL....LNL
LNLLLLLLNL
LNLPPPPLNL
LNLLLLLLNL
LNL....LNL
LNL....LNL
LNL....LNL
LNLLLLLLNL
LNLPPPPLNL
LNLLLLLLNL
LNL....LNL
LNL....LNL
LNL....LNL
LNLLLLLLNL
LNLPPPPLNL
LNLLLLLLNL
LNL....LNL
LNL....LNL
LNL....LNL
LNLLLLLLNL
LNLPPPPLNL
LNLLLLLLNL
LNL....LNL
LNL....LNL
LNL....LNL
LNLLLLLLNL
LNLPPPPLNL
LNLLLLLLNL
LNL....LNL
LNL....LNL
LLL....LLL
""", (5, 37))
sprite('crate', """
..LLL.LLL.LLL.LL
.LbbLLjjLLeeLLnL
.LbaLLjiLLedLLnL
LLLLLLLLLLLLLLLL
LQQQQQQQQQQQQQPL
LPPPPPPPPPPPPPOL
LLLLLLLLLLLLLLLL
LPPPPPPPPPPPPPOL
LOOOOOOOOOOOOONL
LLLLLLLLLLLLLLLL
""", (8, 9))
sprite('cushion', """
..LLLLLLLL..
.LhhhhhhhgL.
LhhhhhhhhggL
LhhhghhhgggL
.LggggggggL.
..LLLLLLLL..
""", (6, 5))
_c = Img.of("""
..LLLLLLLL..
.LhhhhhhhgL.
LhhhhhhhhggL
LhhhghhhgggL
.LggggggggL.
..LLLLLLLL..
"""); _c.swap({'h': 'k', 'g': 'j'}); sprite('cushion2', _c, (6, 5))
BIRD = """
..LLL...
.LbbbL..
ebKbbbL.
.LbccbLL
.LbcccbL
..LLLLL.
...L.L..
"""
sprite('bird_red', BIRD, (4, 6))
_b = Img.of(BIRD); _b.swap({'b': 'l', 'c': 'm'}); sprite('bird_blue', _b.flip(), (3, 6))
_b = Img.of(BIRD); _b.swap({'b': 'e', 'c': 'd', 'e': 'c'}); sprite('bird_gold', _b, (4, 6))
sprite('basket', """
..LLLLLL..
.L......L.
LLLLLLLLLL
LPOPOPOPOL
LOPOPOPOPL
LPOPOPOPOL
.LLLLLLLL.
""", (5, 6))
sprite('candle', """
..f..
.fef.
..d..
.WWW.
.WXW.
.WXW.
.WXW.
LLLLL
""", (2, 7))
sprite('sign', """
.LLLLLLLLLL.
LQQQQQQQQQPL
LPLLPLPLLLPL
LPPPPPPPPPOL
LPLPLLLPLPOL
LOOOOOOOOOOL
.LLLLLLLLLL.
....LNOL....
....LNOL....
....LNOL....
....LNOL....
...LLLLLL...
""", (6, 11))
sprite('fern', """
....D.....
.D..DC..D.
.DC.DC.DC.
..DCDCDC..
D.DCCCCD.D
.DCCBCCCD.
..CBBBBC..
""", (5, 6))
_s = Img(14, 62)
for _y in range(0, 56): _s.put(2, _y, 'N' if _y % 5 else 'O'); _s.put(11, _y, 'N' if (_y + 2) % 5 else 'O')
_s.stamp("""
LLLLLLLLLLLLLL
LQQQQQQQQQQQPL
LOOOOOOOOOOONL
LLLLLLLLLLLLLL
""", 0, 56)
sprite('swing', _s, (7, 61))
_p = Img(44, 24)
for _y in range(24):
    for _x in range(44):
        _d = ((_x - 21.5) / 21.5) ** 2 + ((_y - 11.5) / 11.5) ** 2
        if _d <= 1: _p.put(_x, _y, 'i' if _d > 0.8 else 'j')
for _x0, _x1, _y in ((10, 16, 6), (24, 33, 8), (8, 13, 14), (20, 26, 17), (30, 35, 14), (14, 18, 10)): _p.hline(_x0, _x1, _y, 'k')
for _x, _y in ((12, 15), (29, 6), (30, 17)):
    _p.stamp("""
.DEED.
DEEEED
DEE.ED
.DDDD.
""", _x, _y)
_p.stamp("""
.h.
hfh
.h.
""", 31, 5)
sprite('pond', _p, (22, 23))
_bl = Img(30, 14)
for _r in range(12):
    _off = 5 - _r // 2
    for _x in range(24): _bl.put(_off + _x, 1 + _r, 'a' if (_r in (0, 11) or _x in (0, 23)) else ('b' if (_x // 3 + _r // 3) % 2 == 0 else 'W'))
sprite('blanket', _bl, (15, 13))

sprite('ui_letter', """
LLLLLLLLLLLLL
LWLWWWWWWWLWL
LWWLWWWWWLWWL
LWWWLWgWLWWWL
LWWWWLgLWWWWL
LWWWWWLWWWWWL
LWXXXXXXXXXWL
LLLLLLLLLLLLL
""")
