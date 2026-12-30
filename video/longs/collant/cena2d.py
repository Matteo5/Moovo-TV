import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2d import *
import acc, planoacc as PA
from acc import X, Y, Z, HW, HH, CZ, FY
TVP, TVS, WIN = PA.TVP, PA.TVS, PA.WIN

def tele(Q, q, cov=1., col=False, talk=1., laugh=0., white=0., p=TVP, s=TVS, extra=None):
    """the living room set with its stocking pulled down by cov (0..1)"""
    def f(c, W, H):
        c.drawPath(ret(-W, -H, W, H), F('#C8CEDA', 1, gl((0, -H), (0, H), ['#E8ECF4', '#9AA2B4'], None)))
        if col: bars(c, W, H); [c.drawPath(pol([(0, 0), (2 * math.cos(a), 2 * math.sin(a)), (2 * math.cos(a + .17), 2 * math.sin(a + .17))]), F('#FFFFFF', .28)) for a in np.arange(0, 6.28, .45) + q * .04]
        anchor(c, W, H, q, talk, laugh, not col); extra and extra(c, W, H)
        if not col: [c.drawLine(-W, y, W, y, S(.006, '#2A3040', .16)) for y in np.arange(-H, H, .035)]
        if white: c.drawPath(ret(-W, -H, W, H), F('#FFFFFF', white))
    screen(Q, q, p, s, f)
    if cov > .02: k = s / TVS; parede(Q, q, (p[0], p[1] - .31 * s - .10, p[2] + .53 * s), 1., lambda c: nylon(c, HW * k, HH * k, cov, q), (-HW * 1.4, HW * 1.4, -HH * 2.1, HH * 1.5))
def edge(cov, dx=0.): return (X + HW * .98 + dx, FY - .04, CZ + HH * 1.06 - 2.12 * HH * cov)

# ---- Q1: the building
@uma
def _q1(): return [A_('moovo', (.55, -.35), {0: dict(E=(-.72, -.05), D=(.72, -.05), r=0, cab=6), 14: dict(cab=-6, E=(-.72, -.20), D=(.72, -.20)), 30: dict(E=(-.62, -.45), D=(.44, .8), r=-30, cab=5), 46: dict(E=(-.72, -.10), D=(.72, -.10), r=0, cab=-6)}, [(0, 'confuso'), (30, 'uau'), (44, 'confuso')], 0, 64, U=.66, sem=3, fala=(0, 52))]
def Q1(Q, q):
    for i, (x, z) in enumerate(WIN): parede(Q, q, (x, 1.49, z), 1., lambda c, i=i: acc.flat(c, i, 200), (-.5, .5, -.5, .5))
    pinta(Q, q, _q1()); tag(Q, q, 31, 64, 'TOUS PIÉGÉS', (.0, 1.4, 3.75), 150, -330, 112); q >= 48 and exclama(Q, q, (.6, -.3, 2.05), 48, '#FFFFFF', '?', 1.1, 20)
# ---- N1: one country, one channel
@uma
def _n1(): return [A_('moovo', (1.15, -.10), {64: dict(r=-150, E=(-.60, -.30), D=(.44, .85)), 100: dict(cab=6), 128: dict(r=-20, E=(-.62, -.35), D=(.44, .85)), 151: dict(E=(-.44, .8), cab=9), 164: dict(cab=-5)}, [(64, 'uau'), (128, 'esperto'), (151, 'cansado')], 64, 175, U=.66, sem=3)]
def N1(Q, q):
    p, z, f = proj(q, (0, 3.6, 5.05)); e = f / z
    def w(c):
        for i in range(4):
            r = ((q * .035 + i * .5) % 2.0); [c.drawArc(skia.Rect.MakeLTRB(float(p[0]) - r * e, float(p[1]) - r * e, float(p[0]) + r * e, float(p[1]) + r * e), a, 70, False, S(12, '#FFD23F', max(0, .9 - r * .45))) for a in (-35, 145)]
    Q.pinta(w); pinta(Q, q, _n1()); grey(Q, suav((q - 149) / 8.))
    if 68 <= q < 104: yr_paint(Q, q)
    tag(Q, q, 118, 149, '1 SEULE CHAÎNE', (0, 3.6, 5.0), 60, -260, 108); big(Q, q, 151, 175, 'NOIR ET BLANC', 330, 118, '#FFFFFF')
