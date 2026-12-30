import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2d import *
from plano import CLIPES
LIME = ('#F2FF9A', '#C8F02A', '#A4CC18', '#6E8E0C'); ORG = ('#FFC08A', '#FF7A1F', '#D85A0C', '#8E3A06')
bonecos.YH['casque'] = bonecos.YH['coco']; bonecos.HAT['casque'] = lambda c, p: bonecos.redondo(c, p, ('#F3F5FF', '#FFFFFF', '#B8C4E8'), faixa='#C8D4F4', ab=.555, cp=.445, h=.31)
cast('vol1', LIME, '#1C1830', '#100E20', 'casque', botoes='#2A2E4A', bolso=False)
cast('vol2', ORG, '#1C1830', '#100E20', 'casque', botoes='#2A2E4A', bolso=False)
cast('garde', ('#5A7AE8', '#2E4CC0', '#2238A0', '#142470'), '#3A2A20', '#201610', 'quepe', botoes='#FFD23F')
cast('boss', ('#A9B2D8', '#6A76A8', '#4A5688', '#2C3560'), '#C8642E', '#8A3E18', botoes='#F3F5FF')
def stripes(c, full=1):
    [(c.drawPath(ret(-.255, y, .255, y + .11, .02), F('#F6FAFF')), c.drawPath(ret(-.255, y, .255, y + .11, .02), S(.018))) for y in (.86, 1.14)]
def mask(c):
    p = skia.Path(); p.addPath(ret(-.47, -.17, .47, .17, .10)); [p.addPath(el(sx * .17, 0, .135, .135)) for sx in (-1, 1)]; p.setFillType(skia.PathFillType.kEvenOdd); c.save(); c.clipPath(el(0, 0, .5, .5), doAntiAlias=True); c.drawPath(p, F('#1B1E38')); c.restore(); [c.drawPath(el(sx * .17, 0, .135, .135), S(.022)) for sx in (-1, 1)]
def thief(*more):
    def f(c, s, q): stripes(c); mask(c); [m(c, s, q) for m in more]
    return f
def crown2(c, x, y, k=1., rot=0, sq=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k * sq); G = '#FFC93A'
    for i, a in enumerate((-.30, -.15, 0, .15, .30)): z = cur([(a * .9, .10), (a * 1.35, -.12), (a * .9, -.30), (0, -.36)]); c.drawPath(z, S(.10)); c.drawPath(z, S(.055, G)); c.drawPath(el(a * 1.30, -.12, .035, .035), F('#FFFFFF'))
    b = ret(-.32, .06, .32, .22, .04); c.drawPath(b, F(G)); c.drawPath(b, S(.035)); [c.drawPath(z, w) for a in (-.21, 0, .21) for z in (el(a, .14, .052, .052),) for w in (F('#1FE08A'), S(.018))]; [c.drawPath(el(a, .14, .026, .026), F('#FFFFFF')) for a in (-.105, .105)]
    o = el(0, -.40, .07, .07); c.drawPath(o, F('#1FE08A')); c.drawPath(o, S(.026)); [c.drawLine(*l, S(.05)) for l in ((0, -.60, 0, -.48), (-.05, -.55, .05, -.55))]; [c.drawLine(*l, S(.024, '#FFF6D0')) for l in ((0, -.60, 0, -.48), (-.05, -.55, .05, -.55))]; c.restore()
def gem(c, x, y, k, cor, kind=0):
    c.save(); c.translate(x, y); c.scale(k, k)
    if kind == 0: z = pol([(-.5, -.2), (-.25, -.5), (.25, -.5), (.5, -.2), (0, .5)]); c.drawPath(z, F(cor)); c.drawPath(z, S(.09)); c.drawPath(pol([(-.25, -.5), (0, -.2), (.25, -.5)]), S(.05, '#FFFFFF')); c.drawLine(-.5, -.2, .5, -.2, S(.05, '#FFFFFF'))
    elif kind == 1: c.drawPath(el(0, 0, .45, .45), S(.20)); c.drawPath(el(0, 0, .45, .45), S(.10, '#FFC93A')); [(c.drawPath(el(.45 * math.cos(a), .45 * math.sin(a), .11, .11), F(cor)), c.drawPath(el(.45 * math.cos(a), .45 * math.sin(a), .11, .11), S(.05))) for a in np.linspace(.3, 2.8, 5)]
    else: z = cur([(-.55, .25), (-.3, -.15), (0, -.45), (.3, -.15), (.55, .25)]); c.drawPath(z, S(.24)); c.drawPath(z, S(.13, '#FFC93A')); [(c.drawPath(el(a, b, .10, .10), F(cor)), c.drawPath(el(a, b, .10, .10), S(.05))) for a, b in ((-.3, -.15), (0, -.45), (.3, -.15))]
    c.restore()
JEW = (('#3A7BFF', 1), ('#1FE08A', 2), ('#FF3EA5', 0), ('#3A7BFF', 2), ('#EAF8FF', 0), ('#1FE08A', 1), ('#9B6BFF', 0), ('#EAF8FF', 1), ('#FFD23F', 2))
def glint(Q, q, P, q0, per=16, r=120):
    t = (q - q0) % per
    if q >= q0 and t < 7: w = proj(q, P)[0]; Q.estrela(float(w[0]), float(w[1]), r * math.sin(math.pi * t / 7.), '#FFFFFF', 1, 20, 4)
def bag(c, x, y, k=1., full=0., txt='88 M€'):
    c.save(); c.translate(x, y); c.scale(k, k); w = .30 + .16 * full
    if full > .1: [gem(c, a * full, -.42 - .06 * abs(i - 2), .22, JEW[i][0], JEW[i][1]) for i, a in enumerate((-.22, -.11, 0, .11, .22))]
    z = cur([(-.20, -.34), (-w, .0), (-w * 1.02, .34), (0, .44), (w * 1.02, .34), (w, .0), (.20, -.34)], True, .8); c.drawPath(z, F('#4A3E8A')); c.drawPath(z, S(.05)); b = ret(-.22, -.40, .22, -.28, .04); c.drawPath(b, F('#FFD23F')); c.drawPath(b, S(.035)); word(c, txt, 0, .10, .22, '#FFD23F', w * 1.5); c.restore()
def rays(c, r, q, cor='#FFE9A8', n=12): [c.drawPath(pol([(0, 0), (r * math.cos(a - .09), r * math.sin(a - .09)), (r * math.cos(a + .09), r * math.sin(a + .09))]), F(cor, .34)) for a in np.linspace(0, 6.283, n, False) + q * .012]
def glass(Q, q, x, y, z=1.60, w=.80, h=1.05, crack=0.):
    """glass box around a jewel"""
    def d(c):
        b = ret(-w / 2, -h / 2, w / 2, h / 2, .03); c.drawPath(b, F('#CFE8FF', .16)); c.drawPath(b, S(.030, '#F3FAFF', .95)); [c.drawPath(pol([(-w * .38 + a, h * .42), (-w * .22 + a, h * .42), (w * .06 + a, -h * .42), (-w * .10 + a, -h * .42)]), F('#FFFFFF', .20)) for a in (0, w * .30)]
        if crack > 0: [c.drawPath(pol([(0, 0), (.16 * math.cos(a), .16 * math.sin(a)), (.30 * math.cos(a + .2), .30 * math.sin(a + .2)), (crack * .6 * math.cos(a), crack * .6 * math.sin(a))], False) if False else cur([(0, 0), (.16 * math.cos(a), .16 * math.sin(a)), (crack * .5 * math.cos(a + .18), crack * .5 * math.sin(a + .18))]), S(.020, '#FFFFFF')) for a in np.linspace(0, 6.283, 9, False)]
    parede(Q, q, (x, y, z), 1., d, (-w, w, -h, h))
