# Moovo TV look test: A = night of the logo, B = things go wrong (magenta).
import json, os
H = os.path.dirname(os.path.abspath(__file__))
NQ = 150
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
BOCA = (list(BOCA) + [0] * NQ)[:NQ]

SOL = (-.62, .50, -.62)
NOITE = dict(csombra='#1C2D5E', esc='#2C4076', luz='#BFD4FF', ar=('#1C2D5E', 25, 320, .40), florada=.34, vinheta=.26)
VIRADA = dict(csombra='#7A2A6E', esc='#8A3A98', luz='#FFC89A', ar=('#FF3EA5', 25, 320, .30), florada=.34, vinheta=.24)
TONS = NOITE

E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)

CLIPES = dict(
    A=dict(q=(0, 80), fo=[(0, 3.6), (80, 3.3)], tons=NOITE,
           cam=[E(0, (-.9, -3.1, 1.10), (-.02, .5, .93), 1120), E(80, (.25, -2.8, 1.25), (-.02, .5, .93), 1190)]),
    B=dict(q=(71, 149), fo=[(71, 3.3), (149, 3.0)], tons=VIRADA,
           cam=[E(71, (.7, -2.9, 1.35), (-.02, .5, .93), 1150), E(149, (-.2, -2.6, 1.10), (-.02, .5, .92), 1220)],
           treme=[(100, .03, 6)]))

EMENDAS = [('A', 'B', 76, (1, 0), 'cortina')]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