def yr_paint(Q, q): Q.pinta(lambda c: (c.save(), c.translate(540, 330), c.scale(210, 210), stamp(c, 0, 0, '1962', q, 68, 1.05, .42, .62), c.restore()), alfa=min(1, (104 - q) / 5))
# ---- S1: the expert
@uma
def _s1():
    e = A_('savant', [(175, (1.7, 1.25, .26)), (180, (1.7, 1.25, .26)), (204, (0, 1.25, .26)), (397, (0, 1.25, .26))], {175: dict(r=-80), 206: dict(r=0, ag=.0, E=(-.40, .55), D=(.40, .55)), 214: dict(ag=.15), 237: dict(E=(-.16, .62), D=(.40, .6), cab=5), 252: dict(E=(-.40, .55), D=(.14, .20), cab=-5), 270: dict(D=(.66, -.40), E=(-.40, .55), cab=0), 284: dict(D=(.56, .05), E=(-.62, -.30)), 298: dict(E=(-.40, .55), D=(.60, -.50)), 316: dict(D=(.62, -.62), pula=.05), 332: dict(E=(-.72, -.45), D=(.72, -.45), pula=.12), 342: dict(pula=0), 353: dict(E=(-.40, .5), D=(.70, .05), cab=6), 372: dict(E=(-.66, .1), D=(.66, .1), cab=-6)}, [(175, 'calmo'), (237, 'orgulho'), (252, 'neutro'), (270, 'fala'), (298, 'esperto'), (330, 'grita'), (352, 'fala')], 175, 397, U=.70, sem=4, fala=(268, 392), frente=savant)
    return [e]
def S1(Q, q):
    pinta(Q, q, _s1()); deskfront(Q, q, 0)
    tag(Q, q, 191, 234, 'L’EXPERT', (0, 1.2, 2.30), 230, -250, 124, '#1E8CFF'); tag(Q, q, 238, 254, 'COSTUME', (.02, 1.2, 1.35), 300, -560, 120); tag(Q, q, 254, 271, 'AIR SÉRIEUX', (.05, 1.2, 1.95), -240, -430, 116)
    for i, (t, q0) in enumerate((('RÉFRACTION !', 272), ('SPECTRE !', 284))): bubble(Q, q, q0, (284, 298)[i], t, (0, 1.2, 2.25), 330, ('#9B6BFF', '#FF3EA5')[i])
    if 332 <= q < 397: colour_title(Q, q, 332, 397, 'EN COULEUR !')
def deskfront(Q, q, x0):
    """the desk is in front of him: redraw its face as a flat board, the set stays in 3D behind"""
    L = 1.05
    def d(c):
        b = ret(-1.05, -.46, 1.05, .50, .04); c.drawPath(b, F('#7648D8', 1, gl((0, -.4), (0, .5), ['#8A5CF0', '#5A34B0'], None))); c.drawPath(b, S(.03)); t = ret(-1.13, -.56, 1.13, -.46, .03); c.drawPath(t, F('#F3F5FF')); c.drawPath(t, S(.03)); c.drawPath(ret(-.9, -.02, .9, .10), F('#FFD23F'))
    parede(Q, q, (x0, .34, .50), 1., d, (-1.3, 1.3, -.7, .6))
def colour_title(Q, q, q0, q1, txt, y=330):
    def fn(c, k):
        c.save(); c.translate(540, y); c.scale(k, k); w = 940; x = -w / 2 + 40; f = skia.Font(fonte(), 128); z = min(128, 128 * 850 / f.measureText(txt)); f = skia.Font(fonte(), z); tot = f.measureText(txt); x = -tot / 2
        for i, ch in enumerate(txt): a = f.measureText(ch); letra(c, ch, x + a / 2, 12 * math.sin(q * .3 + i * .7), z, TRAIL[i % 5], '#FFFFFF' if False else TR, .14); x += a
        c.restore()
    onscreen(Q, q, q0, q1, fn)
