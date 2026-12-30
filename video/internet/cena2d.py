import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'commun'))
from moovo2d import *
from plano import *
import plano
X, Y, Z = TVP; KNOB = (X + .455 * TVS, Y - .36 * TVS, Z + .70 * TVS)
ORD = [2, 0, 1, 5, 6, 3, 4]
def windows(Q, q, off):
    """lit windows and wifi of each house, off(i) = frame when house i goes dark"""
    for j in sorted(range(len(HOUSES)), key=lambda j: -HOUSES[j][1]):
        x, y, s = HOUSES[j]; z = SL(y); on = q < off(j) or (q < off(j) + 5 and q % 2)
        def d(c):
            for wx, wz in ((-.30, 0), (.02, 0)): r = ret(wx - .11, -.13, wx + .11, .13, .02); c.drawPath(r, F('#FFD86A' if on else '#26305E')); c.drawPath(r, S(.030)); c.drawLine(wx, -.13, wx, .13, S(.018))
        parede(Q, q, (x, y - .54 * s, z + .62 * s), s, d, (-.5, .3, -.25, .25)); wifi(Q, q, (x - .1, y - .3, z + 2.0 * s), on, .85 * s)
def pulse(Q, q, q0):
    """ring sent out by the set"""
    for d in (0, 5, 10):
        t = q - q0 - d
        if 0 <= t < 18: p, z, f = proj(q, (X, Y, Z + 1.2)); e = f / z * (.15 + t * .16); Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), e, e * .72), S(20, TR, (1 - t / 18) * .7)), c.drawPath(el(float(p[0]), float(p[1]), e, e * .72), S(11, '#FFD23F', 1 - t / 18))))
def show(Q, q, q0, face=None):
    on = q >= q0
    def f(c, W, H):
        if not on: c.drawPath(ret(-W, -H, W, H), F('#2A3354')); return
        t = q - q0
        if t < 4: c.drawPath(ret(-W, -H * (t + 1) / 5, W, H * (t + 1) / 5), F('#FFFFFF')); return
        bars(c, W, H)
    screen(Q, q, TVP, TVS, f)
def press(q0): return lambda q: (KNOB[0] + (.07 if q < q0 else .0), KNOB[1] - .05, KNOB[2])
@uma
def _owner():
    K = {0: dict(wE=1, wD=0, r=-55, inc=-4, D=(.44, .90)), CLIC: dict(inc=-14, ag=.12, ramp=2), 16: dict(inc=-2, ag=0), 24: dict(wE=0, E=(-.50, .50), D=(.46, .60), r=-10), 34: dict(D=(.60, -.40), pula=.06), 44: dict(pula=0, D=(.46, .60)), 60: dict(cab=8), 72: dict(cab=-7), 84: dict(cab=8), 96: dict(cab=-6)}
    return Ator2('moovo', [(0, (.62, .16, .10))], K, [(0, 'esperto'), (CLIC + 2, 'feliz'), (66, 'calmo'), (84, 'feliz')], 0, 104, U=.66, chao=.10, sombra=.5, sem=3, liE=press(CLIC), olhar=[(0, KNOB), (22, (X, 0, 1.2)), (60, (.1, -3, 1.5))])
@uma
def _folk():
    a = Ator2('bleu', [(0, (2.35, 2.7))], {0: dict(r=20), 30: dict(D=(.40, -.70), E=(-.42, .6), cab=-8), 54: dict(D=(.62, -.40), pula=.06), 62: dict(pula=0), 80: dict(D=(-.10, -.75), cab=8)}, [(0, 'neutro'), (28, 'confuso'), (60, 'bravo')], 0, 104, U=.56, sem=5, frente=phone)
    b = Ator2('rose', [(0, (1.55, 2.0))], {0: dict(r=-20), 34: dict(E=(-.24, -.10), D=(.24, -.10), cab=6), 62: dict(E=(-.6, -.45), D=(.6, -.45)), 80: dict(cab=-8)}, [(0, 'neutro'), (30, 'susto'), (60, 'furia')], 0, 104, U=.56, sem=7)
    return [a, b]
def phone(c, s, q):
    e = s.J['D']; r = ret(e[0] - .10, e[1] - .30, e[0] + .10, e[1] + .06, .03); c.drawPath(r, F('#1B2547')); c.drawPath(r, S(.035)); c.drawPath(ret(e[0] - .07, e[1] - .26, e[0] + .07, e[1] - .02, .01), F('#8A8EA4')); hand(c, (e[0], e[1] + .05))