def shards(Q, q, P, q0, n=26):
    t = q - q0
    if 0 <= t < 18:
        R = np.random.RandomState(4); p, z, f = proj(q, P); e = f / z
        def d(c):
            for i in range(n): a, v, s = R.uniform(0, 6.28), R.uniform(.03, .10), R.uniform(.03, .08); x, y = float(p[0]) + e * v * t * math.cos(a), float(p[1]) + e * (v * t * math.sin(a) + .004 * t * t); c.save(); c.translate(x, y); c.rotate(a * 57 + t * 20); g = pol([(-s * e, s * e * .5), (s * e, .2 * s * e), (0, -s * e)]); c.drawPath(g, F('#DDF2FF', .9 * (1 - t / 18.))); c.drawPath(g, S(6, '#5A8AD8', 1 - t / 18.)); c.restore()
        Q.pinta(d)
def sparks(Q, q, P, q0, q1, n=22):
    if q0 <= q < q1:
        R = np.random.RandomState(q); p, z, f = proj(q, P); e = f / z; x0, y0 = float(p[0]), float(p[1]); Q.pinta(lambda c: [c.drawLine(x0, y0, x0 + e * r * math.cos(a), y0 + e * r * math.sin(a), S(w, k)) for a, r, w, k in [(R.uniform(-.6, 3.6), R.uniform(.15, .75), R.choice([5, 9, 13]), R.choice(['#FFD23F', '#FFFFFF', '#FF8A1F'])) for _ in range(n)]]); Q.estrela(x0, y0, 90 + 40 * (q % 2), '#FFFFFF', 1, q * 30, 8)
def saw(side='D', x=.18, y=-.05):
    def f(c, s, q): h = s.J[side]; a, b = float(h[0]), float(h[1]); c.drawPath(ret(a - .14, b - .10, a + .20, b + .10, .05), F('#E0202C')); c.drawPath(ret(a - .14, b - .10, a + .20, b + .10, .05), S(.04)); d = el(a + x + .14, b + y, .17, .17); c.drawPath(d, F('#DCE6FF')); c.drawPath(d, S(.04)); [c.drawLine(a + x + .14, b + y, a + x + .14 + .15 * math.cos(q * 1.3 + k), b + y + .15 * math.sin(q * 1.3 + k), S(.02, '#6A76A8')) for k in (0, 2.1, 4.2)]; hand(c, h)
    return f
def money(q, q0, q1, top=88): return '%d 000 000 €' % int(top * suav((q - q0) / float(q1 - q0)))
# ---- A1: hook, the crown and the price
@uma
def _a1(): return [A_('vol1', [(0, (-1.45, 1.35)), (22, (-.78, 1.15)), (41, (-.70, 1.05))], {0: dict(r=30, E=(-.4, .3), D=(.45, .25)), 14: dict(D=(.70, -.05), cab=6), 29: dict(D=(.95, -.10), cab=-4, inc=6)}, [(0, 'esperto'), (29, 'uau')], 0, 41, U=.66, sem=4, frente=thief()), A_('vol2', [(0, (1.55, 1.35)), (24, (.82, 1.15)), (41, (.74, 1.05))], {0: dict(r=-30, E=(-.45, .25), D=(.4, .3)), 16: dict(E=(-.70, -.05), cab=-6), 31: dict(E=(-.95, -.12), cab=5, inc=6)}, [(0, 'esperto'), (31, 'feliz')], 0, 41, U=.68, sem=6, frente=thief())]
def A1(Q, q):
    parede(Q, q, (0, 1.2, 1.65), 1., lambda c: rays(c, 1.5, q), (-1.5, 1.5, -1.5, 1.5)); pinta(Q, q, _a1()); glass(Q, q, 0, .28); glint(Q, q, (.12, .3, 1.75), 0, 12, 170); big(Q, q, -8, 41, money(q, -2, 22), 330, 128, '#FFD23F')