# ---- S2: the secret
@uma
def _s2(): return [A_('savant', (-.32, 1.25, .26), {397: dict(E=(-.40, .55), D=(.24, .0), cab=8, r=10), 420: dict(E=(-.40, .55), D=(.62, -.55), cab=-5, r=0, pula=.06), 430: dict(pula=0), 468: dict(D=(.72, .10), r=25, cab=0), 500: dict(D=(.72, -.10)), 541: dict(r=0, D=(.62, -.10), E=(-.62, -.10), cab=8), 556: dict(cab=-6)}, [(397, 'esperto'), (420, 'orgulho'), (470, 'fala'), (541, 'feliz')], 397, 573, U=.70, sem=4, fala=(470, 570), frente=lambda c, s, q: (savant(c, s, q), (sock(c, float(s.J['D'][0]), float(s.J['D'][1])), hand(c, s.J['D'])) if 418 <= q < 464 else None))]
TV2 = (.98, .72, .99)
def S2(Q, q):
    pinta(Q, q, _s2()); deskfront2(Q, q); tele(Q, q, suav((q - 464) / 8.) if q >= 464 else 0., col=502 <= q < 541, talk=1., p=TV2, s=.80)
    tag(Q, q, 424, 464, 'UN BAS EN NYLON', (.12, 1.2, 1.95), 180, -290, 104)
    if 484 <= q < 541:                                                      # white light goes in, colours come out
        a = suav((q - 484) / 10.); b = suav((q - 500) / 10.); A0 = (1.02, .42, 1.42)
        P = proj(q, A0)[0]; x, y = float(P[0]), float(P[1])
        def d(c):
            c.drawLine(x + 520 * (1 - 0), y - 560, x + 520 - 520 * a, y - 560 + 560 * a, S(34)); c.drawLine(x + 520, y - 560, x + 520 - 520 * a, y - 560 + 560 * a, S(20, '#FFFFFF'))
            for i, k in enumerate(TRAIL): an = math.radians(214 + i * 13); r = 640 * b; b > .02 and c.drawPath(pol([(x, y), (x + r * math.cos(an), y + r * math.sin(an)), (x + r * math.cos(an + .23), y + r * math.sin(an + .23))]), F(k, .88))
        Q.pinta(d)
    tag(Q, q, 543, 573, 'PRESQUE LOGIQUE', (-.32, 1.2, 2.25), 230, -250, 104, '#FF8A1F')
def deskfront2(Q, q):
    def d(c): b = ret(-1.25, -.46, 1.25, .50, .04); c.drawPath(b, F('#7648D8', 1, gl((0, -.4), (0, .5), ['#8A5CF0', '#5A34B0'], None))); c.drawPath(b, S(.03)); t = ret(-1.33, -.56, 1.33, -.46, .03); c.drawPath(t, F('#F3F5FF')); c.drawPath(t, S(.03)); c.drawPath(ret(-1.1, -.02, 1.1, .10), F('#FFD23F'))
    parede(Q, q, (.35, .34, .50), 1., d, (-1.5, 1.5, -.7, .6))
# ---- the living room
def scissors(c, h, q):
    a = 16 + 14 * math.sin(q * .9); c.save(); c.translate(float(h[0]), float(h[1])); c.rotate(-20)
    for s in (-1, 1): c.save(); c.rotate(s * a); [c.drawLine(0, 0, 0, -.62, S(w, k)) for w, k in ((.13, TR), (.07, '#DCE6FF'))]; r = el(0 + s * .10, .17, .11, .13); c.drawPath(r, S(.10)); c.drawPath(r, S(.055, '#FF3040')); c.restore()
    c.drawPath(el(0, 0, .04, .04), F(TR)); c.restore(); hand(c, h)
def tape(c, h, q): x, y = float(h[0]), float(h[1]); c.save(); c.translate(x, y - .06); r = el(0, 0, .22, .22); c.drawPath(r, S(.19)); c.drawPath(r, S(.12, '#FFD23F')); z = pol([(.16, .14), (.60, .30), (.57, .42), (.10, .26)]); c.drawPath(z, S(.04)); c.drawPath(z, F('#FFE69A')); c.restore(); hand(c, h)
def props1(c, s, q):
    if q < 626: 582 <= q and scissors(c, s.J['D'], q); 594 <= q and tape(c, s.J['E'], q)
