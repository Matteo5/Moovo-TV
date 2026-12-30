import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2d import *
from plano import CLIPES
RED, GRN, GLD, WHT = '#FF5A4A', '#8DF0A0', '#FFD23F', '#FFFFFF'
cast('chef', ('#A9B2D8', '#6A76A8', '#4A5688', '#2C3560'), '#C8642E', '#8A3E18', botoes='#F3F5FF')
cast('juge', ('#7A5AE0', '#4A2AA8', '#361E84', '#20104E'), '#F3F5FF', '#C8D0EC', botoes='#FFD23F', bolso=False)
def glint(Q, q, P, q0, per=16, r=120):
    t = (q - q0) % per
    if q >= q0 and t < 7: w = proj(q, P)[0]; Q.estrela(float(w[0]), float(w[1]), r * math.sin(math.pi * t / 7.), '#FFFFFF', 1, 20, 4)
def siren(Q, q): a = .5 + .5 * math.sin(q * .55); Q.pinta(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), F('#FF1E3C', .20 * a)))
def btc(c, x, y, r, sq=1.):
    c.save(); c.translate(x, y); c.scale(r * max(.12, abs(sq)), r); c.drawPath(el(0, 0, 1, 1), F('#FF9A1F')); c.drawPath(el(0, 0, 1, 1), S(.17)); c.drawPath(el(0, 0, .74, .74), S(.08, '#FFD98A')); [c.drawLine(a, b, a, b + .16, S(.12, WHT)) for a in (-.12, .12) for b in (-.62, .46)]; word(c, 'B', .02, 0, 1.05, WHT, .8); c.restore()
def cup(c, x, y, k=1., half=False, q=0):
    c.save(); c.translate(x, y); c.scale(k, k)
    if half: c.save(); c.clipPath(ret(-.6, -.9, 0, .5))
    c.drawPath(el(.27, .02, .14, .15), S(.14)); c.drawPath(el(.27, .02, .14, .15), S(.07, WHT)); b = cur([(-.28, -.22), (-.25, .18), (-.12, .30), (.12, .30), (.25, .18), (.28, -.22)], True, .5); c.drawPath(b, F(WHT)); c.drawPath(b, S(.045)); c.drawPath(ret(-.27, -.08, .27, .04), F('#FF3EA5')); t = el(0, -.22, .28, .07); c.drawPath(t, F('#6A3A20')); c.drawPath(t, S(.04)); [c.drawPath(cur([(a, -.34), (a + .05 * math.sin(q * .3 + a * 9), -.46), (a, -.58)]), S(.035, WHT, .8)) for a in (-.14, .10)]
    if half: c.restore(); c.drawLine(0, -.26, 0, .31, S(.05)); c.drawPath(ret(-.03, -.17, .0, .27), F('#6A3A20'))
    c.restore()
def scr(Q, q, w=1.25, h=.875, fn=None, P=(0, 2.16, 3.02)): parede(Q, q, P, 1., lambda c: (c.save(), c.clipPath(ret(-w, -h, w, h, .03)), fn(c), c.restore()), (-w - .05, w + .05, -h - .05, h + .05))
def bgd(c, a, b, w=1.3, h=.95): c.drawPath(ret(-w, -h, w, h), F(a, 1, gl((-w, -h), (w, h), [a, b], None)))
def rain(Q, q, q0, q1, n=26, front=True):
    if q0 <= q < q1:
        R = np.random.RandomState(8)
        for i in range(n):
            x, y, v, o, r = R.uniform(-2.2, 2.2), R.uniform(.0, 2.0), R.uniform(.10, .17), R.uniform(0, 34), R.uniform(.11, .17); t = q - q0 - o
            if t >= 0: z = 4.6 - (t * v) % 4.6; parede(Q, q, (x, y, z), 1., lambda c: btc(c, 0, 0, r, math.cos(q * .35 + i)), (-.25, .25, -.25, .25))
def ph(side='D', txt='+115 M€', cor='#249A66', k=1.):
    """phone held in one hand"""
    def f(c, s, q):
        h = s.J[side]; c.save(); c.translate(float(h[0]), float(h[1]) - .12); c.scale(k, k); b = ret(-.17, -.29, .17, .29, .05); c.drawPath(b, F('#12142C')); c.drawPath(b, S(.035)); c.drawPath(ret(-.135, -.24, .135, .24, .02), F(cor)); word(c, txt, 0, 0, .10, WHT, .25); c.restore(); hand(c, h)
    return f
def euros(q, q0, q1, top): return '{:,}'.format(int(top * suav((q - q0) / float(q1 - q0)))).replace(',', ' ')
# ---- A1: hook, the app shows 115 million
def appscreen(c, q):
    bgd(c, '#1E50D8', '#5A2AC8', .75, 1.4); word(c, 'MON SOLDE', 0, -.98, .17, WHT, 1.1); on = q >= 44
    if on: k = salta(q - 44, 1., .35, .5); [c.drawPath(pol([(0, .1), (1.7 * math.cos(a - .1), .1 + 1.7 * math.sin(a - .1)), (1.7 * math.cos(a + .1), .1 + 1.7 * math.sin(a + .1))]), F('#FFE9A8', .28)) for a in np.linspace(0, 6.283, 12, False) + q * .015]; btc(c, 0, -.48, .27 * k, math.cos(q * .18)); f = ret(-.70, -.12, .70, .22, .05); c.drawPath(f, F(WHT)); c.drawPath(f, S(.035)); word(c, euros(q, 44, 66, 115000000) + ' €', 0, .05, .20, '#249A66', 1.26)
    else: f = ret(-.62, -.12, .62, .22, .05); c.drawPath(f, F(WHT)); c.drawPath(f, S(.03)); word(c, '0 €', 0, .05, .24, TR, .8)
@uma
def _a1(): return [A_('moovo', [(0, (-.98, .55)), (104, (-.92, .50))], {0: dict(r=35, E=(-.4, .5), D=(.55, -.15)), 24: dict(D=(.72, -.30), cab=6), 44: dict(r=10, E=(-.62, -.45), D=(.62, -.45), pula=.10), 60: dict(pula=.16, cab=-7), 76: dict(pula=0, cab=7), 92: dict(cab=-6)}, [(0, 'calmo'), (30, 'duvida'), (46, 'uau'), (72, 'feliz')], 0, 104, U=.66, sem=3)]
def A1(Q, q):
    parede(Q, q, (0, 1.03, 1.95), 1., lambda c: (c.save(), c.clipPath(ret(-.72, -1.34, .72, 1.34, .04)), appscreen(c, q), c.restore()), (-.8, .8, -1.4, 1.4)); pinta(Q, q, _a1()); q >= 46 and rain(Q, q, 46, 104, 14); big(Q, q, 2, 40, 'TU OUVRES TON APPLI…', 290, 128, WHT); big(Q, q, 46, 104, '+115 000 000 €', 290, 150, GLD)
