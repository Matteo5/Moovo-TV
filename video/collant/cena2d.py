import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'commun'))
from moovo2d import *
from plano import *
import plano
X, Y, Z = TVP; HW, HH = .60 * TVS, .46 * TVS; CZ = Z + .53 * TVS; FY = Y - .31 * TVS - .10

def edge(q, dx=0.):                                                         # lower edge of the stocking, right side, where the hero holds it
    c = cover(q); return (X + HW * .98 + dx, FY - .04, CZ + HH * 1.06 - 2.12 * HH * c)
def show(Q, q, laugh=0.):
    col = COL <= q < GREY
    def f(c, W, H):
        c.drawPath(ret(-W, -H, W, H), F('#C8CEDA', 1, gl((0, -H), (0, H), ['#E8ECF4', '#9AA2B4'], None)))
        if col: t = q - COL; bars(c, W, H); [c.drawPath(pol([(0, 0), (2 * math.cos(a), 2 * math.sin(a)), (2 * math.cos(a + .17), 2 * math.sin(a + .17))]), F('#FFFFFF', .28)) for a in np.arange(0, 6.28, .45) + t * .04]
        anchor(c, W, H, q, 1. if q < SAUF else .0, laugh, not col)
        if not col: [c.drawLine(-W, y, W, y, S(.006, '#2A3040', .16)) for y in np.arange(-H, H, .035)]
        if GREY <= q < GREY + 5 or COL <= q < COL + 3: c.drawPath(ret(-W, -H, W, H), F('#FFFFFF', .8))
    screen(Q, q, TVP, TVS, f); parede(Q, q, (X, FY, CZ), 1., lambda c: nylon(c, HW, HH, cover(q), q), (-HW * 1.4, HW * 1.4, -HH * 2.1, HH * 1.5))

@uma
def _people():
    K = {0: dict(wE=1, wD=1, r=-50, inc=-10, ag=.12), 7: dict(ag=.30, inc=-14), CLAC: dict(wE=1, wD=1, ag=.62, ramp=3), 24: dict(wE=0, wD=0, E=(-.62, -.30), D=(.60, -.35), ag=0, inc=0, r=-12, pula=.10), 34: dict(pula=0, E=(-.70, .10), D=(.42, .55)), 50: dict(E=(-.80, .02), cab=8), 66: dict(E=(-.46, .55), D=(.46, .55), r=0, cab=-6), 96: dict(cab=6), 122: dict(r=-70, E=(-.30, .30), D=(-.10, .42), fr=10, cab=0), COL: dict(E=(-.62, -.40), D=(.62, -.40), pula=.10, r=-30, fr=0), 160: dict(pula=0), GREY: dict(E=(-.44, .85), D=(.44, .85), fr=4, cab=8, r=-40), SAUF: dict(E=(-.40, .90), D=(.22, -.10), cab=-8, r=-25)}
    P = [(0, (1.10, .10)), (CLAC, (1.10, .10)), (28, (1.26, .05)), (122, (1.26, .05)), (134, (.98, .0)), (230, (.98, .0))]
    h = Ator2('moovo', P, K, [(0, 'furia'), (CLAC, 'orgulho'), (66, 'feliz'), (120, 'foco'), (COL, 'uau'), (GREY + 2, 'confuso'), (SAUF + 4, 'duvida')], 0, 230, U=.66, sombra=.6, sem=3, liE=lambda q: edge(q, -.05), liD=lambda q: edge(q, .03), olhar=[(0, (X, .3, 1.2)), (22, (.2, -3, 1.5)), (44, (X, .3, 1.3)), (66, None), (120, (X, .2, 1.3))])
    m = Ator2('rose', [(0, (-1.72, .35))], {0: dict(E=(-.20, -.02), D=(.22, -.02), r=30), CLAC + 2: dict(E=(-.50, -.55), D=(.50, -.55), pula=.12, ramp=3), 28: dict(pula=0, E=(-.12, .20), D=(.12, .20)), 72: dict(cab=9), 84: dict(cab=-7), 96: dict(cab=9), 108: dict(cab=0)}, [(0, 'susto'), (CLAC + 2, 'feliz'), (70, 'sorri'), (COL, 'uau'), (GREY, 'confuso')], 0, 230, U=.60, sem=6, olhar=[(0, (X, .3, 1.3)), (70, (.6, -3, 1.4)), (120, (X, .3, 1.3))])
    k = Ator2('bleu', [(0, (-1.22, -.35))], {0: dict(r=40), CLAC + 3: dict(E=(-.55, -.60), D=(.55, -.60), pula=.22, ramp=3), 30: dict(pula=0, E=(-.45, .85), D=(.45, .85)), 76: dict(cab=-8), 90: dict(cab=8), 104: dict(cab=-6)}, [(0, 'uau'), (70, 'feliz'), (COL, 'uau'), (GREY, 'triste')], 0, 230, U=.40, sem=9, olhar=[(0, (X, .3, 1.3)), (70, (.6, -3, 1.2)), (120, (X, .3, 1.3))])
    return [m, k, h]
