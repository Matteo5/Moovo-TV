import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2d import *
import acc
from plano import MON, MS
HB, HF = acc.hair_back, acc.hair_front
def J_(K, C, q0, q1, **k): return A_('jour', (-.72, .55), K, C, q0, q1, U=.68, sem=6, tras=HB, frente=HF, **k)
def M_(K, C, q0, q1, sw=0, **k): k.setdefault('frente', lambda c, s, q: sw and acc.sweat(c, s, q, sw)); return A_('moovo', (.68, .55), K, C, q0, q1, U=.70, sem=3, **k)
def studio(Q, q, mode=0): acc.back_screen(Q, q, mode); acc.onair(Q, q, 0)
def head(c, q, mood='ok', shirt='#FFD23F'):
    """small drawing of the hero, for monitors and phones: head radius .5 at the origin"""
    b = cur([(-.66, 1.1), (-.52, .66), (0, .50), (.52, .66), (.66, 1.1)]); c.drawPath(b, F(shirt)); c.drawPath(b, S(.05)); h = el(0, 0, .5, .5); c.drawPath(h, F('#FFFFFF')); c.drawPath(h, S(.05))
    for sx in (-1, 1): w = (.13, .15) if mood == 'peur' else (.05, .07); e = el(sx * .17, 0, *w); c.drawPath(e, F('#FFFFFF' if mood == 'peur' else TR)); c.drawPath(e, S(.03)); mood == 'peur' and c.drawPath(el(sx * .17, 0, .04, .05), F(TR))
    m = el(0, .26, .09, .05 + .05 * abs(math.sin(q * .6))); c.drawPath(m, F('#8A1420')); c.drawPath(m, S(.03)); k = pol([(-.54, -.18), (-.48, -.44), (0, -.60), (.48, -.44), (.54, -.18)]); c.drawPath(k, F('#1C2D5E')); c.drawPath(k, S(.05))
def ask(Q, q, q0, q1, L, P, cor='#FF3EA5', t=84, y=350):
    """bubble on several lines"""
    if not q0 <= q < q1: return
    f = skia.Font(fonte(), t); w = max(f.measureText(l) for l in L) / 2 + 56; n = len(L); hh = n * t * .60 + 40; p = proj(q, P)[0]; k = salta(q - q0, 1., .3, .5); tx = min(max(float(p[0]) - 540, -w * .8), w * .8)
    def d(c): c.save(); c.translate(540, y); c.scale(k, k); b = ret(-w, -hh, w, hh, 56); z = pol([(tx * .7 - 50, hh - 20), (tx * .7 + 50, hh - 20), (tx, hh + 90)]); [c.drawPath(v, S(20)) for v in (z, b)]; [c.drawPath(v, F('#FFFFFF')) for v in (z, b)]; [letra(c, l, 0, (i - (n - 1) / 2) * t * 1.16, t, cor, TR, .08) for i, l in enumerate(L)]; c.restore()
    Q.pinta(d, alfa=min(1, (q1 - q) / 4))

# ---- A1
@uma
def _a1(): return [J_({0: dict(E=(-.44, .62), D=(.62, .05), r=12), 24: dict(cab=6, D=(.72, -.1)), 46: dict(cab=-6)}, 'fala', 0, 65, fala=(0, 60)), M_({0: dict(E=(-.40, .55), D=(.40, .55)), 20: dict(cab=6), 45: dict(E=(-.36, -.18), D=(.36, -.18), pula=.10, ramp=3), 55: dict(pula=0)}, [(0, 'confuso'), (45, 'susto')], 0, 65, sw=3)]
def A1(Q, q): studio(Q, q); pinta(Q, q, _a1()); big(Q, q, 45, 65, 'PAR ERREUR ?!', 330, 128, '#FFD23F')
# ---- Lo: London
def bigclock(c, q):
    c.drawPath(el(0, 0, .66, .66), F('#FFF6D8')); c.drawPath(el(0, 0, .66, .66), S(.07)); c.drawPath(el(0, 0, .66, .66), S(.035, '#FFD23F'))
    for i in range(12): a = math.radians(30 * i); c.drawLine(.54 * math.sin(a), -.54 * math.cos(a), .43 * math.sin(a), -.43 * math.cos(a), S(.045))
    for a, L, w in ((285 + q * .4, .28, .09), (60 + q * 5, .46, .06)): a = math.radians(a); c.drawLine(0, 0, L * math.sin(a), -L * math.cos(a), S(w))
    c.drawPath(el(0, 0, .06, .06), F('#E0202C'))
