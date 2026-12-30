# "Le collant sur la tele": A, A2 = living room (blue), W1 = thousands of windows, B = April 1st (magenta), C = the whole town watches one channel.
import json, os, math, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'commun'))
NQ = 332
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
BOCA = (list(BOCA) + [0] * NQ)[:NQ]
CLAC, TRAP, PROM, COL, GREY, SAUF, AVRIL, PIRE, SEULE = 14, 70, 118, 146, 180, 197, 230, 259, 300
TVP, TVS = (-.42, .95, .42), 1.55
SOL = (-.50, .55, -.66)
NOITE = dict(csombra='#1C2D5E', esc='#2C4076', luz='#CFE0FF', ar=('#1C2D5E', 12, 60, .25), florada=.30, vinheta=.26)
VIRADA = dict(csombra='#7A2A6E', esc='#8A3A98', luz='#FFD0B0', ar=('#FF3EA5', 12, 60, .20), florada=.32, vinheta=.24)
TONS = NOITE
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)
CLIPES = dict(
    A=dict(q=(0, 67), fo=[(0, 2.8), (30, 3.4), (67, 3.0)], tons=NOITE,
           cam=[E(0, (.35, -2.35, 1.55), (.05, .4, 1.40), 1080), E(12, (.28, -2.25, 1.55), (.02, .4, 1.40), 1110), E(24, (.02, -3.35, 1.55), (-.10, .5, 1.42), 1060, 'chicote'), E(50, (.0, -3.00, 1.50), (-.12, .5, 1.42), 1080), E(67, (-.10, -2.30, 1.45), (-.20, .5, 1.40), 1120)],
           treme=[(CLAC, .050, 6)]),
    W1=dict(q=(67, 114), fo=[(67, 4.6), (114, 4.2)], tons=NOITE, sol=(-.45, .70, -.55),
           cam=[E(67, (.70, -2.60, 2.75), (.12, 1.6, 2.92), 1090), E(114, (-.25, -2.20, 2.80), (-.04, 1.6, 2.94), 1110)],
           treme=[(TRAP + 6, .014, 4)]),
    A2=dict(q=(114, 230), fo=[(114, 2.9), (230, 2.6)], tons=NOITE,
           cam=[E(114, (-.30, -2.95, 1.42), (-.04, .5, 1.42), 1070), E(144, (-.10, -2.55, 1.42), (-.02, .5, 1.42), 1080), E(150, (-.05, -2.30, 1.42), (-.04, .5, 1.42), 1080, 'chicote'), E(178, (.0, -2.45, 1.42), (.0, .5, 1.42), 1080), E(192, (.45, -2.75, 1.48), (.26, .5, 1.42), 1090, 'chicote'), E(230, (.40, -2.15, 1.46), (.24, .5, 1.42), 1120)],
           treme=[(COL, .018, 5), (GREY, .022, 5)]),
    B=dict(q=(230, 282), fo=[(230, 2.6), (282, 2.6)], tons=VIRADA,
           cam=[E(230, (.30, -2.75, 1.60), (.24, .9, 1.86), 1110), E(246, (.28, -2.55, 1.60), (.24, .9, 1.84), 1120), E(282, (.42, -2.05, 1.55), (.42, .6, 1.62), 1160)],
           treme=[(AVRIL, .040, 6), (255, .030, 5)]),
    C=dict(q=(264, 331), fo=[(264, 3.4), (300, 3.8), (331, 3.4)], tons=NOITE, sol=(-.45, .70, -.55),
           cam=[E(264, (.90, -3.40, 1.45), (.05, 1.6, 2.35), 1160), E(292, (.20, -3.90, 1.55), (.0, 1.6, 2.55), 1160), E(331, (-.10, -3.45, 1.65), (.0, 1.6, 2.62), 1180)],
           treme=[(SEULE, .022, 5)]))
EMENDAS = [('A', 'W1', 67, (1, 0), 'portal', dict(ini=0)), ('W1', 'A2', 114, (1, 0), 'portal', dict(ini=0)), ('A2', 'B', AVRIL, (1, 0), 'portal', dict(ini=0)), ('B', 'C', 273, (1, 0), 'cortina')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
def cover(q): return .34 + .22 * (q / CLAC) ** 2 if q < CLAC else 1. - .05 * math.exp(-(q - CLAC) * .3) * math.cos((q - CLAC) * 1.1)
WIN = [(x, z) for z in (2.15, 3.55) for x in (-1.15, 0., 1.15)] + [(-1.15, .85)]   # lit windows of the building