# ---- A2: every window lights up
HAIR = ('#5A3A2A', '#2E2A40', '#C8642E', '#7A2E1E', '#3A2A20'); TOP = ('#FFD23F', '#1EC8FF', '#9B6BFF', '#FF3EA5', '#3CC88A')
def pane(c, i, q, t):
    k = salta(t, 1., .35, .5); c.save(); c.clipPath(ret(-.39, -.38, .39, .38)); c.drawPath(ret(-.4, -.4, .4, .4), F('#FFF0B0')); c.translate(0, .55 * (1 - k) + .04 * math.sin(q * .55 + i)); b = cur([(-.20, .45), (-.18, .16), (0, .10), (.18, .16), (.20, .45)], True, .6); c.drawPath(b, F(TOP[i % 5])); c.drawPath(b, S(.03)); h = el(0, -.06, .19, .19); c.drawPath(h, F(WHT)); c.save(); c.clipPath(h, doAntiAlias=True); c.drawPath(el((-.10, .10)[i % 2], -.22, .20, .12), F(HAIR[i % 5])); c.restore(); c.drawPath(h, S(.03)); [c.drawPath(el(sx * .07, -.05, .034, .042), F(TR)) for sx in (-1, 1)]; c.drawPath(el(0, .05, .05, .045), F('#8A1020'))
    p = ret(.15, .06, .29, .28, .02); c.drawPath(p, F('#249A66')); c.drawPath(p, S(.025)); c.drawLine(-.20, .25, -.30, -.10, S(.07)); c.drawLine(-.20, .25, -.30, -.10, S(.035, TOP[i % 5])); c.restore()
def A2(Q, q):
    O = np.random.RandomState(2).permutation(16)
    for n in range(16):
        t = q - 106 - 3.2 * n
        if t >= 0: i, j = O[n] % 4, O[n] // 4; parede(Q, q, (-1.62 + 1.08 * i, 1.99, 1.15 + 1.12 * j), 1., lambda c: pane(c, int(O[n]), q, t), (-.42, .42, -.42, .42))
    big(Q, q, 119, 153, 'DES CENTAINES !', 280, 140, GLD); big(Q, q, 155, 180, 'LE MÊME SOIR', 280, 150, WHT)
# ---- A3 / C4: the big button
def dome(c, press, txt):
    h = .42 * (1 - .55 * press); b = cur([(-.70, .0), (-.62, -h * .7), (-.3, -h), (.3, -h), (.62, -h * .7), (.70, .0), (.35, .10), (-.35, .10)], True, .9); c.drawPath(b, F('#F2303A')); c.drawPath(b, S(.05)); c.drawPath(cur([(-.45, -h * .72), (-.15, -h * .9), (.2, -h * .92)]), S(.05, '#FFB0B0')); word(c, txt, 0, -h * .38, .22, WHT, 1.05)
def push(q, k): t = q - k; return 0 if t < -3 else (1 if t < 4 else max(0, 1 - (t - 4) / 8.))
def button(Q, q, k, txt): parede(Q, q, (0, .42, .64), 1.05, lambda c: dome(c, push(q, k), txt), (-.85, .85, -.6, .25))
@uma
def _a3(): return [A_('tech', (-.15, 1.25), {180: dict(r=0, E=(-.4, .5), D=(.4, .5)), 192: dict(cab=7), 204: dict(D=(.55, -.65), E=(-.55, .2), cab=-5), 220: dict(D=(.60, -.85)), 225: dict(D=(.30, .75), inc=8), 232: dict(D=(.55, .1), inc=0, E=(-.62, -.35), cab=8)}, [(180, 'calmo'), (198, 'esperto'), (225, 'feliz'), (233, 'medo')], 180, 242, U=.74, sem=5)]
def A3(Q, q): pinta(Q, q, _a3()); button(Q, q, 225, 'ENVOYER'); shake_lines(Q, q, (0, .3, .9), 225, 12, .6, 1.2, WHT); big(Q, q, 198, 218, 'ERREUR…', 290, 170, RED); big(Q, q, 219, 242, 'UN SEUL CLIC !', 290, 150, GLD)
# ---- B1: Seoul
@uma
def _b1(): return [A_('bleu', [(242, (-2.4, .3)), (310, (-.35, .3))], {242: dict(r=60, E=(-.4, .5), D=(.45, .1))}, 'sorri', 242, 310, U=.62, sem=4, frente=ph('D', 'BTC', '#FF8A1F')), A_('rose', [(242, (2.5, .9)), (310, (.60, .9))], {242: dict(r=-60, E=(-.45, .15), D=(.4, .5))}, 'calmo', 242, 310, U=.60, sem=7, frente=ph('E', 'BTC', '#FF8A1F')), A_('vert', [(242, (.2, 1.3)), (310, (1.9, 1.3))], {242: dict(r=60, E=(-.4, .5), D=(.4, .5))}, 'neutro', 242, 310, U=.58, sem=9)]
def B1(Q, q): pinta(Q, q, _b1()); big(Q, q, 244, 268, 'CORÉE DU SUD', 280, 150, WHT); big(Q, q, 270, 310, '6 FÉVRIER 2026', 280, 140, GLD)
# ---- B2: the little game
def wheel(c, q):
    a0 = 30 * (q - 310) - .22 * (q - 310) ** 2 if q < 366 else 30 * 56 - .22 * 56 ** 2; C = ('#FF3EA5', '#1EC8FF', '#FFD23F', '#9B6BFF', '#3CC88A', '#FF8A1F', '#F3F5FF', '#2E6AC8'); c.save(); c.rotate(a0)
    for i in range(8): z = skia.Path(); z.moveTo(0, 0); z.arcTo(skia.Rect.MakeLTRB(-1.02, -1.02, 1.02, 1.02), 45 * i, 45, False); z.close(); c.drawPath(z, F(C[i])); c.drawPath(z, S(.03)); c.save(); c.rotate(45 * i + 22.5); c.translate(.70, 0); c.rotate(90); (btc(c, 0, 0, .15) if i % 2 else cup(c, 0, .03, .42, i == 4, q)); c.restore()
    c.restore(); c.drawPath(el(0, 0, .15, .15), F(GLD)); c.drawPath(el(0, 0, .15, .15), S(.05)); p = pol([(-.13, -1.20), (.13, -1.20), (0, -.90)]); c.drawPath(p, F('#F2303A')); c.drawPath(p, S(.045))