@uma
def _l1a(): return [A_('moovo', [(573, (.62, -.25)), (618, (.62, -.25)), (628, (1.24, .05)), (738, (1.24, .05))], {573: dict(r=0, E=(-.40, .5), D=(.40, .5)), 580: dict(D=(.52, -.02)), 592: dict(E=(-.52, -.02)), 606: dict(cab=6), 624: dict(wE=1, wD=1, r=-50, inc=-10), 640: dict(wE=0, wD=0, E=(-.6, -.2), D=(.5, -.3), r=-20, inc=0), 654: dict(r=-85, E=(-.40, .6), D=(.40, .6))}, [(573, 'foco'), (594, 'feliz'), (626, 'furia'), (640, 'orgulho'), (657, 'foco')], 573, 738, U=.66, sem=3, frente=props1, liE=lambda q: edge(cov1(q), -.05), liD=lambda q: edge(cov1(q), .03))]
def cov1(q): return .06 + .94 * suav((q - 624) / 9.)
def nod(q0, n, per=22, amp=15, start=0.):
    """heads go back and forth"""
    return {q0 + int(per * i / 2): dict(fr=amp * (1 if i % 2 else -.7), cab=(5 if i % 2 else -4), ramp=9) for i in range(n)}
@uma
def _fam(q0, q1, on, n):
    return [A_('rose', (-1.62, -.05), {q0: dict(r=62, E=(-.44, .85), D=(.44, .85)), **nod(on + 3, n)}, [(q0, 'sorri'), (on, 'foco')], q0, q1, U=.60, sem=6), A_('bleu', (-1.10, -.70), {q0: dict(r=40, E=(-.44, .85), D=(.44, .85)), **nod(on + 7, n)}, [(q0, 'uau')], q0, q1, U=.42, sem=9)]
def L1(Q, q):
    tele(Q, q, cov1(q) if q >= 622 else 0., talk=1.); P = _l1a() + _fam(573, 738, 660, 7); pinta(Q, q, P); star(Q, q, edge(1., -.3), 632, 380)
    tag(Q, q, 583, 606, 'CISEAUX', (.95, -.3, 1.72), 60, -420, 116, '#1E8CFF') if q < 594 else tag(Q, q, 594, 618, 'ADHÉSIF', (.28, -.3, 1.72), -90, -420, 116, '#FF8A1F')
    big(Q, q, 660, 706, 'BOUGE LA TÊTE', 330, 118, '#FFD23F')
    if q >= 708: s = math.sin((q - 708) * .28); Q.pinta(lambda c: [(c.save(), c.translate(540 + 60 * s + k * 230, 330), c.scale(k, 1), c.drawPath(pol([(0, -34), (90, -34), (90, -84), (190, 0), (90, 84), (90, 34), (0, 34)]), S(26)), c.drawPath(pol([(0, -34), (90, -34), (90, -84), (190, 0), (90, 84), (90, 34), (0, 34)]), F('#FFD23F')), c.restore()) for k in (-1, 1)])
# ---- Pa: panic
def fly(Q, q, q0, P0, V, kind, cor):
    t = q - q0
    if not 0 <= t < 26: return
    P = tuple(P0[i] + V[i] * t / 26. for i in range(2)) + (P0[2] + V[2] * t / 26. - 2.2 * (t / 26.) ** 2 + 1.2 * t / 26.,)
    def d(c):
        c.save(); c.rotate(t * 14)
        if kind == 's': sock(c, 0, -.4, .9, cor)
        elif kind == 't': z = pol([(-.30, -.30), (-.10, -.34), (.10, -.34), (.30, -.30), (.46, -.02), (.28, .06), (.24, -.04), (.24, .36), (-.24, .36), (-.24, -.04), (-.28, .06), (-.46, -.02)]); c.drawPath(z, S(.07)); c.drawPath(z, F(cor))
        else: z = pol([(-.24, -.36), (.24, -.36), (.30, .40), (.05, .40), (0, -.05), (-.05, .40), (-.30, .40)]); c.drawPath(z, S(.07)); c.drawPath(z, F(cor))
        c.restore()
    parede(Q, q, P, .8, d, (-1., 1., -1., 1.))