@uma
def _lo(): return [A_('moovo', [(65, (-.35, -.65)), (107, (.55, -.65))], {65: dict(r=65, E=(-.4, .4), D=(.4, .4))}, 'sorri', 65, 107, U=.60, sem=3, frente=acc.cv)]
def Lo(Q, q): parede(Q, q, (0, 2.42, 5.7), 1.05, lambda c: bigclock(c, q), (-.8, .8, -.8, .8)); pinta(Q, q, _lo()); big(Q, q, 66, 107, 'LONDRES 2006', 250, 140, '#FFFFFF')
# ---- H1: he waits for a job in IT
@uma
def _h1(): return [A_('moovo', (.55, .60), {107: dict(E=(-.22, .52), D=(.22, .52), r=-6), 124: dict(cab=6), 142: dict(cab=-6, ag=.06), 150: dict(ag=0), 166: dict(cab=6), 184: dict(r=10, cab=-5), 198: dict(cab=5)}, [(107, 'calmo'), (124, 'sorri'), (166, 'feliz')], 107, 211, U=.70, sem=3, frente=acc.cv)]
def pcidea(c, q):
    c.scale(1.05, 1.05); b = ret(-190, -130, 190, 90, 20); c.drawPath(b, F('#C8D4F0')); c.drawPath(b, S(14)); i = ret(-160, -102, 160, 62, 10); c.drawPath(i, F('#12142C')); c.drawPath(i, S(8)); [c.drawLine(-135, -76 + 30 * k, -135 + min(1, ((q - 174) - 4 * k) / 6.) * (200, 130, 240, 90)[k], -76 + 30 * k, S(11, TRAIL[k])) for k in range(4) if q > 174 + 4 * k]; z = pol([(-250, 150), (250, 150), (200, 96), (-200, 96)]); c.drawPath(z, F('#E8EDFF')); c.drawPath(z, S(14))
def H1(Q, q): pinta(Q, q, _h1()); tag(Q, q, 118, 160, 'IL ATTEND', (.55, .5, 2.12), -190, -300, 124); cloud(Q, q, 168, 211, lambda c: pcidea(c, q), (.55, .5, 2.1), 380, 380, 215)
# ---- H2: the journalist waits too
def gavel(c, q):
    a = -38 * max(0, math.sin((q - 288) * .28)); c.save(); c.translate(60, 60); c.rotate(a); [c.drawLine(0, 0, -210, -90, S(w, k)) for w, k in ((44, TR), (24, '#C88A54'))]; c.save(); c.translate(-215, -92); c.rotate(23); r = ret(-46, -92, 46, 92, 14); c.drawPath(r, F('#8A4A2A')); c.drawPath(r, S(14)); [c.drawPath(ret(-54, y - 12, 54, y + 12, 6), F('#FFD23F')) for y in (-60, 60)]; c.restore(); c.restore(); b = ret(-270, 92, -40, 132, 12); c.drawPath(b, F('#8A4A2A')); c.drawPath(b, S(12)); letra(c, 'PROCÈS', 165, 108, 76, '#7648D8', TR, .10)
def press_(c, s, q): tie(c, '#1E8CFF'); b = ret(-.34, .80, -.02, .98, .03); c.drawPath(b, S(.04)); c.drawPath(b, F('#FFFFFF')); word(c, 'PRESSE', -.18, .89, .10, '#E0202C', .26)
@uma
def _h2(): return [A_('expert', (.02, .45), {211: dict(r=10, E=(-.44, .9), D=(.44, .9)), 232: dict(E=(-.40, .5), D=(.20, -.12), cab=5), 256: dict(D=(.44, .9), cab=-5), 268: dict(D=(.60, -.35), E=(-.5, .4), cab=0), 300: dict(D=(.5, .1)), 316: dict(D=(.62, -.40), cab=6), 340: dict(cab=-6)}, [(211, 'calmo'), (256, 'orgulho'), (288, 'esperto')], 211, 361, U=.72, sem=5, frente=press_)]
def monitor(Q, q, fn): screen(Q, q, (MON[0], MON[1], 1.28), MS, fn)
def H2(Q, q):
    monitor(Q, q, lambda c, W, H: bars(c, W, H)); pinta(Q, q, _h2()); tag(Q, q, 230, 282, 'UN JOURNALISTE', (.02, .4, 2.22), 160, -260, 108, '#9B6BFF'); cloud(Q, q, 288, 316, lambda c: gavel(c, q), (.02, .4, 2.2), 380, 400, 215); big(Q, q, 318, 361, 'EN DIRECT !', 330, 150, '#FF5A4A')