def A(Q, q):
    show(Q, q); pinta(Q, q, _people())
    P = (X + .4, FY - .1, CZ); star(Q, q, P, CLAC, 420); shake_lines(Q, q, P, CLAC, 13, .45, 1.1); titulo(Q, q, CLAC, 40, 'CLAC !', P=(.05, .2, 2.62), t=190, cor='#FFD23F')
def A2(Q, q):
    show(Q, q); pinta(Q, q, _people())
    titulo(Q, q, COL + 1, GREY - 2, 'EN COULEUR ?', P=(.05, .2, 2.50), t=118, cor='#FFD23F')
    if q >= SAUF + 8: exclama(Q, q, (1.02, 0, 2.30), SAUF + 9, '#FFFFFF', '?', 1.0, 24)

# ---- April 1st
def calendar(c, q):
    t = q - AVRIL; k = 1 + .25 * math.exp(-t * .5); c.save(); c.scale(k, k); c.drawPath(ret(-.78, -.86, .86, .96), SOMB(.5, .05)); b = pol(torto([(-.78, -.90), (.78, -.90), (.78, .92), (-.78, .92)], .010, .06)); c.drawPath(b, F('#FFFFFF')); c.drawPath(b, S(.030)); r = ret(-.78, -.90, .78, -.48); c.drawPath(r, F('#E8283A')); c.drawPath(r, S(.030)); word(c, 'AVRIL', 0, -.69, .34, '#FFFFFF', 1.35); word(c, '1', -.10, .22, 1.10, '#1B2547'); word(c, 'er', .34, -.10, .36, '#1B2547'); [(c.drawPath(ret(x - .03, -1.02, x + .03, -.80, .02), F('#5A6690')), c.drawPath(ret(x - .03, -1.02, x + .03, -.80, .02), S(.018))) for x in (-.45, 0, .45)]; c.restore()
def fish(c, x, y, k, q):
    c.save(); c.translate(x, y); c.rotate(-14 + 6 * math.sin(q * .5)); c.scale(k, k); b = cur([(-.46, 0), (-.16, -.22), (.22, -.14), (.36, 0), (.22, .15), (-.16, .22)], True); t = pol([(.28, 0), (.56, -.22), (.50, 0), (.56, .22)]); [(c.drawPath(z, S(.07)), c.drawPath(z, F(k_))) for z, k_ in ((t, '#FF8A1F'), (b, '#1EC8FF'))]; c.drawPath(el(-.24, -.04, .055, .055), F('#FFFFFF')); c.drawPath(el(-.25, -.04, .026, .026), F(TR)); c.drawPath(cur([(-.10, -.12), (-.04, 0), (-.10, .12)]), S(.022)); [c.drawPath(cur([(u, -.07), (u + .04, 0), (u, .07)]), S(.018, '#0C6A94')) for u in (.04, .14)]; c.restore(); w = ret(x - .09, y - .24 * k - .05, x + .09, y - .24 * k + .05); c.drawPath(w, F('#FFF0C4', .9)); c.drawPath(w, S(.014))
@uma
def _victim():
    return Ator2('moovo', [(230, (1.0, .10))], {230: dict(r=180, E=(-.50, .80), D=(.50, .80)), 252: dict(r=180, cab=0), 258: dict(r=-20, E=(-.24, -.10), D=(.24, -.10), pula=.10, ramp=3), 266: dict(pula=0, cab=6)}, [(230, 'uau'), (254, 'grita')], 230, 282, U=.70, sombra=.6, sem=3, frente=lambda c, s, q: fish(c, 0, .62, .62, q) if q < 254 else None)
def B(Q, q):
    show(Q, q, 1.); parede(Q, q, (.50, 2.24, 3.02), .86, lambda c: calendar(c, q), (-1.3, 1.3, -1.4, 1.3)); pinta(Q, q, [_victim()]); shake_lines(Q, q, (.50, 2.2, 3.0), AVRIL, 14, .9, 1.7, '#FFF6D0')
    if q >= 256: titulo(Q, q, 256, 282, 'HA HA HA !', P=(.35, 2.2, 4.12), t=128, cor='#FFFFFF')