@uma
def _pa():
    a = A_('orange', [(738, (1.35, .75)), (775, (1.35, .75)), (811, (-2.4, .2))], {738: dict(r=170, E=(-.40, .1), D=(.40, .1)), **{742 + 6 * i: dict(E=(-.40, .3 - .8 * (i % 2)), D=(.40, -.5 + .8 * (i % 2)), ramp=3) for i in range(5)}, 775: dict(r=-80, E=(-.6, -.5), D=(.6, -.5))}, [(738, 'medo'), (770, 'grita')], 738, 811, U=.66, sem=5, frente=lambda c, s, q: q >= 775 and hathead(c, s, q))
    b = A_('jaune2', [(738, (-2.6, -.3)), (750, (-2.6, -.3)), (800, (2.6, -.3)), (811, (2.9, -.3))], {738: dict(r=80, E=(-.6, -.5), D=(.6, -.5))}, 'grita', 738, 811, U=.62, sem=8)
    k = A_('violet', (.25, 1.35), {738: dict(r=180, E=(-.3, .1), D=(.3, .1)), **{744 + 7 * i: dict(E=(-.5, .3 - .7 * (i % 2)), D=(.5, -.4 + .7 * (i % 2)), ramp=3) for i in range(9)}}, 'medo', 738, 811, U=.64, sem=2)
    return [k, a, b]
def Pa(Q, q):
    pinta(Q, q, _pa()); R = np.random.RandomState(3); C = ('#FF3EA5', '#FFD23F', '#1EC8FF', '#3CC88A', '#FF8A1F', '#F3F5FF')
    for i in range(14): x = (1.6, .25)[i % 2]; fly(Q, q, 742 + 5 * i, (x, 1.2, 1.2), (R.uniform(-2.4, .8), R.uniform(-1.6, -.4), R.uniform(1.2, 2.2)), 'tp'[i % 2], C[i % 6])
    big(Q, q, 757, 786, 'PANIQUE !', 330, 176, '#FF5A4A'); tag(Q, q, 790, 811, 'OÙ SONT LES BAS ?!', (-.6, .4, 2.1), 160, -270, 96)
# ---- L2: everybody tries
@uma
def _l2(): return [A_('moovo', [(811, (1.24, .05)), (918, (1.24, .05))], {811: dict(r=-20, E=(-.45, .1), D=(.45, -.05)), 824: dict(wE=1, wD=1, r=-50, inc=-10), 834: dict(wE=0, wD=0, r=-85, inc=0, E=(-.4, .6), D=(.4, .6), ag=0), 840: dict(ag=.45, ramp=4), **nod(856, 3), 884: dict(fr=0, cab=0)}, [(811, 'foco'), (838, 'feliz'), (878, 'neutro')], 811, 918, U=.66, sem=3, liE=lambda q: edge(cov2(q), -.05), liD=lambda q: edge(cov2(q), .03), frente=lambda c, s, q: scissors(c, s.J['D'], q) if q < 823 else None)]
def cov2(q): return .06 + .94 * suav((q - 825) / 7.)
def L2(Q, q):
    tele(Q, q, cov2(q) if q >= 822 else 0., talk=1. if q < 878 else .15); pinta(Q, q, _l2() + _fam(811, 918, 853, 3)); star(Q, q, edge(1., -.3), 831, 320)
    for t, a, b, k in (('ON DÉCOUPE', 813, 826, '#1E8CFF'), ('ON COLLE', 826, 838, '#FF8A1F'), ('ON S’ASSOIT', 838, 853, '#FF3EA5'), ('ON BOUGE', 853, 876, '#FFD23F')): big(Q, q, a, b, t, 330, 132, k)
    grey(Q, .9 * suav((q - 878) / 5.)); big(Q, q, 880, 894, 'RIEN.', 330, 190, '#FFFFFF'); big(Q, q, 896, 918, 'TOUJOURS GRIS', 330, 116, '#C8CEDA')
