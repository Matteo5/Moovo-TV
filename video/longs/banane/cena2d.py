import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2c import *
from plano import CLIPES
CY, YEL = '#8DF0FF', '#FFD23F'
cast('vend', ('#8DF0A0', '#2EA86A', '#1E8A50', '#0E5230'), '#C8C6D8', '#A8A6BE', 'plana', botoes='#FFF6E0')
cast('arti', ('#5A5E88', '#2E3254', '#20243E', '#12142A'), '#F3F5FF', '#C8C6D8', 'specs', botoes='#FF3EA5', bolso=False)
cast('ache', ('#A9B8FF', '#3E5AE8', '#2C44C4', '#182880'), '#1C1830', '#100E20', botoes='#F3F5FF', bolso=False)
cast('comm', ('#7A3A5A', '#4A1E3A', '#36122A', '#200818'), '#A8683A', '#7A4420', botoes='#FFD23F', bolso=False)
M_ = lambda P, K, C, a, b, U=.70, **k: A_('moovo', P, K, C, a, b, U=U, sem=3, **k)
def pop_(Q, q, q0, P, fn, k=1., box=1.): q >= q0 and parede(Q, q, P, k * salta(q - q0, 1., .3, .5), fn, (-box, box, -box, box))
# ---- the star: a banana, whole / peeled / rotten, and its tape
def nana(c, x=0, y=0, k=1., rot=0, col=YEL, rot_=0., bite=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    z = cur([(-.58, -.34), (-.50, .02), (-.22, .30), (.16, .36), (.50, .18), (.62, -.10), (.54, -.14), (.34, .04), (.04, .08), (-.24, -.04), (-.42, -.38)], True, .9); a = {0: ('#FFE678', '#F4B818')}.get(0) if rot_ < .3 else ('#C89A3A', '#7A5220') if rot_ < .8 else ('#7A5A2A', '#3E2A14'); c.drawPath(z, F(a[0], 1, gl((0, -.3), (0, .4), list(a), None)))
    c.save(); c.clipPath(z, doAntiAlias=True); c.drawPath(cur([(-.50, -.30), (-.36, .06), (-.10, .22), (.20, .24), (.56, .02)], False), S(.03, '#A86A08', .55)); [c.drawPath(el(px, py, r * min(1, .35 + rot_ * 1.2), r * .7), F('#5A3A12', .85)) for px, py, r in ((-.32, .06, .06), (.0, .20, .05), (.30, .20, .065), (-.12, .10, .04), (.44, .06, .05)) if rot_ > .05 or r < .045]; c.restore(); c.drawPath(z, S(.05)); t = pol([(-.60, -.32), (-.64, -.52), (-.52, -.56), (-.42, -.37)]); c.drawPath(t, F('#8A6A1A')); c.drawPath(t, S(.045)); t = el(.59, -.12, .05, .04); c.drawPath(t, F('#5A3A12')); c.drawPath(t, S(.035)); c.restore()
def tapeb(c, x=0, y=0, k=1., rot=-42): c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); z = pol([(-.52, -.10), (-.49, -.05), (-.52, 0), (-.49, .05), (-.52, .10), (.52, .10), (.49, .05), (.52, 0), (.49, -.05), (.52, -.10)]); c.drawPath(z, F('#C8D0E4', .97)); c.drawPath(z, S(.045)); c.drawLine(-.40, -.04, .40, -.04, S(.02, WHT, .8)); c.restore()
def oeuvre(c, k=1., rot_=0., tape=1): nana(c, 0, 0, k, 12, rot_=rot_); tape and tapeb(c, -.03 * k, .17 * k, .86 * k)
def pelee(c, x, y, k=1., rot=0, n=0):
    """peeled banana in the hand; n = bites taken"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); top = (-.80, -.56, -.36)[min(n, 2)]; b = ret(-.13, top, .13, .12, .12); c.drawPath(b, F('#FFF6D8')); c.drawPath(b, S(.045))
    if n: [(c.drawPath(el(-.09 + .09 * i, top + .0, .055, .05), F(TR)), ) for i in range(3)]; [c.drawPath(el(-.09 + .09 * i, top - .025, .05, .045), F('#FFF6D8')) for i in range(0)]
    for s in (-1, 0, 1): z = cur([(s * .10 - .08, -.06), (s * .34, -.02 + .06 * abs(s)), (s * .42, .26), (s * .22, .20), (.08 * s + .06, .14)], True, .8); c.drawPath(z, F(YEL)); c.drawPath(z, S(.04))
    z = cur([(-.15, -.02), (-.13, .34), (0, .56), (.13, .34), (.15, -.02)], True, .7); c.drawPath(z, F('#F4B818')); c.drawPath(z, S(.045)); c.restore()
def hold(fn, side='D', dy=-.16): return lambda c, s, q: (fn(c, float(s.J[side][0]), float(s.J[side][1]) + dy, q), hand(c, s.J[side]))
def bulle(c, t, w=.62, h=.34, k=WHT, sz=.22): z = ret(-w, -h, w, h, .14); c.drawPath(z, F(k)); c.drawPath(z, S(.05)); word(c, t, 0, .01, sz, TR, w * 1.8)
# ---- A: hook
def flash(Q, q, L): [Q.pinta(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), F(WHT, .32 * (1 - (q - a) / 5.)))) for a in L if a <= q < a + 5]
def A1(Q, q): k = salta(q + 6, 1., .3, .5); parede(Q, q, (0, 2.14, 2.02), 1., lambda c: oeuvre(c, 1.42 * k), (-1.4, 1.4, -1.2, 1.2)); glint(Q, q, (.35, 2., 2.2), 10, 18, 160); big(Q, q, -8, 38, 'UNE BANANE…', 290, 160, WHT); big(Q, q, 40, 75, euros(q, 34, 54, 6000000) + ' $', 290, 164, RED)
def croque(n0, a, b): return lambda c, s, q: (pelee(c, float(s.J['D'][0]) + .02, float(s.J['D'][1]) - .22, .72, 14, (q >= a) + (q >= b)), hand(c, s.J['D']))
@uma
def _a2(): return [A_('ache', (.0, .45), {75: dict(r=0, E=(-.4, .4), D=(.62, -.25)), 92: dict(D=(.36, .22), cab=4), 98: dict(D=(.34, .18), cab=-4), 108: dict(D=(.62, -.20), cab=6), 118: dict(cab=-6)}, [(75, 'orgulho'), (92, 'foco'), (100, 'feliz')], 75, 127, U=.78, sem=4, frente=croque(0, 98, 999))]
def A2(Q, q): pinta(Q, q, _a2()); shake_lines(Q, q, (.15, .4, 1.75), 98, 10, .3, .7, WHT); big(Q, q, 96, 127, 'IL L’A MANGÉE !', 290, 148, RED)
@uma
def _a3(): return [M_((-.35, .40), {127: dict(r=0, E=(-.4, .4), D=(.62, -.15)), 142: dict(D=(.70, -.05), cab=6), 168: dict(D=(.24, -.02), cab=-8), 188: dict(cab=7), 204: dict(E=(-.62, -.55), D=(.4, .4), cab=-5), 226: dict(E=(-.24, -.35), cab=5)}, [(127, 'esperto'), (166, 'duvida'), (204, 'esperto')], 127, 247, U=.74, fala=(127, 240))]
def A3(Q, q): q < 203 and parede(Q, q, (.72, 1.2, 2.45), .95, lambda c: oeuvre(c, .95), (-1., 1., -.9, .9)); pop_(Q, q, 204, (.55, .5, 2.42), lambda c: (cloud_(c), word(c, '? ? ? $', 0, 0, .27, TR, 1.0)), 1., 1.1); pinta(Q, q, _a3()); big(Q, q, 129, 162, 'ET TOI ?', 290, 180, WHT); big(Q, q, 164, 201, 'TU METS COMBIEN ?', 290, 134, GLD); big(Q, q, 204, 247, 'GARDE TON CHIFFRE', 290, 132, '#FF7AC0')
def cloud_(c): L = ((-.42, .0, .26), (.42, .0, .26), (-.18, -.16, .28), (.2, -.16, .28), (0, .10, .30)); [c.drawPath(el(x, y, r + .035, r + .035), F(TR)) for x, y, r in L]; [c.drawPath(el(x, y, r), F(WHT)) if 0 else c.drawPath(el(x, y, r, r), F(WHT)) for x, y, r in L]; [(c.drawPath(el(x, y, r, r), F(WHT)), c.drawPath(el(x, y, r, r), S(.035))) for x, y, r in ((-.50, .46, .08), (-.62, .64, .05))]
# ---- B: the street
def B1(Q, q): big(Q, q, 249, 297, 'NEW YORK', 290, 176, WHT); big(Q, q, 268, 297, 'NOVEMBRE 2024', 460, 110, GLD)
def V_(P, K, C, a, b, U=.70, **k): return A_('vend', P, K, C, a, b, U=U, sem=5, **k)
@uma
def _b2(): return [V_((-.15, 1.95), {297: dict(r=0, E=(-.5, .1), D=(.5, .1)), 318: dict(D=(.62, -.45), cab=6), 344: dict(cab=-6), 366: dict(E=(-.62, -.35), D=(.5, .1), cab=5)}, [(297, 'sorri'), (318, 'feliz')], 297, 394, U=.74, fala=(300, 340), frente=lambda c, s, q: 312 <= q < 366 and (nana(c, float(s.J['D'][0]) + .05, float(s.J['D'][1]) - .22, .55, -20), hand(c, s.J['D'])))]
def B2(Q, q): pinta(Q, q, _b2()); big(Q, q, 300, 344, 'UN VENDEUR DE RUE', 290, 130, WHT); big(Q, q, 348, 394, 'UNE MAISON D’ENCHÈRES', 290, 110, GLD); q >= 348 and parede(Q, q, (1.25, .55, 2.28), salta(q - 348, 1., .3, .5), lambda c: (c.drawPath(pol([(-.36, -.17), (.24, -.17), (.42, 0), (.24, .17), (-.36, .17)]), F('#C8243A')), c.drawPath(pol([(-.36, -.17), (.24, -.17), (.42, 0), (.24, .17), (-.36, .17)]), S(.04)), word(c, 'ENCHÈRES', -.05, .0, .115, WHT, .56)), (-.6, .6, -.4, .4))
def piece(c, k=1.): d = el(0, 0, .30 * k, .30 * k); c.drawPath(d, F('#FFC93A')); c.drawPath(d, S(.05)); c.drawPath(el(0, 0, .22 * k, .22 * k), S(.025, '#A86A08')); word(c, '¢', 0, .01, .32 * k, '#A86A08', .4)
@uma
def _b3(): return [V_((-.30, .45), {394: dict(r=0, E=(-.4, .4), D=(.62, -.30)), 414: dict(cab=6), 432: dict(cab=-6), 446: dict(cab=6)}, [(394, 'sorri'), (420, 'feliz')], 394, 456, U=.76, frente=hold(lambda c, x, y, q: nana(c, x + .05, y - .10, .62, -20)))]
def B3(Q, q): pinta(Q, q, _b3()); [pop_(Q, q, a, (x, .4, z), lambda c: piece(c), .8, .5) for a, x, z in ((414, .95, 1.55), (420, 1.10, 1.05), (426, .72, .85))]; big(Q, q, 396, 416, 'LE PRIX ?', 290, 170, WHT); big(Q, q, 418, 456, '- DE 0,50 $', 290, 170, GRN)
# ---- C: the wall, the artist, the estimate
@uma
def _c1(): return [A_('gris', [(456, (.98, .75)), (517, (.95, .75))], {456: dict(r=-20, E=(-.62, -.62), D=(.4, .3)), 480: dict(cab=-5), 500: dict(E=(-.70, -.45), cab=6), 508: dict(E=(-.4, .4), D=(.4, .4))}, [(456, 'foco'), (502, 'orgulho')], 456, 517, U=.66, sem=6)]
def C1(Q, q): k = salta(q - 459, 1., .3, .5) if q >= 459 else 0; parede(Q, q, (-.10, 2.12, 2.25), 1., lambda c: (nana(c, 0, 0, 1.25 * k, 12), q >= 498 and tapeb(c, -.04, .21, 1.08 * salta(q - 498, 1., .3, .5))), (-1.2, 1.2, -1., 1.)); pinta(Q, q, _c1()); shake_lines(Q, q, (-.1, 2.1, 2.25), 498, 12, .7, 1.2, GLD); big(Q, q, 458, 484, 'LE SOIR MÊME…', 290, 150, '#3A2AA8' if 0 else WHT); big(Q, q, 487, 517, 'SCOTCHÉE AU MUR !', 290, 134, GLD)
@uma
def _c2(): return [A_('arti', (-.0, .55), {517: dict(r=0, E=(-.62, -.35), D=(.62, -.35)), 536: dict(cab=7), 556: dict(E=(-.4, .4), D=(.62, -.55), cab=-6), 576: dict(D=(.24, -.02), cab=6), 588: dict(cab=-6)}, [(517, 'orgulho'), (556, 'esperto'), (576, 'feliz')], 517, 600, U=.74, sem=5)]
def C2(Q, q): pinta(Q, q, _c2()); big(Q, q, 519, 548, 'UNE ŒUVRE D’ART ?!', 290, 130, WHT); big(Q, q, 552, 600, 'L’ARTISTE BLAGUEUR', 290, 124, GLD); [parede(Q, q, (x + .08 * math.sin(q * .2 + i), .9, 2.15 + .45 * i + .02 * ((q - 572) % 20)), 1., lambda c: letra(c, 'HA', 0, 0, .26, k, TR, .12), (-.4, .4, -.3, .3)) for i, (x, k) in enumerate(((-.80, WHT), (.80, GLD), (-.62, '#FF7AC0'))) if q >= 572 + 4 * i]
@uma
def _c3(): return [A_('savant', (-.78, .55), {600: dict(r=20, E=(-.5, -.0), D=(.62, -.30)), 622: dict(cab=6), 646: dict(D=(.62, -.55), cab=-6), 668: dict(cab=6)}, [(600, 'foco'), (640, 'orgulho')], 600, 690, U=.68, sem=5, fala=(600, 680))]
def C3(Q, q): parede(Q, q, (.62, 1.4, 2.15), 1., lambda c: (rays(c, 1.7, q), oeuvre(c, 1.0)), (-1.7, 1.7, -1.7, 1.7)); q >= 632 and parede(Q, q, (.62, .7, 1.15), salta(q - 632, 1., .3, .5), lambda c: (c.rotate(-4), (lambda b: (c.drawPath(b, F(WHT)), c.drawPath(b, S(.045))))(ret(-.80, -.22, .80, .22, .04)), word(c, 'ESTIMÉE 1 500 000 $', 0, .01, .15, TR, 1.45)), (-1., 1., -.5, .5)); pinta(Q, q, _c3()); big(Q, q, 604, 634, 'LES EXPERTS :', 290, 150, WHT); big(Q, q, 637, 690, '1,5 MILLION MAX', 290, 136, GLD)
# ---- D: the auction
def mart(c, s, q): h = s.J['D']; x, y = float(h[0]), float(h[1]); gavel(c, x, y, -70 if (q % 14) > 4 else -20); hand(c, h)
def CP(P, a, b, L, U=.72, mood='grita', more=None): return A_('comm', P, {a: dict(r=0, E=(-.62, -.35), D=(.5, -.35)), **{l: dict(D=(.62, -.55) if i % 2 == 0 else (.55, .0), cab=(6, -6)[i % 2], E=((-.62, -.35), (-.66, -.60))[i % 2]) for i, l in enumerate(L)}}, [(a, mood)], a, b, U=U, sem=7, frente=lambda c, s, q: (bow(c), more and more(c, s, q)), fala=(a, b - 4))
def bow(c): [(c.drawPath(z, F('#E0202C')), c.drawPath(z, S(.03))) for z in (pol([(0, .60), (-.16, .52), (-.16, .70)]), pol([(0, .60), (.16, .52), (.16, .70)]))]
def ham(a): return lambda c, s, q: (gavel(c, float(s.J['D'][0]), float(s.J['D'][1]), -75 if q < a - 3 else -75 + 80 * min(1, (q - a + 3) / 3.) if q < a + 8 else -30), hand(c, s.J['D']))
@uma
def _d1(): return [CP((.0, 1.10), 690, 721, (698, 706, 714), .80, 'feliz', ham(706))]
def D1(Q, q): pinta(Q, q, _d1()); shake_lines(Q, q, (.5, .6, 1.4), 706, 10, .4, .9, WHT); big(Q, q, 692, 721, 'C’EST PARTI !', 290, 166, GLD)
def paddle(c, x, y, n, k): c.drawLine(x, y, x, y - .30, S(.10)); c.drawLine(x, y, x, y - .30, S(.05, '#A8683A')); d = el(x, y - .48, .22, .22); c.drawPath(d, F(k)); c.drawPath(d, S(.045)); word(c, str(n), x, y - .47, .22, TR, .3)
@uma
def _d2():
    L = [CP((-.72, 1.75), 721, 815, (738, 752, 764, 778, 790, 804), .62)]
    for i, (n, x, u, off, num, k) in enumerate((('ache', -.95, .60, 0, 7, YEL), ('rose', .0, .58, 9, 12, '#FF9AD0'), ('orange', .95, .60, 4, 23, CY))):
        up = {721: dict(r=0, E=(-.4, .4), D=(.4, .3)), **{738 + off + 13 * j: dict(D=((.42, -.62), (.42, .20))[j % 2], cab=(5, -5)[j % 2]) for j in range(6)}}; L.append(A_(n, (x, .25), up, [(721, 'foco'), (760, 'grita')], 721, 815, U=u, sem=4 + i, frente=lambda c, s, q, num=num, k=k: (paddle(c, float(s.J['D'][0]), float(s.J['D'][1]) + .08, num, k), hand(c, s.J['D']))))
    return L
def D2(Q, q): t, a = ('1 000 000', 738) if q < 762 else ('2 000 000', 762) if q < 788 else ('4 000 000', 788); parede(Q, q, (.55, 2.12, 2.55), 1., lambda c: (word(c, 'ENCHÈRE', 0, -.27, .14, CY, 1.4), word(c, t + ' $' if q >= 738 else '…', 0, .08, .25 * (1 + .25 * max(0, 1 - (q - a) / 7.)) if q >= a else .25, GLD, 1.55)), (-.9, .9, -.55, .55)); pinta(Q, q, _d2()); [big(Q, q, x, y, n, 290, 150 + 14 * i, k) for i, (x, y, n, k) in enumerate(((738, 761, '1 MILLION !', WHT), (762, 787, '2 MILLIONS !!', GLD), (788, 815, '4 MILLIONS !!!', RED)))]
@uma
def _d3(): return [M_((-.0, .40), {815: dict(r=0, E=(-.4, .4), D=(.62, -.15)), 824: dict(D=(.70, -.05), cab=6), 838: dict(cab=-8, D=(.24, -.02)), 850: dict(E=(-.62, -.1), D=(.62, -.1), cab=6)}, [(815, 'esperto'), (838, 'duvida'), (850, 'susto')], 815, 870, U=.76, fala=(815, 866))]
def D3(Q, q): pinta(Q, q, _d3()); big(Q, q, 816, 846, 'TU CONTINUES ?', 290, 146, GLD); big(Q, q, 849, 870, 'EUX, OUI !', 290, 170, RED)
def horloge(c, u, t): d = el(0, 0, .42, .42); c.drawPath(d, F(WHT)); c.drawPath(d, S(.07)); a = 2 * math.pi * u; z = skia.Path(); z.moveTo(0, 0); z.arcTo(skia.Rect.MakeLTRB(-.36, -.36, .36, .36), -90, max(.1, 360 * u), False); z.close(); c.drawPath(z, F('#FF7AC0')); c.drawLine(0, 0, .32 * math.sin(a), -.32 * math.cos(a), S(.05)); b = ret(-.34, .14, .34, .34, .05); c.drawPath(b, F(TR)); word(c, t, 0, .245, .15, WHT, .6)
@uma
def _d4(): return [CP((-.45, 1.10), 870, 929, (884, 898, 910, 920), .78, 'grita', ham(910))]
def D4(Q, q): u = min(1, (q - 870) / 34.); parede(Q, q, (.85, 1.2, 2.45), 1.05, lambda c: horloge(c, u, '%d MIN' % int(7 * u)), (-.6, .6, -.6, .6)); pinta(Q, q, _d4()); shake_lines(Q, q, (.05, .6, 1.4), 910, 14, .5, 1.1, GLD); big(Q, q, 874, 906, '7 MINUTES…', 290, 160, WHT); big(Q, q, 910, 929, 'VENDU !', 290, 210, GRN)
def D5(Q, q): parede(Q, q, (0, 2.05, 2.05), 1., lambda c: oeuvre(c, 1.25 + .05 * math.sin(q * .3)), (-1.3, 1.3, -1.1, 1.1)); confete(Q, q, 932); glint(Q, q, (.4, 1.9, 2.3), 940, 16, 180); big(Q, q, 931, 1021, euros(q, 929, 960, 6200000) + ' $', 290, 164, GLD); big(Q, q, 984, 1021, 'FRAIS COMPRIS', 460, 100, WHT)
# ---- E: what he really bought
def scotch(c, k=1.): c.save(); c.scale(k, k); t = pol([(.10, .36), (.62, .36), (.59, .46), (.62, .56), (.10, .56)]); c.drawPath(t, F('#C8D0E4')); c.drawPath(t, S(.045)); d = el(0, .10, .44, .46); c.drawPath(d, F('#C8D0E4')); c.drawPath(d, S(.055)); c.drawPath(el(0, .10, .33, .35), S(.02, '#8A94B8')); d = el(0, .10, .20, .21); c.drawPath(d, F('#A8683A')); c.drawPath(d, S(.045)); d = el(0, .10, .13, .14); c.drawPath(d, F(TR)); c.restore()
def certif(c, k=1., t='CERTIFICAT'): c.save(); c.scale(k, k); b = ret(-.46, -.58, .46, .58, .03); c.drawPath(b, F('#FFF6E0')); c.drawPath(b, S(.05)); c.drawPath(ret(-.40, -.52, .40, .52, .02), S(.02, '#A86A08')); word(c, t, 0, -.36, .13, TR, .74); nana(c, .0, -.02, .36, 0); tapeb(c, 0, .04, .32); [c.drawLine(-.28, y, .10, y, S(.025, '#8A8EA4')) for y in (.26, .35)]; d = el(.24, .34, .11, .11); c.drawPath(d, F('#E0202C')); c.drawPath(d, S(.03)); c.restore()
def E1(Q, q):
    for i, (a, x, fn, t, k) in enumerate(((1059, -1.0, lambda c: nana(c, 0, 0, .72, 8), 'UNE BANANE', GLD), (1084, 0, lambda c: scotch(c, .82), 'DU SCOTCH', WHT), (1114, 1.0, lambda c: certif(c, .82), 'UN CERTIFICAT', '#FF7AC0'))): pop_(Q, q, a, (x, .75, 1.68 + .03 * math.sin(q * .2 + i)), fn, 1., 1.); big(Q, q, a, (1084, 1114, 1138)[i], t, 290, (156, 160, 144)[i], k); q >= a and shake_lines(Q, q, (x, .7, 1.7), a, 9, .5, .8, WHT)
    big(Q, q, 1023, 1057, 'IL REPART AVEC QUOI ?', 290, 118, WHT)
def mouche(c, q, i): x, y = .65 * math.cos(q * .23 + i * 2.1), .40 * math.sin(q * .31 + i * 1.7) - .15; [c.drawPath(el(x + s * .04, y - .04, .04, .025), F(WHT, .8)) for s in (-1, 1)]; c.drawPath(el(x, y, .035, .03), F(TR))
@uma
def _e2(): return [A_('gris', (-.82, .55), {1138: dict(r=20, E=(-.4, .4), D=(.24, .02), cab=-6), 1160: dict(cab=6), 1182: dict(D=(.62, -.60), E=(-.4, .4), cab=-5), 1200: dict(cab=6)}, [(1138, 'triste'), (1182, 'feliz')], 1138, 1216, U=.68, sem=6, frente=lambda c, s, q: q >= 1180 and (nana(c, float(s.J['D'][0]) + .06, float(s.J['D'][1]) - .2, .55, -15), hand(c, s.J['D'])))]
def E2(Q, q): parede(Q, q, (.35, 2.14, 2.15), 1., lambda c: (oeuvre(c, 1.0, min(1, max(0, (q - 1142) / 24.))), q >= 1156 and [mouche(c, q, i) for i in range(4)]), (-1., 1., -.9, .9)); pinta(Q, q, _e2()); big(Q, q, 1142, 1178, 'ÇA POURRIT !', 290, 160, '#C8F02A'); big(Q, q, 1181, 1216, 'ON LA REMPLACE', 290, 144, WHT)
def ampoule(c, q): rays(c, .85, q, '#FFF6B0', 12); d = el(0, -.10, .32, .34); c.drawPath(d, F('#FFE866')); c.drawPath(d, S(.055)); b = ret(-.15, .22, .15, .42, .04); c.drawPath(b, F('#A9B8E0')); c.drawPath(b, S(.045)); nana(c, 0, -.10, .34, 0)
def mode(c): b = ret(-.58, -.74, .58, .74, .03); c.drawPath(b, F(WHT)); c.drawPath(b, S(.05)); word(c, 'MODE D’EMPLOI', 0, -.60, .115, '#E0202C', 1.0); [(word(c, str(i + 1), -.42, y, .18, TR, .2), fn(y)) for i, (y, fn) in enumerate(((-.32, lambda y: nana(c, .08, y, .36, 0)), (.06, lambda y: tapeb(c, .08, y, .5, 0)), (.46, lambda y: (nana(c, .08, y, .36, 8), tapeb(c, .07, y + .06, .33)))))]
@uma
def _e3(): return [A_('ache', (-.70, .50), {1216: dict(r=20, E=(-.4, .4), D=(.62, -.35)), 1240: dict(cab=6), 1260: dict(E=(-.24, -.05), D=(.4, .4), cab=-7), 1278: dict(cab=7)}, [(1216, 'orgulho'), (1258, 'duvida')], 1216, 1293, U=.70, sem=4)]
def E3(Q, q): q >= 1230 and q < 1258 and parede(Q, q, (.62, 1.0, 2.30), salta(q - 1230, 1., .3, .5), lambda c: ampoule(c, q), (-1., 1., -1., 1.)); pop_(Q, q, 1258, (.68, .9, 1.80), lambda c: (c.rotate(4), mode(c)), 1.05, 1.); pinta(Q, q, _e3()); big(Q, q, 1218, 1256, 'IL ACHÈTE L’IDÉE', 290, 140, GLD); big(Q, q, 1258, 1293, '+ LE MODE D’EMPLOI !', 290, 120, WHT)
# ---- F: he eats it
def appareil(c, s, q): h = s.J['D']; x, y = float(h[0]) - .05, float(h[1]) - .10; b = ret(x - .20, y - .14, x + .20, y + .14, .04); c.drawPath(b, F('#1B2547')); c.drawPath(b, S(.035)); d = el(x, y, .09, .09); c.drawPath(d, F(CY)); c.drawPath(d, S(.03)); (q // 5 + int(x * 10)) % 4 == 0 and c.drawPath(el(x + .13, y - .20, .12, .12), F(WHT, .9)); hand(c, h)
@uma
def _f1(): return [A_('ache', (.0, 1.55), {1293: dict(r=0, E=(-.62, -.35), D=(.62, -.35)), 1316: dict(cab=6), 1344: dict(E=(-.66, -.60), cab=-6), 1364: dict(cab=6)}, [(1293, 'orgulho'), (1340, 'feliz')], 1293, 1380, U=.74, sem=4, fala=(1300, 1370))] + [A_(n, (x, .10), {1293: dict(r=r, E=(-.4, .3), D=(.42 if r < 0 else .5, -.40)), 1320 + 6 * i: dict(cab=5), 1350 + 5 * i: dict(cab=-5)}, [(1293, 'foco')], 1293, 1380, U=.56, sem=5 + i, frente=appareil) for i, (n, x, r) in enumerate((('rose', -1.0, 40), ('vert', 1.05, -40)))]
def F1(Q, q): pinta(Q, q, _f1()); flash(Q, q, (1312, 1338, 1361)); big(Q, q, 1296, 1338, 'PATRON DE LA CRYPTO', 290, 120, WHT); big(Q, q, 1341, 1380, 'À HONG KONG', 290, 158, GLD)
@uma
def _f2(): return [A_('ache', (.0, .45), {1380: dict(r=0, E=(-.4, .4), D=(.62, -.20)), 1400: dict(cab=6), 1418: dict(D=(.36, .22), cab=4), 1424: dict(D=(.34, .18), cab=-4), 1434: dict(D=(.62, -.15), cab=5), 1446: dict(D=(.36, .22), cab=4), 1451: dict(D=(.34, .18), cab=-4), 1462: dict(D=(.62, -.35), E=(-.62, -.35), cab=6)}, [(1380, 'esperto'), (1416, 'foco'), (1426, 'feliz')], 1380, 1476, U=.80, sem=4, frente=lambda c, s, q: (croque(0, 1424, 1451)(c, s, q)))]
def F2(Q, q): pinta(Q, q, _f2()); [shake_lines(Q, q, (.15, .4, 1.8), a, 10, .3, .7, WHT) for a in (1424, 1451)]; flash(Q, q, (1425, 1455)); big(Q, q, 1384, 1412, 'IL LA DÉCOLLE…', 290, 146, WHT); big(Q, q, 1418, 1476, 'ET IL LA MANGE !', 290, 144, RED)
@uma
def _f3(): return [M_((-.80, .50), {1476: dict(r=0, E=(-.4, .4), D=(.24, -.02), cab=7), 1494: dict(cab=-7), 1510: dict(r=25, D=(.62, -.45), cab=5), 1534: dict(E=(-.62, -.35), D=(.62, -.35), cab=-6)}, [(1476, 'duvida'), (1508, 'uau'), (1536, 'feliz')], 1476, 1563, U=.66, fala=(1476, 1556))]
def F3(Q, q): parede(Q, q, (.25, 2.14, 2.10), 1., lambda c: (oeuvre(c, 1.25 * salta(q - 1530, 1., .3, .5)) if q >= 1530 else (c.drawPath(cur([(-.72, -.40), (-.60, .06), (-.24, .38), (.22, .42), (.62, .20), (.76, -.12), (.40, .06), (.0, .08), (-.30, -.08), (-.52, -.46)], True, .9), S(.03, '#A9A0D8')), letra(c, '?', 0, .0, .6, '#FF7AC0', TR, .12), q >= 1506 and tapeb(c, 0, .07, .0001))), (-1.3, 1.3, -1.1, 1.1)); pinta(Q, q, _f3()); shake_lines(Q, q, (.25, 2.1, 2.1), 1530, 12, .8, 1.3, GLD); big(Q, q, 1478, 1500, 'ET L’ŒUVRE ?', 290, 164, WHT); big(Q, q, 1503, 1528, 'ELLE EXISTE TOUJOURS', 290, 116, GRN); big(Q, q, 1531, 1563, 'UNE AUTRE BANANE !', 290, 128, GLD)
# ---- G: the street seller
@uma
def _g1(): return [V_((-.0, 1.95), {1563: dict(r=0, E=(-.5, .1), D=(.5, .1)), 1590: dict(cab=-6), 1610: dict(D=(.55, -.15), cab=6), 1630: dict(cab=9)}, [(1563, 'neutro'), (1608, 'triste')], 1563, 1648, U=.74, frente=lambda c, s, q: q >= 1608 and ((lambda h: (c.save(), c.translate(float(h[0]), float(h[1]) - .22), piece(c, .62), c.restore(), hand(c, h)))(s.J['D'])))]
def G1(Q, q): pinta(Q, q, _g1()); big(Q, q, 1565, 1600, 'ET LE VENDEUR ?', 290, 140, WHT); big(Q, q, 1606, 1648, 'QUELQUES CENTIMES', 290, 126, RED)
@uma
def _g2(): return [A_('ache', (-.62, .40), {1648: dict(r=15, E=(-.4, .4), D=(.4, .4)), 1664: dict(D=(.62, -.5), E=(-.62, -.45), pula=.06, cab=6), 1690: dict(pula=0, cab=-6), 1720: dict(cab=6)}, [(1648, 'esperto'), (1664, 'feliz')], 1648, 1760, U=.62, sem=4, fala=(1650, 1690)), V_((.72, .40), {1648: dict(r=-15, E=(-.4, .4), D=(.4, .4)), 1668: dict(E=(-.62, -.45), D=(.62, -.45), pula=.12), 1692: dict(pula=0, cab=-7), 1712: dict(E=(-.24, -.02), cab=7), 1740: dict(cab=-6)}, [(1648, 'neutro'), (1668, 'uau'), (1712, 'duvida')], 1648, 1760, U=.62)]
def G2(Q, q): pinta(Q, q, _g2()); big(Q, q, 1652, 1706, euros(q, 1650, 1678, 100000) + ' BANANES !', 290, 124, GLD); big(Q, q, 1710, 1760, '= 25 000 $', 290, 176, GRN)
def sacd(c, k, t): z = cur([(-.12, -.30), (-.34, .05), (-.34, .34), (.34, .34), (.34, .05), (.12, -.30)], True, .8); c.save(); c.scale(k, k); c.drawPath(z, F('#C88A54')); c.drawPath(z, S(.05)); c.drawLine(-.14, -.30, .14, -.30, S(.08, GLD)); c.restore(); word(c, t, 0, .06 * k, .15 * k + .03, WHT, .7 * k)
def G3(Q, q): parede(Q, q, (-1.15, 1.0, 1.12), 1., lambda c: (nana(c, 0, 0, .70, 8), tapeb(c, -.02, .12, .60)), (-.9, .9, -.8, .8)); parede(Q, q, (1.15, 1.0, 2.14), 1., lambda c: [nana(c, dx, dy, .32, r) for dx, dy, r in ((-.24, .02, 10), (.22, .04, -10), (0, -.10, 5), (-.12, -.22, -8), (.14, -.22, 12))], (-.8, .8, -.8, .8)); [parede(Q, q, (x, .9, z), 1., lambda c: ((lambda b: (c.drawPath(b, F(WHT)), c.drawPath(b, S(.04))))(ret(-.52, -.15, .52, .15, .04)), word(c, t, 0, .005, .17, TR, .94)), (-.7, .7, -.3, .3)) for x, z, t in ((-1.12, .48, '6 200 000 $'), (1.12, 1.45, '25 000 $'))]; big(Q, q, 1764, 1782, 'COMPARE…', 290, 160, WHT); big(Q, q, 1784, 1828, '250 FOIS MOINS !', 290, 146, RED)
# ---- Z: over to you
@uma
def _z1(): return [M_((.0, .40), {1828: dict(r=0, E=(-.4, .4), D=(.62, -.15)), 1840: dict(D=(.70, -.05), cab=6), 1862: dict(D=(.24, -.02), cab=-7)}, [(1828, 'esperto'), (1862, 'duvida')], 1828, 1878, U=.78, fala=(1828, 1874))]
def Z1(Q, q): pinta(Q, q, _z1()); q >= 1836 and parede(Q, q, (.92, .6, 2.62), salta(q - 1836, 1., .3, .5), lambda c: (cloud_(c), word(c, '? $', 0, 0, .34, TR, 1.0)), (-1., 1., -.8, .8)); big(Q, q, 1838, 1878, 'TON CHIFFRE ?', 290, 156, GLD)
ZL = ((1922, 'arti', -1.02, .68, 'L’ARTISTE', '#FF7AC0'), (1946, 'ache', 0, .88, 'L’ACHETEUR', GLD), (1970, 'vend', 1.02, .68, 'LE VENDEUR', GRN))
@uma
def _z2(): return [A_(n, (x, 1.2), {1878: dict(r=0, E=(-.4, .4), D=(.4, .4)), a: dict(E=(-.62, -.55), D=(.62, -.55), pula=.10, cab=6), a + 16: dict(pula=0, E=(-.4, .3), D=(.62, -.35), cab=-6), a + 40: dict(cab=6)}, [(1878, 'neutro'), (a, 'feliz'), (a + 26, 'esperto')], 1878, 2035, U=.56, sem=4 + i) for i, (a, n, x, h, t, k) in enumerate(ZL)]
SOL_ = {'arti': (-1.02, .61), 'ache': (0, .81), 'vend': (1.02, .61)}
def Z2(Q, q):
    pinta(Q, q, _z2())
    for i, (a, n, x, h, t, k) in enumerate(ZL): hot = q >= a and (q < (1946, 1970, 1992)[i] or (q >= 1992 and ((q - 1992) // 9) % 3 == i)); parede(Q, q, (x, .74, h - .42), 1.18 if hot else 1., lambda c: (c.drawPath(el(0, 0, .19, .19), F(k if hot else WHT)), c.drawPath(el(0, 0, .19, .19), S(.035)), word(c, str(i + 1), 0, .01, .26, TR, .3)), (-.35, .35, -.35, .35)); big(Q, q, a, (1946, 1970, 1992)[i], '%d. %s ?' % (i + 1, t), 290, 140, k)
    big(Q, q, 1880, 1920, 'LE PLUS MALIN ?', 290, 146, WHT); big(Q, q, 1993, 2035, '1, 2 OU 3 ?', 290, 176, GLD)
