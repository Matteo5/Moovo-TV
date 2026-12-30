# "Le mannequin", hook v2. A = the arm snaps (blue), B = the bone (magenta), C = wanted poster, G = fairground.
import json, os, math
H = os.path.dirname(os.path.abspath(__file__))
NQ = 344
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
BOCA = (list(BOCA) + [0] * NQ)[:NQ]

SNAP, TAG, WAVE, BONE, DEAD, SHOT, YEAR, PAY = 18, 42, 82, 143, 164, 223, 236, 306      # frames of the spoken words

SOL = (-.50, .55, -.66)
NOITE = dict(csombra='#1C2D5E', esc='#2C4076', luz='#CFE0FF', ar=('#1C2D5E', 12, 60, .30), florada=.30, vinheta=.26)
VIRADA = dict(csombra='#7A2A6E', esc='#8A3A98', luz='#FFD0B0', ar=('#FF3EA5', 12, 60, .24), florada=.32, vinheta=.24)
OUEST = dict(csombra='#1C2D6E', esc='#2C4090', luz='#FFDCA0', ar=('#6A4AC0', 10, 60, .22), florada=.30, vinheta=.28)
TONS = NOITE

E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)

CLIPES = dict(
    A=dict(q=(0, 143), fo=[(0, 2.6), (30, 3.3), (62, 2.5), (90, 3.1), (143, 2.1)], tons=NOITE,
           cam=[E(0, (.40, -2.35, 1.35), (.12, 0, 1.36), 1130), E(16, (.30, -2.25, 1.35), (.14, 0, 1.36), 1160), E(28, (.24, -3.50, 1.25), (.38, 0, 1.16), 1080, 'chicote'),
                E(46, (.10, -3.25, 1.25), (.20, 0, 1.26), 1090), E(76, (-.35, -2.45, 1.40), (-.18, 0, 1.44), 1130), E(96, (.55, -3.00, 1.18), (.48, 0, 1.16), 1160, 'chicote'),
                E(122, (.80, -2.75, 1.18), (.66, 0, 1.18), 1200), E(143, (1.00, -2.15, 1.28), (.98, -.1, 1.24), 1360)],
           treme=[(SNAP, .055, 6), (TAG, .016, 4)]),
    B=dict(q=(143, 190), fo=[(143, 1.9), (160, 1.9), (170, 2.6), (190, 2.3)], tons=VIRADA,
           cam=[E(143, (1.10, -2.05, 1.30), (1.02, -.1, 1.30), 1480), E(159, (1.05, -1.90, 1.28), (.98, -.1, 1.32), 1560),
                E(168, (-.25, -2.70, 1.35), (-.42, 0, 1.50), 1180, 'chicote'), E(190, (-.45, -2.15, 1.45), (-.52, 0, 1.60), 1290)],
           treme=[(BONE, .045, 5), (DEAD + 3, .035, 6)]),
    C=dict(q=(174, 259), fo=[(174, 4.2), (236, 3.8), (259, 3.6)], tons=OUEST, sol=(-.45, .70, -.55),
           cam=[E(174, (-1.00, -3.40, 1.40), (.18, .8, 1.52), 1300), E(212, (.45, -3.20, 1.50), (.20, .8, 1.55), 1290), E(259, (.18, -2.95, 1.52), (.12, .8, 1.60), 1290)],
           treme=[(SHOT, .022, 4), (SHOT + 4, .022, 4), (SHOT + 8, .026, 4), (YEAR + 1, .040, 6)]),
    G=dict(q=(243, 343), fo=[(243, 4.6), (300, 4.4), (343, 3.6)], tons=NOITE,
           cam=[E(243, (1.90, -4.10, 1.95), (.10, .7, 1.45), 1180), E(286, (.35, -3.95, 1.60), (.0, .7, 1.50), 1230), E(343, (-.10, -2.75, 1.62), (.0, .8, 1.62), 1280)],
           treme=[(PAY, .012, 4)]))

EMENDAS = [('A', 'B', BONE, (1, 0), 'portal', dict(ini=0)),   # hard cut on the word "os"
           ('B', 'C', 182, (1, 0), 'cortina'), ('C', 'G', 251, (-1, 0), 'cortina')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)

# ---- shared motion: the dummy is pulled, then swings
UD = .70
def heave(q): return .55 + .45 * min(1, max(0, q / SNAP)) ** 2 if q < SNAP else 0.
def dummy(q):
    if q < SNAP: return (-.62 + .20 * heave(q), .05, .22)
    t = q - SNAP; a = .36 * math.exp(-t / 40.) if q < BONE else .08
    return (-.62 - a * math.sin(t * .20), .05, .22 + .03 * abs(math.sin(t * .20)))
def grip(q): return (.10 + .22 * heave(q), -.12, 1.47 - .03 * heave(q))