# ---- Av: April fool
@uma
def _av(): return [A_('moovo', (1.05, .10), {918: dict(r=-40, E=(-.4, .7), D=(.4, .7)), 942: dict(r=0, E=(-.62, -.35), D=(.62, -.35), pula=.12, ramp=3), 952: dict(pula=0, E=(-.24, -.10), D=(.24, -.10), cab=6)}, [(918, 'duvida'), (942, 'susto'), (952, 'grita')], 918, 970, U=.70, sem=3)]
def Av(Q, q):
    tele(Q, q, 1., laugh=1. if q >= 940 else 0., talk=0.)
    if q >= 940: parede(Q, q, (.50, 2.24, 3.02), .86, lambda c: acc.calendar(c, q - 942 + PA.AVRIL), (-1.3, 1.3, -1.4, 1.3)); shake_lines(Q, q, (.50, 2.2, 3.0), 942, 14, .9, 1.7, '#FFF6D0')
    pinta(Q, q, _av()); q < 940 and big(Q, q, 926, 940, 'LA VÉRITÉ…', 330, 130, '#FFFFFF')
    for i in range(3):                                                      # paper fish rain
        t = q - 944 - 5 * i
        if t >= 0: parede(Q, q, (-1.2 + 1.0 * i, .2, 3.3 - .085 * t), .9, lambda c, i=i: acc.fish(c, 0, 0, .8, q + 9 * i), (-1., 1., -1., 1.))
# ---- So: years later
@uma
def _so(): return [A_('gris', (-.05, .28), {970: dict(r=0, E=(-.44, .55), D=(.44, .55), ag=.42), 988: dict(E=(-.60, -.05), cab=6), 1010: dict(D=(.62, -.10), E=(-.44, .5), cab=-6), 1034: dict(E=(-.60, -.10), D=(.60, -.10), cab=5), 1052: dict(cab=-5)}, [(970, 'feliz')], 970, 1068, U=.70, sem=4, fala=(970, 1062), frente=lambda c, s, q: glasses(c)), A_('bleu', (-.86, -.35), {970: dict(r=60), 1040: dict(E=(-.5, -.5), D=(.5, -.5), pula=.1), 1050: dict(pula=0)}, [(970, 'uau'), (1036, 'feliz')], 970, 1068, U=.44, sem=9), A_('rose', (.86, -.40), {970: dict(r=-60), 1044: dict(E=(-.5, -.5), D=(.5, -.5), pula=.1), 1054: dict(pula=0)}, [(970, 'uau'), (1038, 'feliz')], 970, 1068, U=.44, sem=12)]
def papa(c, q):
    """dad, head first in a drawer, socks flying"""
    c.save(); c.translate(0, 50); c.scale(.82, .82); b = ret(-230, 30, 60, 190, 12); c.drawPath(b, F('#C88A54')); c.drawPath(b, S(12)); d = ret(-250, 6 + 6 * math.sin(q * .8), 80, 66, 10); c.save(); c.translate(-60, -40); c.rotate(24 + 8 * math.sin(q * .7)); c.drawPath(ret(-70, -110, 70, 40, 40), F('#FF8A1F')); c.drawPath(ret(-70, -110, 70, 40, 40), S(12)); [(c.drawLine(x, -105, x + 26 * math.sin(q * .6 + x), -185, S(30)), c.drawLine(x, -105, x + 26 * math.sin(q * .6 + x), -185, S(16, '#8E4206'))) for x in (-34, 34)]; c.restore(); c.drawPath(d, F('#E0A468')); c.drawPath(d, S(12))
    for i in range(4): t = ((q + i * 7) % 28) / 28.; c.save(); c.translate(-40 + 330 * t * (1 if i % 2 else .8), -10 - 210 * math.sin(3.1 * t)); c.rotate(q * 9 + i * 80); c.scale(110, 110); sock(c, 0, -.4, .9, ('#D88A5E', '#FF3EA5', '#1EC8FF', '#FFD23F')[i]); c.restore()
    letra(c, 'PAPA', 240, 120, 74, '#FF3EA5', TR, .12); c.restore()
