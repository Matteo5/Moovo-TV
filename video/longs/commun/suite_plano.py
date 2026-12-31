# Shared shot-list helpers of the long stories.
import json
SOL = (-.50, .55, -.66)
NOITE = dict(csombra='#1C2D5E', esc='#2C4076', luz='#CFE0FF', ar=('#1C2D5E', 12, 60, .22), florada=.32, vinheta=.26)
JOUR_ = dict(csombra='#3A4A9E', esc='#5A6AB8', luz='#FFE8C0', ar=('#9AB0FF', 12, 60, .14), florada=.24, vinheta=.20)
VIRADA = dict(csombra='#7A2A6E', esc='#8A3A98', luz='#FFD0B0', ar=('#FF3EA5', 12, 60, .20), florada=.32, vinheta=.24)
TONS = NOITE
def boca(H, NQ):
    try: B = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
    except Exception: B = [0] * NQ
    return (list(B) + [0] * NQ)[:NQ]
E = lambda q, C, A, f, c='pico', g=0: (q, C, A, f, c, g)
def sc(q0, q1, *K, tons=NOITE, fo=3.6, treme=()):
    return dict(q=(q0, q1), fo=fo if isinstance(fo, list) else [(q0, fo), (q1, fo)], tons=tons, cam=[E(k[0], k[1], k[2], k[3] * 1.09, *k[4:]) for k in K], treme=list(treme))
def mv(q0, q1, side=1, near=3.0, z=1.85, h=1.55, foc=1040, tons=NOITE, treme=(), mid=None, push=.5, x=0.):
    """default move: slide in from one side, settle, slow push. near = final camera distance in front of the action"""
    m = mid or q0 + min(34, int((q1 - q0) * .45)); K = [(q0, (x + 1.05 * side, -near - push - .35, h), (x, .8, z), foc - 10), (m, (x + .12 * side, -near - .15, h), (x, .8, z), foc), (q1, (x - .10 * side, -near + .12, h), (x, .8, z), foc)]
    return sc(q0, q1, *K, tons=tons, fo=near + .6, treme=treme)
def link(CLIPES):
    O = list(CLIPES); EM = [(a, b, CLIPES[b]['q'][0], (1, 0), 'portal', dict(ini=0)) for a, b in zip(O, O[1:])]; import camera as CM; CM.liga_emendas(CLIPES, EM); return EM