@uma
def _b2(): return [A_('chef', [(310, (-1.4, .75)), (330, (-.88, .7)), (373, (-.86, .7))], {310: dict(r=40, E=(-.4, .5), D=(.55, -.35)), 332: dict(D=(.75, -.65), cab=6), 346: dict(E=(-.62, -.3), D=(.62, -.3), r=0, cab=-6), 358: dict(pula=.10, cab=6)}, [(310, 'fala'), (346, 'feliz')], 310, 373, U=.70, sem=6, frente=lambda c, s, q: tie(c), fala=(312, 366)), A_('bleu', (.92, .7), {310: dict(r=-40, E=(-.4, .5), D=(.4, .5)), 334: dict(E=(-.62, -.4), D=(.62, -.4), cab=6), 356: dict(pula=.14, cab=-6)}, [(310, 'sorri'), (334, 'uau'), (356, 'feliz')], 310, 373, U=.66, sem=8)]
def B2(Q, q): parede(Q, q, (0, 2.03, 2.65), 1., lambda c: wheel(c, q), (-1.1, 1.1, -1.3, 1.1)); pinta(Q, q, _b2()); q >= 352 and confete(Q, q); big(Q, q, 340, 373, 'LE PETIT JEU !', 270, 140, GLD)
def confete(Q, q):
    R = np.random.RandomState(3); L = [(R.uniform(0, 1080), R.uniform(-600, 0), R.uniform(24, 40), TRAIL[i % 5], R.uniform(0, 6)) for i in range(46)]
    Q.pinta(lambda c: [(c.save(), c.translate(x + 26 * math.sin(q * .2 + o), y + v * (q - 352)), c.rotate(q * 11 + o * 50), c.drawPath(ret(-13, -8, 13, 8, 2), F(k)), c.restore()) for x, y, v, k, o in L])
# ---- B3: half a coffee
@uma
def _b3(): return [A_('jaune2', (-.25, 1.25), {373: dict(r=0, E=(-.4, .3), D=(.4, .3)), 388: dict(E=(-.62, -.2), D=(.62, -.2), cab=6), 404: dict(cab=-6), 424: dict(D=(.50, -.5), E=(-.4, .3), cab=7), 440: dict(cab=-7), 452: dict(E=(-.24, .0), D=(.24, .0)), 468: dict(E=(-.62, .3), D=(.62, .3)), 482: dict(cab=8)}, [(373, 'sorri'), (386, 'feliz'), (424, 'duvida'), (452, 'esperto'), (479, 'orgulho')], 373, 495, U=.74, sem=5)]
def B3(Q, q):
    pinta(Q, q, _b3()); k = salta(q - 453, 1., .3, .5) if q >= 453 else 0; k > 0 and parede(Q, q, (.12, .40, 1.13), 1.0, lambda c: cup(c, 0, 0, .9 * k, q >= 479, q), (-.6, .6, -.7, .5)); shake_lines(Q, q, (.12, .3, 1.15), 479, 12, .4, .8, WHT)
    big(Q, q, 375, 386, 'LE CADEAU ?', 290, 150, WHT); big(Q, q, 387, 420, '2 000 WONS', 290, 164, GLD); big(Q, q, 423, 450, 'MÊME PAS 2 €', 290, 150, RED); big(Q, q, 479, 495, '½ CAFÉ !', 290, 156, GLD)
# ---- C1 / C2 / C3: the form
def form(c, q, sel=0, cur_=0):
    bgd(c, '#C2187B' if sel == 2 else '#1E50D8', '#6A3AE0' if sel == 2 else '#3A2AA8'); word(c, 'ENVOI DU CADEAU', 0, -.68, .18, WHT, 2.); word(c, '1. MONTANT', -.62, -.38, .13, GLD, .95); f = ret(-1.10, -.26, 1.10, .06, .04); c.drawPath(f, F(WHT)); c.drawPath(f, S(.03)); t = '2 000' if q >= 568 else ('2 0' if q >= 566 else ''); t and word(c, t, 0, -.10, .25, TR, 1.2)
    if not t and q % 12 < 7: c.drawLine(-.95, -.20, -.95, 0, S(.03))
    word(c, '2. MONNAIE', -.62, .24, .13, GLD, .95)
    for i, (x, n, g) in enumerate(((-.56, 'WONS', '#3CC88A'), (.56, 'BITCOINS', '#FF8A1F'))): on = sel == i + 1; b = ret(x - .52, .36, x + .52, .72, .06); c.drawPath(b, F(g if on or cur_ == i + 1 else WHT)); c.drawPath(b, S(.055 if on else .03)); word(c, n, x, .54, .18, WHT if on or cur_ == i + 1 else TR, .9)