def A(Q, q):
    windows(Q, q, lambda j: CUT + 4 * ORD.index(j)); pinta(Q, q, _folk()); show(Q, q, CLIC); pinta(Q, q, [_owner()]); pulse(Q, q, CLIC + 2)
    star(Q, q, (KNOB[0], KNOB[1] - .1, KNOB[2]), CLIC, 260, 6); shake_lines(Q, q, KNOB, CLIC, 11, .16, .45); titulo(Q, q, CLIC, 24, 'CLIC !', P=(.05, .2, 2.62), t=180, cor='#FFD23F'); titulo(Q, q, 30, 60, 'COUPÉ !', P=(.0, 3.0, 4.75), t=170, cor='#FF5A4A')
    tag(Q, q, LUI, 101, 'C’EST LUI !', (.62, .1, 2.08), -260, -300, 120)

def C(Q, q):
    windows(Q, q, lambda j: AGAIN + 2 + 2 * ORD.index(j)); show(Q, q, AGAIN); pinta(Q, q, _again()); pulse(Q, q, AGAIN + 1); star(Q, q, (KNOB[0], KNOB[1] - .1, KNOB[2]), AGAIN, 300, 6); titulo(Q, q, AGAIN + 2, 222, 'ENCORE !!', P=(.0, 1.0, 3.30), t=170, cor='#FFD23F')
@uma
def _again():
    h = Ator2('moovo', [(189, (.62, .16, .10))], {189: dict(wE=1, r=-50, inc=-12, D=(.44, .90)), 197: dict(inc=0), 203: dict(wE=0, E=(-.6, -.40), D=(.6, -.40), pula=.10, r=-10), 212: dict(pula=0, E=(-.5, .45), D=(.5, .45)), 226: dict(cab=8)}, [(189, 'feliz')], 189, 240, U=.66, chao=.10, sombra=.5, sem=3, liE=press(AGAIN - 5))
    t = Ator2('tech', [(189, (-1.50, 1.75)), (240, (-1.45, 1.70))], {189: dict(E=(-.24, -.15), D=(.24, -.15), r=20), 200: dict(E=(-.62, -.55), D=(.62, -.55), pula=.18, ramp=3), 207: dict(pula=0), 213: dict(pula=.14), 220: dict(pula=0), 230: dict(cab=9)}, [(189, 'grita'), (212, 'furia')], 189, 240, U=.60, sem=6)
    r = Ator2('rose', [(189, (1.60, 1.95))], {189: dict(E=(-.24, -.10), D=(.24, -.10)), 204: dict(E=(-.62, -.5), D=(.62, -.5)), 216: dict(cab=9)}, [(189, 'furia')], 189, 240, U=.56, sem=8)
    return [t, r, h]
cast('tech', ('#FFC08A', '#FF8A1F', '#D86A0C', '#8E4206'), '#3A2A20', '#201610', 'plana', cinto='#5A2E1A')

# ---- 7 o'clock, new cables
def clock(c, q):
    t = q - SEPT; sh = 9 * math.sin(t * 1.4) * math.exp(-max(0, t) / 14.) if t >= 0 else 0; k = 1 + (.22 * math.exp(-t * .25) if t >= 0 else 0); c.save(); c.scale(k, k); c.rotate(sh); m = 420 if t >= 0 else 420 - (SEPT - q) * 1.6
    c.drawPath(el(0, 0, .70, .70), F('#FFD23F')); c.drawPath(el(0, 0, .70, .70), S(.045)); c.drawPath(el(0, 0, .58, .58), F('#FFFFFF')); c.drawPath(el(0, 0, .58, .58), S(.030))
    for i in range(12): a = math.radians(30 * i); c.drawLine(.50 * math.sin(a), -.50 * math.cos(a), (.42 if i % 3 else .37) * math.sin(a), -(.42 if i % 3 else .37) * math.cos(a), S(.035))
    for a, L, w in ((m / 720 * 360, .27, .075), (m / 60 * 360, .42, .050)): a = math.radians(a); c.drawLine(0, 0, L * math.sin(a), -L * math.cos(a), S(w, '#E8283A' if t >= 0 else '#1B2547'))
    c.drawPath(el(0, 0, .055, .055), F(TR)); c.restore()
