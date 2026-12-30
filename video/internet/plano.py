# "La tele qui coupait Internet": A = the click (blue), B = 7 o'clock and new cables, C = off again (magenta), G = identity parade.
import json, os, math, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'commun'))
NQ = 366
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
BOCA = (list(BOCA) + [0] * NQ)[:NQ]
CLIC, CUT, LUI, SEPT, CABLE, AGAIN, FOUND, TV, OWNER, RIEN = 7, 17, 62, 109, 155, 189, 248, 266, 317, 342
SOL = (-.50, .55, -.66)
NOITE = dict(csombra='#1C2D5E', esc='#2C4076', luz='#CFE0FF', ar=('#1C2D5E', 14, 70, .25), florada=.30, vinheta=.26)
AUBE = dict(csombra='#2A3A7E', esc='#4A5AA8', luz='#FFE0B8', ar=('#7A8AF0', 12, 60, .20), florada=.30, vinheta=.24)
VIRADA = dict(csombra='#7A2A6E', esc='#8A3A98', luz='#FFD0B0', ar=('#FF3EA5', 14, 70, .20), florada=.32, vinheta=.24)
TONS = NOITE
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)
CLIPES = dict(
    A=dict(q=(0, 104), fo=[(0, 2.5), (14, 2.5), (26, 4.4), (56, 4.2), (66, 3.0), (104, 3.0)], tons=NOITE,
           cam=[E(0, (.10, -2.20, 1.55), (.0, .2, 1.36), 1090), E(12, (.05, -2.05, 1.55), (.0, .2, 1.38), 1130), E(26, (-.10, -3.30, 2.25), (-.05, 2.0, 1.85), 1010, 'chicote'),
                E(56, (.10, -3.05, 2.25), (.0, 2.0, 1.85), 1030), E(68, (.25, -2.75, 1.75), (.12, .4, 1.62), 1060, 'chicote'), E(104, (.35, -2.45, 1.70), (.20, .4, 1.58), 1080)],
           treme=[(CLIC, .040, 5), (CUT, .020, 5), (LUI, .012, 4)]),
    B=dict(q=(88, 189), fo=[(88, 5.0), (140, 4.8), (152, 3.8), (189, 3.4)], tons=AUBE, sol=(-.45, .70, -.55),
           cam=[E(88, (-1.60, -3.20, 1.60), (-.85, 1.6, 2.90), 1040), E(112, (-1.10, -2.90, 1.70), (-.85, 1.6, 3.00), 1090), E(140, (-1.0, -2.70, 1.75), (-.82, 1.6, 2.98), 1100),
                E(154, (.60, -3.00, 1.80), (.85, 1.0, 2.10), 1080, 'chicote'), E(189, (.90, -2.60, 1.85), (.95, 1.0, 2.15), 1110)],
           treme=[(SEPT, .034, 8), (CABLE + 8, .020, 4)]),
    C=dict(q=(189, 240), fo=[(189, 3.2), (240, 3.0)], tons=VIRADA,
           cam=[E(189, (-.10, -3.35, 1.95), (-.02, 1.0, 1.75), 1040), E(204, (-.12, -3.05, 1.95), (-.02, 1.0, 1.78), 1060), E(240, (-.30, -2.70, 1.75), (-.15, .6, 1.62), 1080)],
           treme=[(AGAIN, .048, 7)]),
    G=dict(q=(222, 365), fo=[(222, 3.6), (300, 3.3), (365, 2.9)], tons=NOITE,
           cam=[E(222, (-1.10, -3.10, 1.50), (-.10, .8, 1.42), 1080), E(256, (-.25, -3.00, 1.45), (-.02, .8, 1.42), 1100), E(266, (.0, -2.45, 1.40), (.0, .8, 1.30), 1140, 'chicote'), E(300, (.05, -2.30, 1.42), (.02, .8, 1.32), 1150),
                E(314, (.35, -3.05, 1.50), (.36, .8, 1.42), 1090, 'chicote'), E(340, (.45, -2.85, 1.52), (.42, .8, 1.44), 1100), E(365, (.62, -2.20, 1.62), (.58, .6, 1.52), 1160)],
           treme=[(FOUND, .014, 4), (TV, .044, 7), (RIEN, .024, 5)]))
EMENDAS = [('A', 'B', 96, (1, 0), 'poste'), ('B', 'C', AGAIN, (1, 0), 'portal', dict(ini=0)), ('C', 'G', 231, (-1, 0), 'cortina')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
TVP, TVS = (-.52, .30, .52), .95
SL = lambda y: max(0., .42 * (y - 2.2))                                      # hillside
HOUSES = [(-1.55, 3.4, .95), (1.65, 3.3, .95), (.15, 4.6, 1.0), (-2.6, 5.6, 1.05), (2.7, 5.5, 1.05), (-.85, 6.7, 1.1), (1.35, 6.9, 1.1)]