def arrow(c, x, y, k=1.): z = pol([(x, y), (x, y + .34 * k), (x + .08 * k, y + .26 * k), (x + .14 * k, y + .38 * k), (x + .20 * k, y + .35 * k), (x + .14 * k, y + .24 * k), (x + .25 * k, y + .24 * k)]); c.drawPath(z, S(.09)); c.drawPath(z, F(WHT))
@uma
def _c1(): return [A_('tech', (-.55, 1.42), {495: dict(r=20, E=(-.4, .35), D=(.4, .35)), 512: dict(cab=6), 526: dict(cab=-5), 540: dict(E=(-.22, .55), D=(.30, .55)), **{548 + 5 * i: dict(E=(-.22, .55 - .10 * (i % 2)), D=(.30, .45 + .10 * (i % 2))) for i in range(5)}, 574: dict(E=(-.62, -.1), D=(.62, -.1), cab=7)}, [(495, 'calmo'), (540, 'foco'), (572, 'feliz')], 495, 591, U=.60, sem=5), A_('vert', [(495, (1.9, .9)), (530, (1.02, .8)), (591, (1.0, .8))], {495: dict(r=-40, E=(-.4, .5), D=(.4, .5)), 535: dict(E=(-.62, -.55), cab=-6), 560: dict(cab=6)}, [(495, 'sorri'), (560, 'neutro')], 495, 591, U=.58, sem=8)]
def C1(Q, q): scr(Q, q, fn=lambda c: form(c, q)); pinta(Q, q, _c1()); big(Q, q, 499, 534, 'L’EMPLOYÉ', 270, 150, WHT); big(Q, q, 568, 591, '2 000… OK !', 270, 150, GRN)
def hov(q): return 1 if (q - 600) % 28 < 14 else 2
@uma
def _c2(): return [A_('tech', (-.80, .75), {591: dict(r=130, E=(-.4, .5), D=(.45, .2)), 612: dict(r=20, D=(.24, -.02), E=(-.35, .4), cab=8), 632: dict(cab=-8), 652: dict(cab=8), 672: dict(cab=-8, E=(-.62, -.2), D=(.62, -.2))}, [(591, 'neutro'), (612, 'duvida'), (660, 'confuso')], 591, 695, U=.60, sem=5)]
def C2(Q, q):
    x = -.5 + 1.1 * suav(((q - 600) % 28) / 14. if (q - 600) % 28 < 14 else 2 - ((q - 600) % 28) / 14.) if q >= 616 else -.1
    scr(Q, q, fn=lambda c: (form(c, q, 0, (1 if x < .05 else 2) if q >= 616 else 0), arrow(c, x, .46 if q >= 616 else .1))); pinta(Q, q, _c2()); big(Q, q, 620, 648, 'WONS…', 270, 160, GRN); big(Q, q, 650, 692, '…OU BITCOINS ?', 270, 140, '#FF9A1F')
@uma
def _c3(): return [A_('tech', (-.72, .75), {695: dict(r=30, D=(.70, -.35), E=(-.4, .5)), 712: dict(D=(.78, -.6), cab=6), 720: dict(E=(-.62, -.2), D=(.62, -.35), r=0, cab=-6), 734: dict(cab=6)}, [(695, 'esperto'), (712, 'feliz'), (732, 'orgulho')], 695, 747, U=.60, sem=5)]
def C3(Q, q): scr(Q, q, fn=lambda c: (form(c, q, 2 if q >= 712 else 0, 2), arrow(c, .5, .50 - (.06 if 710 <= q < 714 else 0)))); shake_lines(Q, q, (.56, 2.0, 2.2), 712, 12, .35, .8, WHT); pinta(Q, q, _c3()); big(Q, q, 697, 711, 'IL CHOISIT…', 270, 140, WHT); big(Q, q, 712, 747, 'BITCOINS !!', 270, 164, '#FF9A1F')
@uma
def _c4(): return [A_('tech', (-.15, 1.25), {747: dict(r=0, E=(-.45, .1), D=(.55, -.65)), 760: dict(D=(.62, -.90), cab=-5), 768: dict(D=(.30, .75), inc=8), 777: dict(D=(.62, -.35), E=(-.62, -.35), inc=0, cab=6), 785: dict(cab=-6)}, [(747, 'esperto'), (768, 'feliz')], 747, 792, U=.74, sem=5)]
def C4(Q, q):
    pinta(Q, q, _c4()); button(Q, q, 768, 'ENVOYER'); shake_lines(Q, q, (0, .3, .9), 768, 14, .6, 1.3, WHT)
    for i in range(14):
        t = q - 769 - i * .8
        if 0 <= t < 20: a = -1.2 + 2.4 * i / 13.; w = (math.sin(a) * .13 * t, .35, .9 + math.cos(a) * .22 * t - .0035 * t * t); parede(Q, q, w, 1., lambda c: btc(c, 0, 0, .15, math.cos(q * .4 + i)), (-.25, .25, -.25, .25))
    big(Q, q, 768, 792, 'ENVOYÉ !', 270, 180, GLD)
# ---- D1 / D2: it rains bitcoins
@uma
def _d1(): return [A_('bleu', (-.95, .7), {792: dict(r=15, E=(-.5, .1), D=(.55, -.1)), 806: dict(E=(-.62, -.45), cab=6), 822: dict(pula=.12, cab=-6), 842: dict(pula=.18)}, [(792, 'susto'), (822, 'feliz')], 792, 865, U=.68, sem=4, frente=ph('D', '2 000 B', '#FF8A1F')), A_('rose', (.02, .45), {792: dict(r=0, E=(-.55, .0), D=(.5, .2)), 812: dict(D=(.62, -.45), cab=-6), 828: dict(cab=6, pula=.10), 842: dict(pula=.18)}, [(792, 'uau'), (828, 'feliz')], 792, 865, U=.70, sem=7, frente=ph('E', '2 000 B', '#FF8A1F')), A_('violet', (.98, .75), {792: dict(r=-15, E=(-.5, .1), D=(.4, .5)), 810: dict(D=(.62, -.5), cab=6), 842: dict(pula=.18, cab=-6)}, [(792, 'duvida'), (812, 'uau'), (842, 'feliz')], 792, 865, U=.66, sem=9, frente=ph('E', '2 000 B', '#FF8A1F'))]
def D1(Q, q): rain(Q, q, 792, 865, 30); pinta(Q, q, _d1()); big(Q, q, 808, 839, '2 000 BITCOINS', 280, 140, '#FF9A1F'); big(Q, q, 840, 865, 'CHACUN !', 280, 186, GLD)
@uma
def _d2(): return [A_('moovo', [(865, (-1.9, .3)), (892, (-.62, .25)), (992, (-.60, .25))], {865: dict(r=50, E=(-.4, .5), D=(.4, .5)), 894: dict(r=25, D=(.62, -.55), E=(-.4, .5), cab=-8), 918: dict(cab=6), 945: dict(r=0, E=(-.62, -.45), D=(.62, -.45), pula=.12), 960: dict(pula=0, cab=8), 976: dict(cab=-8)}, [(865, 'neutro'), (894, 'uau'), (945, 'grita'), (970, 'confuso')], 865, 992, U=.66, sem=3), A_('vert', [(900, (2.2, .5)), (930, (.85, .45)), (992, (.82, .45))], {900: dict(r=-50, E=(-.4, .5), D=(.4, .5)), 932: dict(E=(-.24, -.05), D=(.24, -.05), cab=6), 950: dict(E=(-.62, -.3), D=(.62, -.3), cab=-6)}, [(900, 'sorri'), (932, 'susto')], 900, 992, U=.64, sem=7)]
def D2(Q, q):
    rain(Q, q, 866, 992, 18); pinta(Q, q, _d2()); [glint(Q, q, P, 870 + o, 18, 150) for P, o in (((-.4, 1.0, 1.6), 0), ((.7, 1.0, 1.1), 7), ((.1, 1.2, 2.3), 12))]
    big(Q, q, 878, 933, (euros(q, 878, 910, 620000) if q < 910 else '620 000') + ' BTC', 280, 160, '#FF9A1F'); big(Q, q, 943, 992, '+ DE 35 MILLIARDS €', 280, 130, GLD)