def coil(c, s, q):
    """old cable out, new cable in"""
    e, d = np.array(s.J['E'], float), np.array(s.J['D'], float)
    if q < CABLE + 8: P, k = d, '#8A5A4A'
    else: P, k = e, '#1EC8FF'
    for r in (.30, .22, .14): c.drawPath(el(float(P[0]), float(P[1]) + .16, r, r * .95), S(.085)); c.drawPath(el(float(P[0]), float(P[1]) + .16, r, r * .95), S(.045, k))
    hand(c, e); hand(c, d)
@uma
def _tech():
    t = Ator2('tech', [(88, (1.02, .62, 1.35))], {88: dict(r=20, E=(-.45, .20), D=(.45, .30)), CABLE: dict(D=(.72, -.20), E=(-.45, .10), inc=6), CABLE + 7: dict(D=(.50, .60), E=(-.80, -.35), inc=-8, ramp=3), 176: dict(E=(-.70, -.55), D=(.60, -.50), inc=0, cab=6), 184: dict(cab=-6)}, [(88, 'foco'), (CABLE + 7, 'orgulho'), (174, 'feliz')], 88, 189, U=.62, sombra=0, chao=1.35, sem=4, frente=coil)
    v = Ator2('violet', [(88, (-1.9, .55))], {88: dict(r=20, E=(-.2, .1), D=(.2, .1)), SEPT + 2: dict(E=(-.36, -.22), D=(.36, -.22), pula=.14, ramp=3), 120: dict(pula=0), 136: dict(cab=8)}, [(88, 'cansado'), (SEPT + 2, 'susto'), (134, 'triste')], 88, 189, U=.58, sem=8)
    g = Ator2('rose', [(88, (-.10, .35))], {88: dict(r=-20, E=(-.2, .1), D=(.2, .1)), SEPT + 4: dict(E=(-.36, -.22), D=(.36, -.22), pula=.14, ramp=3), 122: dict(pula=0), 150: dict(r=50, E=(-.4, .8), D=(.4, .8)), 176: dict(E=(-.6, -.5), D=(.6, -.5))}, [(88, 'neutro'), (SEPT + 4, 'grita'), (134, 'cansado'), (174, 'feliz')], 88, 189, U=.58, sem=11)
    return [t, v, g]
def B(Q, q):
    parede(Q, q, (-.85, 1.62, 3.12), .92, lambda c: clock(c, q), (-1.2, 1.2, -1.2, 1.2)); on = q < SEPT + 3 or q >= 178; wifi(Q, q, (-3.0, 3., 2.3), on, .9); wifi(Q, q, (1.9, 3., 2.35), on, .9); wifi(Q, q, (.55, 4.4, 2.6), on, .9)
    pinta(Q, q, _tech()); shake_lines(Q, q, (-.85, 1.5, 3.12), SEPT, 14, .8, 1.3, '#FFF6D0'); titulo(Q, q, SEPT + 1, 146, '7 H 00', P=(-.85, 1.5, 4.55), t=190, cor='#FFD23F')
    star(Q, q, (.55, .5, 2.7), CABLE + 7, 300); 
    if q >= CABLE + 8: titulo(Q, q, CABLE + 8, 189, 'CÂBLES NEUFS', P=(.95, .8, 4.15), t=104, cor='#8DF0FF')

# ---- identity parade
def heights(c):
    for i in range(6): y = 1.6 - i * .55; c.drawLine(-2.6, y, 2.6, y, S(.022, '#CFE0FF', .75)); [word(c, '%d' % (50 + 50 * i), x, y - .11, .17, '#CFE0FF', alfa=.85) for x in (-1.45, 1.45)]
