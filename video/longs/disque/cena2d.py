import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2d import *
from plano import CLIPES
RED, GRN, GLD, WHT = '#FF5A4A', '#8DF0A0', '#FFD23F', '#FFFFFF'
cast('juge', ('#7A5AE0', '#4A2AA8', '#361E84', '#20104E'), '#F3F5FF', '#C8D0EC', botoes='#FFD23F', bolso=False)
bonecos.YH['casque'] = bonecos.YH['coco']; bonecos.HAT['casque'] = lambda c, p: bonecos.redondo(c, p, ('#F3F5FF', '#FFFFFF', '#B8C4E8'), faixa='#C8D4F4', ab=.555, cp=.445, h=.31)
def specs(c, p):
    """glasses drawn as a hat, so they follow the eyes when the head turns"""
    if p.costas: return
    m = (p.vira or 0) + (p.dex or 0); sep = .285 * (1 - .55 * abs(p.vira or 0)); y = .035 + (p.sobe or 0) + (p.dey or 0); c.save(); c.translate(-(p.vira or 0) * .55, 0); c.rotate(p.dang or 0); [(c.drawPath(el(m + i * .165, y, .148, .148), S(.036, '#1B2547')), c.drawArc(skia.Rect.MakeLTRB(m + i * .165 - .10, y - .10, m + i * .165 + .10, y + .10), 200, 50, False, S(.022, '#FFFFFF', .8))) for i in (-1, 1)]; c.drawLine(m - .02, y - .01, m + .02, y - .01, S(.036, '#1B2547')); c.restore()
bonecos.YH['specs'] = 0.; bonecos.HAT['specs'] = specs
cast('info', ('#8FF0E0', '#22C8B0', '#149C88', '#0A6658'), '#C8642E', '#8A3E18', 'specs', botoes='#F3F5FF')
cast('maire', ('#8A94B8', '#3E4A7A', '#2C3560', '#182044'), '#B8BCCC', '#8A8EA4', botoes='#FFD23F')
cast('chefd', ('#FFC08A', '#FF7A1F', '#D85A0C', '#8E3A06'), '#5A3A2A', '#3A2418', 'casque', botoes='#2A2E4A', bolso=False)
def glint(Q, q, P, q0, per=16, r=120):
    t = (q - q0) % per
    if q >= q0 and t < 7: w = proj(q, P)[0]; Q.estrela(float(w[0]), float(w[1]), r * math.sin(math.pi * t / 7.), '#FFFFFF', 1, 20, 4)
def btc(c, x, y, r, sq=1.):
    c.save(); c.translate(x, y); c.scale(r * max(.12, abs(sq)), r); c.drawPath(el(0, 0, 1, 1), F('#FF9A1F')); c.drawPath(el(0, 0, 1, 1), S(.17)); c.drawPath(el(0, 0, .74, .74), S(.08, '#FFD98A')); [c.drawLine(a, b, a, b + .16, S(.12, WHT)) for a in (-.12, .12) for b in (-.62, .46)]; word(c, 'B', .02, 0, 1.05, WHT, .8); c.restore()
def bgd(c, a, b, w=1.3, h=.95): c.drawPath(ret(-w, -h, w, h), F(a, 1, gl((-w, -h), (w, h), [a, b], None)))
def euros(q, q0, q1, top): return '{:,}'.format(int(top * suav((q - q0) / float(q1 - q0)))).replace(',', ' ')
def confete(Q, q, Q0):
    R = np.random.RandomState(3); L = [(R.uniform(0, 1080), R.uniform(-600, 0), R.uniform(24, 40), TRAIL[i % 5], R.uniform(0, 6)) for i in range(46)]
    Q.pinta(lambda c: [(c.save(), c.translate(x + 26 * math.sin(q * .2 + o), y + v * (q - Q0)), c.rotate(q * 11 + o * 50), c.drawPath(ret(-13, -8, 13, 8, 2), F(k)), c.restore()) for x, y, v, k, o in L])
def gavel(c, x, y, a): c.save(); c.translate(x, y); c.rotate(a); [c.drawLine(0, 0, .55, 0, S(w, k)) for w, k in ((.13, TR), (.07, '#A8683A'))]; b = ret(.42, -.24, .72, .24, .04); c.drawPath(b, F('#C88A54')); c.drawPath(b, S(.045)); [c.drawPath(ret(.40, y0, .74, y0 + .07), F(GLD)) for y0 in (-.17, .10)]; c.restore()
def wig(c): [(c.drawPath(el(x, y, r, r), S(.05)), ) for x, y, r in WG]; [c.drawPath(el(x, y, r, r), F('#F3F5FF')) for x, y, r in WG]
WG = [(-.50, -.05, .13), (-.52, .18, .13), (.50, -.05, .13), (.52, .18, .13), (-.40, -.28, .16), (.40, -.28, .16), (-.18, -.42, .18), (.18, -.42, .18)]
def J_(K, C, a, b, hit=9999):
    def f(c, s, q): wig(c); h = s.J['D']; H = hit if isinstance(hit, tuple) else (hit,); t = q - ([x for x in H if q >= x - 6] or [9999])[-1]; an = -80 if t < -4 else (-80 + 95 * suav((t + 4) / 4.) if t < 0 else (15 - 60 * suav((t - 5) / 10.) if t > 5 else 15)); gavel(c, float(h[0]), float(h[1]), an); hand(c, h)
    return A_('juge', (0, 2.05), K, C, a, b, U=.78, sem=11, frente=f, base=lambda q: (0, 0, .62), chao=False, sombra=0)
def purse(c, x, y): z = cur([(x - .18, y - .32), (x - .42, y), (x - .40, y + .32), (x, y + .42), (x + .40, y + .32), (x + .42, y), (x + .18, y - .32)], True, .8); c.drawPath(z, F('#3CC88A')); c.drawPath(z, S(.05)); b = ret(x - .20, y - .38, x + .20, y - .27, .04); c.drawPath(b, F(GLD)); c.drawPath(b, S(.035)); word(c, '€', x, y + .06, .40, WHT, .5)
def stripes(c, full=1):
    [(c.drawPath(ret(-.255, y, .255, y + .11, .02), F('#F6FAFF')), c.drawPath(ret(-.255, y, .255, y + .11, .02), S(.018))) for y in (.86, 1.14)]