# ---- D3 / D4: from half a coffee to a football club
@uma
def _d3(): return [A_('bleu', (.0, .20), {992: dict(r=0, E=(-.4, .3), D=(.45, .15)), 1004: dict(cab=8, inc=6), 1016: dict(cab=-8, E=(-.62, -.2)), 1028: dict(cab=5, E=(-.4, .4)), 1042: dict(cab=-5)}, [(992, 'confuso'), (1010, 'uau'), (1028, 'duvida')], 992, 1050, U=.76, sem=4, frente=ph('D', '+115 M€', '#249A66', 1.35))]
def D3(Q, q): pinta(Q, q, _d3()); big(Q, q, 994, 1022, 'LEUR TÊTE !', 280, 160, WHT); cloud(Q, q, 1025, 1050, lambda c: (c.save(), c.scale(480, 480), cup(c, .10, .04, .95, True, q), c.restore()), (0, .2, 1.75), 400, 360, 230)
def ball(c, r, a): c.save(); c.rotate(a); c.scale(r, r); c.drawPath(el(0, 0, 1, 1), F(WHT)); c.save(); c.clipPath(el(0, 0, 1, 1), doAntiAlias=True); [c.drawPath(pol([(x + .32 * math.cos(b), y + .32 * math.sin(b)) for b in np.linspace(.3, 6.58, 5, False)]), F(TR)) for x, y in [(0, 0)] + [(.95 * math.cos(b), .95 * math.sin(b)) for b in np.linspace(.3, 6.58, 5, False)]]; c.restore(); c.drawPath(el(0, 0, 1, 1), S(.14)); c.restore()
def scarf(c, s, q): z = ret(-.24, .56, .24, .70, .05); c.drawPath(z, F('#F2303A')); c.drawPath(z, S(.035)); y = ret(.06, .64, .20, 1.10, .03); c.drawPath(y, F('#F2303A')); c.drawPath(y, S(.035)); [c.drawPath(ret(.08, a, .18, a + .07), F(WHT)) for a in (.76, .92)]
@uma
def _d4(): return [A_('bleu', (-.70, .35), {1050: dict(r=20, E=(-.4, .5), D=(.4, .5)), 1062: dict(D=(.62, -.3), cab=6), 1078: dict(cab=-5), 1086: dict(E=(-.62, -.5), D=(.62, -.5), pula=.18, r=0), 1100: dict(pula=.18, cab=7)}, [(1050, 'esperto'), (1086, 'feliz')], 1050, 1114, U=.70, sem=4, frente=scarf), A_('orange', [(1050, (.55, 1.2)), (1078, (.45, 1.3)), (1114, (.75, 1.4))], {1050: dict(r=100, E=(-.4, .5), D=(.4, .5)), 1088: dict(r=0, E=(-.62, -.45), D=(.62, -.45), pula=.14)}, [(1050, 'foco'), (1088, 'feliz')], 1050, 1114, U=.60, sem=9)]
def D4(Q, q):
    t = min(1, max(0, (q - 1076) / 10.)); P = np.array([.7, .9, .16]) * (1 - t) + np.array([.75, 2.3, 1.35]) * t; parede(Q, q, tuple(P), 1., lambda c: ball(c, .17, q * 20 if q < 1086 else 1086 * 20), (-.3, .3, -.3, .3)); pinta(Q, q, _d4()); shake_lines(Q, q, (.75, 2.0, 1.4), 1086, 12, .3, .8, WHT); big(Q, q, 1052, 1082, 'DE QUOI RACHETER…', 280, 124, WHT); big(Q, q, 1084, 1114, 'UN CLUB DE FOOT !', 280, 130, GLD)
# ---- E1 / E2: the vault is nearly empty
@uma
def _e1(): return [A_('chef', (-1.0, .55), {1114: dict(r=30, E=(-.4, .5), D=(.4, .5)), 1128: dict(D=(.62, -.15), cab=6), 1150: dict(cab=-6, D=(.72, .1)), 1175: dict(E=(-.55, .1), cab=6), 1203: dict(r=0, E=(-.62, -.35), D=(.62, -.35), pula=.08), 1212: dict(pula=0, cab=-8)}, [(1114, 'duvida'), (1150, 'cansado'), (1203, 'medo')], 1114, 1225, U=.70, sem=6, frente=lambda c, s, q: tie(c), fala=(1116, 1190)), A_('tech', [(1114, (1.9, .8)), (1140, (1.02, .7)), (1225, (1.0, .7))], {1114: dict(r=-40, E=(-.4, .5), D=(.4, .5)), 1144: dict(E=(-.24, -.05), D=(.24, -.05), cab=6), 1180: dict(cab=-6), 1205: dict(E=(-.62, -.3), D=(.62, -.3))}, [(1114, 'sorri'), (1144, 'medo'), (1203, 'susto')], 1114, 1225, U=.66, sem=5)]
def E1(Q, q): pinta(Q, q, _e1()); big(Q, q, 1116, 1140, 'PETIT PROBLÈME…', 280, 130, WHT); big(Q, q, 1172, 1201, 'STOCK : 40 000 BTC', 280, 124, GLD); big(Q, q, 1203, 1225, '15 FOIS MOINS !', 280, 144, RED)
def ghost(c, k, q): c.saveLayerAlpha(None, int(255 * max(0, k))); b = ret(-.52, -.28, .52, .28, .04); c.drawPath(b, F('#A8F0C8')); c.drawPath(b, S(.045)); c.drawPath(ret(-.45, -.21, .45, .21, .03), S(.02, '#249A66')); btc(c, 0, 0, .17); c.restore()
@uma
def _e2(): return [A_('chef', (.0, .45), {1225: dict(r=0, E=(-.62, -.15), D=(.62, -.15)), 1244: dict(cab=6, E=(-.75, .05), D=(.75, .05)), 1262: dict(E=(-.62, -.45), D=(.62, -.45), cab=-6), 1282: dict(E=(-.40, -.02), D=(.40, -.02), pula=.06), 1291: dict(pula=0, cab=8)}, [(1225, 'fala'), (1262, 'duvida'), (1282, 'grita')], 1225, 1304, U=.72, sem=6, frente=lambda c, s, q: tie(c), fala=(1227, 1300))]
def E2(Q, q):
    for i in range(7): a = -1.2 + .4 * i; t = q - 1230 - 2 * i; t >= 0 and parede(Q, q, (1.55 * math.sin(a), 1.2, 1.15 + 1.55 * math.cos(a) + .06 * math.sin(q * .2 + i)), salta(t, .8, .3, .5), lambda c: (c.rotate(math.degrees(a) * .5), ghost(c, 1 - max(0, (q - 1282 - i) / 9.), q)), (-.7, .7, -.5, .5))
    pinta(Q, q, _e2()); star(Q, q, (0, 1.2, 2.3), 1284); big(Q, q, 1238, 1280, 'DISTRIBUÉ…', 280, 150, GRN); big(Q, q, 1282, 1304, 'N’EXISTE PAS !', 280, 144, RED)