# ---- Me: the same first name
def nametag(c, s, q):
    b = ret(-.40, .72, .40, 1.10, .04); c.drawPath(b, S(.05)); c.drawPath(b, F('#FFFFFF')); c.drawPath(ret(-.40, .72, .40, .85, .02), F('#E0202C')); word(c, 'PRÉNOM', 0, .785, .10, '#FFFFFF', .5); word(c, '? ? ?', 0, .975, .18, '#1B2547', .6)
@uma
def _me():
    k = lambda s: {361: dict(r=0, E=(-.44, .7), D=(.44, .7)), 382: dict(r=62 * s, E=(-.62, -.45), D=(.62, -.45), pula=.12, ramp=3), 391: dict(pula=0)}
    return [A_('moovo', (-.74, .4), k(1), [(361, 'neutro'), (382, 'uau')], 361, 399, U=.74, sem=3, frente=nametag), A_('expert', (.74, .4), k(-1), [(361, 'neutro'), (382, 'susto')], 361, 399, U=.74, sem=5, frente=nametag)]
def Me(Q, q): pinta(Q, q, _me()); big(Q, q, 361, 381, 'ET ILS ONT…', 330, 130, '#FFFFFF'); shake_lines(Q, q, (0, .3, 1.7), 382, 15, .9, 1.6, '#FFF6D0'); big(Q, q, 382, 399, 'LE MÊME PRÉNOM !', 330, 108, '#FFD23F')
# ---- Pr: five minutes to find the expert
@uma
def _pr():
    h = A_('moovo', (.92, .60), {399: dict(E=(-.22, .52), D=(.22, .52), r=-10), 418: dict(r=-40, cab=6), 476: dict(cab=-5), 508: dict(r=-20, E=(-.40, .5), D=(.40, .5), cab=9), 526: dict(D=(.44, -.92), E=(-.44, .6), pula=.10, cab=-4), 540: dict(pula=0), 552: dict(D=(.46, -.55), cab=6), 560: dict(D=(.12, .30), E=(-.5, .2), cab=-7), 570: dict(cab=7)}, [(399, 'calmo'), (418, 'uau'), (508, 'duvida'), (526, 'feliz')], 399, 583, U=.68, sem=3, frente=lambda c, s, q: acc.cv(c, s, q) if q < 506 else None)
    p = A_('prod', [(399, (-2.05, 1.6)), (404, (-2.05, 1.6)), (424, (-.75, .35)), (583, (-.75, .35))], {399: dict(r=30, E=(-.5, -.3), D=(.5, -.3)), 424: dict(r=0, E=(-.62, -.5), D=(.62, -.5), pula=.08), 434: dict(pula=0), 444: dict(D=(.52, -.62), E=(-.35, .3), cab=5), 470: dict(r=25, E=(-.17, .05), D=(.30, .05), inc=6), 498: dict(inc=0, cab=-6), 520: dict(r=40), 545: dict(D=(.72, -.10), E=(-.4, .5), cab=6), 572: dict(D=(.62, -.45), cab=-5)}, [(399, 'grita'), (444, 'medo'), (472, 'grita'), (508, 'foco'), (545, 'duvida'), (566, 'feliz')], 399, 583, U=.66, sem=7, frente=acc.headset, fala=(476, 503))
    return [p, h]