# ---- one channel for a whole country
def drop(i): return 70 + (0, 6, 3, 12, 9, 15, 18)[i]
def flat(c, i, q):
    lv = 1 if q > 114 else suav((q - drop(i)) / 5.); y = -.55 * (1 - lv)
    r = np.random.default_rng(i); c.drawPath(ret(-.42, -.42, .42, .42), F('#FFD98A', 1, gl((0, -.4), (0, .4), ['#FFE6A8', '#F0A848'], None))); on = q >= SEULE
    c.save(); c.translate(-.06 if i % 2 else .08, .06); b = ret(-.24, -.20, .24, .20, .03); c.drawPath(b, F('#8A4E2E')); c.drawPath(b, S(.022)); s = ret(-.19, -.15, .19, .15, .03); c.save(); c.clipPath(s, doAntiAlias=True); c.drawPath(s, F('#DCE2EE'))
    if on and (q - SEULE) % 30 < 18: c.drawPath(s, F('#1EC8FF')); word(c, '1', 0, 0, .30, '#FFFFFF')
    else: anchor(c, .19, .15, q + i, 0, 1.)
    c.restore(); c.drawPath(s, S(.018)); c.translate(0, y); n = pol([(-.26, -.22), (.26, -.22), (.27, .23), (-.27, .23)]); c.drawPath(n, F('#D88A5E', .30)); c.drawPath(cur([(-.08, -.21), (-.06, -.33), (.06, -.37), (.20, -.32), (.18, -.27), (.06, -.27), (.05, -.21)], True), F('#D88A5E')); c.drawPath(cur([(-.08, -.21), (-.06, -.33), (.06, -.37), (.20, -.32), (.18, -.27), (.06, -.27), (.05, -.21)], True), S(.018)); c.restore()
    for k in range(2):
        x = (-.27, .28)[k] + .03 * r.normal(); j = .015 * math.sin(q * .3 + i + k); h = el(x, .26 + j, .10, .10); b = cur([(x - .15, .46), (x - .10, .37 + j), (x + .10, .37 + j), (x + .15, .46)]); c.drawPath(b, F(TRAIL[(i + k) % 5])); c.drawPath(b, S(.02)); c.drawPath(h, F(('#5A3A2A', '#2E2A40', '#C8642E')[(i + k) % 3])); c.drawPath(h, S(.02))
    c.drawLine(0, -.42, 0, -.22, S(.02)); c.drawPath(ret(-.42, -.42, .42, .42), S(.02))
def hang(c, s, q):
    e = s.J['E']; z = cur([(e[0] - .07, e[1]), (e[0] - .10, e[1] + .40), (e[0] - .05, e[1] + .62), (e[0] - .26, e[1] + .74), (e[0] - .24, e[1] + .84), (e[0] + .06, e[1] + .82), (e[0] + .10, e[1] + .42), (e[0] + .07, e[1])], True, .8); c.drawPath(z, F('#D88A5E', .95)); c.drawPath(z, S(.034)); hand(c, e)
@uma
def _street():
    h = Ator2('moovo', [(264, (.62, -.35))], {264: dict(r=150, E=(-.55, .45), D=(.44, .92)), 272: dict(r=150), 283: dict(r=16, cab=4), 300: dict(cab=-6, D=(.60, .30), E=(-.60, .45)), 312: dict(D=(.66, -.05), cab=6)}, [(264, 'uau'), (278, 'cansado'), (SEULE, 'confuso'), (314, 'cansado')], 264, 331, U=.62, sombra=.6, sem=3, frente=hang)
    return [h]
def C(Q, q):
    for i, (x, z) in enumerate(plano.WIN): parede(Q, q, (x, 1.49, z), 1., lambda c, i=i: flat(c, i, q), (-.5, .5, -.5, .5))
    pinta(Q, q, _street())
def W1(Q, q):
    for i, (x, z) in enumerate(plano.WIN): parede(Q, q, (x, 1.49, z), 1., lambda c, i=i: flat(c, i, q), (-.5, .5, -.5, .5))
    for i, (x, z) in enumerate(plano.WIN):
        if drop(i) + 4 <= q < drop(i) + 12: shake_lines(Q, q, (x, 1.4, z), drop(i) + 4, 9, .42, .62, '#FFF6D0')
    tag(Q, q, TRAP + 6, 114, 'C’EST UN PIÈGE', (.05, 1.4, 3.86), 160, -330, 100)