# ---- F1 / F2: they sell, the price falls
def sellph(c, s, q):
    n = 0 if q < 1363 else min(1, .4 + .6 * ((q - 1363) % 6 < 3)); c.save(); c.translate(0, .98); b = ret(-.34, -.42, .34, .42, .07); c.drawPath(b, F('#12142C')); c.drawPath(b, S(.045)); c.drawPath(ret(-.28, -.35, .28, .35, .03), F('#1E50D8')); word(c, '2 000 BTC', 0, -.22, .11, WHT, .5); btc(c, 0, -.05, .10); z = ret(-.24, .10 + .02 * n, .24, .29 + .02 * n, .05); c.drawPath(z, F('#F2303A' if not n else '#FF7A6A')); c.drawPath(z, S(.03)); word(c, 'VENDRE', 0, .195 + .02 * n, .11, WHT, .42); c.restore(); hand(c, s.J['E']); hand(c, s.J['D'])
@uma
def _f1(): return [A_('violet', (.0, .30), {1304: dict(r=0, E=(-.36, 1.0), D=(.36, 1.0)), 1320: dict(cab=8), 1334: dict(cab=-8), 1350: dict(cab=0, inc=8), **{1363 + 4 * i: dict(D=((.15, 1.05), (.36, .95))[i % 2]) for i in range(5)}}, [(1304, 'duvida'), (1326, 'esperto'), (1363, 'feliz')], 1304, 1385, U=.80, sem=9, frente=sellph)]
def F1(Q, q): pinta(Q, q, _f1()); big(Q, q, 1320, 1360, 'PAS UNE SECONDE…', 280, 124, WHT); big(Q, q, 1363, 1385, 'TOUT VENDRE !', 280, 150, RED)
def chart(c, q):
    bgd(c, '#141B4A', '#3A1E6A', 1.45, 1.05); [c.drawLine(-1.4, y, 1.4, y, S(.010, '#5A6AD0')) for y in (-.6, -.2, .2, .6)]; u = min(1, max(0, (q - 1396) / 74.)); X = np.linspace(-1.3, 1.3, 40); R = np.random.RandomState(6); Y = np.where(X < .05, -.45 + .07 * np.sin(X * 9), -.45 + 1.15 * np.clip((X - .05) / .75, 0, 1) ** .8) + R.uniform(-.04, .04, 40); n = max(2, int(40 * u)); p = skia.Path(); p.moveTo(float(X[0]), float(Y[0])); [p.lineTo(float(a), float(b)) for a, b in zip(X[1:n], Y[1:n])]; k = '#FF5A4A' if q >= 1426 else '#8DF0A0'; c.drawPath(p, S(.13)); c.drawPath(p, S(.07, k)); c.drawPath(el(float(X[n - 1]), float(Y[n - 1]), .08, .08), F(WHT)); btc(c, -1.12, -.74, .15); word(c, 'BITCOIN', -.45, -.74, .19, WHT, 1.)
    if q >= 1436: s = salta(q - 1436, 1., .35, .5); c.save(); c.translate(-.62, .45); c.scale(s, s); b = ret(-.55, -.24, .55, .24, .06); c.drawPath(b, F('#F2303A')); c.drawPath(b, S(.045)); word(c, '−15 %', 0, .0, .34, WHT, .95); c.restore()
@uma
def _f2(): return [A_('vert', (-.98, .75), {1385: dict(r=20, E=(-.4, .5), D=(.4, .5)), 1400: dict(cab=6), 1426: dict(r=0, E=(-.62, -.4), D=(.62, -.4), pula=.12), 1438: dict(pula=0, cab=-7), 1466: dict(E=(-.24, -.05), D=(.24, -.05), cab=7)}, [(1385, 'calmo'), (1426, 'susto'), (1466, 'triste')], 1385, 1496, U=.66, sem=7), A_('moovo', (.90, .60), {1385: dict(r=-30, E=(-.4, .5), D=(.4, .5)), 1398: dict(E=(-.72, -.5), cab=6), 1428: dict(E=(-.75, -.1), cab=-7), 1450: dict(r=0, E=(-.72, -.1), D=(.72, -.1)), 1475: dict(cab=7)}, [(1385, 'fala'), (1426, 'uau'), (1460, 'confuso')], 1385, 1496, U=.70, sem=3, fala=(1387, 1494))]
def F2(Q, q): parede(Q, q, (0, 2.15, 2.75), 1., lambda c: (c.save(), c.clipPath(ret(-1.42, -1.02, 1.42, 1.02, .03)), chart(c, q), c.restore()), (-1.5, 1.5, -1.1, 1.1)); pinta(Q, q, _f2()); big(Q, q, 1426, 1460, 'ÇA S’ÉCROULE !', 270, 144, RED); big(Q, q, 1462, 1496, 'EN MINUTES !', 270, 150, WHT)
# ---- G1 / G2: panic, block, recover
def alarm(c, q):
    if q < 1554: bgd(c, '#F2303A', '#A8104A'); z = pol([(0, -.58), (.62, .38), (-.62, .38)]); c.save(); c.scale(1 + .05 * math.sin(q * .8), 1 + .05 * math.sin(q * .8)); c.drawPath(z, S(.14)); c.drawPath(z, F(GLD)); word(c, '!', 0, .05, .62, TR, .3); c.restore(); word(c, 'ERREUR ERREUR ERREUR', 0, .66, .15, WHT, 2.2)
    else: bgd(c, '#2A3270', '#141B36'); s = salta(q - 1554, 1., .35, .5); c.save(); c.scale(s, s); c.drawPath(cur([(-.24, -.10), (-.24, -.42), (0, -.60), (.24, -.42), (.24, -.10)]), S(.20)); c.drawPath(cur([(-.24, -.10), (-.24, -.42), (0, -.60), (.24, -.42), (.24, -.10)]), S(.10, '#DCE6FF')); b = ret(-.42, -.14, .42, .46, .07); c.drawPath(b, F(GLD)); c.drawPath(b, S(.06)); c.drawPath(el(0, .10, .08, .08), F(TR)); c.drawLine(0, .10, 0, .28, S(.07)); c.restore(); word(c, 'BLOQUÉ', 0, .68, .18, WHT, 1.4)