# ---- A2: in seven minutes
def chrono(c, q, q0, q1):
    t = int(420 * suav((q - q0) / float(q1 - q0))); b = ret(-.62, -.26, .62, .26, .08); c.drawPath(b, F('#12142C')); c.drawPath(b, S(.05)); word(c, '%d:%02d' % (t // 60, t % 60), 0, .0, .38, '#FF5A4A', 1.1)
@uma
def _a2(): return [A_('vol1', [(41, (-.62, .45)), (74, (-.78, .35))], {41: dict(r=20, E=(-.62, -.30), D=(.50, -.60), pula=.10), 52: dict(pula=0, cab=8), 62: dict(cab=-6)}, [(41, 'grita'), (56, 'feliz')], 41, 74, U=.70, sem=4, frente=thief(lambda c, s, q: (crown2(c, float(s.J['D'][0]) + .05, float(s.J['D'][1]) - .22, .85, 10), hand(c, s.J['D'])))), A_('vol2', [(41, (.70, .45)), (74, (.84, .35))], {41: dict(r=-20, E=(-.4, .35), D=(.4, .35)), 52: dict(cab=-6), 64: dict(cab=8)}, [(41, 'uau'), (54, 'feliz')], 41, 74, U=.70, sem=6, frente=thief(lambda c, s, q: (bag(c, 0, .98, 1.1, 1.), hand(c, s.J['E']), hand(c, s.J['D']))))]
def A2(Q, q): parede(Q, q, (0, 2.3, 3.35), 1.25, lambda c: chrono(c, q, 41, 60), (-.8, .8, -.4, .4)); pinta(Q, q, _a2()); shake_lines(Q, q, (0, .4, 1.7), 41, 14, .8, 1.5, '#FFF6D0'); big(Q, q, 57, 74, '7 MINUTES !', 300, 136, '#FFFFFF')
# ---- A3: in broad daylight
def shades(c, s, q): [c.drawPath(el(sx * .17, .0, .15, .13), F('#1B2547')) for sx in (-1, 1)]; c.drawLine(-.10, -.03, .10, -.03, S(.05, '#1B2547'))
@uma
def _a3(): return [A_('vol2', [(74, (-.9, .55)), (108, (.35, .45))], {74: dict(r=60, E=(-.5, .1), D=(.55, -.1))}, 'feliz', 74, 108, U=.68, sem=6, frente=thief(lambda c, s, q: (bag(c, -.05, .98, .95, 1.), hand(c, s.J['E'])))), A_('rose', (1.18, .95), {74: dict(r=-25, E=(-.45, -.10), D=(.44, .6)), 90: dict(cab=8, E=(-.62, -.40))}, [(74, 'neutro'), (88, 'uau')], 74, 108, U=.62, sem=5), A_('violet', (-1.45, 1.0), {74: dict(r=25, D=(.5, .1), E=(-.4, .6)), 88: dict(cab=-7, D=(.62, -.40))}, [(74, 'duvida'), (90, 'susto')], 74, 108, U=.62, sem=9)]
def A3(Q, q): pinta(Q, q, _a3()); big(Q, q, 80, 108, 'EN PLEIN JOUR !', 300, 122, '#FFD23F')
# ---- A4: the password?
def camview(c, W, H, i, q):
    c.drawPath(ret(-W, -H, W, H), F(('#3A5AC8', '#4A4AB8', '#2E6AC0')[i % 3])); [c.drawLine(-W, y, W, y, S(.006, '#FFFFFF', .10)) for y in np.arange(-H + ((q * .008) % .08), H, .08)]
    k = i % 6
    if k == 0: crown2(c, 0, .06, .55)
    elif k == 1: c.drawPath(pol([(-.30, .22), (.30, .22), (0, -.24)]), F('#9AE0FF')); c.drawPath(pol([(-.30, .22), (.30, .22), (0, -.24)]), S(.02))
    elif k == 2: c.drawPath(ret(-.18, -.24, .18, .18), F('#FFC93A')); c.drawPath(ret(-.18, -.24, .18, .18), S(.02)); c.drawPath(el(0, -.04, .08, .10), F('#FFE4C8')); c.drawPath(cur([(-.12, .17), (0, .05), (.12, .17)]), S(.05, '#5A3A2A'))
    elif k == 3: [(c.drawPath(el(x, -.06, .06, .06), F('#FFFFFF')), c.drawPath(ret(x - .06, .01, x + .06, .22, .03), F(z))) for x, z in ((-.18, '#FF3EA5'), (.02, '#1EC8FF'), (.20, '#FF8A1F'))]
    elif k == 4: gem(c, 0, 0, .40, '#EAF8FF', 0)
    else: c.drawPath(ret(-.22, -.18, .22, .22), F('#F0D8A8')); c.drawPath(ret(-.08, -.05, .08, .22), F('#3A56C0'))
    c.drawPath(el(-W + .08, -H + .07, .03, .03), F('#FF3040', 1 if q % 20 < 12 else .2)); c.drawPath(ret(-W, -H, W, H), S(.02))
def field(c, w, txt, cor='#1B2547', bad=0, size=.26): b = ret(-w, -.20, w, .20, .06); c.drawPath(b, F('#FFFFFF')); c.drawPath(b, S(.045, '#FF3040' if bad else TR)); word(c, txt, 0, .01, size, cor, w * 1.8)
@uma
def _a4(): return [A_('moovo', (.0, .45), {108: dict(E=(-.40, .55), D=(.40, .55), r=12), 124: dict(D=(.62, -.35), cab=6), 140: dict(cab=-6), 158: dict(D=(.18, -.02), E=(-.35, .35), cab=8, r=-8), 176: dict(E=(-.62, -.30), D=(.62, -.30), cab=-4)}, [(108, 'fala'), (128, 'esperto'), (158, 'duvida'), (176, 'uau')], 108, 196, U=.72, sem=3, fala=(108, 192))]
def A4(Q, q):
    for i in range(6): parede(Q, q, (-1.12 + 1.12 * (i % 3), 2.21, 1.95 + .80 * (i // 3)), 1., lambda c, i=i: camview(c, .48, .33, i, q), (-.55, .55, -.4, .4))
    pinta(Q, q, _a4()); big(Q, q, 110, 134, 'LE CASSE DU LOUVRE', 300, 104, '#FFD23F')
    if q >= 156: onscreen(Q, q, 156, 196, lambda c, k: (c.save(), c.translate(540, 330), c.scale(k * 430, k * 430), word(c, 'MOT DE PASSE :', 0, -.34, .19, '#FFFFFF', 1.6), field(c, .88, '? ' * min(6, 1 + (q - 160) // 5), '#E0202C', 0, .24), c.restore()))
# ---- P1 / P2: Sunday, 9:30
def clock(c, q, h=9.5, spin=0): c.drawPath(el(0, 0, .5, .5), F('#FFF6D8')); c.drawPath(el(0, 0, .5, .5), S(.07)); c.drawPath(el(0, 0, .5, .5), S(.03, '#FFD23F')); [c.drawLine(.40 * math.sin(a), -.40 * math.cos(a), .32 * math.sin(a), -.32 * math.cos(a), S(.035)) for a in np.linspace(0, 6.283, 12, False)]; [c.drawLine(0, 0, L * math.sin(a), -L * math.cos(a), S(w)) for a, L, w in ((math.radians(30 * (h + spin)), .22, .075), (math.radians(360 * ((h + spin) % 1)), .34, .05))]
@uma
def _p1(): return [A_('moovo', [(196, (-.95, -.9)), (269, (.35, -.9))], {196: dict(r=60, E=(-.4, .4), D=(.4, .4)), 235: dict(D=(.55, -.35))}, 'sorri', 196, 269, U=.64, sem=3), A_('bleu', [(196, (1.6, .4)), (269, (.9, .6))], {196: dict(r=-50, E=(-.4, .5), D=(.4, .5))}, 'calmo', 196, 269, U=.58, sem=5), A_('violet', [(196, (-2.1, .6)), (269, (-1.4, .6))], {196: dict(r=50, E=(-.4, .5), D=(.4, .5))}, 'sorri', 196, 269, U=.58, sem=8)]
def P1(Q, q):
    pinta(Q, q, _p1()); big(Q, q, 197, 234, '19 OCTOBRE 2025', 300, 116, '#FFFFFF')
    if q >= 235: onscreen(Q, q, 235, 269, lambda c, k: (c.save(), c.translate(540, 350), c.scale(k * 380, k * 380), clock(c, q, 9.5, min(0, (q - 247) * .06)), c.restore()))
def photo(c, s, q): h = s.J['D']; x, y = float(h[0]), float(h[1]); b = ret(x - .13, y - .20, x + .13, y + .12, .04); c.drawPath(b, F('#1B2547')); c.drawPath(b, S(.03)); c.drawPath(el(x, y - .04, .05, .05), F('#8DE4FF')); hand(c, h)
@uma
def _p2(): return [A_('rose', [(269, (-1.5, .9)), (337, (-.95, .7))], {269: dict(r=40, D=(.55, -.25), E=(-.4, .5))}, 'feliz', 269, 337, U=.64, sem=5, frente=photo), A_('vert', [(269, (-.5, 1.0)), (337, (-.05, .8))], {269: dict(r=40, E=(-.62, -.5), D=(.62, -.5)), 300: dict(E=(-.4, .5), D=(.4, .5))}, 'uau', 269, 337, U=.60, sem=8), A_('garde', (1.05, .30), {269: dict(r=-20, E=(-.44, .6), D=(.44, .6)), 300: dict(E=(-.70, -.05), cab=5), 322: dict(cab=-6)}, [(269, 'calmo'), (312, 'cansado')], 269, 337, U=.68, sem=7), A_('orange', [(269, (-2.0, .5)), (337, (-1.5, .3))], {269: dict(r=40, E=(-.4, .5), D=(.4, .5))}, 'sorri', 269, 337, U=.60, sem=11)]
def P2(Q, q): pinta(Q, q, _p2()); tag(Q, q, 284, 334, 'N°1 MONDIAL', (0, 1.6, 2.0), -120, -330, 116, '#1E8CFF')
# ---- T1 / T2 / T3: the truck, the vests, the lift
def exhaust(Q, q, P, q0, n=5):
    for i in range(n):
        t = q - q0 - 5 * i
        if 0 <= t < 22: p, z, f = proj(q, P); e = f / z * (.10 + .016 * t); Q.pinta(lambda c: c.drawPath(el(float(p[0]) - e * .4 * t * .2, float(p[1]) - 3 * t, e, e * .8), F('#E8E4FF', .7 * (1 - t / 22.))))
@uma
def _t1(): return [A_('vol1', [(337, (-1.35, .15)), (370, (-.95, .15)), (424, (.35, .45))], {337: dict(r=40, E=(-.4, .5), D=(.4, .5)), 372: dict(D=(.55, -.55), cab=-6), 392: dict(D=(.70, -.75), cab=5)}, [(337, 'foco'), (392, 'esperto')], 337, 424, U=.62, sem=4, frente=thief()), A_('vol2', (1.25, .35), {337: dict(r=-30, E=(-.4, .5), D=(.4, .5)), 366: dict(E=(-.6, -.45), cab=6), 384: dict(E=(-.4, -.7), cab=-5)}, [(337, 'neutro'), (384, 'feliz')], 337, 424, U=.62, sem=6, frente=thief())]
def T1(Q, q): exhaust(Q, q, (-2.5, 1.2, .3), 337); pinta(Q, q, _t1()); tag(Q, q, 356, 390, 'UN CAMION', (-1.6, 1.0, 1.75), 260, -330, 124, '#1E8CFF'); tag(Q, q, 392, 424, 'UN MONTE-CHARGE', (.45, 1.7, 2.35), -120, -430, 96)
def shrug(q0): return {q0: dict(E=(-.72, -.15), D=(.72, -.15), cab=7), q0 + 12: dict(cab=-7)}
@uma
def _t2(): return [A_('vol1', [(424, (-.55, .05)), (482, (-.55, .05)), (515, (-.95, .5))], {424: dict(r=0, E=(-.55, .15), D=(.55, .15)), 436: dict(cab=6), 456: dict(D=(.72, .25), cab=-5), 482: dict(E=(-.4, .5), D=(.4, .5), r=-20)}, [(424, 'orgulho'), (482, 'neutro')], 424, 515, U=.70, sem=4, frente=thief()), A_('vol2', [(424, (.62, .15)), (482, (.62, .15)), (515, (1.05, .5))], {424: dict(r=0, E=(-.4, .55), D=(.4, .55)), 456: dict(E=(-.70, .35), cab=6), 482: dict(E=(-.4, .5), r=20)}, [(424, 'esperto'), (482, 'neutro')], 424, 515, U=.70, sem=6, frente=thief(lambda c, s, q: 456 <= q < 482 and conehand(c, s))), A_('rose', [(480, (-2.2, -.2)), (515, (-.35, -.2))], {480: dict(r=60, E=(-.4, .5), D=(.4, .5)), 498: dict(cab=-8)}, 'calmo', 480, 515, U=.66, sem=5), A_('bleu', [(480, (2.3, -.1)), (515, (.45, -.1))], {480: dict(r=-60, E=(-.4, .5), D=(.4, .5)), 498: dict(cab=6)}, 'sorri', 480, 515, U=.66, sem=9)]
def conehand(c, s): h = s.J['E']; x, y = float(h[0]), float(h[1]); z = pol([(x - .04, y - .34), (x + .04, y - .34), (x + .16, y + .10), (x - .16, y + .10)]); c.drawPath(z, F('#FF6A1F')); c.drawPath(z, S(.04)); c.drawPath(pol([(x - .085, y - .18), (x + .085, y - .18), (x + .12, y - .04), (x - .12, y - .04)]), F('#FFFFFF')); hand(c, h)
def T2(Q, q): pinta(Q, q, _t2()); big(Q, q, 426, 454, 'GILETS JAUNES', 300, 128, '#D8FF3A'); big(Q, q, 456, 480, '+ CÔNES', 300, 160, '#FF8A1F'); big(Q, q, 486, 515, 'TOUT VA BIEN…', 300, 128, '#8DF0A0')
def lift(q): t = suav((q - 515) / 41.); return np.array([-.35 + 1.40 * t, 1.18 + .55 * t, .95 + 2.25 * t])
def basket(c): b = ret(-.62, -.42, .62, .12, .03); [c.drawLine(x, -.42, x, .05, S(.030, '#DCE6FF')) for x in np.linspace(-.58, .58, 7)]; c.drawPath(ret(-.64, -.46, .64, -.38, .03), F('#FF8A1F')); c.drawPath(ret(-.64, -.46, .64, -.38, .03), S(.03)); c.drawPath(ret(-.66, .04, .66, .16, .03), F('#FF8A1F')); c.drawPath(ret(-.66, .04, .66, .16, .03), S(.035))
@uma
def _t3():
    P = lambda dx: [(q, (lift(q)[0] + dx, lift(q)[1])) for q in range(515, 557, 4)] + [(556, (lift(556)[0] + dx, lift(556)[1]))]; k = dict(chao=False, sombra=0)
    return [A_(n, P(dx), {515: dict(r=0, E=(-.44, .5), D=(.44, .5)), 530: dict(cab=6 * s, **({'D': (.55, -.75)} if s > 0 else {'E': (-.55, -.5)})), 546: dict(cab=-6 * s)}, m, 515, 556, U=.56, sem=4 + i, frente=thief(), base=lambda q: (0, 0, lift(q)[2])) for i, (n, dx, s, m) in enumerate((('vol1', -.28, 1, 'feliz'), ('vol2', .30, -1, 'esperto')))]
def T3(Q, q):
    pinta(Q, q, _t3()); p = lift(q); parede(Q, q, (p[0], p[1] - .32, p[2] + .02), 1., basket, (-.8, .8, -.6, .3)); big(Q, q, 517, 556, 'ET ÇA MONTE…', 300, 130, '#FFFFFF')
# ---- W1: the disc cutter
def hole(c, q):
    a = 6.283 * suav((q - 560) / 20.); r = .78
    if q < 580: c.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), 200, math.degrees(a), False, S(.06, '#FFFFFF')); c.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), 200, math.degrees(a), False, S(.025, '#FF8A1F'))
    else: c.drawPath(el(0, 0, r, r), F('#0E1236')); c.drawPath(el(0, 0, r, r), S(.05, '#FFFFFF')); [c.drawPath(pol([(r * math.cos(b - .1), r * math.sin(b - .1)), (r * math.cos(b + .1), r * math.sin(b + .1)), (r * .82 * math.cos(b), r * .82 * math.sin(b))]), F('#DDF2FF')) for b in np.linspace(0, 6.283, 11, False)]; crown2(c, .1, .1, .7)
def bigsaw(q):
    def f(c): c.drawPath(ret(-.72, -.13, -.22, .13, .06), F('#E0202C')); c.drawPath(ret(-.72, -.13, -.22, .13, .06), S(.045)); d = el(0, 0, .26, .26); c.drawPath(d, F('#DCE6FF')); c.drawPath(d, S(.045)); [c.drawLine(0, 0, .22 * math.cos(q * 1.3 + k), .22 * math.sin(q * 1.3 + k), S(.025, '#6A76A8')) for k in (0, 2.1, 4.2)]; c.drawPath(el(0, 0, .06, .06), F('#1B2547'))
    return f
def tip(q): a = math.radians(200) + 6.283 * suav((q - 560) / 20.); return (.25 + .78 * math.cos(a), 1.40, 1.95 - .78 * math.sin(a))
@uma
def _w1(): return [A_('vol1', (-.72, .75), {556: dict(r=60, E=(-.35, .3), D=(.66, -.10)), 566: dict(D=(.80, -.55)), 572: dict(D=(.86, .10)), 580: dict(E=(-.6, -.4), D=(.6, -.4), pula=.08, r=20), 588: dict(pula=0)}, [(556, 'foco'), (580, 'feliz')], 556, 594, U=.68, sem=4, frente=thief()), A_('vol2', (1.42, .75), {556: dict(r=-40, E=(-.24, -.02), D=(.24, -.02)), 580: dict(E=(-.62, -.35), D=(.62, -.35), cab=6)}, [(556, 'medo'), (580, 'uau')], 556, 594, U=.66, sem=6, frente=thief())]
def W1(Q, q): parede(Q, q, (.25, 1.46, 1.95), 1., lambda c: hole(c, q), (-1., 1., -1., 1.)); pinta(Q, q, _w1()); sparks(Q, q, tip(q), 558, 580); q < 580 and parede(Q, q, tip(q), .9, bigsaw(q), (-1., .6, -.6, .6)); shards(Q, q, (.25, 1.2, 1.95), 580); big(Q, q, 558, 580, 'BZZZZZZ !', 300, 156, '#FF8A1F'); big(Q, q, 581, 594, 'ENTRÉS !', 300, 170, '#FFFFFF')
# ---- G1: the crown jewels
@uma
def _g1(): return [A_('vol1', [(594, (-1.9, .3)), (618, (-1.20, .3)), (646, (-1.15, .3))], {594: dict(r=60, E=(-.4, .3), D=(.5, .1)), 620: dict(r=25, E=(-.62, -.35), D=(.62, -.35), cab=5), 634: dict(cab=-6)}, [(594, 'esperto'), (620, 'uau')], 594, 646, U=.66, sem=4, frente=thief()), A_('vol2', [(594, (-2.6, .5)), (626, (1.10, .4)), (646, (1.12, .4))], {594: dict(r=60, E=(-.4, .3), D=(.5, .1)), 628: dict(r=-20, E=(-.24, -.05), D=(.24, -.05), cab=-6), 638: dict(cab=6)}, [(594, 'foco'), (626, 'feliz')], 594, 646, U=.66, sem=6, frente=thief())]
def G1(Q, q): [(glass(Q, q, x, 1.05), glint(Q, q, (x + .1, 1.0, 1.7), 596 + o, 14, 150)) for x, o in ((-.52, 0), (.52, 7))]; pinta(Q, q, _g1()); big(Q, q, 606, 646, 'LES JOYAUX !', 300, 150, '#FFD23F')
# ---- G2: alarm, cutting the cases
def siren(Q, q):
    a = .5 + .5 * math.sin(q * .55); Q.pinta(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), F('#FF1E3C', .20 * a)))
@uma
def _g2(): return [A_('vol1', (-.80, .35), {646: dict(r=0, E=(-.62, -.45), D=(.62, -.45), pula=.12), 656: dict(pula=0, cab=6), 676: dict(r=50, D=(.62, .02), E=(-.35, .3)), 690: dict(D=(.72, -.12)), 704: dict(D=(.66, .12))}, [(646, 'susto'), (676, 'foco')], 646, 718, U=.68, sem=4, frente=thief(lambda c, s, q: q >= 676 and saw()(c, s, q))), A_('vol2', (.90, .40), {646: dict(r=0, E=(-.72, -.30), D=(.72, -.30), pula=.12), 656: dict(pula=0, cab=-6), 676: dict(r=-45, E=(-.5, .2), D=(.4, .3)), 700: dict(cab=7, E=(-.62, .05))}, [(646, 'grita'), (676, 'foco'), (700, 'uau')], 646, 718, U=.68, sem=6, frente=thief())]
def G2(Q, q): pinta(Q, q, _g2()); glass(Q, q, 0, .24, crack=max(0, (q - 684) / 34.)); siren(Q, q); sparks(Q, q, (-.30, .10, 1.58), 678, 717); big(Q, q, 646, 675, 'ALARME !!', 300, 178, '#FFFFFF'); big(Q, q, 690, 718, 'ILS DÉCOUPENT !', 300, 120, '#FF8A1F')
# ---- G3: nine jewels in the bag
@uma
def _g3(): return [A_('vol2', (.0, .45), {718: dict(r=0, E=(-.40, .45), D=(.40, .45)), **{724 + 7 * i: dict(cab=(6, -6)[i % 2]) for i in range(9)}}, 'feliz', 718, 789, U=.72, sem=6, frente=thief(lambda c, s, q: (bag(c, 0, 1.0, 1.25, min(1., max(0, (q - 724) / 45.))), hand(c, s.J['E']), hand(c, s.J['D'])))), A_('vol1', (-1.05, .75), {718: dict(r=30, E=(-.4, .4), D=(.6, -.2)), 732: dict(D=(.72, -.45)), 744: dict(D=(.6, -.1)), 756: dict(D=(.72, -.5)), 770: dict(D=(.5, .3), cab=8)}, 'foco', 718, 789, U=.66, sem=4, frente=thief())]
def G3(Q, q):
    pinta(Q, q, _g3())
    for i in range(9):
        t = (q - 720 - 5 * i) / 12.
        if 0 <= t < 1: A, B = np.array([(-1.25, 1.25)[i % 2], .8, 1.5]), np.array([0, .2, 1.45]); w = A + (B - A) * t + np.array([0, 0, 3.0 * t * (1 - t)]); p, z, f = proj(q, w); e = f / z * .42; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(q * 14), gem(c, 0, 0, e, *JEW[i]), c.restore()))
    siren(Q, q); n = min(9, max(0, (q - 726) // 5)); n and big(Q, q, 726, 789, '%d BIJOU%s' % (n, 'X' if n > 1 else ''), 300, 170, '#FFD23F')
# ---- F1 / F2: they drop the crown
def crown_path(q):
    if q < 817: return None
    t = q - 817
    if t < 15: u = t / 15.; return (.55 - .45 * u, .45, 1.55 + .6 * u - 2.0 * u * u), t * 24, 1.
    u = min(1, (t - 15) / 9.); return (.10 - .10 * u, .42, .15 + .5 * u * (1 - u)), 360 + 14 * u, .8
@uma
def _f1(): return [A_('vol2', [(789, (-1.6, .7)), (814, (.45, .6)), (841, (2.3, .7))], {789: dict(r=60, E=(-.5, .1), D=(.55, -.1), inc=8)}, 'medo', 789, 841, U=.66, sem=6, frente=thief(lambda c, s, q: (bag(c, -.05, .95, 1., 1.), hand(c, s.J['E'])))), A_('vol1', [(789, (-.5, 1.1)), (841, (2.6, 1.1))], {789: dict(r=65, E=(-.6, -.3), D=(.6, .1), inc=8)}, 'foco', 789, 841, U=.66, sem=4, frente=thief())]
def F1(Q, q):
    pinta(Q, q, _f1()); w = crown_path(q)
    if w: parede(Q, q, w[0], .95, lambda c: crown2(c, 0, 0, 1.05, w[1], w[2]), (-1., 1., -1., 1.))
    big(Q, q, 793, 815, 'ILS FUIENT…', 300, 136, '#FFFFFF'); shake_lines(Q, q, (.05, .3, .3), 832, 12, .5, 1.0, '#FFFFFF'); big(Q, q, 819, 841, 'OUPS !', 300, 200, '#FF5A4A')
@uma
def _f2(): return [A_('moovo', [(841, (-2.6, .9)), (888, (-2.6, .9)), (904, (-.80, .60)), (931, (-.75, .55))], {841: dict(r=40, E=(-.4, .5), D=(.4, .5)), 906: dict(D=(.66, .30), E=(-.62, -.30), r=20, cab=8), 918: dict(cab=-6, E=(-.7, -.5))}, [(841, 'neutro'), (904, 'uau')], 841, 931, U=.70, sem=3, fala=(904, 928)), A_('rose', [(888, (2.4, 1.0)), (908, (.85, .8)), (931, (.82, .8))], {888: dict(r=-40, E=(-.4, .5), D=(.4, .5)), 910: dict(E=(-.24, -.08), D=(.24, -.08), cab=-6)}, [(888, 'calmo'), (908, 'susto')], 888, 931, U=.64, sem=5)]
def F2(Q, q): pinta(Q, q, _f2()); [glint(Q, q, P, 843 + o, 15, 150) for P, o in (((.30, .1, .60), 0), ((-.34, .1, .40), 5), ((.05, .1, .92), 10))]; big(Q, q, 843, 888, '%d DIAMANTS' % min(1354, int((q - 842) * 62)) if q < 866 else '1 354 DIAMANTS', 300, 124, '#FFD23F'); big(Q, q, 898, 931, 'PAR TERRE !', 300, 150, '#FFFFFF')
# ---- S1 / S2: scooters, thirty seconds
def scoot(c, q, cor, V):
    c.save(); c.translate(0, .015 * math.sin(q * 1.7))
    for i, (x, col, hel) in enumerate(((-.36, V[1], '#1B2547'), (.02, V[0], '#E0202C'))):
        b = cur([(x - .17, -.48), (x - .20, -.98), (x, -1.12), (x + .20, -.98), (x + .15, -.48)], True, .7); c.drawPath(b, F(col)); c.drawPath(b, S(.045)); c.drawPath(ret(x - .18, -.80, x + .18, -.72), F('#F6FAFF')); c.drawPath(cur([(x + .10, -.95), (x + .30, -.80), (x + (.52 if i else .36), -.86)]), S(.10)); c.drawPath(cur([(x + .10, -.95), (x + .30, -.80), (x + (.52 if i else .36), -.86)]), S(.055, col))
        h = el(x + .03, -1.38, .27, .27); c.drawPath(h, F(hel)); c.drawPath(h, S(.045)); v = ret(x + .02, -1.48, x + .31, -1.27, .09); c.drawPath(v, F('#FFFFFF')); c.drawPath(v, S(.03)); c.drawPath(el(x + .13, -1.38, .032, .045), F(TR)); c.drawPath(el(x + .24, -1.38, .028, .045), F(TR))
    b = cur([(-.72, -.42), (-.55, -.58), (.10, -.52), (.22, -.30), (.42, -.34), (.50, -.92), (.62, -.92), (.66, -.30), (.40, -.12), (-.40, -.12), (-.72, -.22)], True, .5); c.drawPath(b, F(cor)); c.drawPath(b, S(.05)); c.drawLine(.46, -.94, .62, -1.02, S(.06)); c.drawPath(el(.62, -.70, .06, .07), F('#FFF6C0')); c.drawPath(el(.62, -.70, .06, .07), S(.025))
    for x in (-.45, .62): c.drawPath(el(x, -.17, .18, .18), F('#141B36')); c.drawPath(el(x, -.17, .08, .08), F('#DCE6FF')); [c.drawLine(x, -.17, x + .15 * math.cos(q * .9 + k), -.17 + .15 * math.sin(q * .9 + k), S(.018, '#DCE6FF')) for k in (0, 2.1, 4.2)]
    c.restore()
def S1(Q, q):
    for i, (y, d, cor, V, b) in enumerate(((1.5, -24, '#1EC8FF', ('#FF7A1F', '#4A5688'), 0), (.45, 0, '#FF3EA5', ('#C8F02A', '#6A76A8'), 1))):
        x = -2.6 + (q - 931 - d) * .085
        for k in range(5): t = (q * 2 + k * 9 + i * 4) % 40; p, z, f = proj(q, (x - 1.0 - .03 * t, y, .30 + .012 * t)); e = f / z * (.05 + .006 * t); Q.pinta(lambda c: c.drawPath(el(float(p[0]), float(p[1]), e, e * .8), F('#F3F0FF', .7 * (1 - t / 40.))))
        parede(Q, q, (x, y, 0), 1.10, lambda c, cor=cor, V=V: scoot(c, q, cor, V), (-1.1, 1.1, -1.9, .1))
    Q.pinta(lambda c: [c.drawLine((i * 173 - q * 46) % 1400 - 200, 560 + i * 118, (i * 173 - q * 46) % 1400 + 60, 560 + i * 118, S(9, '#FFFFFF', .5)) for i in range(8)]); big(Q, q, 935, 987, 'VROOOUM !', 300, 160, '#FFD23F')
@uma
def _s2(): return [A_('garde', [(987, (-2.3, .6)), (1006, (-.62, .45)), (1051, (-.58, .45))], {987: dict(r=60, E=(-.5, .1), D=(.55, -.2), inc=8), 1007: dict(inc=0, r=15, E=(-.62, -.45), D=(.62, -.45), pula=.08), 1016: dict(pula=0, cab=6), 1032: dict(E=(-.4, .9), D=(.4, .9), cab=10)}, [(987, 'foco'), (1007, 'grita'), (1030, 'triste')], 987, 1051, U=.70, sem=7), A_('garde', [(987, (-3.0, .9)), (1012, (.68, .75)), (1051, (.70, .75))], {987: dict(r=60, E=(-.5, .1), D=(.55, -.2), inc=8), 1014: dict(inc=0, r=40, D=(.72, -.25), E=(-.4, .5)), 1034: dict(E=(-.72, -.10), D=(.72, -.10), r=0, cab=-8)}, [(987, 'foco'), (1014, 'furia'), (1034, 'cansado')], 987, 1051, U=.66, sem=10)]
def S2(Q, q):
    pinta(Q, q, _s2()); big(Q, q, 988, 1007, 'RATÉS…', 300, 170, '#FFFFFF')
    if q >= 1007: onscreen(Q, q, 1007, 1051, lambda c, k: (c.save(), c.translate(540, 380), c.scale(k * 520, k * 520), clock30(c, q), c.restore()))
def clock30(c, q): c.drawPath(el(0, 0, .46, .46), F('#FFFFFF')); c.drawPath(el(0, 0, .46, .46), S(.075)); c.drawPath(ret(-.07, -.60, .07, -.48, .02), F(TR)); a = min(180, (q - 1007) * 9); z = skia.Path(); z.moveTo(0, 0); z.arcTo(skia.Rect.MakeLTRB(-.40, -.40, .40, .40), -90, a, False); z.close(); c.drawPath(z, F('#FF5A4A', .85)); word(c, '30 s', 0, .02, .30, TR, .75)
# ---- K1: the car park
@uma
def _k1():
    g = {1051: dict(r=30, E=(-.40, .40), D=(.40, .40)), 1072: dict(cab=6), 1090: dict(cab=-6), 1112: dict(r=80), 1130: dict(r=100)}
    return [A_('vol2', [(1051, (-.50, .35)), (1112, (-.50, .35)), (1140, (-2.6, .7)), (1176, (-2.8, .7))], g, [(1051, 'feliz'), (1105, 'esperto')], 1051, 1141, U=.70, sem=6, frente=thief(lambda c, s, q: (bag(c, 0, 1., 1.1, 1.), hand(c, s.J['E']), hand(c, s.J['D'])))), A_('vol1', [(1051, (.62, .45)), (1112, (.62, .45)), (1140, (2.7, .7)), (1176, (2.9, .7))], {1051: dict(r=-30, E=(-.62, .1), D=(.4, .5)), 1074: dict(E=(-.62, -.35), D=(.62, -.35), cab=-6), 1092: dict(cab=6), 1112: dict(r=-80)}, [(1051, 'orgulho'), (1074, 'feliz')], 1051, 1141, U=.70, sem=4, frente=thief())]
def K1(Q, q):
    pinta(Q, q, _k1()); q < 1112 and glint(Q, q, (-.35, .2, 1.45), 1053, 15, 130); big(Q, q, 1052, 1086, '+ 37 MINUTES', 300, 134, '#FFFFFF'); tag(Q, q, 1100, 1139, 'VUS ICI', (.05, .5, 1.15), 60, -830, 140, '#1E8CFF')
    if q >= 1141:
        k = min(1, (q - 1141) / 9.); Q.pinta(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), F('#0A0E2A', .42 * k))); s = salta(q - 1144, 1., .3, .5)
        q >= 1144 and Q.pinta(lambda c: (c.save(), c.translate(540, 830), c.scale(s, s), c.rotate(4 * math.sin(q * .3)), letra(c, '?', 0, 0, 560, '#FFD23F', TR, .10), c.restore())); big(Q, q, 1146, 1176, 'DISPARUS', 300, 170, '#FF5A4A')
# ---- R1: one camera out of two
def quayview(c, q):
    c.drawPath(ret(-.8, -.6, .8, .6), F('#F0D8A8')); c.drawPath(ret(-.8, .32, .8, .6), F('#9A92D8')); [(c.drawPath(ret(x - .14, -.42, x + .14, .02), F('#3A56C0')), c.drawPath(ret(x - .14, -.42, x + .14, .02), S(.03))) for x in (-.45, .0, .45)]; c.drawLine(-.42, .36, .30, -.02, S(.07)); c.drawLine(-.42, .36, .30, -.02, S(.035, '#DCE6FF')); b = ret(-.72, .20, -.34, .44, .04); c.drawPath(b, F('#FFFFFF')); c.drawPath(b, S(.03)); [c.drawPath(el(x, .46, .06, .06), F('#141B36')) for x in (-.64, -.42)]; t = ((q - 1230) * .02) % 1.; x, y = -.42 + .72 * t, .30 - .38 * t; [(c.drawPath(el(x + d, y - .06, .05, .05), F('#FFFFFF')), c.drawPath(ret(x + d - .05, y, x + d + .05, y + .12, .02), F(k))) for d, k in ((-.06, '#C8F02A'), (.06, '#FF7A1F'))]
    if q % 20 < 12: c.drawPath(el(-.60, -.46, .05, .05), F('#FF3040'))
    word(c, 'EN DIRECT', -.28, -.46, .11, '#FF3040', .5)
def snow(c, q):
    R = np.random.RandomState(q); c.drawPath(ret(-.8, -.6, .8, .6), F('#5A6488')); [c.drawPath(ret(x, y, x + .09, y + .035), F(k, .7)) for x, y, k in [(R.uniform(-.8, .75), R.uniform(-.6, .58), R.choice(['#FFFFFF', '#141B36', '#A9B2D8'])) for _ in range(150)]]
    if q >= 1274: s = salta(q - 1274, 1., .35, .6); c.save(); c.scale(s, s); [c.drawLine(-.42 * u, -.42, .42 * u, .42, S(w, k)) for w, k in ((.24, TR), (.15, '#FF3040')) for u in (-1, 1)]; c.restore()
@uma
def _r1(): return [A_('moovo', (-.05, .40), {1176: dict(E=(-.40, .55), D=(.40, .55), r=15), 1195: dict(D=(.62, -.35), cab=6), 1215: dict(cab=-6, D=(.40, .5)), 1236: dict(r=150, E=(-.5, .2), D=(.5, .2)), 1262: dict(cab=6), 1276: dict(r=0, E=(-.62, -.30), D=(.62, -.30), pula=.08), 1284: dict(pula=0, cab=8), 1294: dict(cab=-6)}, [(1176, 'fala'), (1200, 'duvida'), (1276, 'grita')], 1176, 1302, U=.68, sem=3, fala=(1176, 1298))]
def R1(Q, q):
    parede(Q, q, (-.88, 2.18, 2.95), 1., lambda c: (c.save(), c.scale(.92, .90), c.clipPath(ret(-.8, -.6, .8, .6)), quayview(c, q), c.restore()), (-.85, .85, -.65, .65)); parede(Q, q, (.88, 2.18, 2.95), 1., lambda c: (c.save(), c.scale(.92, .90), c.clipPath(ret(-.8, -.6, .8, .6)), snow(c, q), c.restore()), (-.85, .85, -.65, .65)); pinta(Q, q, _r1()); big(Q, q, 1196, 1232, 'ET CE N’EST PAS TOUT…', 300, 112, '#FFFFFF'); tag(Q, q, 1240, 1272, 'CAMÉRA 1 : OK', (-.88, 2.1, 3.25), 100, -260, 100, '#249A66'); tag(Q, q, 1275, 1302, 'CAMÉRA 2 : EN PANNE', (.88, 2.1, 3.25), -100, -260, 84)
# ---- M1 / M2: the password
WORD = 'LOUVRE'
def loginscr(c, q, done):
    c.save(); c.clipPath(ret(-1.17, -.82, 1.17, .82, .03)); c.drawPath(ret(-1.2, -.9, 1.2, .9), F('#1E50D8', 1, gl((-1, -.8), (1, .8), ['#C2187B', '#6A3AE0'] if done else ['#1E50D8', '#3A2AA8'], None))); word(c, 'VIDÉOSURVEILLANCE', 0, -.60, .19, '#FFFFFF', 2.0); word(c, 'MOT DE PASSE', 0, -.22, .15, '#FFD23F', 1.4); c.save(); c.translate(0, .10)
    n = len(WORD) if done else min(5, max(0, (q - 1352) // 8)); field(c, .98, WORD if done else ('•' * n + ('|' if q % 12 < 7 else ' ')) if n or q > 1345 else ' ', '#E0202C' if done else '#1B2547', 0, .40 if done else .34); c.restore()
    if done: b = ret(-.80, .42, .80, .70, .05); c.drawPath(b, F('#249A66')); c.drawPath(b, S(.04)); word(c, 'ACCÈS AUTORISÉ', 0, .56, .16, '#FFFFFF', 1.4)
    c.restore()
def audit(c, s, q):
    if q >= 1345: return
    z = pol([(-.34, .52), (.34, .52), (.34, 1.30), (-.34, 1.30)]); c.drawPath(z, F('#FFF6E0')); c.drawPath(z, S(.04)); word(c, 'AUDIT', 0, .66, .17, '#E0202C', .5); word(c, '2014', 0, .84, .15, '#1B2547', .5); [c.drawLine(-.24, y, .24, y, S(.025, '#B8C0D8')) for y in (.98, 1.08, 1.18)]; hand(c, s.J['E']); hand(c, s.J['D'])
@uma
def _m1(): return [A_('moovo', [(1302, (-.62, .40)), (1340, (-.62, .40)), (1356, (-.92, .60)), (1400, (-.92, .60))], {1302: dict(E=(-.34, .95), D=(.34, .95), r=0), 1318: dict(cab=8), 1330: dict(cab=-5), 1345: dict(E=(-.4, .5), D=(.55, .0), r=60), 1362: dict(D=(.70, -.30), r=110), 1380: dict(cab=6)}, [(1302, 'duvida'), (1330, 'uau'), (1345, 'foco')], 1302, 1400, U=.70, sem=3, frente=audit, fala=(1302, 1398))]
def M1(Q, q): parede(Q, q, (0, 2.10, 2.55), 1., lambda c: loginscr(c, q, 0), (-1.25, 1.25, -.9, .9)); pinta(Q, q, _m1()); big(Q, q, 1306, 1342, 'UN VIEIL AUDIT…', 300, 122, '#FFFFFF')
@uma
def _m2(): return [A_('moovo', (-1.05, .50), {1400: dict(E=(-.72, -.40), D=(.72, -.40), pula=.14), 1408: dict(pula=0, cab=8)}, 'susto', 1400, 1419, U=.70, sem=3), A_('garde', (1.12, .55), {1400: dict(E=(-.24, -.04), D=(.24, -.04), r=-10), 1410: dict(cab=8)}, 'triste', 1400, 1419, U=.68, sem=7)]
def M2(Q, q): parede(Q, q, (0, 2.10, 2.55), 1., lambda c: loginscr(c, q, 1), (-1.25, 1.25, -.9, .9)); pinta(Q, q, _m2()); shake_lines(Q, q, (0, 1.8, 2.5), 1400, 16, 1.2, 1.9, '#FFFFFF'); big(Q, q, 1400, 1419, 'LOUVRE !!', 280, 190, '#FFD23F')
# ---- C1: the workshop
def tweez(c, s, q): savant(c, s, q); h = s.J['D']; x, y = float(h[0]), float(h[1]); [c.drawLine(x, y, x + .26, y + d, S(w, k)) for w, k in ((.07, TR), (.035, '#DCE6FF')) for d in (.16, .22)]; hand(c, h)
@uma
def _c1(): return [A_('savant', (-.42, 1.15, .22), {1419: dict(E=(-.40, .5), D=(.40, .1), inc=6), 1432: dict(E=(-.62, -.30), D=(.62, -.30), cab=8), 1445: dict(cab=-6), 1456: dict(D=(.55, .15), E=(-.40, .4), inc=10), 1466: dict(D=(.62, .05)), 1474: dict(D=(.52, .18))}, [(1419, 'triste'), (1432, 'susto'), (1456, 'foco')], 1419, 1484, U=.70, sem=8, frente=tweez)]
def C1(Q, q): pinta(Q, q, _c1()); tag(Q, q, 1432, 1455, 'ÉCRASÉE', (.10, .4, 1.3), 160, -560, 140); tag(Q, q, 1458, 1484, 'EN RÉPARATION', (.10, .4, 1.3), 160, -560, 112, '#249A66'); q >= 1456 and glint(Q, q, (.12, .3, 1.3), 1458, 13, 120)
# ---- B1: the lift maker's advert
def advert(c, q):
    c.save(); c.clipPath(ret(-1.33, -.98, 1.33, .98)); c.drawPath(ret(-1.4, -1., 1.4, 1.), F('#FFF6E0')); c.save(); c.translate(.55, .25); rays(c, 2.4, q, '#FFC93A', 14); c.restore(); c.save(); c.translate(-.02, .30); c.scale(.92, .92)
    c.drawPath(ret(.62, -.60, 1.30, .62), F('#F0D8A8')); c.drawPath(ret(.62, -.60, 1.30, .62), S(.035)); c.drawPath(ret(.80, -.46, 1.12, -.02), F('#3A56C0')); c.drawPath(ret(.80, -.46, 1.12, -.02), S(.03)); [c.drawLine(-.50, .34 + d, .70, -.10 + d, S(w, k)) for w, k in ((.09, TR), (.045, '#DCE6FF')) for d in (0, .10)]; b = ret(-1.05, .10, -.28, .46, .05); c.drawPath(b, F('#FF8A1F')); c.drawPath(b, S(.04)); b = ret(-1.25, .02, -.95, .46, .06); c.drawPath(b, F('#FFFFFF')); c.drawPath(b, S(.04)); [(c.drawPath(el(x, .50, .11, .11), F('#141B36')), c.drawPath(el(x, .50, .05, .05), F('#DCE6FF'))) for x in (-1.08, -.45)]; t = ((q - 1549) * .03) % 1.; x, y = -.40 + 1.0 * t, .24 - .37 * t; c.drawPath(ret(x - .14, y - .06, x + .14, y + .02), F('#FF8A1F')); c.drawPath(ret(x - .14, y - .06, x + .14, y + .02), S(.03)); crown2(c, x, y - .14, .32); c.restore()
    if q < 1579: word(c, 'LE MONTE-CHARGE', 0, -.74, .24, '#E0202C', 2.4)
    else: k = salta(q - 1579, 1., .3, .5); c.save(); c.translate(0, -.70); c.scale(k, k); word(c, 'PARFAIT QUAND', 0, -.12, .21, '#1B2547', 2.4); word(c, 'VOUS ÊTES PRESSÉ', 0, .12, .24, '#E0202C', 2.45); c.restore()
    c.restore()
@uma
def _b1(): return [A_('boss', (-.78, .45, .16), {1484: dict(E=(-.40, .5), D=(.40, .5), r=0), 1498: dict(E=(-.62, -.50), D=(.62, -.50), pula=.10), 1508: dict(pula=0, cab=6), 1530: dict(E=(-.40, .4), D=(.62, -.55), cab=-6), 1550: dict(r=20, D=(.72, -.60)), 1580: dict(E=(-.62, -.35), D=(.62, -.35), r=0, cab=6), 1600: dict(cab=-8, D=(.40, -.20))}, [(1484, 'esperto'), (1498, 'feliz'), (1530, 'orgulho'), (1580, 'feliz')], 1484, 1619, U=.68, sem=7, frente=lambda c, s, q: tie(c, '#E0202C'), fala=(1579, 1616))]
def B1(Q, q): parede(Q, q, (0, 2.12, 3.02), 1., lambda c: advert(c, q), (-1.45, 1.45, -1.1, 1.1)); pinta(Q, q, _b1()); big(Q, q, 1485, 1498, 'LE GAGNANT ?', 250, 132, '#FFFFFF'); confete(Q, q, 1498, (0, .4, 2.6), 70, seed=2); [moedas(Q, q, z, (-1.6, .5, .4), (-.2, .6, 1.2), 7, seed=z) for z in (1505, 1560)]; tag(Q, q, 1502, 1546, 'LE FABRICANT !', (-.78, .4, 2.35), 330, -560, 120, '#1E8CFF')
# ---- J1: four suspects
@uma
def _j1(): return [A_(n, (x, y), {1619: dict(E=(-.40, .5), D=(.40, .5), r=0), 1630 + 5 * i: dict(E=(-.26, .1), D=(.26, .1), cab=(6, -6)[i % 2]), 1660: dict(cab=(-7, 7)[i % 2])}, [(1619, m), (1663, 'triste')], 1619, 1676, U=.62, sem=4 + 3 * i) for i, (n, x, y, m) in enumerate((('vol1', -1.35, .75, 'neutro'), ('gris', -.46, .60, 'furia'), ('violet', .44, .60, 'cansado'), ('vol2', 1.32, .75, 'neutro')))]
def J1(Q, q):
    pinta(Q, q, _j1()); big(Q, q, 1620, 1642, 'UN AN APRÈS', 300, 146, '#FFFFFF'); big(Q, q, 1645, 1676, '4 SUSPECTS', 300, 160, '#FF8A1F')
# ---- J2: not a trace
@uma
def _j2(): return [A_('garde', (.0, .55), {1676: dict(r=-40, E=(-.24, -.10), D=(.4, .5)), 1690: dict(r=40, E=(-.4, .5), D=(.24, -.10)), 1705: dict(r=0, E=(-.72, -.15), D=(.72, -.15), cab=8), 1718: dict(cab=-8)}, [(1676, 'foco'), (1690, 'duvida'), (1705, 'triste')], 1676, 1731, U=.68, sem=7)]
def J2(Q, q):
    pinta(Q, q, _j2()); s = 1 + .05 * math.sin(q * .3); [(glass(Q, q, x, .72), parede(Q, q, (x, .70, 1.62), s, lambda c: (letra(c, '?', 0, 0, .62, '#FFD23F', TR, .12)), (-.5, .5, -.6, .6))) for x in (-1.05, 1.05)]; big(Q, q, 1678, 1703, 'LES 8 BIJOUX ?', 300, 136, '#FFFFFF'); big(Q, q, 1705, 1731, 'INTROUVABLES', 300, 134, '#FF5A4A')
# ---- V1: impossible to sell
@uma
def _v1(): return [A_('vol2', (.0, 1.25), {1731: dict(E=(-.62, .05), D=(.62, .05), r=0), 1748: dict(cab=6, D=(.72, -.30)), 1768: dict(E=(-.62, -.45), D=(.62, -.45), pula=.10), 1778: dict(pula=0, cab=-8)}, [(1731, 'feliz'), (1752, 'orgulho'), (1768, 'susto')], 1731, 1799, U=.70, sem=6, frente=thief()), A_('rose', [(1731, (-2.2, .0)), (1758, (-.98, -.15)), (1799, (-.95, -.15))], {1731: dict(r=60, E=(-.4, .5), D=(.4, .5)), 1768: dict(r=40, D=(.80, -.20), E=(-.4, .4), pula=.05), 1776: dict(pula=0, cab=6)}, [(1731, 'sorri'), (1768, 'grita')], 1731, 1799, U=.66, sem=5), A_('bleu', [(1731, (2.3, .0)), (1760, (1.02, -.10)), (1799, (1.0, -.10))], {1731: dict(r=-60, E=(-.4, .5), D=(.4, .5)), 1770: dict(r=-40, E=(-.80, -.20), D=(.4, .4)), 1782: dict(cab=-6)}, [(1731, 'sorri'), (1770, 'grita')], 1731, 1799, U=.66, sem=9)]
def V1(Q, q):
    pinta(Q, q, _v1()); [parede(Q, q, (x, .22, 1.16), 1., lambda c, i=i: gem(c, 0, 0, .40, *JEW[i]), (-.4, .4, -.4, .4)) for i, x in enumerate((-.90, -.45, 0, .45, .90))]; big(Q, q, 1739, 1766, 'INVENDABLES !', 280, 134, '#FFFFFF')
    if q >= 1768: ask2(Q, q, 1768, 1799)
def ask2(Q, q, a, b): bubble(Q, q, a, b, 'ÇA VIENT DU LOUVRE !', (-.95, -.1, 2.0), 300, '#E0202C', 540, 84)
# ---- Z1: change your password
def phone(c, s, q):
    k = salta(q - 1812, 1., .3, .5) if q >= 1812 else 0
    if k <= 0: return
    c.save(); c.translate(.0, 1.12); c.scale(k, k); b = ret(-.62, -.34, .62, .36, .06); c.drawPath(b, F('#12142C')); c.drawPath(b, S(.04)); c.drawPath(ret(-.55, -.28, .55, .30, .03), F('#3A2AA8')); word(c, 'MOT DE PASSE', 0, -.17, .12, '#FFFFFF', .9); f = ret(-.46, -.06, .46, .18, .04); c.drawPath(f, F('#FFFFFF')); c.drawPath(f, S(.025));
    word(c, 'PRÉNOM' if q < 1858 else '••••••••••', 0, .06, .17, '#E0202C' if q < 1858 else '#249A66', .8); c.restore(); hand(c, s.J['E']); hand(c, s.J['D'])
@uma
def _z1(): return [A_('moovo', [(1799, (.0, .35)), (1876, (.0, .35)), (1894, (.0, .35))], {1799: dict(E=(-.40, .55), D=(.40, .55), r=10), 1812: dict(E=(-.60, .95), D=(.60, .95), r=0), 1826: dict(cab=6), 1840: dict(cab=-6), 1858: dict(cab=0, inc=4), 1872: dict(cab=6)}, [(1799, 'esperto'), (1826, 'duvida'), (1840, 'confuso'), (1858, 'orgulho')], 1799, 1894, U=.72, sem=3, frente=phone, fala=(1799, 1888))]
def Z1(Q, q): glass(Q, q, 0, 1.05); glint(Q, q, (.12, 1.0, 1.75), 1800, 16, 130); pinta(Q, q, _z1()); big(Q, q, 1836, 1857, 'TON PRÉNOM ?!', 280, 130, '#FF5A4A'); big(Q, q, 1858, 1894, 'CHANGE-LE !', 280, 156, '#FFD23F')
