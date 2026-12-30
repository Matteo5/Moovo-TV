# "En direct par erreur": A = live studio (blue), B = waiting room, C = wrong man (magenta), G = he improvises, I = the job.
import json, os, math, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'commun'))
NQ = 368
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
BOCA = (list(BOCA) + [0] * NQ)[:NQ]
LIVE, PAS, JOB, EXPERT, WRONG, ASK, IMPRO, PIRE, POSTE, NON = 14, 52, 87, 152, 189, 219, 254, 293, 316, 344
SOL = (-.50, .55, -.66)
NOITE = dict(csombra='#1C2D5E', esc='#2C4076', luz='#CFE0FF', ar=('#1C2D5E', 12, 60, .22), florada=.32, vinheta=.26)
HALL = dict(csombra='#2A3A7E', esc='#4A5AA8', luz='#FFE0B8', ar=('#7A8AF0', 12, 60, .14), florada=.26, vinheta=.22)
VIRADA = dict(csombra='#7A2A6E', esc='#8A3A98', luz='#FFD0B0', ar=('#FF3EA5', 12, 60, .20), florada=.32, vinheta=.24)
TONS = NOITE
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)
CLIPES = dict(
    A=dict(q=(0, 96), fo=[(0, 2.4), (30, 3.4), (96, 2.9)], tons=NOITE,
           cam=[E(0, (.42, -2.10, 1.62), (.52, .4, 1.56), 1200), E(13, (.44, -1.80, 1.62), (.54, .4, 1.60), 1260), E(24, (.0, -3.35, 1.70), (.0, .6, 1.68), 1080, 'chicote'), E(50, (-.05, -3.15, 1.70), (.0, .6, 1.70), 1090),
                E(60, (.25, -2.75, 1.65), (.28, .5, 1.72), 1100, 'chicote'), E(96, (.40, -2.45, 1.65), (.40, .5, 1.70), 1130)],
           treme=[(LIVE, .046, 6), (PAS, .016, 4)]),
    B=dict(q=(80, 189), fo=[(80, 3.6), (140, 3.2), (152, 3.6), (189, 3.4)], tons=HALL, sol=(-.45, .70, -.55),
           cam=[E(80, (.80, -3.10, 1.55), (.50, .8, 1.52), 1090), E(130, (.62, -2.75, 1.50), (.50, .8, 1.50), 1110), E(146, (-.70, -2.90, 1.55), (-.55, .8, 1.55), 1100, 'chicote'), E(189, (-.55, -2.60, 1.55), (-.52, .8, 1.55), 1120)],
           treme=[(EXPERT + 12, .014, 4)]),
    C=dict(q=(189, 232), fo=[(189, 3.4), (232, 3.2)], tons=VIRADA, sol=(-.45, .70, -.55),
           cam=[E(189, (.10, -3.30, 1.60), (.06, .6, 1.52), 1070), E(204, (.12, -3.05, 1.60), (.08, .6, 1.52), 1080), E(232, (.30, -2.85, 1.60), (.24, .6, 1.52), 1090)],
           treme=[(WRONG, .046, 7)]),
    G=dict(q=(216, 304), fo=[(216, 3.2), (304, 3.0)], tons=NOITE,
           cam=[E(216, (-.55, -3.00, 1.70), (-.15, .5, 1.66), 1080), E(246, (-.25, -2.85, 1.70), (-.05, .5, 1.68), 1090), E(258, (.45, -2.55, 1.66), (.44, .5, 1.74), 1110, 'chicote'), E(304, (.55, -2.30, 1.66), (.50, .5, 1.74), 1130)],
           treme=[(IMPRO + 6, .012, 4)]),
    I=dict(q=(288, 367), fo=[(288, 3.4), (367, 2.9)], tons=NOITE, sol=(-.45, .70, -.55),
           cam=[E(288, (-.70, -3.20, 1.55), (.05, .8, 1.62), 1090), E(326, (.20, -3.00, 1.58), (.08, .8, 1.62), 1100), E(367, (.10, -2.45, 1.62), (.10, .8, 1.66), 1120)],
           treme=[(NON, .044, 7)]))
EMENDAS = [('A', 'B', 88, (1, 0), 'cortina'), ('B', 'C', WRONG, (1, 0), 'portal', dict(ini=0)), ('C', 'G', 224, (1, 0), 'cortina'), ('G', 'I', 296, (-1, 0), 'cortina')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