def So(Q, q): pinta(Q, q, _so()); cloud(Q, q, 1014, 1068, lambda c: papa(c, q), (0, .3, 2.05), 400, 430, 235); tag(Q, q, 973, 1010, 'DES ANNÉES APRÈS', (0, .3, 2.15), 60, -260, 100, '#1E8CFF')
# ---- Co: real colour at last
@uma
def _co(): return [A_('moovo', [(1068, (1.24, .05)), (1252, (1.24, .05))], {1068: dict(r=0, E=(-.44, .85), D=(.44, .85)), 1072: dict(E=(-.62, -.3), cab=6), 1100: dict(r=-60, E=(-.5, .3), D=(.5, .3)), 1104: dict(E=(-.68, -.5), D=(.68, -.5), pula=.14, ramp=3), 1116: dict(pula=0), 1160: dict(r=0, E=(-.44, .8), D=(.22, -.10), cab=-6), 1181: dict(cab=6), 1196: dict(r=170, E=(-.62, -.35), D=(.62, -.35), pula=.1, ramp=3), 1206: dict(pula=0), 1217: dict(r=-30, E=(-.40, .6), D=(.22, -.05), cab=-6), 1236: dict(r=0, E=(-.68, -.5), D=(.68, -.5), pula=.1), 1246: dict(pula=0)}, [(1068, 'esperto'), (1104, 'uau'), (1160, 'duvida'), (1196, 'susto'), (1217, 'duvida'), (1236, 'feliz')], 1068, 1252, U=.68, sem=3)]
def Co(Q, q):
    tele(Q, q, 0., col=q >= 1104, white=.9 if 1102 <= q < 1106 else 0.)
    if q >= 1172: cal2(Q, q)
    pinta(Q, q, _co()); star(Q, q, (X, FY, CZ), 1104, 460); tag(Q, q, 1138, 1168, '1970', (X, FY, CZ + .55), 260, -260, 170, '#9B6BFF')
    if 1104 <= q < 1138: colour_title(Q, q, 1106, 1138, 'EN COULEUR !')
    big(Q, q, 1214, 1234, 'ENCORE ?!', 300, 150, '#FF5A4A'); q >= 1236 and Q.pinta(lambda c: (c.save(), c.translate(400, 380), c.scale(230, 230), stamp(c, 0, 0, 'VRAI !', q, 1236, 1.15, .42, .60, -9, '#1E9A5A'), c.restore()))
def cal2(Q, q):
    """the calendar page: hidden date, then April 1st again"""
    if q < 1195: parede(Q, q, (.95, 2.10, 3.02), .86, lambda c: (c.drawPath(ret(-.78, -.90, .78, .92), F('#FFFFFF')), c.drawPath(ret(-.78, -.90, .78, .92), S(.03)), c.drawPath(ret(-.78, -.90, .78, -.48), F('#E8283A')), c.drawPath(ret(-.78, -.90, .78, -.48), S(.03)), word(c, '1970', 0, -.69, .34, '#FFFFFF', 1.35), word(c, '?', 0, .24 + .04 * math.sin(q * .5), 1.1, '#1B2547')), (-1.3, 1.3, -1.4, 1.3))
    else: parede(Q, q, (.95, 2.10, 3.02), .86, lambda c: acc.calendar(c, q - 1195 + PA.AVRIL), (-1.3, 1.3, -1.4, 1.3)); shake_lines(Q, q, (.95, 2.1, 3.0), 1195, 14, .9, 1.7, '#FFF6D0')
# ---- Sp: the spaghetti harvest
def phone(c, s, q): e = s.J['D']; x, y = float(e[0]), float(e[1]); c.save(); c.translate(x, y); c.rotate(-70); z = cur([(-.26, -.10), (-.16, -.14), (-.10, -.04), (.10, -.04), (.16, -.14), (.26, -.10), (.24, .06), (-.24, .06)], True, .5); c.drawPath(z, S(.07)); c.drawPath(z, F('#E8322E')); c.restore(); hand(c, e)
def strand(c, s, q):
    for k in ('E', 'D'): h = s.J[k]; [(c.drawPath(cur([(float(h[0]) + i * .035, float(h[1])), (float(h[0]) + i * .06, float(h[1]) + .3), (float(h[0]) + i * .04 + .03 * math.sin(q * .2 + i), float(h[1]) + .62)]), S(w, k_))) for w, k_ in ((.05, TR), (.026, '#FFE27A')) for i in (-2, -1, 0, 1, 2)]; hand(c, h)