@uma
def _g1(): return [A_('chef', [(1496, (-2.2, .5)), (1524, (.9, .45)), (1548, (-.72, .4)), (1575, (-.70, .4))], {1496: dict(r=60, E=(-.62, -.45), D=(.62, -.45), inc=6), 1524: dict(r=-60), 1550: dict(r=0, inc=0, D=(.65, -.6), E=(-.4, .4)), 1561: dict(D=(.45, .2), pula=.05), 1568: dict(pula=0, cab=6)}, [(1496, 'grita'), (1561, 'foco')], 1496, 1575, U=.62, sem=6, frente=lambda c, s, q: tie(c)), A_('tech', [(1496, (2.2, .9)), (1530, (-.9, .85)), (1552, (.80, .75)), (1575, (.80, .75))], {1496: dict(r=-60, E=(-.62, -.45), D=(.62, -.45), inc=6), 1530: dict(r=60), 1553: dict(r=0, inc=0, E=(-.24, -.05), D=(.24, -.05)), 1564: dict(E=(-.4, .4), D=(.4, .4), cab=8)}, [(1496, 'medo'), (1564, 'cansado')], 1496, 1575, U=.60, sem=5)]
def G1(Q, q): scr(Q, q, fn=lambda c: alarm(c, q)); pinta(Q, q, _g1()); q < 1554 and siren(Q, q); big(Q, q, 1498, 1521, 'PANIQUE !!', 270, 176, WHT); big(Q, q, 1528, 1553, '35 MINUTES', 270, 160, GLD); big(Q, q, 1554, 1575, 'TOUT BLOQUÉ !', 270, 150, RED)
@uma
def _g2(): return [A_('chef', (-1.0, .55), {1575: dict(r=20, E=(-.4, .4), D=(.62, -.3)), 1588: dict(E=(-.62, -.45), D=(.62, -.45), r=0, pula=.10), 1602: dict(pula=0, cab=6), 1611: dict(E=(-.4, .4), D=(.24, -.02), cab=-8), 1636: dict(E=(-.72, -.10), D=(.72, -.10), cab=6), 1660: dict(cab=-6)}, [(1575, 'foco'), (1588, 'feliz'), (1610, 'duvida'), (1636, 'triste')], 1575, 1688, U=.70, sem=6, frente=lambda c, s, q: tie(c)), A_('violet', [(1622, (2.4, .4)), (1642, (.95, .4)), (1688, (.85, .4))], {1622: dict(r=-40, E=(-.4, .5), D=(.4, .5)), 1644: dict(r=0, E=(-.62, .1), D=(.62, .1), cab=6), 1668: dict(cab=-6)}, [(1622, 'esperto'), (1660, 'orgulho')], 1622, 1688, U=.70, sem=9, frente=lambda c, s, q: (shades(c), purse(c, 0, 1.02), hand(c, s.J['E']), hand(c, s.J['D'])))]
def shades(c): [(c.drawPath(ret(sx * .17 - .14, -.10, sx * .17 + .14, .08, .05), F(TR))) for sx in (-1, 1)]; c.drawLine(-.05, -.05, .05, -.05, S(.05)); [c.drawLine(sx * .17 - .07, -.05, sx * .17 - .02, .03, S(.025, WHT, .8)) for sx in (-1, 1)]
def purse(c, x, y): z = cur([(x - .18, y - .32), (x - .42, y), (x - .40, y + .32), (x, y + .42), (x + .40, y + .32), (x + .42, y), (x + .18, y - .32)], True, .8); c.drawPath(z, F('#3CC88A')); c.drawPath(z, S(.05)); b = ret(x - .20, y - .38, x + .20, y - .27, .04); c.drawPath(b, F(GLD)); c.drawPath(b, S(.035)); word(c, '€', x, y + .06, .40, WHT, .5)
def G2(Q, q):
    for i in range(16):
        t = (q - 1575 - 1.6 * i) / 13.
        if 0 <= t < 1: s = (-1) ** i; A, B = np.array([s * 2.4, .4, 2.4 + .3 * (i % 4)]), np.array([-.1, 1.4, 1.0]); w = A + (B - A) * suav(t); parede(Q, q, tuple(w), 1., lambda c: btc(c, 0, 0, .15, math.cos(q * .4 + i)), (-.25, .25, -.25, .25))
    pinta(Q, q, _g2()); glint(Q, q, (-.2, 1.0, 1.3), 1590, 20, 130); big(Q, q, 1580, 1609, '99,7 % RÉCUPÉRÉS', 280, 130, GRN); big(Q, q, 1610, 1630, 'PRESQUE…', 280, 170, WHT); big(Q, q, 1638, 1688, '1 788 BTC VENDUS', 280, 128, '#FF9A1F')
