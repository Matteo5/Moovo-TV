import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2c import *
from plano import CLIPES
CY = '#8DF0FF'
cast('vol1', ('#5A6690', '#2E3658', '#20264A', '#12162E'), '#1C1830', '#100E20', botoes='#FFD23F', bolso=False)
cast('vol2', ('#7A5AE0', '#4A3490', '#362470', '#20144A'), '#1C1830', '#100E20', botoes='#FFD23F', bolso=False)
cast('faux', ('#A9B2D8', '#4A5688', '#36406C', '#20284A'), '#2E2A40', '#1C1830', botoes='#F3F5FF', bolso=False)
cast('flic', ('#5A7AE8', '#2E4CC0', '#2238A0', '#142470'), '#3A2A20', '#201610', 'quepe', botoes='#FFD23F')
cast('labo', ('#FFFFFF', '#EEF3FF', '#C8D4F4', '#8A9CD0'), '#C8642E', '#8A3E18', 'specs', botoes='#6A76A8')
cast('fermier', ('#A8F0C8', '#3CA86A', '#24864E', '#145A3C'), '#B8BCCC', '#8A8EA4', 'plana', botoes='#FFD23F')
def T_(n, P, K, C, a, b, U=.66, more=None, sem=4, **k): return A_(n, P, K, C, a, b, U=U, sem=sem, frente=lambda c, s, q: (mask(c), more and more(c, s, q)), **k)
M_ = lambda P, K, C, a, b, U=.70, **k: A_('moovo', P, K, C, a, b, U=U, sem=3, **k)
def bread(up=1): return cur([(-.56, -.10), (-.52, -.32), (-.26, -.46), (.26, -.46), (.52, -.32), (.56, -.10)], True, .7)
def salami(c, x=0, y=0, k=1., bite=0, rot=0):
    """baguette-style salami sandwich, optionally half eaten on the right"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); clip = None
    if bite:
        clip = skia.Path(); clip.addRect(skia.Rect.MakeLTRB(-1, -1, .16, 1)); d = skia.Path(); [d.addPath(el(.18, yy, .13, .13)) for yy in (-.40, -.18, .04, .26)]; clip = skia.Op(clip, d, skia.PathOp.kDifference_PathOp); c.save(); c.clipPath(clip, doAntiAlias=True)
    low = cur([(-.56, .10), (-.50, .32), (.50, .32), (.56, .10)], True, .6); Z = [(low, '#E0A050')]; [(c.drawPath(z, F(m)), c.drawPath(z, S(.045))) for z, m in Z]
    g = cur([(-.60, .10), (-.45, .0), (-.28, .13), (-.10, .0), (.08, .13), (.26, .0), (.44, .13), (.60, .02), (.56, .16), (-.56, .16)], True); c.drawPath(g, F('#3CC88A')); c.drawPath(g, S(.035))
    for i in range(5): d = el(-.44 + .22 * i, .0, .17, .105); c.drawPath(d, F('#D8303A')); c.drawPath(d, S(.032)); [c.drawPath(el(-.44 + .22 * i + a, b, .022, .018), F('#FFD8D0')) for a, b in ((-.07, -.02), (.03, .03), (.07, -.03))]
    t = bread(); c.drawPath(t, F('#F0B868', 1, gl((0, -.46), (0, -.08), ['#F8CC80', '#E0984A'], None))); c.drawPath(t, S(.045)); [c.drawLine(a, -.40, a - .09, -.24, S(.035, '#C87A34')) for a in (-.26, -.02, .22)]
    if bite: c.restore(); c.save(); b = skia.Path(); [b.addPath(el(.18, yy, .13, .13)) for yy in (-.40, -.18, .04, .26)]; full = skia.Path(); [full.addPath(z) for z in (low, t, g)]; c.clipPath(full, doAntiAlias=True); c.clipRect(skia.Rect.MakeLTRB(-1, -1, .16, 1)); [c.drawPath(el(.18, yy, .13, .13), S(.05)) for yy in (-.40, -.18, .04, .26)]; c.restore()
    c.restore()
def dia(c, x, y, k, cor='#BFF0FF', rot=0): c.save(); c.translate(x, y); c.rotate(rot); gem(c, 0, 0, k, cor, 0); c.restore()
def sac(c, x, y, k=1., rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); z = cur([(-.10, -.40), (-.36, -.06), (-.40, .28), (-.20, .42), (.20, .42), (.40, .28), (.36, -.06), (.10, -.40)], True, .8); c.drawPath(z, F('#2E3A78', 1, gl((-.4, -.4), (.4, .4), ['#5A6AC0', '#1E2858'], None))); c.drawPath(z, S(.05)); z = cur([(-.05, -.40), (-.20, -.62), (.0, -.54), (.20, -.62), (.05, -.40)], True, .6); c.drawPath(z, F('#4A5AB0')); c.drawPath(z, S(.04)); c.drawLine(-.12, -.40, .12, -.40, S(.07, GLD)); c.restore()
def sachand(side='D', k=.62): return lambda c, s, q: (sac(c, float(s.J[side][0]), float(s.J[side][1]) + .26 * k + .10, k), hand(c, s.J[side]))
def gant(c, k=1.):
    c.save(); c.scale(k, k); z = cur([(-.22, .46), (-.24, .05), (-.40, -.10), (-.36, -.24), (-.20, -.14), (-.20, -.42), (-.08, -.48), (-.03, -.22), (.02, -.50), (.13, -.48), (.13, -.20), (.22, -.40), (.32, -.34), (.26, .05), (.22, .46)], True, .6); c.drawPath(z, F('#8A94B8')); c.drawPath(z, S(.05)); b = ret(-.27, .34, .27, .50, .04); c.drawPath(b, F('#E0202C')); c.drawPath(b, S(.04)); c.restore()
def phone(c, k=1.): c.save(); c.scale(k, k); b = ret(-.24, -.46, .24, .46, .06); c.drawPath(b, F('#141B36')); c.drawPath(b, S(.045)); b = ret(-.18, -.36, .18, .10, .02); c.drawPath(b, F(CY)); [c.drawPath(ret(-.17 + .125 * i, .17 + .09 * j, -.07 + .125 * i, .23 + .09 * j, .01), F(WHT)) for i in range(3) for j in range(3)]; c.restore()
def pop_(Q, q, q0, P, fn, k=1., box=1.): q >= q0 and parede(Q, q, P, k * salta(q - q0, 1., .3, .5), fn, (-box, box, -box, box))
# ---- A: hook
@uma
def _a1(): return [T_('vol1', [(0, (-1.02, .60)), (88, (-.94, .55))], {0: dict(r=30, E=(-.4, .4), D=(.62, -.35), pula=.05), 20: dict(E=(-.62, -.45), D=(.62, -.45), pula=.14), 40: dict(pula=0, cab=8), 56: dict(D=(.66, -.2), cab=-7), 74: dict(cab=7)}, [(0, 'uau'), (24, 'feliz')], 0, 88, U=.66), T_('vol2', [(0, (1.20, .75)), (88, (1.12, .70))], {0: dict(r=-30, E=(-.62, -.3), D=(.4, .4)), 28: dict(E=(-.62, -.5), D=(.62, -.5), pula=.10), 50: dict(pula=0, cab=-8), 70: dict(cab=8)}, [(0, 'uau'), (30, 'feliz')], 0, 88, U=.64, sem=6)]
def A1(Q, q): [glint(Q, q, P, o, 15, 190) for P, o in (((.35, .9, 1.3), 0), ((.9, .7, .7), 5), ((-.2, .7, .8), 9))]; pinta(Q, q, _a1()); big(Q, q, -8, 44, euros(q, -3, 20, 100000000) + ' $', 290, 140, GLD); big(Q, q, 45, 88, 'EN UN WEEK-END', 290, 146, WHT)
def loupe(c, x, y, k=1.): c.save(); c.translate(x, y); c.scale(k, k); c.rotate(35); [c.drawLine(0, .30, 0, .72, S(w, m)) for w, m in ((.17, TR), (.09, '#A8683A'))]; c.drawPath(el(0, 0, .30, .30), F('#CFE8FF', .45)); c.drawPath(el(0, 0, .30, .30), S(.12)); c.drawPath(el(0, 0, .30, .30), S(.05, GLD)); c.restore()
@uma
def _a2(): return [T_('vol1', [(88, (-.10, .55)), (112, (-.05, .5))], {88: dict(r=0, E=(-.62, -.35), D=(.62, -.35)), 104: dict(cab=6)}, [(88, 'orgulho')], 88, 117, U=.76), A_('flic', [(117, (1.7, .4)), (132, (.50, .45)), (172, (.42, .42))], {117: dict(r=-50, E=(-.5, .1), D=(.4, .5)), 134: dict(r=-25, E=(-.62, .25), inc=-6, cab=-5), 152: dict(cab=6)}, [(117, 'foco'), (146, 'uau')], 117, 172, U=.74, sem=8, frente=lambda c, s, q: (loupe(c, float(s.J['E'][0]) - .10, float(s.J['E'][1]) - .25, .75), hand(c, s.J['E'])))]
def A2(Q, q): pinta(Q, q, _a2()[:1] if q < 117 else _a2()[1:]); big(Q, q, 90, 116, 'LE CASSE PARFAIT', 290, 138, GRN); big(Q, q, 118, 172, 'SAUF UNE TRACE…', 290, 144, RED)
IT = ((198, -1.02, gant, 'GANT'), (219, 0, phone, 'TÉLÉPHONE'), (249, 1.02, lambda c, k: salami(c, 0, 0, k * .92), 'SANDWICH'))
def A3(Q, q):
    parede(Q, q, (0, 1.0, 1.9), 1., lambda c: rays(c, 3., q, '#FFE9A8', 14), (-2.4, 2.4, -2., 2.))
    for i, (a, x, fn, t) in enumerate(IT):
        pop_(Q, q, a, (x, 1.0, 1.60 + .04 * math.sin(q * .2 + i)), lambda c: fn(c, .80), 1., 1.1); parede(Q, q, (x, .64, .50), 1., lambda c: (c.drawPath(el(0, 0, .20, .20), F(WHT)), c.drawPath(el(0, 0, .20, .20), S(.035)), word(c, str(i + 1), 0, .01, .28, TR, .3)), (-.3, .3, -.3, .3)); big(Q, q, a, IT[i + 1][0] if i < 2 else 275, t + ' ?', 290, 160, (CY, GLD, '#FF7AC0')[i])
    big(Q, q, 173, 197, 'À TON AVIS…', 290, 156, WHT)
# ---- B: Antwerp and the vault
def B1(Q, q): pinta(Q, q, _b1()); big(Q, q, 276, 342, 'ANVERS', 290, 190, WHT); big(Q, q, 306, 342, 'FÉVRIER 2003', 460, 116, GLD)
@uma
def _b1(): return [A_('bleu', [(275, (-1.9, .7)), (342, (.2, .55))], {275: dict(r=70, E=(-.4, .5), D=(.45, .2)), 300: dict(cab=5), 324: dict(cab=-5)}, [(275, 'sorri')], 275, 342, U=.58, sem=6)]
@uma
def _b2(): return [A_('flic', (-1.02, .70), {342: dict(r=20, E=(-.4, .4), D=(.4, .4)), 384: dict(D=(.62, -.3), cab=6), 400: dict(r=0, E=(-.24, .0), D=(.24, .0), cab=-5), 420: dict(cab=5)}, [(342, 'neutro'), (398, 'orgulho')], 342, 442, U=.62, sem=8)]
def B2(Q, q): pinta(Q, q, _b2()); big(Q, q, 346, 380, 'SOUS LE QUARTIER…', 290, 130, WHT); big(Q, q, 399, 442, 'IMPRENABLE !', 290, 170, RED)
def ico(c, i, q):
    b = ret(-.50, -.44, .50, .44, .10); c.drawPath(b, F(('#1E50D8', '#7648D8', '#C2388A', '#1E8CB8')[i])); c.drawPath(b, S(.05)); c.translate(0, -.09)
    if i == 0: z = ret(-.20, -.24, .20, .22, .03); c.drawPath(z, F('#C8D4F0')); c.drawPath(z, S(.04)); c.drawPath(el(0, 0, .10, .10), S(.045, '#5A6690'))
    elif i == 1: word(c, '* * * *', 0, .06, .26, GLD, .54); c.drawPath(ret(-.34, -.18, .34, .16, .05), S(.03, WHT))
    elif i == 2: [c.drawPath(el(0, 0, r, r), S(.035, ('#FF8AC8', WHT)[(q // 4 + k) % 2])) for k, r in enumerate((.07, .15, .23))]
    else: z = ret(-.24, -.14, .10, .14, .04); c.drawPath(z, F(WHT)); c.drawPath(z, S(.04)); z = pol([(.10, -.05), (.26, -.15), (.26, .15), (.10, .05)]); c.drawPath(z, F(WHT)); c.drawPath(z, S(.04)); (q // 6) % 2 and c.drawPath(el(-.16, -.06, .035, .035), F('#FF3040'))
    word(c, ('PORTE BLINDÉE', 'CODE SECRET', 'CAPTEURS', 'CAMÉRAS')[i], 0, .40, .125, WHT, .86)
def B3(Q, q): [pop_(Q, q, a, (x, .9, z), lambda c: ico(c, i, q), 1.12, .8) for i, (a, x, z) in enumerate(((442, -.62, 2.45), (467, .62, 2.45), (489, -.62, 1.35), (508, .62, 1.35)))]
# ---- C: he walks in
def fleur(c, s): c.drawPath(el(.18, .72, .055, .055), F('#FF3EA5')); c.drawPath(el(.18, .72, .055, .055), S(.025)); c.drawPath(el(.18, .72, .02, .02), F(GLD))
def F_(P, K, C, a, b, U=.70, more=None, **k): return A_('faux', P, K, C, a, b, U=U, sem=4, frente=lambda c, s, q: (fleur(c, s), glasses(c), more and more(c, s, q)), **k)
@uma
def _c1(): return [F_([(531, (.0, 2.0)), (562, (.0, 1.75)), (586, (.0, .55))], {531: dict(r=0, E=(-.4, .5), D=(.4, .5)), 562: dict(E=(-.62, -.3), D=(.62, -.3)), 574: dict(cab=7)}, [(531, 'neutro'), (560, 'feliz')], 531, 586)]
def C1(Q, q): q >= 556 and pinta(Q, q, _c1()); pinta(Q, q, _c1b()) if q < 560 else None; big(Q, q, 531, 560, 'TU RENTRES COMMENT ?', 290, 124, WHT); big(Q, q, 563, 586, 'PAR LA PORTE !', 290, 150, GRN)
@uma
def _c1b(): return [M_((.0, .40), {531: dict(r=0, E=(-.4, .4), D=(.24, -.02), cab=8), 546: dict(cab=-8, E=(-.62, -.1), D=(.62, -.1))}, [(531, 'duvida')], 531, 560, U=.74, fala=(531, 556))]
def carte(c, s, q): h = s.J['D']; x, y = float(h[0]), float(h[1]) - .16; b = ret(x - .30, y - .18, x + .30, y + .18, .03); c.drawPath(b, F('#FFF6E0')); c.drawPath(b, S(.035)); word(c, 'MARCHAND', x, y - .06, .10, TR, .5); word(c, 'DE DIAMANTS', x, y + .07, .08, '#A8683A', .5); hand(c, h)
@uma
def _c2(): return [F_((.0, 1.50), {586: dict(r=0, E=(-.5, .25), D=(.5, .25)), 604: dict(cab=6), 626: dict(D=(.62, -.35), cab=-5), 646: dict(cab=6)}, [(586, 'sorri'), (626, 'esperto')], 586, 663, U=.78, more=lambda c, s, q: q >= 626 and carte(c, s, q), fala=(586, 655))]
def C2(Q, q): pinta(Q, q, _c2()); big(Q, q, 588, 622, 'IL LOUE UN BUREAU', 290, 132, WHT); big(Q, q, 627, 663, '« MARCHAND »', 290, 150, GLD)
@uma
def _c3(): return [F_([(663, (-1.6, .35)), (700, (-.2, .35)), (727, (.35, .35))], {663: dict(r=50, E=(-.4, .5), D=(.45, .2)), **{674 + 12 * i: dict(D=((.62, -.60), (.50, -.72))[i % 2], cab=(-6, 6)[i % 2]) for i in range(5)}}, [(663, 'feliz')], 663, 727, U=.70, fala=(690, 727)), A_('rose', (-.85, 1.65), {663: dict(r=10, E=(-.4, .4), D=(.62, -.55)), 684: dict(cab=7), 704: dict(cab=-6)}, [(663, 'feliz')], 663, 727, U=.62, sem=7), A_('orange', (1.10, 1.55), {663: dict(r=-20, E=(-.62, -.5), D=(.4, .4)), 690: dict(cab=-7), 712: dict(cab=7)}, [(663, 'sorri')], 663, 727, U=.62, sem=5)]
def C3(Q, q): pinta(Q, q, _c3()); big(Q, q, 664, 694, 'PENDANT DES ANNÉES', 290, 126, WHT); big(Q, q, 697, 727, 'BONJOUR ! BONJOUR !', 290, 124, GLD)
@uma
def _c4(): return [F_([(727, (.78, .55)), (779, (.72, .55))], {727: dict(r=-20, E=(-.4, .4), D=(.4, .4)), 740: dict(E=(-.55, -.60), cab=-6), 756: dict(r=0, E=(-.24, -.35), D=(.4, .4), cab=6), 768: dict(cab=-5)}, [(727, 'neutro'), (748, 'esperto')], 727, 779, U=.68)]
def C4(Q, q): pinta(Q, q, _c4()); glint(Q, q, (0, 2.2, 2.3), 730, 14, 170); big(Q, q, 729, 752, 'ET EN BAS…', 290, 160, WHT); tag(Q, q, 753, 779, 'SON COFFRE !', (0, 2.3, 2.1), -140, -330, 118, '#E0257E')
# ---- D: the weekend
@uma
def _d1(): return [T_(n, [(779, (x - 1.5, y)), (817, (x, y))], {779: dict(r=60, E=(-.4, .1), D=(.45, .1), inc=8, pula=.04), **{784 + 6 * k + i: dict(cab=(-5, 5)[k % 2]) for k in range(5)}}, [(779, 'esperto')], 779, 817, U=u, sem=4 + i, more=m) for i, (n, x, y, u, m) in enumerate((('vol2', -.65, .75, .60, None), ('vol1', .10, .50, .62, sachand('E', .5)), ('vol2', .85, .30, .62, None)))]
def lampe(Q, q): a = .20 + .04 * math.sin(q * .7); Q.pinta(lambda c: c.drawPath(pol([(560, 1050), (980 + 60 * math.sin(q * .12), 420), (760 + 60 * math.sin(q * .12), 330)]), F('#FFF6B0', a)))
def D1(Q, q): pinta(Q, q, _d1()); lampe(Q, q); big(Q, q, 781, 817, 'UN WEEK-END…', 290, 160, WHT)
@uma
def _d2(): return [T_('vol1', (-.92, .50), {817: dict(r=20, E=(-.4, .4), D=(.62, -.3)), 834: dict(E=(-.62, -.5), D=(.62, -.5), pula=.14), 856: dict(pula=0, cab=8), 876: dict(E=(-.3, .3), D=(.45, .2), cab=-6), 900: dict(cab=6)}, [(817, 'foco'), (834, 'uau'), (860, 'feliz')], 817, 928, U=.66), T_('vol2', (.95, .45), {817: dict(r=-20, E=(-.62, -.3), D=(.4, .4)), 838: dict(E=(-.62, -.5), D=(.62, -.5), pula=.12), 862: dict(pula=0, cab=-8), 890: dict(E=(-.5, .2), D=(.3, .3), cab=6)}, [(817, 'foco'), (838, 'feliz')], 817, 928, U=.66, sem=6)]
def lingot(c, k): c.save(); c.scale(k, k); z = pol([(-.42, .22), (-.28, -.18), (.28, -.18), (.42, .22)]); c.drawPath(z, F('#FFC93A')); c.drawPath(z, S(.07)); word(c, 'OR', 0, .05, .24, '#A86A08', .4); c.restore()
def D2(Q, q):
    R = np.random.RandomState(6)
    for i in range(22):
        x, y, v, o = R.uniform(-1.5, 1.5), R.uniform(.3, 1.8), R.uniform(.08, .13), R.uniform(0, 30); t = q - 836 - o
        if t >= 0: z = 4.4 - (t * v) % 4.4; parede(Q, q, (x, y, z), 1., lambda c: (c.rotate(q * 6 + i * 40), lingot(c, .34) if i % 4 == 1 and q > 896 else gem(c, 0, 0, .30, JEW[i % 9][0], 1 if i % 4 == 3 and q > 908 else 0)), (-.4, .4, -.4, .4))
    pinta(Q, q, _d2()); big(Q, q, 832, 875, '+ DE 100 COFFRES !', 290, 132, GLD); big(Q, q, 878, 896, 'DIAMANTS', 290, 170, CY); big(Q, q, 899, 910, 'OR', 290, 200, GLD); big(Q, q, 911, 928, 'BIJOUX', 290, 190, '#FF7AC0')
def dort(c, q): [c.drawPath(cur([(sx * .32 - .16, -.05), (sx * .32, .05), (sx * .32 + .16, -.05)]), S(.06)) for sx in (-1, 1)]; m = .06 + .05 * math.sin(q * .16); c.drawPath(el(0, .26, .09, m), F('#8A1020')); c.drawPath(el(0, .26, .09, m), S(.035))
def D3(Q, q): parede(Q, q, (0, 1.46, 2.15), 1., lambda c: dort(c, q), (-.8, .8, -.6, .6)); [parede(Q, q, (.55 + .22 * i + .05 * math.sin(q * .2 + i), 1.2, 2.7 + .32 * i + .02 * ((q + 8 * i) % 20)), 1., lambda c: letra(c, 'Z', 0, 0, .26 + .10 * i, WHT, TR, .12), (-.4, .4, -.4, .4)) for i in range(3)]; big(Q, q, 930, 952, 'ET L’ALARME ?', 290, 156, WHT); big(Q, q, 954, 981, 'RIEN DU TOUT !', 290, 150, RED)
# ---- E: the getaway
@uma
def _e1(): return [M_((-.30, .30), {981: dict(r=0, E=(-.4, .4), D=(.62, -.15)), 996: dict(D=(.70, -.05), cab=6), 1020: dict(E=(-.62, -.35), D=(.62, -.35), cab=-7), 1036: dict(cab=7)}, [(981, 'esperto'), (1006, 'feliz')], 981, 1048, U=.72, fala=(981, 1042), frente=lambda c, s, q: shades(c))]
def shades(c): [(c.drawPath(ret(sx * .19 - .15, -.10, sx * .19 + .15, .11, .06), F('#1B2547')), c.drawLine(sx * .19 - .07, -.05, sx * .19 - .01, .05, S(.03, WHT, .7))) for sx in (-1, 1)]; c.drawLine(-.08, -.04, .08, -.04, S(.05, '#1B2547'))
def E1(Q, q): pinta(Q, q, _e1()); [glint(Q, q, P, 984 + o, 17, 150) for P, o in (((.9, .5, .9), 0), ((1.1, .5, .75), 8))]; big(Q, q, 985, 1020, 'AVEC 100 MILLIONS…', 290, 128, WHT); big(Q, q, 1021, 1048, 'TU PARS OÙ ?', 290, 170, GLD)
def conduct(c, i): h = el(0, 0, .15, .15); c.drawPath(h, F(WHT)); c.save(); c.clipPath(h, doAntiAlias=True); c.drawPath(ret(-.2, -.06, .2, .05), F('#1B1E38')); c.restore(); [c.drawPath(el(sx * .05 + .02, -.005, .03, .034), F(WHT)) for sx in (-1, 1)]; [c.drawPath(el(sx * .05 + .03, -.005, .013, .016), F(TR)) for sx in (-1, 1)]; c.drawPath(h, S(.025))
def E2(Q, q):
    b = .018 * math.sin(q * 1.3); [parede(Q, q, (x, .42, 1.05 + b), 1., lambda c: conduct(c, i), (-.25, .25, -.25, .25)) for i, x in enumerate((-.40, .22))]
    parede(Q, q, (-.08, .75, 1.60 + 2 * b), 1., lambda c: (c.rotate(4 * math.sin(q * .9)), sac(c, 0, 0, .80)), (-.7, .7, -.7, .7)); Q.pinta(lambda c: [c.drawLine(x, y, x + 260, y, S(9, WHT, .55)) for x, y in (((-(q * 90 + 300 * i) % 1500) - 260, 620 + 130 * i) for i in range(6))])
    big(Q, q, 1062, 1100, 'L’AUTOROUTE…', 290, 156, WHT); big(Q, q, 1104, 1126, 'UN SAC-POUBELLE ?!', 290, 128, GLD); big(Q, q, 1128, 1152, 'À BRÛLER !', 290, 168, RED)
    q >= 1130 and parede(Q, q, (.72, .40, 1.95), salta(q - 1130, 1., .3, .5), lambda c: flamme(c, q), (-.5, .5, -.6, .5))
def flamme(c, q): f = .05 * math.sin(q * 1.4); [(c.drawPath(z, F(k)), i == 0 and c.drawPath(z, S(.05))) for i, (z, k) in enumerate(((cur([(-.26, .30), (-.24, -.02), (-.08 + f, -.50), (.10, -.16), (.22 - f, -.30), (.27, .10), (.20, .32)], True), '#FF7A1F'), (cur([(-.13, .30), (-.12, .08), (.0 + f, -.18), (.12, .10), (.12, .30)], True), '#FFD23F')))]
@uma
def _e3(): return [T_('vol2', [(1152, (-1.0, .45)), (1190, (-.72, .45)), (1229, (-.72, .45))], {1152: dict(r=20, E=(-.62, -.45), D=(.45, .2), cab=6), 1166: dict(cab=-8), 1178: dict(cab=8), 1190: dict(r=35, D=(.30, -.72), E=(-.4, .3), cab=-4), 1201: dict(D=(.80, -.25), inc=8), 1212: dict(inc=0, E=(-.62, -.5), D=(.62, -.5), cab=6)}, [(1152, 'susto'), (1166, 'grita'), (1212, 'susto')], 1152, 1229, U=.72, more=lambda c, s, q: (tears(c, s, q), q < 1201 and sachand('D', .75)(c, s, q)))]
def E3(Q, q):
    u = (q - 1201) / 15.; 0 <= u < 1 and parede(Q, q, fly((-.15, .4, 1.8), (1.05, 1.5, .5), u, .7), 1., lambda c: sac(c, 0, 0, .62, 30 * u * 14), (-.7, .7, -.7, .7)); q >= 1216 and parede(Q, q, (1.05, 1.5, .36), 1., lambda c: sac(c, 0, 0, .75, 12), (-.7, .7, -.7, .7)); pinta(Q, q, _e3()); shake_lines(Q, q, (1.05, 1.4, .4), 1216, 10, .4, .8, WHT); big(Q, q, 1158, 1196, 'UN COMPLICE PANIQUE', 290, 118, WHT); big(Q, q, 1202, 1229, 'DANS UN BOIS !', 290, 154, RED)
# ---- F: the landowner, the police, the bag
def rateau(c, s, q): h = s.J['E']; x, y = float(h[0]), float(h[1]); [c.drawLine(x, y - .75, x - .05, y + 1.25, S(w, m)) for w, m in ((.11, TR), (.06, '#C88A54'))]; [c.drawLine(x - .26, y - .75, x + .26, y - .75, S(w, m)) for w, m in ((.12, TR), (.06, '#A9B8E0'))]; [c.drawLine(x - .24 + .12 * i, y - .75, x - .24 + .12 * i, y - .95, S(w, m)) for i in range(5) for w, m in ((.075, TR), (.035, '#A9B8E0'))]; hand(c, h)
@uma
def _f1(): return [A_('fermier', [(1229, (-1.9, .45)), (1252, (-.62, .45)), (1319, (-.60, .45))], {1229: dict(r=60, E=(-.45, .2), D=(.45, .3)), 1254: dict(r=30, cab=6), 1270: dict(D=(.62, -.1), cab=-6), 1288: dict(r=0, D=(.70, -.45), cab=-8, pula=.06), 1300: dict(pula=0, cab=8), 1310: dict(cab=-8)}, [(1229, 'calmo'), (1256, 'duvida'), (1286, 'furia')], 1229, 1319, U=.72, sem=5, frente=rateau, fala=(1284, 1315))]
def F1(Q, q): pinta(Q, q, _f1()); big(Q, q, 1230, 1250, 'PAS DE CHANCE', 290, 146, WHT); big(Q, q, 1254, 1284, 'C’EST SON TERRAIN', 290, 132, WHT); big(Q, q, 1287, 1319, 'ENCORE DES DÉCHETS !', 290, 120, RED)
def tel(side='D', cor='#12142C'):
    def f(c, s, q): h = s.J[side]; x, y = float(h[0]), float(h[1]); b = ret(x - .10, y - .24, x + .10, y + .20, .04); c.drawPath(b, F(cor)); c.drawPath(b, S(.03)); hand(c, h)
    return f
@uma
def _f2(): return [A_('fermier', (.0, .45), {1319: dict(r=0, E=(-.62, -.2), D=(.46, -.02)), 1328: dict(cab=-8), 1338: dict(cab=8)}, [(1319, 'furia')], 1319, 1349, U=.78, sem=5, frente=tel('D'), fala=(1319, 1347))]
def F2(Q, q): pinta(Q, q, _f2()); big(Q, q, 1320, 1349, '« ALLÔ, POLICE ? »', 290, 134, '#8FB0FF')
def env(c): b = ret(-.44, -.30, .44, .30, .04); c.drawPath(b, F('#FFF6E0')); c.drawPath(b, S(.045)); [c.drawLine(-.44 * s, -.28, 0, .04, S(.035)) for s in (-1, 1)]; dia(c, 0, .10, .22); word(c, 'ANVERS', 0, .23, .09, TR, .5)
def ticket(c): z = pol([(-.26, -.46), (.26, -.46), (.26, .42), (.17, .36), (.09, .44), (0, .36), (-.09, .44), (-.17, .36), (-.26, .42)]); c.drawPath(z, F(WHT)); c.drawPath(z, S(.04)); word(c, 'ÉPICERIE', 0, -.34, .11, TR, .42); [(c.drawLine(-.18, y, .06, y, S(.025, '#8A8EA4')), c.drawLine(.12, y, .19, y, S(.025, '#8A8EA4'))) for y in (-.20, -.10, .0)]; word(c, 'SALAMI', -.02, .13, .11, '#E0202C', .4)
@uma
def _f3(): return [A_('flic', (.34, 1.60), {1349: dict(r=-15, E=(-.62, .15), D=(.4, .4), cab=-6), 1372: dict(E=(-.45, .1), D=(.4, .2), cab=6), 1400: dict(cab=-6), 1420: dict(D=(.55, .0), cab=6), 1440: dict(cab=-5)}, [(1349, 'foco'), (1378, 'uau'), (1420, 'duvida')], 1349, 1449, U=.74, sem=8)]
def F3(Q, q): pinta(Q, q, _f3()); pop_(Q, q, 1378, (-.28, .55, 1.20), lambda c: (c.rotate(-8), env(c)), .85, .8); pop_(Q, q, 1420, (.98, .50, 1.36), lambda c: (c.rotate(7), ticket(c)), .95, .8); big(Q, q, 1352, 1376, 'DANS LE SAC…', 290, 154, WHT); big(Q, q, 1378, 1418, 'DES ENVELOPPES', 290, 142, GLD); big(Q, q, 1420, 1449, 'UN TICKET', 290, 170, CY)
def mouche(c, q, i): x, y = .55 * math.cos(q * .23 + i * 2.1), .30 * math.sin(q * .31 + i * 1.7) - .25; [c.drawPath(el(x + s * .04, y - .04, .04, .025), F(WHT, .8)) for s in (-1, 1)]; c.drawPath(el(x, y, .035, .03), F(TR))
def F4(Q, q): parede(Q, q, (0, 1.6, 1.75), 1., lambda c: rays(c, 3., q, '#FFE9A8', 14), (-2.4, 2.4, -2., 2.)); pop_(Q, q, 1454, (0, .75, 1.48 + .03 * math.sin(q * .15)), lambda c: (salami(c, .16, 0, 1.35, 1 if q >= 1496 else 0), [mouche(c, q, i) for i in range(3)]), 1., 1.4); shake_lines(Q, q, (0, .7, 1.5), 1456, 14, .8, 1.3, WHT); q >= 1496 and shake_lines(Q, q, (.35, .7, 1.5), 1496, 9, .3, .6, GLD); big(Q, q, 1456, 1494, 'UN SANDWICH !', 290, 164, GLD); big(Q, q, 1497, 1529, 'À MOITIÉ MANGÉ', 290, 144, RED)
# ---- G / H: caught
@uma
def _g1(): return [T_('vol1', (-.35, .75), {1529: dict(r=10, E=(-.4, .4), D=(.55, -.1)), 1545: dict(r=20, E=(-.62, -.3), D=(.62, -.35), cab=6)}, [(1529, 'calmo'), (1545, 'susto')], 1529, 1564, U=.72, more=lambda c, s, q: q < 1546 and (salami(c, float(s.J['D'][0]) + .06, float(s.J['D'][1]) - .20, .55), hand(c, s.J['D'])))]
def G1(Q, q): parede(Q, q, (1.0, 1.1, 2.93), 1., lambda c: (q // 4) % 2 and c.drawPath(el(.1, .0, .05, .05), F('#FF3040')), (-.3, .3, -.3, .3)); pinta(Q, q, _g1()); Q.pinta(lambda c: ([c.drawPath(pol([(x, y + sy * 130), (x, y), (x + sx * 130, y)], False) if False else cur([(x, y + sy * 130), (x, y), (x + sx * 130, y)], False, 0.), S(14, WHT, .9)) for x, y, sx, sy in ((90, 430, 1, 1), (990, 430, -1, 1), (90, 1420, 1, -1), (990, 1420, -1, -1))], (q // 6) % 2 and c.drawPath(el(150, 500, 20, 20), F('#FF3040')))); big(Q, q, 1531, 1564, 'FILMÉ AU MAGASIN ?', 290, 126, WHT)
def helice(c, q):
    for i in range(13): y = -.72 + .12 * i; a = q * .13 + i * .55; x = .28 * math.cos(a); c.drawLine(-x, y, x, y, S(.03, WHT, .9)); [(c.drawPath(el(sx * x, y, .065, .065), F(k)), c.drawPath(el(sx * x, y, .065, .065), S(.025))) for sx, k in ((-1, '#FF3EA5'), (1, '#1EC8FF'))]
@uma
def _g2(): return [A_('labo', (-.45, 1.55), {1564: dict(r=15, E=(-.4, .3), D=(.45, .0), cab=6), 1584: dict(cab=-5), 1600: dict(E=(-.62, -.45), D=(.62, -.45), pula=.08)}, [(1564, 'foco'), (1598, 'uau')], 1564, 1609, U=.78, sem=4, frente=lambda c, s, q: q < 1600 and (salami(c, float(s.J['D'][0]) + .10, float(s.J['D'][1]) - .15, .50, 1), hand(c, s.J['D'])))]
def G2(Q, q): pinta(Q, q, _g2()); pop_(Q, q, 1578, (.90, .8, 1.75), lambda c: helice(c, q), 1.05, .95); big(Q, q, 1566, 1594, 'SUR LE SANDWICH…', 290, 130, WHT); big(Q, q, 1598, 1609, 'DE L’ADN !', 290, 184, GRN)
@uma
def _h1(): return [J_({1609: dict(r=0, E=(-.4, .3), D=(.62, -.45)), 1630: dict(cab=5), 1640: dict(D=(.70, -.62)), 1645: dict(D=(.62, -.05), cab=-4), 1656: dict(cab=5)}, [(1609, 'foco'), (1642, 'furia')], 1609, 1668, 1645), T_('vol1', (.85, .45), {1609: dict(r=0, E=(-.20, .45), D=(.20, .45)), 1626: dict(cab=6), 1646: dict(cab=10, inc=6)}, [(1609, 'neutro'), (1646, 'triste')], 1609, 1668, U=.62)]
def H1(Q, q): pinta(Q, q, _h1()); big(Q, q, 1612, 1642, 'LE CHEF :', 290, 160, WHT); big(Q, q, 1645, 1668, '10 ANS DE PRISON', 290, 136, RED)
@uma
def _h2(): return [A_('flic', (-.80, .35), {1668: dict(r=20, E=(-.4, .4), D=(.62, -.1)), 1692: dict(cab=-6), 1720: dict(r=0, E=(-.70, .0), D=(.70, .0), cab=7), 1736: dict(cab=-7)}, [(1668, 'duvida'), (1720, 'triste')], 1668, 1748, U=.66, sem=8)]
def H2(Q, q): [parede(Q, q, (x, y, 1.62 + .04 * math.sin(q * .2 + x)), 1., lambda c: (c.drawPath(pol([(-.24, -.10), (-.12, -.24), (.12, -.24), (.24, -.10), (0, .24)]), S(.03, WHT, .9)), letra(c, '?', 0, -.02, .30, GLD, TR, .12)), (-.5, .5, -.5, .5)) for x, y in ((-1.05, .9), (0, .6), (1.05, .9))]; pinta(Q, q, _h2()); big(Q, q, 1670, 1696, 'LES DIAMANTS ?', 290, 150, CY); big(Q, q, 1718, 1748, 'JAMAIS RETROUVÉS', 290, 134, RED)
# ---- Z1: would you have finished it?
def snack(c, s, q):
    b = 1 if q >= 1836 else 0; h = s.J['D']; salami(c, float(h[0]) + (.02 if q >= 1828 else .08), float(h[1]) - .20, .72, b); hand(c, h)
    if 1836 <= q < 1864: [c.drawPath(el(.10 + .5 * math.cos(a) * (q - 1835) * .05, .30 + .02 * (q - 1835) + .3 * math.sin(a) * .5, .03, .025), F('#E0A050')) for a in (0., 1.3, 2.4, 3.3, 4.6)]
@uma
def _z1(): return [M_((.0, .45), {1748: dict(r=0, E=(-.4, .4), D=(.62, -.20)), 1764: dict(cab=6), 1790: dict(cab=-7, D=(.62, -.40)), 1812: dict(cab=6), 1826: dict(D=(.34, .22), cab=3), 1836: dict(D=(.30, .18), cab=-3, E=(-.4, .3)), 1850: dict(D=(.62, -.10), cab=6), 1864: dict(cab=-6)}, [(1748, 'esperto'), (1790, 'duvida'), (1836, 'feliz')], 1748, 1875, U=.80, frente=snack, fala=(1748, 1826))]
def Z1(Q, q): pinta(Q, q, _z1()); shake_lines(Q, q, (.15, .40, 1.75), 1836, 10, .3, .7, WHT); big(Q, q, 1750, 1788, 'QUESTION…', 290, 170, WHT); big(Q, q, 1791, 1875, 'TU L’AURAIS FINI ?', 290, 142, GLD)