@uma
def _sp():
    a = A_('rose', [(1252, (-.62, .55)), (1385, (-.62, .55))], {1252: dict(r=-20, E=(-.60, -.62), D=(.44, .6)), 1275: dict(E=(-.5, -.35)), 1290: dict(E=(-.60, -.62)), 1312: dict(r=0, E=(-.62, -.40), D=(.62, -.40)), 1340: dict(cab=6, pula=.05), 1350: dict(pula=0, cab=-6), 1372: dict(cab=6)}, [(1252, 'sorri'), (1330, 'orgulho')], 1252, 1385, U=.66, sem=5, frente=strand)
    b = A_('vert', (1.15, .75), {1252: dict(r=20, D=(.60, -.60), E=(-.44, .6)), 1280: dict(D=(.5, -.3)), 1300: dict(D=(.6, -.62)), 1340: dict(r=0, D=(.6, -.3), cab=6)}, 'feliz', 1252, 1385, U=.66, sem=7, frente=strand)
    h = A_('moovo', (.38, -.30), {1385: dict(r=0, D=(.42, .02), E=(-.44, .5)), 1396: dict(E=(-.62, -.10), cab=6), 1407: dict(r=30, E=(-.40, .5), cab=-4), 1420: dict(E=(-.62, -.35), r=10, cab=6)}, [(1385, 'uau'), (1407, 'esperto'), (1420, 'feliz')], 1385, 1438, U=.66, sem=3, fala=(1387, 1425), frente=phone)
    return [a, b], [h]
def Sp(Q, q):
    a, b = _sp(); pinta(Q, q, a if q < 1386 else b); tag(Q, q, 1256, 1290, 'PAS LES SEULS !', (-.6, .6, 2.2), 200, -290, 104); tag(Q, q, 1300, 1336, 'ANGLETERRE 1957', (1.2, .8, 2.3), -190, -270, 100, '#1E8CFF'); tag(Q, q, 1341, 1385, 'SPAGHETTIS', (-.12, .5, 1.42), 160, -620, 116, '#FF8A1F')
    bubble(Q, q, 1396, 1438, 'ÇA SE PLANTE ?', (.38, -.3, 2.05), 340, '#FF3EA5', 540, 96)
# ---- Fi: loops into the hook
@uma
def _fi(): return [A_('moovo', [(1438, (1.55, .05)), (1456, (1.55, .05)), (1478, (1.20, .10)), (1548, (1.20, .10)), (1561, (1.10, .10))], {1438: dict(r=-60, E=(-.44, .85), D=(.44, .85)), 1470: dict(r=-50, E=(-.5, .2)), 1488: dict(E=(-.60, -.40), r=-15, cab=5), 1512: dict(E=(-.52, .0), r=20, cab=-6), 1532: dict(r=10, cab=6), 1548: dict(wE=1, wD=1, r=-50, inc=-10, ag=.12, cab=0, ramp=6)}, [(1438, 'calmo'), (1484, 'uau'), (1512, 'duvida'), (1536, 'esperto'), (1548, 'furia')], 1438, 1561, U=.66, sem=3, liE=lambda q: edge(.34, -.05), liD=lambda q: edge(.34, .03), frente=lambda c, s, q: sockhand('E')(c, s, q) if 1470 <= q < 1546 else None)]
def Fi(Q, q):
    tele(Q, q, .34 * suav((q - 1545) / 5.) if q >= 1545 else 0., talk=1., extra=lambda c, W, H: savtv(c, W, H))
    if q >= 1512: parede(Q, q, (.95, 2.10, 2.95), .72, lambda c: acc.calendar(c, q - 1514 + PA.AVRIL) if q >= 1514 else None, (-1.3, 1.3, -1.4, 1.3))
    pinta(Q, q, _fi()); q < 1510 and tag(Q, q, 1458, 1490, 'UN EXPERT', (X - .15, FY, CZ + .60), 200, -330, 110, '#1E8CFF'); tag(Q, q, 1518, 1550, 'LA DATE !', (.95, 2.0, 3.45), -330, -250, 120)
def savtv(c, W, H): k = H / .45; c.save(); c.scale(k, k); [c.drawPath(el(sx * .075, -.07, .062, .062), S(.016)) for sx in (-1, 1)]; c.restore()
