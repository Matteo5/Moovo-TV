import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2c import *
from plano import CLIPES
CY = '#8DF0FF'
cast('emp', ('#8FF0E0', '#22C8B0', '#149C88', '#0A6658'), '#C8642E', '#8A3E18', 'specs', botoes='#F3F5FF')
cast('dir', ('#A9B2D8', '#4A5688', '#36406C', '#20284A'), '#C8C6D8', '#A8A6BE', botoes='#F3F5FF', bolso=False)
cast('inge', ('#FFC08A', '#FF7A1F', '#D85A0C', '#8E3A06'), '#5A3A2A', '#3A2418', 'casque', botoes='#2A2E4A', bolso=False)
cast('inge2', ('#F2FF9A', '#C8F02A', '#A4CC18', '#6E8E0C'), '#7A2E1E', '#4A1810', 'casque', botoes='#2A2E4A', bolso=False)
def B_(P, K, C, a, b, U=.70, more=None, **k): return A_('emp', P, K, C, a, b, U=U, sem=4, frente=lambda c, s, q: (more and more(c, s, q)), **k)
# ---- the faces of the call: (jacket, hair, extra), number 3 is the only human
FACE = (('#4A5688', '#C8C6D8', 'tie'), ('#FF3EA5', '#7A2E1E', 'long'), ('#22C8B0', '#C8642E', 'glasses'), ('#FF8A1F', '#2E2A40', 'coco')); BACK = (('#5A7AE8', '#3A4AB0'), ('#C9B0FF', '#8A5AE0'), ('#FFE08A', '#F0B424'), ('#8FE6FF', '#3AA0D8')); NOM = ('LE DIRECTEUR', 'COLLÈGUE 1', 'LUI', 'COLLÈGUE 2')
def bust(c, i, q, talk=1., fake=0., bored=0):
    """head and shoulders, half height about .6; fake 0..1 turns it into a wire mask"""
    top, hair, ex = FACE[i]; c.save(); c.translate(0, .012 * math.sin(q * .3 + i * 2)); b = cur([(-.46, .70), (-.38, .38), (0, .24), (.38, .38), (.46, .70)], True, .6); c.drawPath(b, F(top if fake < .5 else '#26327A')); c.drawPath(b, S(.035))
    if ex == 'tie' and fake < .5: z = pol([(-.13, .27), (.13, .27), (0, .56)]); c.drawPath(z, F(WHT)); z = pol([(-.04, .30), (.04, .30), (.06, .60), (0, .68), (-.06, .60)]); c.drawPath(z, F('#E0202C'))
    h = el(0, -.06, .34, .33)
    if fake >= .5:
        c.drawPath(h, F('#101A4A')); c.save(); c.clipPath(h, doAntiAlias=True); [(c.drawPath(el(0, -.06, .34 * abs(math.cos(a)), .33), S(.012, CY)), ) for a in (.5, .95, 1.3)]; [c.drawLine(-.4, y, .4, y, S(.012, CY)) for y in np.linspace(-.34, .24, 7)]; c.restore(); c.drawPath(h, S(.035, CY)); [(c.drawPath(el(sx * .13, -.07, .07, .055), F('#FF3040')), c.drawPath(el(sx * .13, -.07, .026, .026), F(WHT))) for sx in (-1, 1)]; [c.drawLine(-.12 + .06 * k, .12, -.12 + .06 * k, .12 + .05 * abs(math.sin(q * .9 + k)), S(.03, '#FF3040')) for k in range(5)]; c.restore(); return
    if ex == 'long': z = cur([(-.40, .22), (-.43, -.12), (-.24, -.42), (.24, -.42), (.43, -.12), (.40, .22)], True, .8); c.drawPath(z, F(hair)); c.drawPath(z, S(.035))
    c.drawPath(h, F(WHT)); c.save(); c.clipPath(h, doAntiAlias=True); z = cur([(-.40, -.14), (-.16, -.27 if ex != 'coco' else -.20), (.10, -.22), (.40, -.18), (.40, -.5), (-.40, -.5)], True, .8); c.drawPath(z, F(hair)); c.restore(); c.drawPath(h, S(.035)); bl = .15 if (q + i * 23) % 70 < 4 else 1
    if ex == 'glasses': [c.drawPath(el(sx * .13, -.05, .105, .105), S(.028, '#1B2547')) for sx in (-1, 1)]
    [c.drawPath(el(sx * .13, -.05, .042, .052 * bl), F(TR)) for sx in (-1, 1)]; m = .012 + .05 * talk * abs(math.sin(q * .55 + i * 1.7)); z = el(0, .13, .07, m); c.drawPath(z, F('#8A1020')); c.drawPath(z, S(.02)); c.restore()
def tile(c, i, q, w, h, talk=1., fake=0., num=0, name=1, ring=None, s=1.):
    b = ret(-w, -h, w, h, .05); c.save(); c.clipPath(b, doAntiAlias=True); a = BACK[i] if fake < .5 else ('#1B2A66', '#0E1440'); c.drawPath(ret(-w, -h, w, h), F(a[0], 1, gl((-w, -h), (w, h), list(a), None))); c.save(); c.translate(0, h - .62 * s); c.scale(s, s); bust(c, i, q, talk, fake); c.restore()
    if name: c.drawPath(ret(-w, h - .17, w, h), F('#141B36', .86)); word(c, NOM[i], 0, h - .085, .105, WHT, w * 1.7)
    c.restore(); c.drawPath(b, S(.030, ring or '#0E1430'))
    if ring: c.drawPath(b, S(.06, ring))
    if num: d = el(-w + .17, -h + .17, .135, .135); c.drawPath(d, F(GLD)); c.drawPath(d, S(.03)); word(c, str(num), -w + .17, -h + .175, .20, TR, .2)