def Pr(Q, q):
    pinta(Q, q, _pr()); shake_lines(Q, q, (-.75, .2, 1.7), 417, 13, .7, 1.2, '#FFF6D0')
    if 444 <= q < 474:
        t = 300 - (q - 444); big(Q, q, 444, 474, '%d MIN %02d' % (t // 60, t % 60), 330, 170, '#FF5A4A' if q % 8 < 5 else '#FFFFFF')
    ask(Q, q, 477, 505, ['IL EST OÙ,', 'L’EXPERT ?'], (-.75, .35, 2.05), '#1E8CFF', 96); tag(Q, q, 532, 545, 'MOI !', (1.18, .5, 2.35), -260, -200, 150); ask(Q, q, 545, 560, ['C’EST BIEN VOUS ?'], (-.75, .35, 2.05), '#1E8CFF', 84, 320); ask(Q, q, 560, 583, ['OUI !'], (.92, .5, 2.1), '#FF8A1F', 150, 320)
# ---- Em: dragged away
@uma
def _em():
    x = lambda q: .75 - 1.7 * (q - 583) / 47.
    return [A_('prod', [(583, (-.35, .15)), (630, (-2.05, .15))], {583: dict(wD=1, E=(-.62, -.40), r=-62, inc=-10)}, [(583, 'foco')], 583, 630, U=.68, sem=7, frente=acc.headset, liD=lambda q: (x(q) - .56, .06, 1.34)), A_('moovo', [(583, (.75, .30)), (630, (-.95, .30))], {583: dict(wE=1, D=(.66, -.40), r=-40, inc=-14), 600: dict(cab=8), 614: dict(cab=-6)}, [(583, 'uau'), (607, 'feliz')], 583, 630, U=.70, sem=3, liE=lambda q: (x(q) - .52, .10, 1.32))]
def Em(Q, q):
    pinta(Q, q, _em()); t = q - 583; [parede(Q, q, (.95 + .28 * i + .02 * t * (i - .6), .1, 1.5 + .055 * t - .0022 * t * t + .1 * i), 1., lambda c, i=i: acc.paper(c, t + i * 9), (-.4, .4, -.4, .4)) for i in range(3)]; big(Q, q, 583, 607, 'C’EST PARTI !', 330, 144, '#FFD23F')
# ---- Mk: make-up, microphone, odd job interview
def bib(c, s, q):
    b = cur([(-.34, .52), (0, .60), (.34, .52), (.42, 1.02), (0, 1.16), (-.42, 1.02)], True, .6); c.drawPath(b, F('#FFFFFF')); c.drawPath(b, S(.04)); q >= 634 and [c.drawPath(el(sx * .27, .14, .12, .09), F('#FF7AB0', .75)) for sx in (-1, 1)]
    if q >= 650: k = salta(q - 650, 1., .3, .5); c.save(); c.translate(.16, .72); c.scale(k, k); [c.drawPath(el(0, 0, .07, .09), z) for z in (S(.05), F('#1B2547'))]; c.drawLine(0, .09, .06, .42, S(.03, '#1B2547')); c.restore()
def puff(c, s, q): e = s.J['D']; x, y = float(e[0]), float(e[1]); p = el(x + .05, y - .10, .15, .13); c.drawPath(p, F('#FFC0DC')); c.drawPath(p, S(.04)); hand(c, e)
@uma
def _mk(): return [A_('moovo', (.0, .55), {630: dict(r=0, E=(-.40, .55), D=(.40, .55), ag=.26), 634: dict(cab=9, ramp=3), 641: dict(cab=-6), 650: dict(cab=5), 677: dict(cab=0), 690: dict(E=(-.40, .5), D=(.20, -.08), cab=8), 712: dict(cab=-6)}, [(630, 'confuso'), (636, 'cansado'), (650, 'uau'), (677, 'duvida'), (712, 'feliz')], 630, 738, U=.72, sem=3, frente=bib, fala=(700, 734)), A_('rose', [(630, (-.98, .30)), (672, (-.98, .30)), (690, (-1.7, .5)), (738, (-1.7, .5))], {630: dict(r=45, D=(.60, -.20), E=(-.4, .5)), **{633 + 5 * i: dict(D=(.72 if i % 2 else .56, -.10 - .1 * (i % 2)), ramp=3) for i in range(7)}, 674: dict(r=20, D=(.42, .5))}, 'sorri', 630, 738, U=.66, sem=5, frente=puff), A_('prod', [(630, (2.2, .4)), (642, (1.0, .30)), (672, (1.0, .30)), (690, (1.75, .5)), (738, (1.75, .5))], {630: dict(r=-60), 644: dict(r=-45, D=(.4, .6), E=(-.70, .22)), 656: dict(E=(-.4, .6)), 674: dict(r=-20)}, [(630, 'foco'), (660, 'feliz')], 630, 738, U=.66, sem=7, frente=acc.headset)]
def Mk(Q, q):
    pinta(Q, q, _mk())
    for i in range(6):
        t = q - 634 - 5 * i
        if 0 <= t < 16: R = np.random.RandomState(i); p, z, f = proj(q, (-.25 + R.uniform(-.2, .3), .3, 1.75 + R.uniform(-.2, .2))); e = f / z * (.10 + .025 * t); Q.pinta(lambda c: [c.drawPath(el(float(p[0]) + e * a, float(p[1]) + e * b - 2 * t, e * .7, e * .6), F('#FFE4F0', .75 * (1 - t / 16.))) for a, b in ((-.5, 0), (.5, .1), (0, -.45))])
    big(Q, q, 632, 647, 'MAQUILLAGE', 330, 124, '#FF7AC8'); big(Q, q, 648, 676, 'MICRO', 330, 170, '#FFD23F'); ask(Q, q, 690, 738, ['DRÔLE', 'D’ENTRETIEN !'], (.0, .5, 2.0), '#FF8A1F', 96)
# ---- S1: presented under the wrong name
def scr(Q, q, a, b, cb='#FFD23F'):
    """what the wall screen says"""
    def d(c):
        c.save(); c.clipPath(ret(-1.17, -.545, 1.17, .545)); c.drawPath(ret(-1.2, -.6, 1.2, .6), F('#1E50D8', 1, gl((-1, 0), (1, 0), ['#1E50D8', '#6A3AE0'], None))); word(c, a, 0, -.20, .25, '#FFFFFF', 2.0); word(c, b, 0, .18, .34, cb, 2.0); c.restore()
    parede(Q, q, (0, 2.22, 2.55), 1., d, (-1.25, 1.25, -.65, .65)); acc.onair(Q, q, 0)
@uma
def _s1(): return [J_({738: dict(E=(-.44, .62), D=(.62, .05), r=0), 760: dict(D=(.80, -.05), cab=5, r=15), 786: dict(D=(.86, -.18), cab=-5)}, 'sorri', 738, 811, fala=(740, 806)), M_({738: dict(E=(-.40, .55), D=(.40, .55)), 760: dict(cab=5), 790: dict(cab=9, E=(-.40, .55), D=(.22, -.10))}, [(738, 'feliz'), (786, 'confuso')], 738, 811)]
def S1(Q, q): scr(Q, q, 'NOTRE INVITÉ', 'L’EXPERT', '#FFD23F'); pinta(Q, q, _s1()); tag(Q, q, 787, 811, 'MAUVAIS NOM !', (0, 2.1, 2.75), 120, -190, 116)
# ---- S2: his face falls
@uma
def _s2(): return [J_({811: dict(E=(-.44, .62), D=(.62, .05), r=12)}, 'sorri', 811, 916, fala=(811, 850)), M_({811: dict(E=(-.40, .55), D=(.40, .55), r=0), 820: dict(cab=0, ag=.0), 832: dict(cab=7, E=(-.34, -.16), D=(.34, -.16), ramp=3), 853: dict(E=(-.40, .55), D=(.40, .55), r=-20), 866: dict(r=22, cab=-6), 880: dict(r=-22, cab=6), 894: dict(r=0, cab=0, E=(-.17, .05), D=(.17, .05))}, [(811, 'feliz'), (818, 'neutro'), (825, 'confuso'), (833, 'susto'), (853, 'medo'), (872, 'grita'), (884, 'medo')], 811, 916, sw=3)]
def S2(Q, q):
    scr(Q, q, 'NOTRE INVITÉ', 'L’EXPERT'); pinta(Q, q, _s2()); star(Q, q, (.68, .3, 1.7), 833, 460); big(Q, q, 855, 872, 'OH NON…', 300, 170, '#FFFFFF'); big(Q, q, 874, 916, 'EN DIRECT !', 300, 156, '#FF5A4A')
# ---- S3: the best question ever
@uma
def _s3(): return [J_({916: dict(E=(-.44, .62), D=(.72, .0), r=18), 930: dict(cab=6), 952: dict(D=(.50, .5), cab=-4)}, 'fala', 916, 1026, fala=(916, 948)), M_({916: dict(E=(-.40, .55), D=(.40, .55), r=-20), 952: dict(r=0, E=(-.34, -.16), D=(.34, -.16), pula=.08, ramp=3), 962: dict(pula=0, cab=8), 970: dict(cab=-8), 978: dict(cab=8), 990: dict(E=(-.72, -.40), D=(.72, -.40), pula=.10, ramp=3, cab=0), 1002: dict(pula=0, cab=6), 1014: dict(cab=-6)}, [(916, 'medo'), (952, 'susto'), (990, 'grita'), (1008, 'susto')], 916, 1026, sw=3, fala=(953, 1012))]
def S3(Q, q):
    scr(Q, q, 'LE VERDICT :', 'SURPRIS ?'); pinta(Q, q, _s3()); ask(Q, q, 917, 950, ['SURPRIS PAR', 'CE VERDICT ?'], (-.72, .5, 2.15), '#FF3EA5', 96); big(Q, q, 953, 988, 'OH OUI !', 215, 170, '#FFD23F'); big(Q, q, 990, 1026, 'TRÈS SURPRIS !', 215, 128, '#FF5A4A')
# ---- S4: confess? no
def escape(c, q):
    d = ret(130, -150, 270, 120, 10); c.drawPath(d, F('#C23A3A')); c.drawPath(d, S(14)); c.drawPath(el(150, -10, 10, 10), F('#FFD23F')); t = ((q - 1034) % 24) / 24.; c.save(); c.translate(-240 + 260 * t, -46 + 10 * abs(math.sin(q * .6))); c.scale(110, 110); head(c, q, 'peur'); c.restore(); a = math.sin(q * .9) * 40; x = -240 + 260 * t; [c.drawLine(x + s * 14, 66, x + s * a, 128, S(16)) for s in (-1, 1)]
@uma
def _s4(): return [J_({1026: dict(E=(-.44, .62), D=(.44, .62), r=12), 1110: dict(D=(.12, .02), E=(-.40, .55), cab=8, r=22), 1130: dict(cab=-6)}, [(1026, 'sorri'), (1108, 'uau')], 1026, 1152), M_({1026: dict(E=(-.40, .55), D=(.40, .55), r=10), 1040: dict(cab=6), 1071: dict(E=(-.40, .55), D=(.40, .55), r=0, cab=0, pula=.05), 1080: dict(pula=0), 1092: dict(cab=5), 1108: dict(E=(-.72, -.30), D=(.72, -.30), cab=0), 1118: dict(E=(-.55, .15), D=(.70, -.45), cab=6), 1130: dict(E=(-.72, -.40), D=(.50, .15), cab=-6), 1142: dict(E=(-.50, .10), D=(.70, -.42), cab=5)}, [(1026, 'medo'), (1071, 'neutro'), (1088, 'sorri'), (1108, 'esperto'), (1126, 'orgulho')], 1026, 1152, sw=2, fala=(1108, 1150))]
def S4(Q, q):
    acc.back_screen(Q, q, 1); acc.onair(Q, q, 0); pinta(Q, q, _s4()); cloud(Q, q, 1030, 1070, lambda c: escape(c, q), (.68, .5, 2.15), 370, 400, 215); big(Q, q, 1072, 1104, 'IL RESTE POLI', 330, 132, '#8DF0A0')
    if q >= 1108: i = min(2, (q - 1108) // 15); ask(Q, q, 1108 + 15 * i, 1108 + 15 * (i + 1), [('BLA BLA BLA', 'L’AVENIR !', 'INTERNET !')[i]], (.68, .5, 2.15), ('#9B6BFF', '#FF3EA5', '#FF8A1F')[i], 110, 330)
# ---- X1: the real one, watching
def feed(c, W, H, q):
    c.drawPath(ret(-W, -H, W, H), F('#1E50D8', 1, gl((-W, 0), (W, 0), ['#1E50D8', '#6A3AE0'], None))); k = H / .45; c.save(); c.scale(k, k); c.translate(.10, .02); c.scale(.42, .42); head(c, q, 'ok'); c.restore(); b = ret(-W, H * .62, W, H); c.drawPath(b, F('#E0202C')); word(c, 'NOTRE EXPERT', 0, H * .81, H * .26, '#FFFFFF', W * 1.7)
def cup(c, s, q):
    press_(c, s, q)
    if q < 1229: e = s.J['D']; x, y = float(e[0]), float(e[1]); h = el(x + .15, y, .08, .10); c.drawPath(h, S(.075)); c.drawPath(h, S(.035, '#FFD23F')); b = ret(x - .12, y - .15, x + .12, y + .15, .04); c.drawPath(b, F('#FFD23F')); c.drawPath(b, S(.036)); hand(c, e)
    elif q < 1246:
        t = q - 1229; [c.drawPath(el(.10 + (.10 + .07 * i % .5) * t * .16 + .02 * i, .24 + (i % 5 - 2) * .012 * t + .004 * t * t, .04, .04), F('#8A5A3A', 1 - t / 17.)) for i in range(14)]
@uma
def _x1(): return [A_('expert', (-.42, .35), {1152: dict(r=20, D=(.40, .1), E=(-.44, .8)), 1172: dict(D=(.22, .02), cab=-4), 1186: dict(D=(.42, .2), cab=4), 1200: dict(r=55, cab=0), 1214: dict(D=(.20, .05), inc=6), 1229: dict(E=(-.62, -.4), D=(.62, -.4), pula=.14, ramp=2, inc=-4), 1240: dict(pula=0, r=45, D=(.74, -.12), E=(-.5, .2), inc=8), 1250: dict(cab=7)}, [(1152, 'calmo'), (1200, 'duvida'), (1214, 'confuso'), (1229, 'grita'), (1242, 'furia')], 1152, 1260, U=.70, sem=5, frente=cup)]
def X1(Q, q):
    monitor(Q, q, lambda c, W, H: feed(c, W, H, q)); pinta(Q, q, _x1()); tag(Q, q, 1160, 1206, 'LE VRAI EXPERT', (-.42, .35, 2.18), 190, -250, 108, '#9B6BFF'); shake_lines(Q, q, (MON[0], .7, 1.8), 1227, 14, .7, 1.3, '#FFF6D0'); big(Q, q, 1229, 1260, 'C’EST QUI, LUI ?!', 330, 116, '#FF5A4A')
# ---- J1: he still takes the interview
@uma
def _j1(): return [A_('savant', (-.78, 1.25, .22), {1260: dict(E=(-.40, .5), D=(.40, .5)), 1300: dict(cab=5, D=(.45, .1)), 1324: dict(cab=-6), 1345: dict(E=(-.62, -.35), D=(.62, -.35)), 1356: dict(cab=7), 1364: dict(cab=-7)}, [(1260, 'neutro'), (1300, 'duvida'), (1345, 'triste')], 1260, 1372, U=.70, sem=8, frente=savant), A_('moovo', [(1260, (1.9, .10)), (1284, (.78, .10)), (1372, (.78, .10))], {1260: dict(r=-60, E=(-.22, .52), D=(.22, .52)), 1286: dict(r=-35, cab=5), 1306: dict(E=(-.70, .05), D=(.40, .55), cab=-5), 1330: dict(E=(-.60, -.30), D=(.60, -.30), cab=5), 1348: dict(E=(-.44, .92), D=(.44, .92), inc=6, cab=12, ag=.10, ramp=3, r=-10)}, [(1260, 'sorri'), (1290, 'feliz'), (1348, 'triste')], 1260, 1372, U=.70, sem=3, frente=lambda c, s, q: acc.cv(c, s, q) if q < 1304 else None)]
def J1(Q, q):
    pinta(Q, q, _j1()); big(Q, q, 1262, 1284, 'LE PLUS BEAU ?', 330, 124, '#FFFFFF'); tag(Q, q, 1290, 1344, 'IL Y VA QUAND MÊME', (.78, .1, 2.12), -190, -300, 88, '#1E8CFF')
    if q >= 1347: Q.pinta(lambda c: (c.save(), c.translate(540, 400), c.scale(270, 270), stamp(c, 0, 0, 'REFUSÉ', q, 1347, 1.35, .45, .60), c.restore()))
# ---- Vu: millions of views
def feedphone(c, q):
    c.save(); c.clipPath(ret(-.76, -1.32, .76, 1.32, .03)); c.drawPath(ret(-.8, -1.4, .8, 1.4), F('#1E50D8', 1, gl((0, -1.3), (0, 1.3), ['#6A3AE0', '#1E50D8'], None))); c.save(); c.translate(0, -.12); c.scale(.86, .86); head(c, q, 'peur'); c.restore()
    n = 10 ** (3 + 4.3 * suav((q - 1374) / 36.)); t = '{:,}'.format(int(n)).replace(',', ' ') if n < 3e6 else 'DES MILLIONS'; b = ret(-.70, -1.22, .70, -.88, .06); c.drawPath(b, F('#FFFFFF')); c.drawPath(b, S(.03)); word(c, t, 0, -1.10, .19, '#E0202C', 1.25); word(c, 'DE VUES', 0, -.95, .10, '#1B2547', 1.)
    for i in range(7): u = ((q * 1.3 + i * 9) % 60) / 60.; x, y = .52 + .10 * math.sin(q * .15 + i), 1.2 - 1.9 * u; c.save(); c.translate(x, y); c.scale(.11, .11); h = skia.Path(); h.moveTo(0, .9); h.cubicTo(-1.6, -.1, -.8, -1.2, 0, -.4); h.cubicTo(.8, -1.2, 1.6, -.1, 0, .9); c.drawPath(h, F('#FF3EA5', 1 - u)); c.restore()
    k = ret(-.70, 1.10, .70, 1.16, .02); c.drawPath(k, F('#FFFFFF', .4)); c.drawPath(ret(-.70, 1.10, -.70 + 1.4 * ((q - 1372) % 60) / 60., 1.16, .02), F('#FF3040')); c.restore()
@uma
def _vu(): return [A_('bleu', (-1.25, .15), {1372: dict(r=40, E=(-.4, .5), D=(.4, .5)), 1386: dict(E=(-.24, -.1), D=(.24, -.1), cab=6), 1419: dict(r=10, D=(.72, -.35), E=(-.3, .3), cab=-6), 1440: dict(cab=8)}, [(1372, 'uau'), (1396, 'feliz')], 1372, 1464, U=.62, sem=5), A_('rose', (1.25, .15), {1372: dict(r=-40, E=(-.4, .5), D=(.4, .5)), 1390: dict(E=(-.62, -.5), D=(.62, -.5), pula=.10), 1400: dict(pula=0), 1424: dict(E=(-.72, -.35), D=(.3, .3), cab=6), 1444: dict(cab=-8)}, [(1372, 'sorri'), (1390, 'feliz')], 1372, 1464, U=.62, sem=7)]
def Vu(Q, q): parede(Q, q, (0, 1.20, 1.64), 1., lambda c: feedphone(c, q), (-.9, .9, -1.45, 1.45)); pinta(Q, q, _vu()); big(Q, q, 1419, 1464, '20 ANS APRÈS', 215, 130, '#FFD23F')
# ---- H3: the moral
@uma
def _h3(): return [A_('moovo', (.55, .60), {1464: dict(E=(-.22, .52), D=(.22, .52), r=-6), 1481: dict(r=-45, pula=.08, ramp=3, cab=5), 1490: dict(pula=0), 1498: dict(E=(-.40, .5), D=(.44, -.85), cab=-5, r=-20), 1519: dict(D=(.24, -.08), cab=8, r=-10), 1530: dict(cab=-5)}, [(1464, 'calmo'), (1481, 'susto'), (1498, 'feliz'), (1519, 'duvida')], 1464, 1540, U=.70, sem=3, frente=lambda c, s, q: acc.cv(c, s, q) if q < 1496 else None)]
def H3(Q, q):
    pinta(Q, q, _h3())
    if 1481 <= q < 1510: ask(Q, q, 1481, 1510, ['HÉ, TOI !'], (-1.6, .5, 1.9), '#FF3EA5', 150, 330)
    big(Q, q, 1519, 1540, 'POURQUOI ?', 330, 158, '#FFD23F')
@uma
def _fz(): return [J_({1540: dict(E=(-.44, .62), D=(.44, .62), r=0)}, 'sorri', 1540, 1566), M_({1540: dict(E=(-.44, .62), D=(.44, .62), cab=6), 1554: dict(cab=0)}, [(1540, 'confuso'), (1552, 'neutro')], 1540, 1566)]
def Fz(Q, q): studio(Q, q); pinta(Q, q, _fz())
