# "Le mannequin" demo. A = the arm snaps (night blue), B = the bone (magenta flip), C = the wanted poster.
import json, os, math
H = os.path.dirname(os.path.abspath(__file__))
NQ = 278
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
BOCA = (list(BOCA) + [0] * NQ)[:NQ]

SNAP, BONE, DEAD, SHOT, YEAR = 71, 139, 177, 230, 243      # frames of the spoken words

SOL = (-.50, .55, -.66)
NOITE = dict(csombra='#1C2D5E', esc='#2C4076', luz='#CFE0FF', ar=('#1C2D5E', 12, 60, .30), florada=.30, vinheta=.26)
VIRADA = dict(csombra='#7A2A6E', esc='#8A3A98', luz='#FFD0B0', ar=('#FF3EA5', 12, 60, .24), florada=.32, vinheta=.24)
OUEST = dict(csombra='#1C2D6E', esc='#2C4090', luz='#FFDCA0', ar=('#6A4AC0', 10, 60, .22), florada=.30, vinheta=.28)
TONS = NOITE

E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)

CLIPES = dict(
    A=dict(q=(0, 139), fo=[(0, 2.7), (71, 3.3), (110, 3.1), (139, 2.0)], tons=NOITE,
           cam=[E(0, (.55, -2.55, 1.30), (.10, 0, 1.32), 1120), E(44, (-.35, -3.15, 1.15), (.22, 0, 1.22), 1130),
                E(69, (.05, -2.95, 1.20), (.25, 0, 1.24), 1180), E(80, (.30, -3.45, 1.25), (.42, 0, 1.12), 1080, 'chicote'),
                E(112, (.65, -3.05, 1.15), (.55, 0, 1.10), 1180), E(139, (1.00, -2.25, 1.25), (1.02, -.1, 1.18), 1330)],
           treme=[(24, .010, 4), (48, .014, 4), (SNAP, .045, 6)]),
    B=dict(q=(139, 205), fo=[(139, 1.9), (156, 1.9), (170, 2.6), (205, 2.2)], tons=VIRADA,
           cam=[E(139, (1.10, -2.05, 1.30), (1.02, -.1, 1.30), 1500), E(154, (1.05, -1.90, 1.28), (1.00, -.1, 1.32), 1560),
                E(170, (-.10, -2.90, 1.25), (-.28, 0, 1.45), 1150, 'chicote'), E(205, (-.45, -2.15, 1.45), (-.40, 0, 1.62), 1300)],
           treme=[(BONE, .040, 5), (DEAD + 4, .035, 6)]),
    C=dict(q=(189, 277), fo=[(189, 4.2), (240, 3.8), (277, 3.4)], tons=OUEST, sol=(-.45, .70, -.55),
           cam=[E(189, (-1.00, -3.40, 1.40), (.18, .8, 1.52), 1300), E(226, (.45, -3.20, 1.50), (.20, .8, 1.55), 1290), E(277, (.18, -2.95, 1.52), (.12, .8, 1.60), 1270)],
           treme=[(SHOT, .022, 4), (SHOT + 5, .022, 4), (SHOT + 10, .026, 4), (YEAR + 1, .040, 6)]))

EMENDAS = [('A', 'B', BONE, (1, 0), 'portal', dict(ini=0)),   # hard cut on the word "os"
           ('B', 'C', 197, (1, 0), 'cortina')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)

# ---- shared motion: the dummy swings, the hand he is pulled by, then the loose arm
UD = .70
def heave(q):
    """0..1, three pulls that get stronger until the arm gives"""
    v = 0.
    for q0, q1, k in ((0, 20, .62), (22, 44, .80), (46, SNAP, 1.)):
        if q0 <= q < q1: v = k * math.sin(math.pi * .5 * (.35 + .65 * (q - q0) / (q1 - q0))) ** 2
    return v
def dummy(q):
    if q < SNAP: return (-.62 + .20 * heave(q), .05, .22)
    t = q - SNAP; a = .34 * math.exp(-t / 55.) if q < 139 else .10
    return (-.60 - a * math.sin(t * .17), .05, .22 + .03 * abs(math.sin(t * .17)))
def grip(q): return (.10 + .22 * heave(q), -.12, 1.47 - .03 * heave(q))