# ---- H1 / H2: court
def gavel(c, x, y, a): c.save(); c.translate(x, y); c.rotate(a); [c.drawLine(0, 0, .55, 0, S(w, k)) for w, k in ((.13, TR), (.07, '#A8683A'))]; b = ret(.42, -.24, .72, .24, .04); c.drawPath(b, F('#C88A54')); c.drawPath(b, S(.045)); [c.drawPath(ret(.40, y0, .74, y0 + .07), F(GLD)) for y0 in (-.17, .10)]; c.restore()
def wig(c): [(c.drawPath(el(x, y, r, r), S(.05)), ) for x, y, r in WG]; [c.drawPath(el(x, y, r, r), F('#F3F5FF')) for x, y, r in WG]
WG = [(-.50, -.05, .13), (-.52, .18, .13), (.50, -.05, .13), (.52, .18, .13), (-.40, -.28, .16), (.40, -.28, .16), (-.18, -.42, .18), (.18, -.42, .18)]
def J_(K, C, a, b, hit=9999):
    def f(c, s, q): wig(c); h = s.J['D']; t = q - hit; an = -80 if t < -4 else (-80 + 95 * suav((t + 4) / 4.) if t < 0 else (15 - 60 * suav((t - 5) / 10.) if t > 5 else 15)); gavel(c, float(h[0]), float(h[1]), an); hand(c, h)
    return A_('juge', (0, 2.05), K, C, a, b, U=.78, sem=11, frente=f, base=lambda q: (0, 0, .62), chao=False, sombra=0)
@uma
def _h1(): return [J_({1688: dict(r=0, E=(-.4, .4), D=(.45, .2)), 1712: dict(cab=5), 1740: dict(cab=-5)}, [(1688, 'neutro'), (1730, 'duvida')], 1688, 1761), A_('chef', [(1688, (-1.6, .5)), (1704, (-.98, .5)), (1761, (-.96, .5))], {1688: dict(r=40, E=(-.4, .5), D=(.55, -.1)), 1716: dict(D=(.78, -.12), inc=8, cab=5), 1732: dict(cab=-6), 1744: dict(cab=6)}, [(1688, 'foco'), (1712, 'furia')], 1688, 1761, U=.70, sem=6, frente=lambda c, s, q: tie(c), fala=(1690, 1745)), A_('violet', (.95, .5), {1688: dict(r=-30, E=(-.4, .5), D=(.4, .5)), 1718: dict(E=(-.24, -.05), D=(.24, -.05), cab=6), 1742: dict(E=(-.62, -.2), D=(.62, -.2), cab=-6)}, [(1688, 'orgulho'), (1718, 'susto')], 1688, 1761, U=.68, sem=9)]
def H1(Q, q): pinta(Q, q, _h1()); big(Q, q, 1716, 1761, 'EN JUSTICE !', 270, 156, WHT)
@uma
def _h2(): return [J_({1761: dict(r=0, E=(-.4, .4), D=(.5, -.35)), 1776: dict(D=(.52, -.45)), 1780: dict(D=(.48, .25)), 1792: dict(D=(.5, .1), cab=5), 1810: dict(cab=-5)}, [(1761, 'foco'), (1780, 'grita'), (1796, 'fala')], 1761, 1824, 1780), A_('chef', (-.98, .55), {1761: dict(r=20, E=(-.24, .0), D=(.24, .0)), 1782: dict(r=0, E=(-.62, -.5), D=(.62, -.5), pula=.18), 1804: dict(pula=.10)}, [(1761, 'medo'), (1782, 'feliz')], 1761, 1824, U=.68, sem=6, frente=lambda c, s, q: tie(c)), A_('violet', (.95, .55), {1761: dict(r=-20, E=(-.24, .0), D=(.24, .0)), 1782: dict(E=(-.4, .5), D=(.4, .5), cab=12, r=0), 1800: dict(E=(-.62, .1), D=(.62, .1), cab=8)}, [(1761, 'medo'), (1782, 'triste')], 1761, 1824, U=.68, sem=9, frente=lambda c, s, q: q >= 1798 and (purse(c, 0, 1.02), hand(c, s.J['E']), hand(c, s.J['D'])))]
def H2(Q, q): pinta(Q, q, _h2()); shake_lines(Q, q, (.45, 1.3, 1.6), 1780, 12, .3, .8, WHT); big(Q, q, 1780, 1797, 'GAGNÉ !', 270, 180, GRN); big(Q, q, 1798, 1824, 'RENDS L’ARGENT !', 270, 136, RED)
# ---- Z1 / Z2: moral
@uma
def _z1(): return [A_('moovo', (.05, .42), {1824: dict(r=0, E=(-.62, -.45), D=(.62, -.45), cab=8), 1838: dict(cab=-8, E=(-.4, .4), D=(.45, .2)), 1851: dict(D=(.50, .0), E=(-.62, -.40), pula=.14), 1864: dict(pula=0, cab=7)}, [(1824, 'cansado'), (1840, 'duvida'), (1851, 'uau')], 1824, 1872, U=.74, sem=3, frente=lambda c, s, q: q >= 1838 and ph('D', '+1 Md€', '#249A66', 1.15)(c, s, q))]
def Z1(Q, q): pinta(Q, q, _z1()); big(Q, q, 1832, 1850, 'UN MATIN…', 270, 160, WHT); big(Q, q, 1851, 1872, 'MILLIARDAIRE ?!', 270, 140, GLD)
@uma
def _z2(): return [A_('moovo', [(1872, (-1.5, .1)), (1890, (-.55, .1)), (1914, (-.50, .1))], {1872: dict(r=60, E=(-.4, .5), D=(.62, -.2), inc=8), 1890: dict(r=0, inc=0, E=(-.62, -.35), D=(.62, -.35)), 1900: dict(E=(-.4, .5), D=(.24, -.02), cab=8)}, [(1872, 'feliz'), (1890, 'susto'), (1900, 'esperto')], 1872, 1914, U=.70, sem=3, fala=(1874, 1910)), A_('juge', [(1872, (2.2, .1)), (1888, (.72, .05)), (1914, (.72, .05))], {1872: dict(r=-50, E=(-.5, .0), D=(.4, .5)), 1889: dict(r=-20, E=(-.66, -.30), cab=-6), 1902: dict(cab=6)}, [(1872, 'foco'), (1889, 'furia')], 1872, 1914, U=.72, sem=11, frente=lambda c, s, q: wig(c))]
def Z2(Q, q): pinta(Q, q, _z2()); big(Q, q, 1874, 1895, 'ATTENDS UN PEU !', 270, 136, RED); big(Q, q, 1896, 1914, 'PAS DE YACHT !', 270, 150, GLD)