G_ = lambda c, s, q: glasses(c)
def I_(P, K, C, a, b, U=.68, more=None, **k): return A_('info', P, K, C, a, b, U=U, sem=4, frente=lambda c, s, q: (more and more(c, s, q)), **k)
def hdd(c, x=0, y=0, k=1., rot=0, lab=None, col='#C8D4F0', glow=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    if glow > 0: [c.drawPath(ret(-.36 - d, -.48 - d, .36 + d, .48 + d, .08 + d), F('#8DF0FF', .22 * glow)) for d in (.05, .11, .18)]
    b = ret(-.36, -.48, .36, .48, .07); c.drawPath(b, F(col, 1, gl((-.4, -.5), (.4, .5), ['#F3F7FF', col, '#8E9CC8'], None))); c.drawPath(b, S(.055)); c.drawPath(el(0, -.12, .27, .27), F('#EAF1FF')); c.drawPath(el(0, -.12, .27, .27), S(.03)); c.drawPath(el(0, -.12, .16, .16), S(.015, '#9FB0DC')); c.drawPath(el(0, -.12, .07, .07), F('#5A6690')); c.drawLine(.24, .20, .04, -.06, S(.055)); c.drawLine(.24, .20, .04, -.06, S(.025, '#A9B8E0'))
    z = ret(-.27, .23, .27, .42, .02); c.drawPath(z, F(WHT if not lab else lab[1])); c.drawPath(z, S(.022)); word(c, lab[0] if lab else 'DISQUE DUR', 0, .325, .105 if lab else .075, WHT if lab else TR, .5); [c.drawPath(el(a, d, .018, .018), F('#5A6690')) for a in (-.31, .31) for d in (-.43, .43)]; c.restore()
def drive(side='D', k=.62, **o): return lambda c, s, q: (hdd(c, float(s.J[side][0]), float(s.J[side][1]) - .22, k, **o), hand(c, s.J[side]))
def fly(A, B, u, h): return tuple(np.array(A) * (1 - u) + np.array(B) * u + np.array([0, 0, 4 * h * u * (1 - u)]))
def fling(Q, q, q0, d, A, B, h=.7, k=.7):
    u = (q - q0) / float(d)
    if 0 <= u < 1: parede(Q, q, fly(A, B, u, h), k, lambda c: hdd(c, 0, 0, 1, 40 * (q - q0) * .6), (-.7, .7, -.7, .7))
def dollar(c, x, y, k, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); b = ret(-.5, -.26, .5, .26, .04); c.drawPath(b, F('#8DF0A0')); c.drawPath(b, S(.06)); c.drawPath(ret(-.42, -.19, .42, .19, .03), S(.025, '#249A66')); c.drawPath(el(0, 0, .15, .15), F('#249A66')); word(c, '$', 0, 0, .24, WHT, .2); c.restore()
def burst(Q, q, P, q0, n=16, life=26, fn=None):
    t = q - q0
    if 0 <= t < life:
        R = np.random.RandomState(5)
        for i in range(n): a, v, sp = R.uniform(-1.1, 1.1), R.uniform(.10, .19), R.uniform(-14, 14); w = (P[0] + math.sin(a) * v * .8 * t, P[1] - .02 * t, P[2] + math.cos(a) * v * t - .0045 * t * t); parede(Q, q, w, 1., lambda c: (fn or dollar)(c, 0, 0, .50, sp * t), (-.6, .6, -.6, .6))
# ---- A1: hook
@uma
def _a1(): return [I_([(0, (-1.10, .60)), (20, (-.72, .55)), (100, (-.74, .55))], {0: dict(r=45, E=(-.4, .5), D=(.55, -.35)), 14: dict(D=(.35, -.75), cab=-6), 22: dict(D=(.78, -.30), inc=8), 34: dict(r=0, inc=0, E=(-.30, .52), D=(.30, .52), cab=6), 50: dict(E=(-.62, -.45), D=(.62, -.45), pula=.14), 66: dict(pula=0, cab=-8), 78: dict(E=(-.24, -.05), D=(.24, -.05), cab=7), 90: dict(cab=-6)}, [(0, 'calmo'), (30, 'orgulho'), (50, 'susto'), (78, 'grita')], 0, 100, more=lambda c, s, q: q < 22 and drive('D', .75)(c, s, q))]
def A1(Q, q): fling(Q, q, 22, 14, (-.15, .5, 1.75), (.62, .60, 1.15), .5, .75); burst(Q, q, (.62, .30, 1.15), 48); burst(Q, q, (.62, .30, 1.15), 74); pinta(Q, q, _a1()); shake_lines(Q, q, (.62, .4, 1.2), 36, 10, .35, .8, WHT); big(Q, q, 4, 40, 'POUBELLE !', 290, 160, WHT); big(Q, q, 46, 100, '1 MILLIARD DE $', 290, 140, GLD)
# ---- A2: he knows where it is
@uma
def _a2(): return [I_([(100, (-1.9, .3)), (122, (-.62, .30)), (203, (-.60, .30))], {100: dict(r=60, E=(-.4, .5), D=(.45, .2)), 124: dict(r=30, D=(.62, -.55), cab=-7), 146: dict(cab=6), 156: dict(r=0, D=(.24, -.02), E=(-.4, .4), cab=8), 180: dict(E=(-.62, -.15), D=(.62, -.15), cab=-8)}, [(100, 'foco'), (124, 'uau'), (156, 'triste'), (180, 'cansado')], 100, 203), A_('chefd', [(140, (2.2, .5)), (156, (.80, .45)), (203, (.78, .45))], {140: dict(r=-50, E=(-.5, .1), D=(.4, .5)), 157: dict(r=-20, E=(-.72, -.35), cab=-5), 176: dict(cab=6)}, [(140, 'foco'), (157, 'furia')], 140, 203, U=.70, sem=8, frente=lambda c, s, q: stripes(c))]
def A2(Q, q): pinta(Q, q, _a2()); tag(Q, q, 108, 152, 'IL EST LÀ !', (.10, 3.6, 2.2), -160, -400, 124, '#1E8CFF'); big(Q, q, 156, 203, 'INTERDIT !', 290, 170, RED)
# ---- B1: 2009, the bedroom
def scr09(c, q):
    bgd(c, '#141B4A', '#1E50D8', .55, .40); [c.drawLine(-.46, -.28 + .10 * i, -.46 + .12 + .5 * abs(math.sin(i * 2.3 + (q // 6))), -.28 + .10 * i, S(.03, '#8DF0A0')) for i in range(4)]; btc(c, .22, .14, .14, math.cos(q * .25))
@uma
def _b1(): return [I_((-.95, .55), {203: dict(r=30, E=(-.4, .5), D=(.45, .2)), 222: dict(cab=6), 246: dict(D=(.66, .02), E=(-.35, .3)), **{262 + 6 * i: dict(D=((.62, -.02), (.70, .10))[i % 2]) for i in range(4)}, 288: dict(E=(-.62, -.4), D=(.62, -.4), r=10, cab=-6), 306: dict(cab=7)}, [(203, 'sorri'), (250, 'foco'), (284, 'feliz')], 203, 322)]
def B1(Q, q):
    parede(Q, q, (.10, .82, 1.54), 1., lambda c: (c.save(), c.clipPath(ret(-.50, -.34, .50, .34, .03)), scr09(c, q), c.restore()), (-.55, .55, -.4, .4)); pinta(Q, q, _b1())
    for i in range(12):
        t = q - 276 - 3.6 * i
        if 0 <= t < 26: a = -1.0 + 2.0 * ((i * 5) % 12) / 11.; parede(Q, q, (.10 + a * .06 * t, .60, 1.7 + .13 * t - .0052 * t * t), 1., lambda c: btc(c, 0, 0, .15, math.cos(q * .4 + i)), (-.25, .25, -.25, .25))
    big(Q, q, 204, 244, 'PAYS DE GALLES', 290, 130, WHT); big(Q, q, 246, 276, '2009', 290, 190, GLD); big(Q, q, 278, 322, '+1 +1 +1…', 290, 150, '#FF9A1F')
# ---- B2 / B3: eight thousand coins, not even a sandwich
@uma
def _b2(): return [I_((-.78, .55), {322: dict(r=20, E=(-.4, .5), D=(.62, -.2)), 336: dict(cab=6, D=(.70, -.35)), 352: dict(cab=-6), 368: dict(r=0, E=(-.62, -.1), D=(.62, -.1)), 388: dict(E=(-.72, .05), D=(.72, .05), cab=8)}, [(322, 'orgulho'), (368, 'duvida'), (388, 'cansado')], 322, 400)]
def B2(Q, q): pinta(Q, q, _b2()); [glint(Q, q, P, 324 + o, 18, 130) for P, o in (((.4, 1.0, 1.35), 0), ((.8, .9, .7), 8))]; big(Q, q, 332, 367, '8 000 BITCOINS', 290, 134, '#FF9A1F'); big(Q, q, 380, 400, '= 0 €', 290, 190, RED)
def sandwich(c, x, y, k=1.):
    c.save(); c.translate(x, y); c.scale(k, k); Z = [(cur([(-.46, .12), (-.44, .30), (.44, .30), (.46, .12)], True, .5), '#E0A050'), (ret(-.48, .04, .48, .14, .04), '#F2303A'), (cur([(-.52, .06), (-.35, -.06), (-.15, .06), (.05, -.06), (.25, .06), (.45, -.05), (.52, .06), (0, .10)], True), '#3CC88A'), (ret(-.47, -.10, .47, -.01, .03), '#FFD23F'), (cur([(-.46, -.08), (-.40, -.30), (0, -.40), (.40, -.30), (.46, -.08)], True, .7), '#F0B868')]
    [(c.drawPath(z, F(k_)), c.drawPath(z, S(.04))) for z, k_ in Z]; [c.drawPath(el(a, b, .022, .014), F('#FFF6E0')) for a, b in ((-.2, -.24), (0, -.30), (.2, -.23), (.08, -.18))]; c.restore()
@uma
def _b3(): return [A_('jaune2', (.42, 1.30), {400: dict(r=-15, E=(-.4, .3), D=(.45, -.05)), 412: dict(D=(.60, -.45), cab=6), 422: dict(cab=-9, E=(-.62, -.1)), 430: dict(cab=9), 438: dict(cab=-9)}, [(400, 'neutro'), (418, 'furia')], 400, 443, U=.72, sem=5, frente=lambda c, s, q: (sandwich(c, float(s.J['D'][0]) + .05, float(s.J['D'][1]) - .22, .62), hand(c, s.J['D']))), I_((-.75, .15), {400: dict(r=40, E=(-.4, .5), D=(.60, .05)), 420: dict(cab=6), 432: dict(cab=10, D=(.45, .35))}, [(400, 'feliz'), (424, 'triste')], 400, 443, more=lambda c, s, q: (btc(c, float(s.J['D'][0]), float(s.J['D'][1]) - .10, .15), hand(c, s.J['D'])))]
def B3(Q, q): pinta(Q, q, _b3()); big(Q, q, 414, 443, 'MÊME PAS ÇA !', 290, 144, RED)
# ---- C1 / C2 / C3: two identical drives, the wrong one goes
@uma
def _c1(): return [I_((.0, 1.55), {443: dict(r=0, E=(-.4, .4), D=(.4, .4)), 456: dict(E=(-.62, .2), D=(.62, .2), cab=6), 476: dict(cab=-6), 494: dict(E=(-.3, .55), D=(.3, .55), inc=6), 514: dict(E=(-.70, -.28), D=(.70, -.28), inc=0), 530: dict(cab=8), 546: dict(cab=-8)}, [(443, 'sorri'), (494, 'foco'), (516, 'uau'), (532, 'confuso')], 443, 561, U=.76, more=lambda c, s, q: q >= 510 and (drive('E', .80)(c, s, q), drive('D', .80)(c, s, q)))]
def C1(Q, q): pinta(Q, q, _c1()); big(Q, q, 444, 470, 'ÉTÉ 2013', 290, 164, WHT); big(Q, q, 472, 512, 'GRAND TRI', 290, 160, GRN); big(Q, q, 520, 561, 'IDENTIQUES ?!', 290, 146, GLD)
@uma
def _c2(): return [I_((.0, 1.0), {561: dict(r=0, E=(-.62, .0), D=(.4, .5)), 580: dict(cab=-6), 592: dict(E=(-.4, .5), D=(.62, -.1), cab=6), 612: dict(E=(-.62, -.35), D=(.62, -.35)), 630: dict(cab=-7)}, [(561, 'neutro'), (612, 'feliz')], 561, 645, U=.56)]
def C2(Q, q):
    pinta(Q, q, _c2()); k = lambda a: salta(q - a, 1., .3, .5) if q >= a else 0
    k(563) > 0 and parede(Q, q, (-.85, .75, 1.52), 1.1 * k(563), lambda c: hdd(c), (-.6, .6, -.7, .7)); k(588) > 0 and parede(Q, q, (.85, .75, 1.52 + .04 * math.sin(q * .25)), 1.1 * k(588), lambda c: hdd(c, glow=min(1, max(0, (q - 606) / 8.)) * (.75 + .25 * math.sin(q * .4))), (-.8, .8, -.9, .9)); q >= 612 and [glint(Q, q, P, 612 + o, 16, 140) for P, o in (((1.1, .6, 1.9), 0), ((.6, .6, 1.2), 7))]; big(Q, q, 563, 586, 'VIDE', 290, 180, WHT); big(Q, q, 608, 645, '8 000 BITCOINS', 290, 134, '#FF9A1F')
@uma
def _c3(): return [I_((-.74, .55), {645: dict(r=45, E=(-.35, .3), D=(.55, -.35)), 654: dict(D=(.35, -.75), cab=-6), 660: dict(D=(.78, -.30), inc=8), 670: dict(r=0, inc=0, E=(-.30, .52), D=(.30, .52), cab=6), 680: dict(cab=-6)}, [(645, 'calmo'), (668, 'orgulho')], 645, 686, more=lambda c, s, q: q < 660 and drive('D', .75, glow=.8)(c, s, q))]
def C3(Q, q): fling(Q, q, 660, 9, (-.15, .5, 1.75), (.62, .60, 1.15), .4, .75); pinta(Q, q, _c3()); shake_lines(Q, q, (.62, .4, 1.2), 669, 12, .35, .9, WHT); big(Q, q, 647, 667, 'DEVINE…', 290, 170, WHT); big(Q, q, 669, 686, 'LE MAUVAIS !', 290, 150, RED)
# ---- D1 / D2: the price takes off, he opens the drawer
def chart(c, q):
    bgd(c, '#141B4A', '#3A1E6A', 1.45, 1.05); [c.drawLine(-1.4, y, 1.4, y, S(.010, '#5A6AD0')) for y in (-.6, -.2, .2, .6)]; u = min(1, max(0, (q - 688) / 50.)); X = np.linspace(-1.3, 1.25, 40); R = np.random.RandomState(6); Y = .72 - 1.45 * np.clip((X + .1) / 1.35, 0, 1) ** 1.7 + R.uniform(-.03, .03, 40); n = max(2, int(40 * u)); p = skia.Path(); p.moveTo(float(X[0]), float(Y[0])); [p.lineTo(float(a), float(b)) for a, b in zip(X[1:n], Y[1:n])]; c.drawPath(p, S(.14)); c.drawPath(p, S(.075, '#8DF0A0')); btc(c, float(X[n - 1]), float(Y[n - 1]), .17, 1.); btc(c, -1.12, -.74, .15); word(c, 'BITCOIN', -.45, -.74, .19, WHT, 1.)
@uma
def _d1(): return [I_((-.90, .65), {686: dict(r=20, E=(-.4, .5), D=(.4, .5)), 704: dict(D=(.62, -.5), cab=-6), 722: dict(cab=6), 733: dict(r=0, E=(-.62, -.5), D=(.62, -.5), pula=.20), 744: dict(cab=-6)}, [(686, 'neutro'), (704, 'uau'), (733, 'feliz')], 686, 750), A_('rose', (.95, .75), {686: dict(r=-20, E=(-.4, .5), D=(.4, .5)), 708: dict(E=(-.62, -.45), cab=6), 733: dict(E=(-.62, -.5), D=(.62, -.5), pula=.16)}, [(686, 'sorri'), (708, 'uau'), (733, 'feliz')], 686, 750, U=.66, sem=7)]
def D1(Q, q): parede(Q, q, (0, 2.15, 2.75), 1., lambda c: (c.save(), c.clipPath(ret(-1.42, -1.02, 1.42, 1.02, .03)), chart(c, q), c.restore()), (-1.5, 1.5, -1.1, 1.1)); pinta(Q, q, _d1()); q >= 732 and confete(Q, q, 726); big(Q, q, 690, 728, 'PLUS TARD…', 270, 150, WHT); big(Q, q, 732, 750, 'ÇA S’ENVOLE !', 270, 146, GRN)
@uma
def _d2(): return [I_((.0, 1.55), {750: dict(r=0, E=(-.62, -.3), D=(.62, -.3), pula=.08), 762: dict(pula=0, E=(-.3, .55), D=(.3, .55), inc=6), 772: dict(inc=0, D=(.62, -.25), E=(-.3, .4)), 784: dict(cab=8), 791: dict(E=(-.24, -.05), cab=-4)}, [(750, 'feliz'), (776, 'duvida'), (790, 'susto')], 750, 798, U=.76, more=lambda c, s, q: q >= 770 and drive('D', .80, lab=('VIDE', '#F2303A') if q >= 786 else None)(c, s, q))]
def D2(Q, q): pinta(Q, q, _d2()); big(Q, q, 752, 770, 'VITE !', 290, 170, WHT); big(Q, q, 788, 798, 'OH NON…', 290, 170, RED)
# ---- E1 / E2: the mountain of rubbish
@uma
def _e1(): return [I_((-.55, .0), {798: dict(r=0, E=(-.24, -.05), D=(.24, -.05), cab=8), 822: dict(r=170, E=(-.4, .4), D=(.4, .4), cab=0), 862: dict(E=(-.62, -.45), D=(.62, -.45)), 900: dict(E=(-.72, -.1), D=(.72, -.1)), 916: dict(r=20, cab=8)}, [(798, 'triste'), (916, 'cansado')], 798, 931)]
def E1(Q, q):
    pinta(Q, q, _e1()); tag(Q, q, 808, 856, 'QUELQUE PART…', (1.25, 3.0, 1.9), 40, -520, 100, '#1E8CFF')
    if 858 <= q: big(Q, q, 858, 931, (euros(q, 858, 884, 1400000) if q < 884 else '1 400 000'), 270, 170, GLD); big(Q, q, 886, 931, 'TONNES !', 440, 150, WHT)
def plan2(c, s, q): z = ret(-.40, .70, .40, 1.22, .02); c.drawPath(z, F('#FFF6E0')); c.drawPath(z, S(.04)); [c.drawPath(ret(a, b, a + .20, b + .16), S(.018, '#7A8AC8')) for a in (-.34, -.10, .14) for b in (.76, .98)]; c.drawPath(ret(.14, .98, .34, 1.14), F('#FF5A4A')); [c.drawLine(.18, 1.01 + d, .30, 1.11 - d, S(.03, WHT)) for d in (0, .10)]; hand(c, s.J['E']); hand(c, s.J['D'])
@uma
def _e2(): return [A_('chefd', (.72, .45), {931: dict(r=0, E=(-.38, .95), D=(.38, .95)), 946: dict(cab=6), 962: dict(cab=-6), 972: dict(cab=6), 986: dict(cab=-4)}, [(931, 'esperto'), (969, 'orgulho')], 931, 999, U=.72, sem=8, frente=lambda c, s, q: (stripes(c), plan2(c, s, q)), fala=(931, 995)), I_((-.80, .55), {931: dict(r=30, E=(-.4, .5), D=(.4, .5)), 952: dict(D=(.24, -.02), cab=-6), 972: dict(E=(-.62, -.45), D=(.62, -.45), cab=6)}, [(931, 'duvida'), (970, 'feliz')], 931, 999)]
def E2(Q, q): pinta(Q, q, _e2()); big(Q, q, 934, 964, 'L’EX-CHEF SAIT !', 290, 130, WHT); big(Q, q, 967, 999, 'DANS CE COIN !', 290, 136, GRN)
# ---- F1 / F2: AI and robot dogs
def eye(c, q):
    c.drawPath(ret(-.52, -.32, .52, .32, .12), F('#141B36')); x = .22 * math.sin(q * .16); [(c.drawPath(el(sx * .22 + x * .3, 0, .13, .13), F('#8DF0FF')), c.drawPath(el(sx * .22 + x * .5, 0, .055, .055), F('#141B36'))) for sx in (-1, 1)]; hit_ = (q - 1012) % 24 < 5; c.drawPath(ret(-.16, .19, .16, .24, .02), F('#8DF0A0' if hit_ else '#FF5A4A'))
JUNK = ('can', 'box', 'duck', 'shoe', 'fish')
def junk(c, n):
    if n == 0: b = ret(-.13, -.24, .13, .20, .04); c.drawPath(b, F('#FF3EA5')); c.drawPath(b, S(.04)); c.drawPath(ret(-.13, -.08, .13, .04), F(WHT))
    elif n == 1: b = ret(-.24, -.20, .24, .20, .02); c.drawPath(b, F('#D89A5E')); c.drawPath(b, S(.04)); c.drawLine(0, -.20, 0, .20, S(.05, '#F0C890'))
    elif n == 2: b = cur([(-.26, .0), (-.10, .02), (-.08, -.22), (.10, -.26), (.14, -.02), (.28, -.06), (.20, .20), (-.18, .20)], True); c.drawPath(b, F('#FFD23F')); c.drawPath(b, S(.04)); c.drawPath(el(.04, -.14, .025, .03), F(TR)); z = pol([(.12, -.14), (.26, -.10), (.12, -.05)]); c.drawPath(z, F('#FF8A1F')); c.drawPath(z, S(.025))
    elif n == 3: b = cur([(-.26, -.16), (-.06, -.18), (.0, .0), (.26, .06), (.28, .20), (-.26, .20)], True, .6); c.drawPath(b, F('#1EC8FF')); c.drawPath(b, S(.04)); c.drawLine(-.26, .16, .28, .16, S(.05, WHT))
    else: c.drawLine(-.18, 0, .16, 0, S(.07)); c.drawLine(-.18, 0, .16, 0, S(.035, WHT)); [(c.drawLine(a, -.12, a, .12, S(.055)), c.drawLine(a, -.12, a, .12, S(.028, WHT))) for a in (-.08, .0, .08)]; b = cur([(.14, -.14), (.30, 0), (.14, .14)], True); c.drawPath(b, F(WHT)); c.drawPath(b, S(.035)); z = pol([(-.18, 0), (-.30, -.14), (-.30, .14)]); c.drawPath(z, F(WHT)); c.drawPath(z, S(.035))
@uma
def _f1(): return [I_((-.98, .35), {999: dict(r=15, E=(-.4, .5), D=(.62, -.3)), 1016: dict(cab=6), 1037: dict(r=30, D=(.62, -.5), cab=-6), 1058: dict(cab=6), 1070: dict(E=(-.62, -.35), D=(.62, -.35))}, [(999, 'esperto'), (1037, 'orgulho'), (1070, 'feliz')], 999, 1084, U=.64)]
def F1(Q, q):
    for i in range(9):
        x = -3.4 + ((q - 999) * .055 + i * .78) % 7.0; parede(Q, q, (x, .95, 1.24), 1.05, lambda c: junk(c, i % 5), (-.4, .4, -.4, .4))
    a = .34 + .12 * math.sin(q * .9); parede(Q, q, (0, 1.28, 2.55), 1., lambda c: eye(c, q), (-.6, .6, -.4, .4)); parede(Q, q, (0, .92, 1.55), 1., lambda c: c.drawPath(pol([(-.14, -.52), (.14, -.52), (.62, .50), (-.62, .50)]), F('#8DF0FF', a)), (-.7, .7, -.6, .6)); pinta(Q, q, _f1()); big(Q, q, 1001, 1034, 'SON PLAN :', 290, 160, WHT); big(Q, q, 1037, 1084, 'UNE I.A. !', 290, 176, '#8DF0FF')
def dog(c, q, ph_=0, bark=0):
    Y = '#FFD23F'; t = q * .55 + ph_
    for x, o, k in ((-.34, 0, '#C89A10'), (.36, 3.1, '#C89A10'), (-.42, 3.1, Y), (.28, 0, Y)): a = .22 * math.sin(t + o); kx, ky = x - .10 + a * .4, -.28; fx, fy = x + a, -.03 - .07 * max(0, math.cos(t + o)); [(c.drawLine(x, -.55, kx, ky, S(w, m)), c.drawLine(kx, ky, fx, fy, S(w * .85, m))) for w, m in ((.15, TR), (.085, k))]; c.drawPath(el(fx, fy, .05, .04), F(TR))
    b = ret(-.56, -.78 + .015 * math.sin(t * 2), .50, -.50, .09); c.drawPath(b, F(Y)); c.drawPath(b, S(.05)); c.drawPath(ret(-.40, -.74, .34, -.66, .03), F('#2A2E4A')); word(c, 'SPOT' if False else 'K-9', -.02, -.58, .10, TR, .4)
    c.save(); c.translate(.52, -.80 - .05 * bark); c.rotate(-8 * bark); [c.drawLine(-.08, .16, .02, 0, S(w, m)) for w, m in ((.15, TR), (.085, Y))]; h = ret(-.10, -.20, .38, .10, .08); c.drawPath(h, F(Y)); c.drawPath(h, S(.05)); c.drawPath(ret(.10, -.15, .36, .0, .05), F('#141B36')); [c.drawPath(el(x, -.075, .032, .042), F('#8DF0FF')) for x in (.18, .29)]; [c.drawPath(pol([(x, -.18), (x + .05, -.36), (x + .11, -.18)]), S(.05)) for x in (-.06, .08)]; [c.drawPath(pol([(x, -.18), (x + .05, -.36), (x + .11, -.18)]), F(Y)) for x in (-.06, .08)]; bark and c.drawPath(ret(.14, .06, .36, .15, .03), F('#F2303A')); c.restore(); c.drawPath(cur([(-.55, -.70), (-.72, -.86), (-.74, -1.02 + .06 * math.sin(t * 2.2))]), S(.09)); c.drawPath(cur([(-.55, -.70), (-.72, -.86), (-.74, -1.02 + .06 * math.sin(t * 2.2))]), S(.045, Y))
@uma
def _f2(): return [I_((-.0, 1.35), {1084: dict(r=0, E=(-.62, -.3), D=(.62, -.3)), 1098: dict(E=(-.62, -.5), D=(.62, -.5), pula=.12, cab=6), 1114: dict(cab=-6)}, [(1084, 'esperto'), (1098, 'feliz')], 1084, 1128, U=.66)]
def F2(Q, q):
    pinta(Q, q, _f2()); [parede(Q, q, (x, y, 0), 1.15, lambda c: dog(c, q, i * 1.7, (q // 5 + i) % 2 if q >= 1104 else 0), (-1., 1.1, -1.4, .1)) for i, (x, y) in enumerate(((-2.6 + (q - 1084) * .055, .55), (-3.3 + (q - 1084) * .062 + 1.9, .05)))]; big(Q, q, 1094, 1128, 'CHIENS ROBOTS !', 290, 134, GLD)
# ---- G1 / G2: the town hall says no
def chain(c): p = cur([(-.20, .58), (-.14, .84), (0, .94), (.14, .84), (.20, .58)]); c.drawPath(p, S(.085)); c.drawPath(p, S(.045, GLD)); m = el(0, .98, .08, .08); c.drawPath(m, F(GLD)); c.drawPath(m, S(.03)); c.drawPath(el(0, .98, .035, .035), F('#F2303A'))
def cake(c, s, q): x, y = float(s.J['D'][0]) + .12, float(s.J['D'][1]) - .20; purse(c, x, y, .62); hand(c, s.J['D'])
_purse = purse
def purse(c, x, y, k=1.): c.save(); c.translate(x, y); c.scale(k, k); _purse(c, 0, 0); c.restore()
@uma
def _g1(): return [I_([(1128, (-1.8, .4)), (1148, (-.72, .35)), (1264, (-.72, .35))], {1128: dict(r=50, E=(-.4, .5), D=(.60, .05)), 1150: dict(D=(.70, -.05), cab=6), 1172: dict(cab=-5), 1194: dict(r=10, D=(.45, .35), cab=9), 1224: dict(E=(-.62, -.1), cab=-8), 1246: dict(cab=8)}, [(1128, 'feliz'), (1194, 'susto'), (1224, 'triste')], 1128, 1264, more=cake), A_('maire', (.78, .55), {1128: dict(r=-20, E=(-.4, .5), D=(.4, .5)), 1156: dict(D=(.24, -.02), cab=6), 1178: dict(cab=-6), 1193: dict(r=0, E=(-.72, -.30), D=(.72, -.30), cab=0, pula=.08), 1204: dict(pula=0, cab=8), 1212: dict(cab=-8), 1222: dict(D=(.62, -.65), E=(-.4, .4), cab=5), 1244: dict(cab=-5)}, [(1128, 'neutro'), (1156, 'duvida'), (1193, 'furia'), (1222, 'fala')], 1128, 1264, U=.72, sem=9, frente=lambda c, s, q: chain(c), fala=(1190, 1256))]
def leaf(c, k): z = cur([(0, .5), (-.42, .1), (-.30, -.35), (0, -.55), (.30, -.35), (.42, .1)], True); c.drawPath(z, S(.12)); c.drawPath(z, F('#3CC88A')); c.drawLine(0, .55, 0, -.32, S(.05, '#145A3C')); [c.drawLine(0, a, sx * .22, a - .16, S(.035, '#145A3C')) for a in (.25, 0) for sx in (-1, 1)]
def G1(Q, q): pinta(Q, q, _g1()); big(Q, q, 1136, 1174, 'IL PARTAGE !', 290, 146, GRN); big(Q, q, 1193, 1220, 'NON !!', 290, 210, RED); big(Q, q, 1223, 1264, 'TROP RISQUÉ', 290, 144, WHT); onscreen(Q, q, 1226, 1264, lambda c, k: (c.save(), c.translate(540, 480), c.scale(150 * k, 150 * k), c.rotate(5 * math.sin(q * .3)), leaf(c, 1), c.restore()))
def flag(c, q): [c.drawLine(0, 0, 0, -1.7, S(w, k)) for w, k in ((.10, TR), (.05, '#C88A54'))]; w = .05 * math.sin(q * .4); z = cur([(0, -1.68), (.35, -1.72 - w), (.72, -1.64 + w), (1.05, -1.68), (1.05, -1.16), (.72, -1.12 + w), (.35, -1.20 - w), (0, -1.16)], True, .4); c.drawPath(z, F('#1E50D8')); c.drawPath(z, S(.05)); word(c, 'MAIRIE', .52, -1.42, .23, WHT, .85)
@uma
def _g2(): return [A_('maire', (.55, .60), {1264: dict(r=0, E=(-.4, .4), D=(.4, .4)), 1284: dict(D=(.62, -.45), cab=6), 1304: dict(E=(-.62, -.1), cab=-6), 1328: dict(D=(.24, .15), E=(-.24, .15), cab=7), 1343: dict(E=(-.62, -.5), D=(.62, -.5), pula=.16), 1356: dict(pula=.1)}, [(1264, 'fala'), (1304, 'esperto'), (1343, 'feliz')], 1264, 1364, U=.74, sem=9, frente=lambda c, s, q: chain(c), fala=(1266, 1362)), I_((-.82, .45), {1264: dict(r=30, E=(-.4, .5), D=(.4, .5)), 1296: dict(D=(.24, -.02), cab=-6), 1328: dict(cab=8), 1344: dict(E=(-.62, -.2), D=(.62, -.2), r=0, cab=-8)}, [(1264, 'triste'), (1300, 'confuso'), (1343, 'grita')], 1264, 1364)]
def G2(Q, q):
    k = salta(q - 1326, 1., .3, .5) if q >= 1326 else 0; k > 0 and parede(Q, q, (.0, 1.35, 1.55), 1.1 * k, lambda c: flag(c, q), (-.3, 1.3, -2., .2)); pinta(Q, q, _g2()); tag(Q, q, 1296, 1324, 'SA DÉCHARGE', (.0, 2.2, 1.9), -160, -400, 110, '#1E8CFF'); big(Q, q, 1266, 1294, 'ET EN PLUS…', 290, 150, WHT); big(Q, q, 1342, 1364, 'IL EST À ELLE !', 290, 140, RED)
# ---- H1: lost twice
@uma
def _h1(): return [J_({1364: dict(r=0, E=(-.4, .4), D=(.5, -.35)), 1377: dict(D=(.52, -.45)), 1381: dict(D=(.48, .25)), 1394: dict(D=(.5, -.2), cab=5), 1430: dict(D=(.52, -.45)), 1435: dict(D=(.48, .25)), 1444: dict(cab=-5)}, [(1364, 'neutro'), (1381, 'grita'), (1396, 'cansado'), (1435, 'furia')], 1364, 1452, (1381, 1435)), I_((-.95, .5), {1364: dict(r=30, E=(-.24, .0), D=(.24, .0)), 1382: dict(r=0, E=(-.62, -.3), D=(.62, -.3), cab=8), 1400: dict(cab=-8, E=(-.4, .5), D=(.4, .5)), 1414: dict(D=(.62, -.6), cab=5, r=20), 1436: dict(E=(-.30, .55), D=(.30, .55), cab=14, inc=8)}, [(1364, 'medo'), (1382, 'susto'), (1412, 'foco'), (1436, 'triste')], 1364, 1452), A_('maire', (.98, .5), {1364: dict(r=-20, E=(-.4, .5), D=(.4, .5)), 1383: dict(E=(-.62, -.4), D=(.62, -.4), pula=.10), 1400: dict(pula=0), 1437: dict(E=(-.62, -.5), D=(.62, -.5), pula=.16)}, [(1364, 'calmo'), (1383, 'feliz'), (1404, 'esperto'), (1437, 'feliz')], 1364, 1452, U=.70, sem=9, frente=lambda c, s, q: chain(c))]
def H1(Q, q): pinta(Q, q, _h1()); [shake_lines(Q, q, (.45, 1.3, 1.6), a, 12, .3, .8, WHT) for a in (1381, 1435)]; big(Q, q, 1366, 1379, 'TRIBUNAL', 290, 150, WHT); big(Q, q, 1381, 1406, 'PERDU !', 290, 184, RED); big(Q, q, 1408, 1432, 'EN APPEL…', 290, 156, WHT); big(Q, q, 1435, 1452, 'ENCORE PERDU !', 290, 136, RED)
# ---- I1 / I2: buying the dump, solar panels
@uma
def _i1(): return [I_((-.72, .40), {1452: dict(r=20, E=(-.4, .5), D=(.4, .5)), 1464: dict(D=(.24, -.02), cab=-6), 1486: dict(D=(.62, -.55), E=(-.55, .1), pula=.12, cab=6), 1500: dict(pula=.06, cab=-6), 1512: dict(cab=6)}, [(1452, 'duvida'), (1468, 'esperto'), (1486, 'grita'), (1500, 'feliz')], 1452, 1520, U=.74, more=lambda c, s, q: (purse(c, float(s.J['E'][0]) - .10, float(s.J['E'][1]) + .30, .72), hand(c, s.J['E'])))]
def I1(Q, q): pinta(Q, q, _i1()); big(Q, q, 1464, 1486, 'ALORS…', 290, 160, WHT); big(Q, q, 1488, 1520, 'JE L’ACHÈTE !', 290, 146, GLD)
def sun(c, q): c.rotate(q * .8); [c.drawPath(pol([(1.5 * math.cos(a), 1.5 * math.sin(a)), (.95 * math.cos(a - .16), .95 * math.sin(a - .16)), (.95 * math.cos(a + .16), .95 * math.sin(a + .16))]), F('#FFB01F')) for a in np.linspace(0, 6.283, 10, False)]; c.rotate(-q * .8); c.drawPath(el(0, 0, .9, .9), F(GLD)); c.drawPath(el(0, 0, .9, .9), S(.10)); [c.drawPath(el(sx * .3, -.1, .09, .13), F(TR)) for sx in (-1, 1)]; c.drawPath(cur([(-.35, .25), (0, .48), (.35, .25)]), S(.10))
@uma
def _i2(): return [A_('maire', (.72, .35), {1520: dict(r=0, E=(-.4, .5), D=(.4, .5)), 1534: dict(E=(-.72, -.4), cab=6), 1548: dict(E=(-.62, -.45), D=(.62, -.45), cab=-6, pula=.08), 1562: dict(cab=6)}, [(1520, 'fala'), (1546, 'feliz')], 1520, 1573, U=.72, sem=9, frente=lambda c, s, q: chain(c), fala=(1522, 1545)), I_((-.80, .35), {1520: dict(r=30, E=(-.55, .1), D=(.4, .4)), 1538: dict(cab=-6), 1550: dict(r=0, E=(-.62, -.15), D=(.62, -.15), cab=9)}, [(1520, 'feliz'), (1538, 'duvida'), (1550, 'susto')], 1520, 1573)]
def I2(Q, q): k = salta(q - 1522, 1., .3, .5) if q >= 1522 else 0; Q.pinta(lambda c: (c.save(), c.translate(850, 600), c.scale(95 * k, 95 * k), sun(c, q), c.restore())) if k > 0 else None; pinta(Q, q, _i2()); big(Q, q, 1542, 1573, 'PANNEAUX SOLAIRES', 290, 118, GLD)
# ---- J1 / J2: a billion, and a bill
@uma
def _j1(): return [I_((.0, .15), {1573: dict(r=0, E=(-.4, .4), D=(.4, .4)), 1590: dict(E=(-.62, -.15), D=(.62, -.15), cab=6), 1612: dict(cab=-6), 1640: dict(E=(-.62, -.5), D=(.62, -.5), pula=.16), 1654: dict(pula=.1, cab=6)}, [(1573, 'triste'), (1600, 'uau'), (1640, 'grita')], 1573, 1663, U=.72)]
def J1(Q, q): burst(Q, q, (.0, 1.0, 1.7), 1640, 22); pinta(Q, q, _j1()); [glint(Q, q, P, 1576 + o, 18, 150) for P, o in (((-.6, 1.0, 1.4), 0), ((.8, 1.0, 1.1), 7), ((.1, 1.2, 2.4), 12))]; big(Q, q, 1575, 1632, 'AU PLUS HAUT…', 280, 144, WHT); big(Q, q, 1638, 1663, '1 MILLIARD DE $', 280, 140, GLD)
def bill(c, s, q):
    h = min(1.5, max(.4, .4 + (q - 1690) * .05)); z = ret(-.44, .50, .44, .50 + h, .02); c.drawPath(z, F('#FFFDF4')); c.drawPath(z, S(.045)); word(c, 'FACTURE', 0, .62, .13, TR, .7); [c.drawLine(-.34, y, .34 if i % 2 else .18, y, S(.020, '#9FB0DC')) for i, y in enumerate(np.arange(.76, .50 + h - .30, .09))]
    if q >= 1713: k = salta(q - 1713, 1., .35, .5); c.save(); c.translate(0, .50 + h - .20); c.scale(k, k); c.rotate(-7); b = ret(-.40, -.12, .40, .12, .03); c.drawPath(b, F('#F2303A')); c.drawPath(b, S(.035)); word(c, '+100 000 £', 0, 0, .15, WHT, .72); c.restore()
    hand(c, s.J['E']); hand(c, s.J['D'])
@uma
def _j2(): return [I_((.0, .40), {1663: dict(r=0, E=(-.46, .60), D=(.46, .60)), 1682: dict(cab=6), 1698: dict(cab=0, inc=6), 1714: dict(E=(-.48, .54), D=(.48, .54), pula=.08, inc=0), 1726: dict(pula=0, cab=9), 1744: dict(cab=-9), 1760: dict(cab=6)}, [(1663, 'duvida'), (1698, 'confuso'), (1713, 'grita'), (1744, 'triste')], 1663, 1773, U=.80, more=bill)]
def J2(Q, q): pinta(Q, q, _j2()); big(Q, q, 1668, 1708, 'ET LUI ?', 290, 170, WHT); big(Q, q, 1713, 1744, '+100 000 £', 290, 170, RED); big(Q, q, 1746, 1773, 'EN FRAIS !', 290, 160, RED)
# ---- K1 / K2: he gives up, the drive stays
def shovel(c, x, y, a): c.save(); c.translate(x, y); c.rotate(a); [c.drawLine(0, -.55, 0, .45, S(w, k)) for w, k in ((.11, TR), (.055, '#C88A54'))]; z = cur([(-.17, .42), (.17, .42), (.16, .78), (0, .95), (-.16, .78)], True, .6); c.drawPath(z, F('#A9B8E0')); c.drawPath(z, S(.045)); c.drawLine(-.14, -.55, .14, -.55, S(.10)); c.restore()
@uma
def _k1(): return [I_([(1773, (-.20, .45)), (1806, (-.20, .45)), (1832, (-1.35, .15))], {1773: dict(r=0, E=(-.4, .5), D=(.55, .15), cab=8), 1788: dict(cab=-8), 1801: dict(D=(.62, .2), inc=6), 1808: dict(r=-60, E=(-.4, .5), D=(.4, .5), cab=12)}, [(1773, 'cansado'), (1801, 'triste')], 1773, 1832, U=.72, more=lambda c, s, q: q < 1801 and (shovel(c, float(s.J['D'][0]), float(s.J['D'][1]), 4), hand(c, s.J['D'])))]
def K1(Q, q):
    if q >= 1801: t = min(1, (q - 1801) / 9.); parede(Q, q, (.32 + .35 * t, .40, .80 - .62 * t), .78, lambda c: shovel(c, 0, 0, 4 + 82 * t * t), (-1.1, 1.1, -1.1, 1.1))
    pinta(Q, q, _k1()); big(Q, q, 1775, 1799, '12 ANS APRÈS…', 290, 146, WHT); big(Q, q, 1801, 1832, 'IL ABANDONNE', 290, 136, RED)
def rat(c, q):
    b = cur([(-.42, .0), (-.36, -.26), (-.05, -.36), (.26, -.26), (.50, -.06), (.30, .02)], True); t = cur([(-.40, -.06), (-.62, -.02), (-.74, -.20 + .05 * math.sin(q * .3))]); c.drawPath(t, S(.09)); c.drawPath(t, S(.045, '#FF9AC8')); c.drawPath(b, F('#8A94B8')); c.drawPath(b, S(.045)); e = el(.12, -.36, .11, .12); c.drawPath(e, F('#FF9AC8')); c.drawPath(e, S(.04)); c.drawPath(el(.29, -.18, .035, .045), F(TR)); c.drawPath(el(.50, -.07, .04, .035), F('#FF3EA5')); [c.drawLine(.42, -.05, .62, -.05 + d, S(.014)) for d in (-.08, .02, .10)]
def K2(Q, q): parede(Q, q, (0, 1.45, 1.78 + .02 * math.sin(q * .2)), 1.25, lambda c: hdd(c, 0, 0, 1, -8 + 1.5 * math.sin(q * .15), glow=.8 + .2 * math.sin(q * .3)), (-.9, .9, -1., 1.)); [glint(Q, q, P, 1836 + o, 17, 130) for P, o in (((.35, 1.2, 2.2), 0), ((-.35, 1.2, 1.4), 9))]; parede(Q, q, (-1.7 + min(1., max(0, (q - 1846) / 26.)) * .85, 1.2, .95 + .02 * abs(math.sin(q * .6))), .95, lambda c: rat(c, q), (-.9, .8, -.6, .2)); big(Q, q, 1866, 1893, 'TOUJOURS LÀ !', 290, 146, '#8DF0FF')
# ---- Z1: check twice
@uma
def _z1(): return [A_('moovo', (.25, .60), {1893: dict(r=30, E=(-.4, .5), D=(.62, -.20)), 1912: dict(cab=6), 1927: dict(D=(.70, -.35), cab=-5), 1946: dict(r=0, D=(.42, -.30), E=(-.30, .1), cab=8), 1960: dict(cab=-8), 1970: dict(E=(-.62, -.5), cab=4)}, [(1893, 'calmo'), (1944, 'duvida'), (1960, 'susto'), (1972, 'esperto')], 1893, 1983, U=.74, sem=3, frente=lambda c, s, q: drive('D', .72, glow=min(1, max(0, (q - 1946) / 8.)))(c, s, q), fala=(1893, 1978))]
def Z1(Q, q): pinta(Q, q, _z1()); big(Q, q, 1899, 1944, 'AVANT DE JETER…', 290, 138, WHT); big(Q, q, 1949, 1983, 'REGARDE 2 FOIS !', 290, 134, GLD)