POS = ((-.665, -.60), (.665, -.60), (-.665, .60), (.665, .60))
def grid(Q, q, fn): parede(Q, q, (0, 2.16, 2.10), 1., lambda c: [(c.save(), c.translate(*POS[i]), fn(c, i), c.restore()) for i in range(4)], (-1.45, 1.45, -1.32, 1.32))
def cross(c, r, k, cor='#FF3040'): [c.drawLine(-r * k, -r * k * s, r * k, r * k * s, S(w, m)) for w, m in ((.20, TR), (.13, cor)) for s in (-1, 1)]
def check(c, r, k): p = pol([(-r * k, 0), (-r * .3 * k, r * .6 * k), (r * k, -r * .7 * k)], False) if False else None; [(c.drawLine(-r * k, 0, -r * .3 * k, r * .65 * k, S(w, m)), c.drawLine(-r * .3 * k, r * .65 * k, r * k, -r * .7 * k, S(w, m))) for w, m in ((.20, TR), (.13, '#3CE08A'))]
# ---- A1: hook, which one is real?
def A1(Q, q):
    hot = -1 if q < 34 else ((q - 34) // 7) % 4; grid(Q, q, lambda c, i: tile(c, i, q, .64, .575, 1. if (q // 16) % 4 == i or q > 70 else .15, 0, i + 1, 0, '#FF3EA5' if i == hot else None)); big(Q, q, -8, 34, 'APPEL EN COURS', 250, 130, WHT); big(Q, q, 35, 71, '1 SEUL EST RÉEL', 250, 142, GLD); big(Q, q, 72, 103, '1, 2, 3 OU 4 ?', 250, 160, '#FF7AC0')
@uma
def _a2(): return [B_((.0, .45), {103: dict(r=0, E=(-.62, -.15), D=(.62, -.15), cab=6), 118: dict(cab=-8, D=(.30, -.62)), 130: dict(cab=7)}, [(103, 'confuso'), (118, 'duvida')], 103, 142, U=.78)]
def A2(Q, q): pinta(Q, q, _a2()); [parede(Q, q, (x, .9, 2.55 + .05 * math.sin(q * .3 + x * 3)), 1., lambda c: letra(c, '?', 0, 0, .62, k, TR, .12), (-.5, .5, -.5, .5)) for x, k in ((-.85, '#FFD23F'), (.85, '#FF7AC0'))]; big(Q, q, 106, 142, 'IL N’A RIEN VU', 290, 144, WHT)
@uma
def _a3(): return [B_((.0, .45), {142: dict(r=0, E=(-.4, .4), D=(.4, .4)), 158: dict(E=(-.62, -.45), D=(.62, -.45), pula=.10), 176: dict(pula=0, cab=-8), 192: dict(E=(-.24, -.05), D=(.24, -.05), cab=8), 206: dict(cab=-6)}, [(142, 'duvida'), (160, 'susto'), (192, 'grita')], 142, 216, U=.74)]
def fuite(Q, q, q0, q1, n=20, P=(0, 1.0)):
    for i in range(n):
        t = q - q0 - 1.8 * i
        if 0 <= t < 34 and q < q1: a = i * 2.4; parede(Q, q, (P[0] + math.cos(a) * (.3 + .055 * t), P[1] + .3 * math.sin(a), 1.0 + .085 * t), 1., lambda c: dollar(c, 0, 0, .46, 14 * math.sin(q * .4 + i)), (-.5, .5, -.4, .4))
def A3(Q, q): fuite(Q, q, 158, 216, 26); pinta(Q, q, _a3()); q >= 161 and big(Q, q, 161, 216, '-' + euros(q, 158, 184, 25000000) + ' $', 290, 126, RED)
# ---- B: Hong Kong, the secret message
def B1(Q, q): big(Q, q, 217, 255, 'HONG KONG', 290, 170, WHT); big(Q, q, 227, 255, 'DÉBUT 2024', 460, 120, GLD)
def lettre(c, k=1., cor='#FFF6E0'): b = ret(-.62, -.40, .62, .40, .05); c.drawPath(b, F(cor)); c.drawPath(b, S(.05)); [c.drawLine(-.62 * s, -.38, 0, .08, S(.04)) for s in (-1, 1)]; d = el(0, .08, .13, .13); c.drawPath(d, F('#E0202C')); c.drawPath(d, S(.03)); word(c, '!', 0, .085, .20, WHT, .2)
@uma
def _b2(): return [B_((-.45, 1.55), {255: dict(r=10, E=(-.30, .40), D=(.30, .40), inc=4), **{262 + 8 * i: dict(D=((.34, .36), (.26, .44))[i % 2]) for i in range(3)}, 288: dict(r=20, inc=0, E=(-.62, -.2), D=(.62, -.3), cab=-6), 318: dict(cab=7), 338: dict(cab=-5)}, [(255, 'foco'), (286, 'uau'), (318, 'duvida')], 255, 349, U=.74)]
def B2(Q, q):
    pinta(Q, q, _b2()); parede(Q, q, (-.45, .85, 1.12), 1., lambda c: (c.drawPath(ret(-.36, -.24, .36, .20, .03), F('#C8D4F0')), c.drawPath(ret(-.36, -.24, .36, .20, .03), S(.03)), c.drawPath(el(0, -.02, .05, .05), F(WHT))), (-.5, .5, -.4, .4))
    if q >= 284: u = suav((q - 284) / 12.); parede(Q, q, (1.9 - 1.15 * u, .55, 2.25 + .05 * math.sin(q * .2) - .1 * u), .95 * (1 + .25 * (q < 300)), lambda c: (c.rotate(-6 + 3 * math.sin(q * .25)), lettre(c)), (-.8, .8, -.6, .6))
    big(Q, q, 258, 284, 'LA FINANCE', 290, 154, WHT); big(Q, q, 286, 316, 'UN MESSAGE…', 290, 150, WHT); big(Q, q, 317, 349, 'DU DIRECTEUR ?', 290, 138, GLD)
def B3(Q, q):
    def scrn(c):
        bgd(c, '#1E50D8', '#5A2AC8', .75, 1.4); d = el(0, -.95, .26, .26); c.save(); c.clipPath(d, doAntiAlias=True); c.drawPath(d, F('#8FB0FF')); c.translate(0, -.90); c.scale(.62, .62); bust(c, 0, q, .2); c.restore(); c.drawPath(d, S(.03)); word(c, 'LE DIRECTEUR', 0, -.60, .11, WHT, 1.2); f = ret(-.64, -.42, .64, .28, .08); c.drawPath(f, F(WHT)); c.drawPath(f, S(.03)); word(c, 'Une opération', 0, -.23, .15, TR, 1.1); k = salta(q - 398, 1., .3, .5) if q >= 398 else 0
        if k > 0: c.save(); c.translate(0, .06); c.rotate(-5); c.scale(k, k); z = ret(-.56, -.15, .56, .15, .03); c.drawPath(z, F('#E0202C')); c.drawPath(z, S(.03)); word(c, 'SECRÈTE', 0, .005, .22, WHT, 1.0); c.restore()
        else: [c.drawPath(el(-.12 + .12 * i, .06 - .04 * abs(math.sin(q * .3 + i)), .035, .035), F('#8A8EA4')) for i in range(3)]
        if q >= 420: j = salta(q - 420, 1., .3, .5); [(c.save(), c.translate(x, .72), c.scale(j * (1 + .06 * math.sin(q * .5 + x * 4)), j), c.drawPath(ret(-.29, -.16, .29, .16, .07), F(cr)), c.drawPath(ret(-.29, -.16, .29, .16, .07), S(.03)), word(c, t, 0, .005, .17, WHT, .5), c.restore()) for x, t, cr in ((-.33, 'OUI', '#249A66'), (.33, 'NON', '#E0202C'))]
    parede(Q, q, (0, 1.03, 1.95), 1., lambda c: (c.save(), c.clipPath(ret(-.72, -1.34, .72, 1.34, .04)), scrn(c), c.restore()), (-.8, .8, -1.4, 1.4)); pinta(Q, q, _b3()); big(Q, q, 420, 445, 'TOI, TU RÉPONDS ?', 290, 140, GLD)
@uma
def _b3(): return [B_([(349, (-1.75, .45)), (372, (-1.02, .42)), (445, (-1.0, .40))], {349: dict(r=50, E=(-.4, .5), D=(.45, .2)), 374: dict(r=35, D=(.55, -.25), cab=6), 398: dict(cab=-8, E=(-.62, -.3)), 420: dict(r=0, D=(.24, -.02), E=(-.4, .4), cab=8)}, [(349, 'foco'), (398, 'susto'), (420, 'duvida')], 349, 445, U=.66)]
def hook(c, q): [c.drawLine(0, -3.2, 0, -.30, S(w, k)) for w, k in ((.05, TR), (.02, WHT))]; p = cur([(0, -.34), (0, .34), (-.10, .52), (-.28, .52), (-.36, .34), (-.36, .20)]); c.drawPath(p, S(.15)); c.drawPath(p, S(.08, '#DCE6FF'))
@uma
def _b4(): return [B_((-.55, .45), {445: dict(r=25, E=(-.4, .4), D=(.55, -.1)), 458: dict(D=(.66, -.40), cab=-7), 470: dict(cab=6)}, [(445, 'duvida'), (460, 'furia')], 445, 480, U=.76)]
def B4(Q, q): parede(Q, q, (.72, .75, 1.85 + .10 * math.sin(q * .28)), 1.05, lambda c: (c.rotate(7 * math.sin(q * .2)), hook(c, q), c.translate(-.10, .55), c.scale(.85, .85), lettre(c)), (-1., 1., -3.3, 1.3)); pinta(Q, q, _b4()); big(Q, q, 458, 480, 'UNE ARNAQUE ?!', 290, 146, RED)
# ---- C: the call
def call(c, q, n, W=1.18, H=.80):
    bgd(c, '#141B4A', '#26327A', W, H)
    if n == 0: word(c, 'APPEL ENTRANT…', 0, -.38, .20, WHT, 2.0); k = 1 + .08 * math.sin(q * .7); d = el(0, .15, .26 * k, .26 * k); c.drawPath(d, F('#3CC88A')); c.drawPath(d, S(.04)); b = ret(-.15, .06, .06, .24, .03); c.drawPath(b, F(WHT)); c.drawPath(pol([(.08, .15), (.17, .07), (.17, .23)]), F(WHT))
    elif n == 1: tile(c, 0, q, W * .97, H * .95, 1., 0, 0, 1, None, 1.15)
    else: [(c.save(), c.translate(x, 0), tile(c, i, q, .375, H * .94, 1. if (q // 11) % 3 == j else .2, 0, 0, 1, None, .92), c.restore()) for j, (i, x) in enumerate(((0, -.785), (1, 0), (3, .785)))]
@uma
def _c1(): return [B_([(480, (-2.0, .78)), (506, (-.98, .78)), (609, (-.96, .76))], {480: dict(r=70, E=(-.4, .5), D=(.45, .2)), 508: dict(r=45, D=(.55, -.2), cab=6), 540: dict(E=(-.62, -.4), D=(.62, -.4), cab=-6), 562: dict(D=(.62, -.55), E=(-.4, .4), cab=5), 586: dict(r=10, E=(-.62, -.4), cab=-6)}, [(480, 'duvida'), (540, 'uau'), (566, 'feliz')], 480, 609, U=.66)]
def C1(Q, q): n = 0 if q < 531 else 1 if q < 564 else 2; parede(Q, q, (0, 2.16, 2.55), 1., lambda c: (c.save(), c.clipPath(ret(-1.18, -.80, 1.18, .80, .03)), call(c, q, n), c.restore()), (-1.25, 1.25, -.9, .9)); pinta(Q, q, _c1()); shake_lines(Q, q, (0, 2.1, 2.55), 531, 14, 1.3, 1.9, GLD); big(Q, q, 484, 520, 'EN VISIO ?', 290, 164, WHT); big(Q, q, 538, 562, 'LE CHEF !', 290, 168, GLD); big(Q, q, 566, 609, 'LES COLLÈGUES !', 290, 138, GRN)
@uma
def _c2(): return [B_((.0, .20), {609: dict(r=0, E=(-.62, -.35), D=(.4, .4)), 640: dict(E=(-.4, .4), D=(.62, -.35), cab=6), 664: dict(E=(-.62, -.1), D=(.62, -.1), cab=-5), 680: dict(E=(-.62, -.5), D=(.62, -.5), pula=.10), 692: dict(cab=6)}, [(609, 'foco'), (640, 'uau'), (668, 'sorri'), (680, 'feliz')], 609, 697, U=.60)]
def C2(Q, q):
    k = lambda a: salta(q - a, 1., .3, .5) if q >= a else 0
    if q < 663: [k(a) > 0 and parede(Q, q, (x, 1.2, 2.35), k(a), lambda c: (c.rotate(r), tile(c, 0, q, .60, .72, t, 0, 0, 0, None, 1.05), word(c, n, 0, .58, .13, WHT, 1.1) if False else None), (-.8, .8, -.9, .9)) for a, x, r, t in ((609, -.78, -4, 0), (616, .78, 4, 1))]; k(622) > 0 and parede(Q, q, (0, 1.1, 2.35), k(622), lambda c: letra(c, '=', 0, 0, .62, GLD, TR, .12), (-.5, .5, -.5, .5))
    pinta(Q, q, _c2())
    for i in range(7):
        x = -1.2 + .4 * i; z = 2.05 + .18 * (i % 3) + (max(0, q - 676 - 1.2 * i) ** 1.6) * .03
        if q >= 663 and z < 6: parede(Q, q, (x, .9, z), 1., lambda c: ([(c.drawPath(cur([(0, .0), (s * .25, -.18 - .12 * math.sin(q * 1.1 + i)), (s * .42, -.02)], True), F(WHT)), c.drawPath(cur([(0, .0), (s * .25, -.18 - .12 * math.sin(q * 1.1 + i)), (s * .42, -.02)], True), S(.03))) for s in (-1, 1)] if q > 676 else None, letra(c, '?', 0, 0, .52, ('#FFD23F', '#FF7AC0', '#8DF0FF')[i % 3], TR, .12)), (-.6, .6, -.5, .5))
    big(Q, q, 610, 638, 'MÊME VISAGE', 290, 148, WHT); big(Q, q, 641, 662, 'MÊME VOIX', 290, 160, WHT); big(Q, q, 678, 697, 'ADIEU LES DOUTES', 290, 134, GRN)
# ---- D: everybody is fake
def D1(Q, q):
    f = lambda i: 1. if i != 2 and q >= 709 + (0, 4, 0, 8)[i] else 0.; j = lambda i: .05 * math.sin(q * 7 + i) if i != 2 and 703 <= q < 722 else 0
    def fn(c, i): c.translate(j(i), 0); tile(c, i, q, .64, .575, 1, f(i), i + 1, 0, '#FF3040' if f(i) else None); [c.drawPath(ret(-.64, y, .64, y + .05), F(CY, .7)) for y in (((q * 37 + i * 50) % 100) / 100. - .5, ((q * 61 + i * 30) % 100) / 100. - .5)] if j(i) else None
    grid(Q, q, fn); q >= 709 and Q.pinta(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), F('#FF1E3C', .16 * (.5 + .5 * math.sin(q * .55))))); big(Q, q, 711, 744, 'TOUS FAUX !', 250, 180, RED)
def clip_(c, i, q): b = ret(-.30, -.22, .30, .22, .03); c.drawPath(b, F('#141B36')); [c.drawPath(ret(x, y, x + .07, y + .05), F(WHT)) for x in (-.26, -.12, .03, .18) for y in (-.205, .155)]; c.save(); c.clipPath(ret(-.27, -.14, .27, .14)); c.drawPath(ret(-.27, -.14, .27, .14), F(BACK[i][0])); c.translate(0, -.0); c.scale(.36, .36); bust(c, i, q, 1); c.restore(); c.drawPath(b, S(.025))
def masque(c, i, q): c.save(); c.scale(.62, .62); c.translate(0, .05); bust(c, i, q, 1, 0 if (q // 9) % 2 else 1); c.restore()
def D2(Q, q):
    L = (0, 1, 3)
    for k in range(9):
        x = -3.6 + ((q - 744) * .050 + k * .85) % 7.65; i = L[k % 3]; parede(Q, q, (x, .95, 1.32), 1.05, lambda c: clip_(c, i, q) if x < 0 else masque(c, i, q), (-.4, .4, -.4, .5))
    a = .34 + .12 * math.sin(q * .9); parede(Q, q, (0, 1.28, 2.55), 1., lambda c: eye(c, q), (-.6, .6, -.4, .4)); parede(Q, q, (0, .92, 1.55), 1., lambda c: c.drawPath(pol([(-.14, -.52), (.14, -.52), (.62, .50), (-.62, .50)]), F(CY, a)), (-.7, .7, -.6, .6)); big(Q, q, 748, 784, 'DES VISAGES…', 290, 150, WHT); big(Q, q, 785, 822, 'FAITS PAR UNE IA', 290, 138, CY); big(Q, q, 830, 861, 'AVEC DE VRAIES VIDÉOS', 290, 116, GLD)
def D3(Q, q):
    k = lambda i: salta(q - (872 + 7 * i), 1., .3, .5) if q >= 872 + 7 * i else 0; o = {0: 0, 1: 1, 3: 2}
    def fn(c, i):
        tile(c, i, q, .64, .575, .2 if i != 2 else (q % 40) / 60., 1. if i != 2 else 0, i + 1, 0, '#3CE08A' if i == 2 and q >= 916 else None)
        if i != 2 and k(o[i]) > 0: cross(c, .34, k(o[i]))
        if i == 2 and q >= 918: c.save(); c.translate(.42, -.32); check(c, .17, salta(q - 918, 1., .3, .5)); c.restore()
    grid(Q, q, fn); big(Q, q, 868, 912, '1 SEUL HUMAIN…', 250, 146, WHT); big(Q, q, 918, 935, 'LE N°3 : LUI !', 250, 150, GRN)
# ---- E: fifteen transfers
@uma
def _e1(): return [B_((-.0, .25), {935: dict(r=0, E=(-.4, .4), D=(.4, .4)), **{956 + 9 * i: dict(D=((.60, -.30), (.52, .10))[i % 2], E=((-.52, .10), (-.60, -.30))[i % 2], cab=(-5, 5)[i % 2]) for i in range(12)}}, [(935, 'calmo'), (956, 'foco'), (1000, 'cansado'), (1040, 'confuso')], 935, 1070, U=.62)]
VIR = [958, 978] + [int(996 + 4.6 * i) for i in range(13)]
def E1(Q, q):
    for n, a in enumerate(VIR):
        u = (q - a) / 14.; i = n % 5
        if 0 <= u < 1: parede(Q, q, fly((0, .5, 1.6), (-1.25 + .625 * i, 1.4, 1.5), u, .55), 1., lambda c: dollar(c, 0, 0, .55, 30 * u), (-.5, .5, -.4, .4))
    [parede(Q, q, (-1.25 + .625 * i, 1.42, 1.62), 1., lambda c: (c.drawPath(el(0, 0, .15, .15), F(WHT)), c.drawPath(el(0, 0, .15, .15), S(.03)), word(c, str(i + 1), 0, .01, .20, TR, .2)), (-.25, .25, -.25, .25)) for i in range(5)]; pinta(Q, q, _e1()); n = sum(q >= a for a in VIR); big(Q, q, 940, 957, 'IL PAIE…', 290, 160, WHT)
    if n: l = VIR[n - 1]; k = 1 + .25 * max(0, 1 - (q - l) / 6.); Q.pinta(lambda c: (c.save(), c.translate(540, 290), c.scale(k, k), letra(c, 'VIREMENT %d' % n, 0, 0, 118, GLD if n < 15 else RED, TR, .12), c.restore()))
    big(Q, q, 1030, 1070, '5 COMPTES', 450, 124, WHT)
M_ = lambda P, K, C, a, b, U=.70, **k: A_('moovo', P, K, C, a, b, U=U, sem=3, **k)
@uma
def _e2(): return [M_((.0, .40), {1070: dict(r=0, E=(-.4, .4), D=(.62, -.15)), 1080: dict(D=(.70, -.05), cab=6), 1096: dict(D=(.24, -.02), cab=-8), 1110: dict(cab=7)}, [(1070, 'esperto'), (1096, 'duvida')], 1070, 1120, U=.76, fala=(1070, 1116))]
def E2(Q, q): parede(Q, q, (0, 1.6, 3.16), .92, lambda c: [(c.save(), c.translate(-1.2 + .6 * (i % 5), -.42 + .42 * (i // 5)), c.scale(*((1.25,) * 2 if (q // 3) % 15 == i else (1, 1))), c.drawPath(el(0, 0, .17, .17), F(GLD if (q // 3) % 15 == i else WHT)), c.drawPath(el(0, 0, .17, .17), S(.03)), word(c, str(i + 1), 0, .01, .18, TR, .24), c.restore()) for i in range(15)], (-1.6, 1.6, -.8, .8)); pinta(Q, q, _e2()); big(Q, q, 1070, 1094, 'ET TOI ?', 290, 180, WHT); big(Q, q, 1095, 1120, 'AU COMBIENTIÈME ?', 290, 138, GLD)
@uma
def _e3(): return [A_('bleu', (.0, .60), {1120: dict(r=0, E=(-.62, -.45), D=(.62, -.45), pula=.14), 1140: dict(cab=-8), 1158: dict(cab=8), 1174: dict(cab=-6)}, [(1120, 'uau'), (1150, 'feliz')], 1120, 1189, U=.60, sem=6, frente=lambda c, s, q: mask(c))]
def E3(Q, q): fuite(Q, q, 1120, 1189, 30, (0, 1.6)); pinta(Q, q, _e3()); big(Q, q, 1120, 1189, euros(q, 1118, 1146, 25000000) + ' $', 290, 146, GLD)
def barbe(c, s, q): z = cur([(-.34, .10), (-.30, .42), (-.12, .95), (0, 1.30 + .03 * math.sin(q * .2)), (.12, .95), (.30, .42), (.34, .10), (.16, .20), (0, .14), (-.16, .20)], True, .7); c.drawPath(z, F('#F3F5FF')); c.drawPath(z, S(.045)); m = el(0, .27, .07, .035); c.drawPath(m, F('#8A1020')); c.drawPath(m, S(.02))
@uma
def _e4(): return [M_((-.0, .40), {1189: dict(r=0, E=(-.4, .5), D=(.4, .5)), 1206: dict(E=(-.62, -.1), D=(.62, -.1), cab=6), 1226: dict(E=(-.3, .5), D=(.55, .15), inc=8, cab=-6), 1244: dict(cab=6)}, [(1189, 'sorri'), (1208, 'duvida'), (1222, 'cansado')], 1189, 1262, U=.74, frente=lambda c, s, q: (q >= 1218 and (barbe(c, s, q), cane(c, s))))]
def cane(c, s): h = s.J['D']; x, y = float(h[0]), float(h[1]); [c.drawPath(cur([(x + .22, y - .12), (x + .10, y - .24), (x, y - .10), (x, y + 1.1)]), S(w, k)) for w, k in ((.12, TR), (.065, '#A8683A'))]; hand(c, h)
def E4(Q, q): pinta(Q, q, _e4()); big(Q, q, 1191, 1216, 'AU SMIC…', 290, 170, WHT); q >= 1217 and big(Q, q, 1217, 1262, '+ DE ' + euros(q, 1214, 1230, 1000) + ' ANS !', 290, 150, GLD)
# ---- F: head office
def tel(side='D', cor='#12142C'):
    def f(c, s, q): h = s.J[side]; x, y = float(h[0]), float(h[1]); b = ret(x - .10, y - .24, x + .10, y + .20, .04); c.drawPath(b, F(cor)); c.drawPath(b, S(.03)); hand(c, h)
    return f
@uma
def _f1(): return [B_((.0, .45), {1262: dict(r=10, E=(-.4, .4), D=(.46, -.02)), 1276: dict(cab=6), 1292: dict(cab=-6, E=(-.62, -.1)), 1310: dict(E=(-.24, -.05), cab=9), 1322: dict(cab=-5)}, [(1262, 'duvida'), (1294, 'foco'), (1308, 'susto')], 1262, 1329, U=.76, more=tel('D'), fala=(1284, 1306))]
def ring(Q, q, P, q0, q1): q0 <= q < q1 and parede(Q, q, P, 1., lambda c: [c.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), -50, 100, False, S(w, k)) for r in (.18, .32, .46) if (q // 3) % 4 > r * 6 - 1.2 for w, k in ((.10, TR), (.055, WHT))], (-.7, .7, -.7, .7))
def F1(Q, q): pinta(Q, q, _f1()); ring(Q, q, (.72, .4, 2.0), 1262, 1300); big(Q, q, 1266, 1290, 'TROP TARD…', 290, 160, RED); big(Q, q, 1294, 1329, '« ALLÔ, LE SIÈGE ? »', 290, 126, WHT)
@uma
def _f2(): return [A_('violet', (.0, 1.55), {1329: dict(r=0, E=(-.4, .3), D=(.46, -.02)), 1342: dict(cab=-8), 1350: dict(E=(-.66, -.25), cab=8), 1360: dict(cab=-8), 1370: dict(cab=8)}, [(1329, 'neutro'), (1348, 'confuso'), (1362, 'susto')], 1329, 1384, U=.76, sem=7, frente=tel('D', '#E0202C'), fala=(1332, 1380))]
def F2(Q, q): pinta(Q, q, _f2()); bubble(Q, q, 1334, 1352, 'UN VIREMENT ?', (0, 1.5, 2.2), 320); big(Q, q, 1352, 1384, 'JAMAIS DEMANDÉ !', 290, 138, RED)
# ---- G: not a small company, nobody arrested
@uma
def _g1(): return [A_('inge', (-.72, .35), {1384: dict(r=15, E=(-.4, .4), D=(.4, .4)), 1400: dict(cab=-6), 1428: dict(D=(.62, -.60), E=(-.4, .4), cab=6), 1462: dict(cab=-6), 1480: dict(cab=5)}, [(1384, 'neutro'), (1426, 'orgulho')], 1384, 1501, U=.62, sem=8, frente=lambda c, s, q: stripes(c)), A_('inge2', (.78, .35), {1384: dict(r=-15, E=(-.4, .4), D=(.4, .4)), 1406: dict(cab=6), 1436: dict(E=(-.62, -.60), cab=-6), 1470: dict(cab=6)}, [(1384, 'neutro'), (1434, 'feliz')], 1384, 1501, U=.60, sem=9, frente=lambda c, s, q: stripes(c))]
def voile(c, x, r, h, l, i):
    a = cur([(x - r, 0), (x - r * .72 + l * .35, -h * .55), (x + l, -h)], False, .5); b = cur([(x + l, -h), (x + r * .72 + l * .30, -h * .5), (x + r, 0)], False, .5); z = skia.Path(a); z.arcTo(skia.Rect.MakeLTRB(0, 0, 0, 0), 0, 0, False) if 0 else None
    z = cur([(x - r, 0), (x - r * .80 + l * .32, -h * .50), (x + l - .02, -h + .02), (x + l + .02, -h), (x + r * .66 + l * .40, -h * .52), (x + r, 0)], True, .55); c.drawPath(z, F('#FFFDF4', 1, gl((x - r, -h), (x + r, 0), ['#FFFFFF', '#FFE8C8'], None))); c.save(); c.clipPath(z, doAntiAlias=True); [c.drawLine(x + l, -h, x + r * u, .1, S(.022, '#D8B890')) for u in (-.6, -.2, .2, .6)]; c.restore(); c.drawPath(z, S(.05))
def opera(c): [voile(c, *v, i) for i, v in enumerate(((-1.62, .50, 1.05, -.42), (1.72, .46, .95, .40), (-1.0, .64, 1.65, -.50), (1.08, .62, 1.45, .46), (-.18, .84, 2.30, -.52)))]; b = ret(-2.3, -.02, 2.3, .34, .03); c.drawPath(b, F('#E8B898')); c.drawPath(b, S(.05)); [c.drawLine(-2.1 + .3 * k, .06, -2.1 + .3 * k, .26, S(.03, '#A8683A')) for k in range(15)]
def G1(Q, q): parede(Q, q, (.0, 2.6, 1.30), 1.12, opera, (-2.5, 2.5, -2.6, .6)); pinta(Q, q, _g1()); big(Q, q, 1388, 1424, 'UNE PETITE BOÎTE ?', 290, 130, WHT); big(Q, q, 1428, 1466, 'NON : DES GÉANTS !', 290, 130, GLD); big(Q, q, 1470, 1501, 'L’OPÉRA DE SYDNEY', 290, 130, WHT)
def toile(c): [c.drawLine(0, 0, .9 * math.cos(a), .9 * math.sin(a), S(.016, WHT, .8)) for a in np.linspace(0, math.pi / 2, 5)]; [c.drawPath(cur([(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, math.pi / 2, 5)], False, .2), S(.014, WHT, .8)) for r in (.25, .45, .65, .85)]
@uma
def _g2(): return [A_('gris', (.72, .30), {1501: dict(r=-20, E=(-.4, .4), D=(.4, .4)), 1520: dict(E=(-.62, -.25), cab=6), 1540: dict(E=(-.70, .0), D=(.70, .0), cab=-6), 1554: dict(cab=6)}, [(1501, 'neutro'), (1538, 'triste')], 1501, 1566, U=.68, sem=5)]
def G2(Q, q): parede(Q, q, (-1.75, 2.0, 3.6), 1.3, toile, (-.1, 1., -.1, 1.)); parede(Q, q, (0, 1.6, 1.55), 1., lambda c: [(c.drawPath(ret(-.34, -.44, .34, .44, .02), F('#FFF0C4')), c.drawPath(ret(-.34, -.44, .34, .44, .02), S(.03)), word(c, 'RECHERCHÉS', 0, -.33, .085, '#A02020', .6), c.drawPath(el(0, .0, .21, .23), F('#2A2E4A')), word(c, '?', 0, .01, .30, WHT, .3))], (-.5, .5, -.6, .6)); pinta(Q, q, _g2()); big(Q, q, 1504, 1530, 'ET LES ESCROCS ?', 290, 138, WHT); big(Q, q, 1532, 1566, '0 ARRESTATION', 290, 148, RED)
# ---- H: what would you do?
@uma
def _h1(): return [M_((-.72, .35), {1566: dict(r=35, E=(-.4, .5), D=(.45, .2)), 1584: dict(D=(.55, -.3), cab=6), 1618: dict(E=(-.62, -.45), D=(.62, -.45), cab=-7), 1636: dict(r=0, E=(-.4, .4), D=(.24, -.02), cab=8)}, [(1566, 'sorri'), (1616, 'susto'), (1636, 'duvida')], 1566, 1654, U=.70)]
def H1(Q, q):
    sh = .02 * math.sin(q * 2.4) if q >= 1616 else 0
    def d(c): c.save(); c.clipPath(ret(-.88, -.65, .88, .65, .03)); c.translate(sh, 0); tile(c, 0, q, .95, .72, 1., 0, 0, 0, None, 1.15); c.restore(); q >= 1612 and (c.save(), c.translate(0, .42), c.rotate(-4), c.drawPath(ret(-.80, -.15, .80, .15, .03), F('#E0202C')), c.drawPath(ret(-.80, -.15, .80, .15, .03), S(.03)), word(c, 'VIREMENT URGENT !', 0, .0, .15, WHT, 1.5), c.restore())
    parede(Q, q, (.35, 1.66, 2.35), 1., d, (-1., 1., -.8, .8)); pinta(Q, q, _h1()); big(Q, q, 1582, 1614, 'TON CHEF APPELLE', 290, 136, WHT); big(Q, q, 1634, 1654, 'TU FAIS QUOI ?', 290, 150, GLD)
def raccroche(c, q): k = 1 + .06 * math.sin(q * .6); c.scale(k, k); d = el(0, 0, .36, .36); c.drawPath(d, F('#F2303A')); c.drawPath(d, S(.05)); c.rotate(0); p = cur([(-.20, .06), (-.12, -.06), (0, -.09), (.12, -.06), (.20, .06)]); c.drawPath(p, S(.11, WHT))
@uma
def _h2(): return [M_((.0, .40), {1654: dict(r=0, E=(-.4, .4), D=(.62, -.35)), 1661: dict(D=(.70, -.10), cab=6, pula=.05), 1682: dict(pula=0, D=(.46, -.02), E=(-.4, .4), cab=-5), 1704: dict(E=(-.62, -.55), cab=5), 1720: dict(cab=-5)}, [(1654, 'furia'), (1682, 'foco'), (1704, 'esperto')], 1654, 1729, U=.76, frente=lambda c, s, q: q >= 1680 and tel('D')(c, s, q), fala=(1690, 1724))]
def H2(Q, q): q < 1682 and parede(Q, q, (.78, .30, 1.75), 1. if q < 1660 else 1 - .14 * math.exp(-(q - 1660) * .3), lambda c: raccroche(c, q), (-.6, .6, -.6, .6)); pinta(Q, q, _h2()); shake_lines(Q, q, (.78, .25, 1.75), 1661, 12, .45, .9, WHT); big(Q, q, 1656, 1680, '1. RACCROCHE', 290, 150, RED); big(Q, q, 1684, 1708, '2. RAPPELLE', 290, 156, GRN); big(Q, q, 1709, 1729, 'LE VRAI NUMÉRO', 290, 140, GRN)
# ---- Z1: is this voice real?
def micro(c): d = el(0, 0, .19, .24); c.drawPath(d, F('#C8D4F0')); [c.drawLine(-.17, y, .17, y, S(.016, '#6A76A8')) for y in (-.12, -.04, .04, .12)]; [c.drawLine(x, -.2, x, .2, S(.016, '#6A76A8')) for x in (-.08, 0, .08)]; c.drawPath(d, S(.045)); b = ret(-.11, .20, .11, .42, .03); c.drawPath(b, F('#FF3EA5')); c.drawPath(b, S(.04))
def wire(c): h = el(0, 0, .5, .5); c.drawPath(h, F('#101A4A')); c.save(); c.clipPath(h, doAntiAlias=True); [c.drawPath(el(0, 0, .5 * abs(math.cos(a)), .5), S(.016, CY)) for a in (.5, .95, 1.3)]; [c.drawLine(-.5, y, .5, y, S(.016, CY)) for y in np.linspace(-.42, .42, 8)]; c.restore(); c.drawPath(h, S(.045, CY)); [(c.drawPath(el(sx * .17, .0, .10, .08), F('#FF3040')), c.drawPath(el(sx * .17, 0, .036, .036), F(WHT))) for sx in (-1, 1)]; [c.drawLine(-.14 + .07 * k, .24, -.14 + .07 * k, .31, S(.035, '#FF3040')) for k in range(5)]
GL = ((1796, 1801), (1806, 1809), (1818, 1845))
@uma
def _z1(): return [M_((-.08, .45), {1729: dict(r=10, E=(-.4, .4), D=(.4, .4)), 1744: dict(D=(.24, .10), inc=6, cab=5), 1772: dict(cab=-7), 1786: dict(cab=7), 1812: dict(E=(-.62, -.1), D=(.62, -.1), cab=0)}, [(1729, 'esperto'), (1772, 'duvida'), (1792, 'esperto')], 1729, 1845, U=.80, fala=(1729, 1794), frente=lambda c, s, q: any(a <= q < b for a, b in GL) and wire(c))]
def Z1(Q, q): pinta(Q, q, _z1()); parede(Q, q, (.62, .24, 1.62), 1., micro, (-.4, .4, -.4, .6)); big(Q, q, 1741, 1770, 'ET MA VOIX ?', 290, 160, WHT); big(Q, q, 1773, 1845, 'VRAIE OU FAUSSE ?', 290, 142, GLD)