CX, CY, CZ, CS = .14, .95, .22, 1.12
def ears(c): [c.drawLine(sx * .05, .02, sx * .46, -.52, S(w, k)) for w, k in ((.055, TR), (.026, '#F3F5FF')) for sx in (-1, 1)]
def suspect(Q, q):
    if q >= TV: parede(Q, q, (CX, CY + .02, CZ + 1.12), 1., ears, (-.6, .6, -.7, .1))
    def f(c, W, H):
        t = q - TV; c.drawPath(ret(-W, -H, W, H), F('#DCE6FF')); 
        for sx in (-1, 1): c.drawPath(el(sx * .15, -.05, .095, .115), F('#FFFFFF')); c.drawPath(el(sx * .15, -.05, .095, .115), S(.022)); c.drawPath(el(sx * .15 + (.045 if q > OWNER - 12 else -.02), -.01, .042, .050), F(TR)); c.drawLine(sx * .06, -.23, sx * .24, -.17, S(.026))
        c.drawPath(cur([(-.10, .20), (-.03, .15), (.04, .15), (.11, .20)]), S(.028)); k = (q % 40) / 40.; c.drawPath(el(.31, -.12 + .25 * k, .024, .036), F('#1EC8FF', 1 - k))
    screen(Q, q, (CX, CY, CZ), CS, f)
    def plate(c): r = ret(-.66, -.15, .66, .17, .03); c.drawPath(r, F('#F2303A')); c.drawPath(r, S(.030)); word(c, 'COUPABLE', 0, .01, .21, '#FFFFFF', 1.18)
    if TV <= q < OWNER + 4: parede(Q, q, (.12, CY - .30, 2.32), 1.15 * salta(q - TV, 1., .3, .5), plate, (-.8, .8, -.5, .3))
    if q < TV:                                                              # shadow before the reveal
        def sh(c): b = ret(-.72, -.55, .72, .58, .10); c.drawPath(b, F('#0C1230')); c.drawPath(b, S(.03)); r = ret(-.78, .42, .78, .86); c.drawPath(r, F('#0C1230')); word(c, '?', 0, .02, .80 + .05 * math.sin(q * .3), '#FFD23F')
        parede(Q, q, (CX - .02, CY - .62, CZ + .62), 1., sh, (-1., 1., -1.2, 1.))
def meter(c, s, q):
    e = s.J['D']; c.save(); c.translate(float(e[0]), float(e[1])); c.rotate(-8); r = ret(-.10, -.24, .26, .16, .04); c.drawPath(r, F('#F3F5FF')); c.drawPath(r, S(.036)); c.drawPath(ret(-.05, -.19, .21, -.02, .02), F('#1B2547')); a = math.radians(-60 + 120 * suav((q - 232) / 14.) + 6 * math.sin(q * 1.3)); c.drawLine(.08, -.03, .08 + .12 * math.sin(a), -.03 - .12 * math.cos(a), S(.022, '#FF3040')); c.drawLine(.26, -.12, .52, -.20, S(.05)); c.drawLine(.26, -.12, .52, -.20, S(.024, '#FFD23F')); c.restore(); hand(c, e)
@uma
def _parade():
    t = Ator2('tech', [(222, (-1.28, .20))], {222: dict(r=45, D=(.60, .30), E=(-.42, .8)), 240: dict(D=(.66, .10), inc=6), TV: dict(E=(-.55, -.55), D=(.62, .0), pula=.12, ramp=3), 276: dict(pula=0), 300: dict(r=30, E=(-.45, .5), cab=5)}, [(222, 'foco'), (238, 'uau'), (TV, 'feliz'), (300, 'esperto')], 222, 365, U=.62, sombra=.6, sem=4, frente=meter, olhar=[(222, (0, .9, 1.))])
    h = Ator2('moovo', [(222, (3.4, .15)), (298, (3.4, .15)), (OWNER, (1.32, .15)), (365, (1.32, .15))], {222: dict(r=-60), 298: dict(r=-60), OWNER + 2: dict(r=-14, E=(-.44, .80), D=(.52, -.30)), RIEN: dict(E=(-.24, -.12), D=(.24, -.12), pula=.10, ramp=3), 350: dict(pula=0, cab=6)}, [(222, 'feliz'), (OWNER + 4, 'sorri'), (330, 'confuso'), (RIEN, 'susto')], 222, 365, U=.66, sombra=.6, sem=3, olhar=[(298, (0, .8, 1.2)), (326, (0, .8, .9)), (RIEN, (.4, -3, 1.5))])
    return [t, h]
def G(Q, q):
    parede(Q, q, (0, 1.68, 1.9), 1., heights, (-2.7, 2.7, -1.9, 1.9)); suspect(Q, q); pinta(Q, q, _parade())
    if TV <= q < TV + 5: Q.pinta(lambda c: c.drawPath(ret(0, 0, 1080, 1920), F('#FFFFFF', .85 * (1 - (q - TV) / 5))))
    shake_lines(Q, q, (.1, .4, 1.), TV, 14, .8, 1.4, '#FFF6D0'); tag(Q, q, OWNER + 4, 365, 'IL L’IGNORAIT', (1.30, .1, 2.10), -330, -250, 100)
