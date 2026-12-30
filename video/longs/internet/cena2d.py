import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite2d import *
import acc, planoacc as PA
from plano import TV2, TS2
ORD = acc.ORD; HS = PA.HOUSES; SLP = PA.SL
KN = (TV2[0] + .455 * TS2, TV2[1] - .36 * TS2, TV2[2] + .70 * TS2); TVC = (TV2[0], TV2[1] - .35, TV2[2] + .55 * TS2)
def pressw(q0, q1=9999): return lambda q: (KN[0] + (.07 if not q0 <= q < q1 else 0.), KN[1] - .05, KN[2])
def helmet(c, cor='#FFD23F'): p = skia.Path(); p.moveTo(-.50, -.16); p.cubicTo(-.50, -.78, .50, -.78, .50, -.16); p.close(); c.drawPath(p, F(cor)); c.drawPath(p, S(.045)); b = ret(-.60, -.22, .60, -.10, .05); c.drawPath(b, F(cor)); c.drawPath(b, S(.045)); r = ret(-.07, -.64, .07, -.22, .05); c.drawPath(r, F('#FFFFFF')); c.drawPath(r, S(.03))
def wave(c, s, q, lvl=0.):
    """hand-held receiver with a dish antenna"""
    e = s.J['D']; x, y = float(e[0]), float(e[1]); c.save(); c.translate(x, y); c.drawLine(.05, -.10, .30, -.52, S(.075)); c.drawLine(.05, -.10, .30, -.52, S(.035, '#F3F5FF')); [(c.drawLine(.12 + i * .07 - .14, -.24 - i * .115 - .05, .12 + i * .07 + .14, -.24 - i * .115 + .08, S(.055)), c.drawLine(.12 + i * .07 - .14, -.24 - i * .115 - .05, .12 + i * .07 + .14, -.24 - i * .115 + .08, S(.022, '#FFD23F'))) for i in range(3)]
    r = ret(-.17, -.20, .17, .20, .04); c.drawPath(r, F('#F3F5FF')); c.drawPath(r, S(.036)); c.drawPath(ret(-.12, -.15, .12, .04, .02), F('#1B2547')); a = math.radians(-60 + 120 * lvl + 6 * math.sin(q * 1.3)); c.drawLine(0, .02, .13 * math.sin(a), .02 - .13 * math.cos(a), S(.022, '#FF3040')); [c.drawPath(el(-.08 + .08 * i, .12, .022, .022), F(('#3CC88A', '#FFD23F', '#FF3040')[i])) for i in range(3)]; c.restore(); hand(c, e)
def gear(cor='#FFD23F', dev=None): return lambda c, s, q: (helmet(c, cor), dev and wave(c, s, q, dev(q)))
def digi(Q, q, q0, q1, txt, y=330, cor='#FF4A3A', t=170):
    """big alarm-clock display"""
    if not q0 <= q < q1: return
    f = skia.Font(fonte(), t); w = f.measureText(txt) / 2 + 60; k = salta(q - q0, 1., .3, .4)
    def d(c): c.save(); c.translate(540, y); c.scale(k, k); b = ret(-w - 22, -t * .78, w + 22, t * .78, 40); c.drawPath(b, F('#7648D8')); c.drawPath(b, S(14)); i = ret(-w, -t * .62, w, t * .62, 24); c.drawPath(i, F('#12142C')); c.drawPath(i, S(8)); letra(c, txt, 0, 0, t, cor, '#12142C', .04); c.restore()
    Q.pinta(d)
def rain(Q, q, k=1.):
    def d(c):
        R = np.random.RandomState(5)
        for i in range(int(90 * k)): x, y, v, L = R.uniform(-100, 1200), R.uniform(0, 1920), R.uniform(46, 74), R.uniform(50, 120); yy = (y + v * q) % 2050 - 90; xx = (x - .22 * v * q) % 1300 - 110; c.drawLine(xx, yy, xx - .22 * L, yy + L, S(3 + 2 * (i % 2), '#BFE0FF', .42))
    Q.pinta(d)
def rings(Q, q, q0, P, n=4, gap=5, cor='#FFD23F', dur=22, r=.16):
    for i in range(n):
        t = q - q0 - gap * i
        if 0 <= t < dur: p, z, f = proj(q, P); e = f / z * (.15 + t * r); a = 1 - t / dur; Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), e, e * .78), S(24, TR, a * .7)), c.drawPath(el(float(p[0]), float(p[1]), e, e * .78), S(13, (cor, '#FF3EA5')[i % 2], a))))
def flash(Q, q, q0, n=6, a=.9): q0 <= q < q0 + n and Q.pinta(lambda c: c.drawPath(ret(0, 0, 1080, 1920), F('#FFFFFF', a * (1 - (q - q0) / n))))
def set_(Q, q, on, face=None, white=0.):
    def f(c, W, H):
        if on: bars(c, W, H); white and c.drawPath(ret(-W, -H, W, H), F('#FFFFFF', white))
        else: c.drawPath(ret(-W, -H, W, H), F('#2A3354')); c.drawPath(pol([(-W * .8, -H), (-W * .3, -H), (-W * .9, H), (-W * 1.4, H)]), F('#FFFFFF', .10))
        face and face(c, W, H)
    screen(Q, q, TV2, TS2, f)

def crowd(q0, q1, up, c0='neutro', c1='grita'):
    H_ = [('violet', -1.55, 1.05, 6), ('bleu', 1.62, 1.15, 5), ('rose', .78, .75, 7), ('orange', -.72, .55, 9)]
    return [A_(n, (x, y), {q0: dict(r=-14 * np.sign(x), E=(-.42, .6), D=(.40, -.30)), up + i: dict(E=(-.62, -.55), D=(.62, -.55), pula=.13, ramp=3), up + 9 + i: dict(pula=0), up + 18 + i: dict(cab=8), up + 27 + i: dict(cab=-8)}, [(q0, c0), (up + i, c1)], q0, q1, U=.58, sem=s) for i, (n, x, y, s) in enumerate(H_)]
def village(Q, q, off): acc.windows(Q, q, off)

# ---- V1
@uma
def _v1(): return crowd(0, 87, 43, 'sorri', 'susto')
def V1(Q, q): village(Q, q, lambda j: 43 + 3 * ORD.index(j)); pinta(Q, q, _v1()); big(Q, q, 45, 70, 'COUPÉ !', 330, 180, '#FF5A4A'); big(Q, q, 72, 87, 'MAIS COMMENT ?!', 330, 112, '#FFFFFF')
# ---- V2
@uma
def _v2(): return crowd(87, 231, 206, 'feliz', 'furia')
def V2(Q, q):
    village(Q, q, lambda j: 204 + 2 * ORD.index(j)); pinta(Q, q, _v2()); tag(Q, q, 97, 138, 'PAYS DE GALLES', (.15, 4.4, 3.2), 60, -260, 104, '#1E8CFF'); big(Q, q, 144, 176, 'CHAQUE MATIN', 330, 124, '#FFFFFF'); digi(Q, q, 178, 204, '7 H 00'); big(Q, q, 206, 231, 'PLUS RIEN !', 330, 160, '#FF5A4A')
# ---- Te: everything tests fine
def _t(n, P, K, C, q0, q1, dev=None, **k): return A_(n, P, K, C, q0, q1, U=.64, frente=gear(dev=dev), **k)
@uma
def _te():
    a = _t('tech', [(231, (2.4, .30)), (247, (1.62, .30)), (326, (1.62, .30)), (348, (3.6, .20))], {231: dict(r=-70, D=(.5, -.05), E=(-.4, .5)), 250: dict(r=-30, D=(.60, -.35)), 270: dict(cab=6), 298: dict(r=0, D=(.45, .10), E=(-.62, -.45), pula=.08), 306: dict(pula=0, cab=-5), 326: dict(r=80, E=(-.4, .5))}, [(231, 'foco'), (282, 'duvida'), (298, 'feliz')], 231, 348, lambda q: .15, sem=4)
    b = _t('tech2', [(231, (-.8, -.55)), (250, (.10, -.55)), (328, (.10, -.55)), (348, (2.4, -.55))], {231: dict(r=60, D=(.4, .5), E=(-.4, .5)), 252: dict(r=20, D=(.62, -.5)), 264: dict(D=(.62, -.2)), 276: dict(D=(.62, -.5)), 300: dict(r=0, D=(.66, -.10), E=(-.66, -.10), cab=6), 312: dict(cab=-6), 328: dict(r=80)}, [(231, 'foco'), (298, 'orgulho')], 231, 348, sem=9)
    return [b, a]
def Te(Q, q):
    parede(Q, q, (-.85, 1.62, 3.12), .92, lambda c: acc.clock(c, 40), (-1.2, 1.2, -1.2, 1.2)); [wifi(Q, q, P, True, .9) for P in ((-3.0, 3., 2.3), (1.9, 3., 2.35), (.55, 4.4, 2.6))]; pinta(Q, q, _te())
    def chk(c, k):
        for i, (t, q0) in enumerate((('CÂBLE', 257), ('BOÎTIER', 264), ('RÉSEAU', 271))):
            if q >= q0: c.save(); c.translate(540, 235 + 118 * i); z = salta(q - q0, 1., .3, .4); c.scale(z, z); b = ret(-300, -50, 300, 50, 22); c.drawPath(b, F('#FFFFFF')); c.drawPath(b, S(12)); letra(c, t, -70, 0, 70, '#1B2547', '#FFFFFF', .02); m = [(170, 0), (200, 26), (256, -30)]; [(c.drawLine(*m[0], *m[1], S(w, k_)), c.drawLine(*m[1], *m[2], S(w, k_))) for w, k_ in ((34, TR), (20, '#2FC46E'))]; c.restore()
    onscreen(Q, q, 257, 298, chk); big(Q, q, 300, 327, 'TOUT MARCHE !', 330, 130, '#8DF0A0'); q >= 328 and bubble(Q, q, 328, 348, 'BONNE JOURNÉE !', (1.0, .2, 2.05), 330, '#FF8A1F', 540, 88)
# ---- Re
@uma
def _re(): return [A_('violet', (-1.55, .35), {348: dict(r=20), 391: dict(E=(-.62, -.5), D=(.62, -.5), pula=.14, ramp=3), 400: dict(pula=0)}, [(348, 'cansado'), (371, 'susto'), (391, 'furia')], 348, 412, U=.60, sem=8), A_('rose', (-.10, .30), {348: dict(r=-20), 393: dict(E=(-.24, -.10), D=(.24, -.10), pula=.14, ramp=3), 402: dict(pula=0)}, [(348, 'neutro'), (371, 'susto'), (391, 'grita')], 348, 412, U=.60, sem=11)]
def Re(Q, q):
    parede(Q, q, (-.85, 1.62, 3.12), .92, lambda c: acc.clock(c, q - 369 + PA.SEPT), (-1.2, 1.2, -1.2, 1.2)); [wifi(Q, q, P, q < 371, .9) for P in ((-3.0, 3., 2.3), (1.9, 3., 2.35), (.55, 4.4, 2.6))]
    pinta(Q, q, _re()); shake_lines(Q, q, (-.85, 1.5, 3.12), 369, 14, .8, 1.3, '#FFF6D0'); big(Q, q, 349, 368, 'LE LENDEMAIN', 300, 112, '#FFFFFF'); big(Q, q, 391, 412, 'REBELOTE !', 330, 160, '#FF5A4A')
# ---- Ca
def cab(c, s, q):
    helmet(c); [(c.drawPath(cur([(float(s.J['E'][0]), float(s.J['E'][1])), (0, .72 + .03 * math.sin(q * .5)), (float(s.J['D'][0]), float(s.J['D'][1]))]), S(w, k))) for w, k in ((.14, TR), (.085, '#1EC8FF'))]; hand(c, s.J['E']); hand(c, s.J['D'])
def shovel(c, s, q): helmet(c); e = s.J['D']; x, y = float(e[0]), float(e[1]); c.drawLine(x, y - .35, x, y + .55, S(.085)); c.drawLine(x, y - .35, x, y + .55, S(.045, '#C88A54')); z = pol([(x - .13, y + .5), (x + .13, y + .5), (x + .10, y + .80), (x, y + .90), (x - .10, y + .80)]); c.drawPath(z, S(.05)); c.drawPath(z, F('#C8D4F0')); hand(c, e)
@uma
def _ca():
    a = A_('tech', (-.72, -.20), {412: dict(r=10, E=(-.60, .15), D=(.60, .15)), **{420 + 9 * i: dict(E=(-.60, .3 - .35 * (i % 2)), D=(.60, -.05 + .35 * (i % 2)), inc=(-6 if i % 2 else 6)) for i in range(4)}, 461: dict(E=(-.45, .75), D=(.45, .75), inc=8, cab=12)}, [(412, 'foco'), (461, 'cansado')], 412, 480, U=.66, sem=4, frente=cab)
    b = A_('tech2', (.85, -.12), {412: dict(r=-15, D=(.5, .3), E=(-.35, .3)), **{418 + 10 * i: dict(D=(.5, -.1 + .45 * (i % 2)), E=(-.2, .1 + .4 * (i % 2)), inc=(10 if i % 2 else -4)) for i in range(4)}, 461: dict(D=(.52, .1), E=(-.5, .7), inc=0, cab=10)}, [(412, 'foco'), (461, 'triste')], 412, 480, U=.66, sem=9, frente=shovel); return [a, b]
def Ca(Q, q): pinta(Q, q, _ca()); tag(Q, q, 432, 460, 'CÂBLE NEUF', (.1, .1, .16), -190, -900, 116, '#1E8CFF'); big(Q, q, 461, 480, 'RIEN À FAIRE.', 330, 134, '#FFFFFF')
# ---- Eq
@uma
def _eq():
    k = lambda s: {523: dict(E=(-.62, .30), D=(.62, .30), r=0), 553: dict(D=(.52, -.62), pula=.10, cab=5 * s), 563: dict(pula=0), 569: dict(cab=-5 * s)}
    return [_t('tech2', [(523, (-.86, 1.2)), (560, (-.86, .45)), (576, (-.86, .45))], k(1), 'orgulho', 523, 576, sem=9), _t('violet', [(523, (.86, 1.2)), (560, (.86, .45)), (576, (.86, .45))], k(-1), 'foco', 523, 576, sem=6), _t('tech', [(523, (0, .7)), (560, (0, -.10)), (576, (0, -.10))], {523: dict(E=(-.44, .5), D=(.50, .0), r=0), 553: dict(D=(.52, -.45), pula=.12), 563: dict(pula=0)}, 'esperto', 523, 576, lambda q: .2, sem=4)]
def months(c):
    c.drawPath(ret(-1.02, -1.0, 1.02, 1.10, .05), F('#FFFFFF')); c.drawPath(ret(-1.02, -1.0, 1.02, 1.10, .05), S(.045)); h = ret(-1.02, -1.0, 1.02, -.62); c.drawPath(h, F('#E8283A')); c.drawPath(h, S(.045))
def Eq(Q, q):
    if q < 523:
        def d(c):
            months(c); word(c, 'EN PANNE', 0, -.81, .26, '#FFFFFF', 1.7)
            for i in range(18): x, y = -.80 + .32 * (i % 6), -.34 + .48 * (i // 6); r = ret(x - .13, y - .17, x + .13, y + .17, .03); c.drawPath(r, F('#E4E8F8')); word(c, str(i + 1), x, y, .17, '#5A6488', .2); q >= 480 + 1.5 * i and [c.drawLine(x - .13, y - s * .15, x + .13, y + s * .15, S(.05, '#E8283A')) for s in (-1, 1)]
        parede(Q, q, (0, 1.6, 1.95), 1., d, (-1.2, 1.2, -1.2, 1.3)); big(Q, q, 501, 523, '18 MOIS !', 330, 180, '#FFD23F')
    else: pinta(Q, q, _eq()); big(Q, q, 523, 552, 'ÉQUIPE SPÉCIALE', 330, 112, '#FFFFFF'); big(Q, q, 553, 576, 'LE TOUT POUR LE TOUT', 330, 90, '#FFD23F')
# ---- Pl / At / Bo : the rain walk
@uma
def _pl():
    w = lambda x0, y, q1=690: [(576, (x0 - 1.5, y)), (q1, (x0, y)), (705, (x0, y))]
    return [_t('tech2', w(-1.05, .75), {576: dict(r=62, E=(-.4, .5), D=(.4, .5))}, 'cansado', 576, 705, sem=9), _t('violet', w(.98, .85), {576: dict(r=62), 690: dict(r=-20)}, 'neutro', 576, 705, sem=6), _t('tech', w(.05, .10), {576: dict(r=55, D=(.62, .0), E=(-.4, .5)), 640: dict(D=(.62, -.40)), 662: dict(D=(.66, -.15)), 684: dict(D=(.60, -.50), E=(-.46, -.02), r=15, cab=8)}, [(576, 'foco'), (684, 'duvida')], 576, 705, lambda q: .1 + .1 * math.sin(q * .1), sem=4)]
def Pl(Q, q):
    village(Q, q, lambda j: 9999); pinta(Q, q, _pl()); rain(Q, q); digi(Q, q, 576, 606, '6 H 00', cor='#8DF0FF'); tag(Q, q, 666, 705, 'IL ÉCOUTE LES ONDES', (.35, 0, 1.90), 90, -330, 84, '#1E8CFF')
@uma
def _at():
    a = _t('tech2', (-.80, .75), {705: dict(r=20, E=(-.4, .5), D=(.4, .5)), 736: dict(cab=9), 760: dict(E=(-.62, -.1), D=(.62, -.1)), 781: dict(cab=-9, E=(-.4, .5), D=(.4, .5))}, [(705, 'neutro'), (736, 'cansado')], 705, 795, sem=9)
    b = _t('violet', (.92, .80), {705: dict(r=-20, E=(-.4, .5), D=(.4, .5)), 742: dict(E=(-.40, .5), D=(.22, -.10), cab=-8), 781: dict(cab=9)}, [(705, 'neutro'), (742, 'cansado')], 705, 795, sem=6)
    c = _t('tech', (.02, .10), {705: dict(r=0, D=(.48, .05), E=(-.44, .5)), 736: dict(cab=-6), 770: dict(E=(-.44, .3)), 787: dict(cab=6)}, [(705, 'foco'), (736, 'triste'), (770, 'duvida')], 705, 795, lambda q: .05, sem=4); return [a, b, c]
def At(Q, q):
    village(Q, q, lambda j: 9999); pinta(Q, q, _at()); rain(Q, q); digi(Q, q, 705, 736, '6 H 30', cor='#8DF0FF'); digi(Q, q, 740, 781, '6 H 59', cor='#FFD23F')
    for a, b, t in ((736, 740, 'RIEN.'), (781, 795, 'TOUJOURS RIEN.')): big(Q, q, a, b + (0 if a > 740 else 0), t, 330, 150, '#FFFFFF')
@uma
def _bo():
    J = {823: dict(E=(-.62, -.55), D=(.62, -.55), pula=.18, ramp=2), 833: dict(pula=0), 865: dict(pula=.10), 873: dict(pula=0)}
    return [_t('tech2', (-1.12, .85), {795: dict(r=20), **J}, [(795, 'cansado'), (823, 'susto'), (888, 'feliz')], 795, 915, sem=9), _t('violet', (1.12, .90), {795: dict(r=-20), **J}, [(795, 'cansado'), (823, 'grita'), (888, 'uau')], 795, 915, sem=6), _t('tech', (.02, .10), {795: dict(r=0, D=(.48, .05), E=(-.44, .5)), 823: dict(D=(.52, -.20), E=(-.62, -.5), pula=.16, ramp=2), 834: dict(pula=0, inc=-8), 855: dict(inc=0), 888: dict(E=(-.60, .30), D=(.60, .10), cab=6), 902: dict(cab=-6)}, [(795, 'duvida'), (823, 'susto'), (850, 'uau')], 795, 915, lambda q: .05 if q < 823 else .5 + .5 * math.sin(q * 1.9), sem=4)]
def Bo(Q, q):
    village(Q, q, lambda j: 823 + ORD.index(j)); rings(Q, q, 823, (.3, 2.5, 1.9), 6, 6, dur=26, r=.13); pinta(Q, q, _bo()); rain(Q, q, .8); digi(Q, q, 795, 822, '7 H 00'); flash(Q, q, 823, 7); shake_lines(Q, q, (.25, .1, 1.7), 823, 16, .7, 1.4, '#FFF6D0'); big(Q, q, 823, 841, 'BOUM !', 330, 230, '#FFD23F')
    def scope(c, k):                                                        # what the screen shows
        c.save(); c.translate(540, 340); c.scale(k, k); b = ret(-440, -170, 440, 170, 34); c.drawPath(b, F('#F3F5FF')); c.drawPath(b, S(16)); i = ret(-404, -136, 404, 136, 18); c.drawPath(i, F('#12142C')); c.save(); c.clipPath(i, doAntiAlias=True); [c.drawLine(x, -140, x, 140, S(3, '#3A4A8A')) for x in range(-400, 401, 80)]; [c.drawLine(-404, y, 404, y, S(3, '#3A4A8A')) for y in (-70, 0, 70)]
        R = np.random.RandomState(q // 2); pts = [(x, (118 if 852 <= q < 915 else 80) * R.uniform(-1, 1) * (1 - abs(x) / 520)) for x in range(-404, 405, 26)]; [c.drawPath(cur(pts, False, .3), S(w, k_)) for w, k_ in ((22, '#5A1030'), (10, '#FF4A6A'))]; c.restore(); c.drawPath(i, S(8)); c.restore()
    onscreen(Q, q, 841, 886, scope); q >= 888 and tag(Q, q, 888, 915, 'PARASITE ÉLECTRIQUE', (.3, 0, 1.75), 40, -330, 84)
# ---- Su: house to house
@uma
def _su():
    w = lambda d, y: [(915, (-3.1 - d, y)), (956, (.6 - d, y)), (972, (2.02 - .62 * d, y)), (990, (2.02 - .62 * d, y))]
    return [_t('violet', w(1.7, .85), {915: dict(r=70), 974: dict(r=60)}, 'foco', 915, 990, sem=6), _t('tech2', w(.95, .55), {915: dict(r=70), 974: dict(r=60)}, 'uau', 915, 990, sem=9), _t('tech', w(0, .30), {915: dict(r=62, D=(.66, .0), E=(-.4, .5), inc=8), 974: dict(r=50, D=(.66, -.25), inc=0)}, [(915, 'foco'), (974, 'uau')], 915, 990, lambda q: suav((q - 915) / 55.) * .9 + .1, sem=4)]
def Su(Q, q):
    pinta(Q, q, _su()); D_ = (2.70, 1.40, 1.15); rings(Q, q, 921, (2.7, 1.3, 1.4), 9, 7, dur=24, r=.05); tag(Q, q, 919, 942, 'LE SIGNAL !', (.9, .8, 1.75), -60, -420, 124, '#FF8A1F') if q < 942 else tag(Q, q, 971, 990, 'C’EST LÀ !', D_, -170, -560, 140)
    if 942 <= q < 970:                                                      # houses struck off one by one
        for i, x in enumerate((-2.4, -.6, 1.0)):
            q >= 943 + 6 * i and parede(Q, q, (x, 1.36, 1.55), salta(q - 943 - 6 * i, 1., .3, .4), lambda c: [c.drawLine(-.42, -s * .42, .42, s * .42, S(w, k)) for w, k in ((.24, TR), (.15, '#FF3040')) for s in (-1, 1)], (-.6, .6, -.6, .6))
# ---- Po: the culprit
def tface(c, W, H):
    k = H / .45; c.save(); c.scale(k, k); [(c.drawPath(el(sx * .15, -.05, .095, .115), F('#FFFFFF')), c.drawPath(el(sx * .15, -.05, .095, .115), S(.022)), c.drawPath(el(sx * .15 + .02, -.01, .042, .050), F(TR)), c.drawLine(sx * .06, -.23, sx * .24, -.17, S(.026))) for sx in (-1, 1)]; c.drawPath(cur([(-.10, .20), (-.03, .15), (.04, .15), (.11, .20)]), S(.028)); c.restore()
@uma
def _po(): return [_t('tech', [(990, (1.55, 1.75)), (1001, (.92, .40)), (1077, (.92, .40))], {990: dict(r=-60, D=(.60, .0), E=(-.4, .4)), 1005: dict(E=(-.62, -.5), D=(.60, -.3), pula=.14, ramp=3), 1015: dict(pula=0), 1036: dict(r=-45, E=(-.66, -.05), cab=6), 1056: dict(E=(-.62, -.35), D=(.5, .1), cab=-6)}, [(990, 'foco'), (1005, 'susto'), (1034, 'feliz')], 990, 1077, lambda q: 1., sem=4)]
def pricetag(c, q):
    c.save(); c.rotate(-8 + 5 * math.sin(q * .22)); c.drawLine(0, -.34, 0, -.62, S(.03)); b = pol([(-.52, -.12), (-.38, -.36), (.52, -.36), (.52, .22), (-.38, .22), (-.52, 0)]); c.drawPath(b, S(.05)); c.drawPath(b, F('#FFD23F')); c.drawPath(el(-.36, -.07, .05, .05), F(TR)); word(c, 'OCCASION', .10, -.06, .19, '#E0202C', .72); c.restore()
def Po(Q, q):
    set_(Q, q, False, tface if q >= 1012 else None)
    if q < 1005:
        def sh(c): b = ret(-.86, -.66, .86, .74, .10); c.drawPath(b, F('#0C1230')); c.drawPath(b, S(.03)); word(c, '?', 0, .04, .95 + .05 * math.sin(q * .3), '#FFD23F')
        parede(Q, q, (TV2[0], TV2[1] - .5, TV2[2] + .60), 1., sh, (-1., 1., -1.2, 1.))
    if q >= 1036: k = salta(q - 1036, 1., .3, .5); parede(Q, q, (TV2[0] - .22, TV2[1] - .52, .66), .78 * k, lambda c: pricetag(c, q), (-.7, .7, -.8, .4))
    pinta(Q, q, _po()); flash(Q, q, 1005, 5); shake_lines(Q, q, TVC, 1005, 14, .9, 1.6, '#FFF6D0'); big(Q, q, 1006, 1036, 'UNE VIEILLE TÉLÉ !', 330, 104, '#FFD23F'); big(Q, q, 1039, 1077, 'ACHETÉE D’OCCASION', 330, 96, '#FFFFFF')
# ---- De: what it does
@uma
def _de(): return [A_('moovo', (TV2[0] + 1.12, .72), {1077: dict(wE=1, r=-55, D=(.44, .8)), 1086: dict(inc=-8, ramp=2), 1096: dict(wE=0, E=(-.5, .45), inc=0, r=-20), 1114: dict(cab=6), 1138: dict(E=(-.46, -.02), D=(.5, .5), cab=9)}, [(1077, 'feliz'), (1120, 'calmo'), (1138, 'confuso')], 1077, 1160, U=.66, sem=3, liE=pressw(1086))]
def De(Q, q):
    set_(Q, q, q >= 1086, white=.9 if 1086 <= q < 1090 else .5 * (1 - (q - 1114) / 8) if 1114 <= q < 1122 else 0.); rings(Q, q, 1114, TVC, 7, 6, dur=26, r=.11); pinta(Q, q, _de()); star(Q, q, (KN[0], KN[1] - .1, KN[2]), 1086, 260, 6); big(Q, q, 1086, 1099, 'CLIC !', 330, 200, '#FFD23F'); big(Q, q, 1114, 1138, 'BZZZZT !', 330, 190, '#FF3EA5'); big(Q, q, 1140, 1160, 'INVISIBLE…', 330, 140, '#FFFFFF')
# ---- Br: the burst goes over the whole village (hook set, pink)
@uma
def _br(): return [A_('tech', (-1.55, 1.6), {1160: dict(r=20, E=(-.5, .4), D=(.5, .4)), 1178: dict(E=(-.24, -.12), D=(.24, -.12), pula=.12, ramp=3), 1188: dict(pula=0), 1212: dict(cab=9)}, [(1160, 'susto'), (1200, 'furia')], 1160, 1238, U=.60, sem=6, frente=lambda c, s, q: helmet(c)), A_('rose', (1.60, 1.8), {1160: dict(r=-20, E=(-.4, .6), D=(.4, .6)), 1185: dict(E=(-.6, -.5), D=(.6, -.5), pula=.12, ramp=3), 1195: dict(pula=0), 1214: dict(cab=9)}, [(1160, 'neutro'), (1185, 'grita')], 1160, 1238, U=.58, sem=8), A_('moovo', (.62, .16, .10), {1160: dict(r=-55, E=(-.44, .85), D=(.44, .85)), 1200: dict(cab=6), 1218: dict(cab=-6)}, 'feliz', 1160, 1238, U=.66, chao=.10, sem=3)]
def Br(Q, q):
    village(Q, q, lambda j: 1172 + 6 * ORD.index(j)); acc.show(Q, q, 1100); [rings(Q, q, q0, (PA.TVP[0], PA.TVP[1], PA.TVP[2] + 1.0), 4, 6, dur=26, r=.15) for q0 in (1160, 1190, 1214)]; pinta(Q, q, _br()); big(Q, q, 1170, 1196, 'TRÈS FORTE', 330, 150, '#FFD23F'); big(Q, q, 1198, 1238, 'TOUT EST BROUILLÉ', 330, 104, '#FF5A4A')
# ---- Ow: every single morning
def cap(c): p = cur([(-.46, -.18), (-.50, -.52), (-.10, -.74), (.40, -.60), (.72, -.30), (.80, -.05), (.70, -.02), (.52, -.26), (.44, -.18), (0, -.30)], True, .7); c.drawPath(p, F('#8DB4FF')); c.drawPath(p, S(.045)); e = el(.76, .02, .09, .09); c.drawPath(e, F('#FFFFFF')); c.drawPath(e, S(.04))
def mug(c, s, q): e = s.J['D']; x, y = float(e[0]), float(e[1]); h = el(x + .15, y, .08, .10); c.drawPath(h, S(.075)); c.drawPath(h, S(.035, '#FF3EA5')); b = ret(x - .12, y - .15, x + .12, y + .15, .04); c.drawPath(b, F('#FF3EA5')); c.drawPath(b, S(.036)); [c.drawPath(cur([(x - .04 + .08 * i, y - .20), (x - .08 + .08 * i + .03 * math.sin(q * .2), y - .30), (x - .02 + .08 * i, y - .42)]), S(.022, '#FFFFFF', .8)) for i in range(2)]; hand(c, e)
@uma
def _ow(): return [A_('moovo', [(1238, (1.9, .95)), (1262, (TV2[0] + 1.12, .72)), (1299, (TV2[0] + 1.12, .72))], {1238: dict(r=-60, D=(.44, .05), E=(-.4, .6)), 1264: dict(E=(-.62, -.55), cab=8), 1274: dict(wE=1, r=-50, cab=0), 1282: dict(inc=-9, ramp=2), 1290: dict(inc=0)}, [(1238, 'cansado'), (1264, 'calmo'), (1282, 'feliz')], 1238, 1299, U=.66, sem=3, liE=pressw(1282), frente=mug)]
def Ow(Q, q):
    set_(Q, q, q >= 1282, white=.9 if 1282 <= q < 1286 else 0.); pinta(Q, q, _ow()); star(Q, q, (KN[0], KN[1] - .1, KN[2]), 1282, 280, 6); rings(Q, q, 1284, TVC, 3, 5, dur=20)
    if 1247 <= q < 1279:                                                    # the days fly by
        i = min(4, int((q - 1247) / 6.4)); Q.pinta(lambda c: letra(c, ('LUNDI', 'MARDI', 'MERCREDI', 'JEUDI', 'VENDREDI')[i], 540, 330, 150, TRAIL[i % 5], TR, .12))
    digi(Q, q, 1279, 1299, '7 H 00')
# ---- Vs
@uma
def _vs(): return crowd(1299, 1333, 1311, 'sorri', 'furia')
def Vs(Q, q): village(Q, q, lambda j: 1309 + ORD.index(j)); pinta(Q, q, _vs()); shake_lines(Q, q, (0, 2., 2.), 1311, 16, 1.2, 2.2, '#FFF6D0'); big(Q, q, 1311, 1333, 'TOUT SAUTAIT !', 330, 128, '#FF5A4A')
# ---- Ho: shame
def blush(c, s, q):
    k = suav((q - 1352) / 14.) * (1 - suav((q - 1400) / 10.))
    if k > .02: [c.drawPath(el(sx * .27, .14, .13, .09), F('#FF3040', .75 * k)) for sx in (-1, 1)]
    if 1372 <= q < 1390: [c.drawPath(cur([(x, -.62 - .04 * math.sin(q * .4)), (x + .06, -.78), (x - .02, -.94)]), S(.05, '#FFFFFF', .85)) for x in (-.25, .05, .32)]
@uma
def _ho(): return [_t('tech', (-1.18, .15), {1333: dict(r=50, D=(.62, .0), E=(-.4, .5)), 1346: dict(D=(.72, .05), cab=6), 1358: dict(D=(.5, .3), cab=0), 1390: dict(E=(-.42, .10), D=(.42, .10)), 1412: dict(D=(.52, -.55), E=(-.4, .5), cab=6)}, [(1333, 'fala'), (1358, 'neutro'), (1390, 'duvida'), (1410, 'feliz')], 1333, 1430, sem=4, fala=(1335, 1356)), A_('moovo', (.98, .10), {1333: dict(r=-50, E=(-.44, .7), D=(.44, .7)), 1352: dict(r=0, E=(-.62, -.35), D=(.62, -.35), pula=.10, ramp=3), 1360: dict(pula=0), 1372: dict(E=(-.17, .02), D=(.17, .02), cab=8, inc=4, ag=.16), 1388: dict(E=(-.40, .5), D=(.46, -.55), r=-15, inc=0, ag=0, cab=0), 1410: dict(cab=6), 1420: dict(cab=-6)}, [(1333, 'feliz'), (1352, 'susto'), (1370, 'vergonha' if False else 'medo'), (1388, 'triste'), (1412, 'sorri')], 1333, 1430, U=.66, sem=3, fala=(1390, 1422), frente=blush)]
def chain(c, q):
    k = suav((q - 1405) / 7.)
    for s in (-1, 1):
        n = int(13 * k)
        for i in range(n): x, y = -.86 + 1.72 * i / 12, s * (-.52 + 1.04 * i / 12); e = el(x, y, .095, .055); c.save(); c.translate(x, y); c.rotate(s * 31); c.translate(-x, -y); c.drawPath(e, S(.085)); c.drawPath(e, S(.045, '#C8D4F0')); c.restore()
    if q >= 1411: z = salta(q - 1411, 1., .3, .5); c.scale(z, z); a = skia.Path(); a.addArc(skia.Rect.MakeLTRB(-.15, -.34, .15, .02), 180, 180); c.drawPath(a, S(.13)); c.drawPath(a, S(.07, '#C8D4F0')); b = ret(-.24, -.17, .24, .24, .05); c.drawPath(b, F('#FFD23F')); c.drawPath(b, S(.045)); c.drawPath(el(0, .0, .05, .05), F(TR)); c.drawLine(0, 0, 0, .12, S(.05))
def Ho(Q, q):
    set_(Q, q, False, tface); q >= 1405 and parede(Q, q, (TV2[0], TV2[1] - .46, TV2[2] + .52), 1., lambda c: chain(c, q), (-1.1, 1.1, -.8, .8)); pinta(Q, q, _ho()); star(Q, q, (TV2[0], .4, 1.1), 1411, 360)
    bubble(Q, q, 1337, 1356, 'C’EST VOTRE TÉLÉ', (-1.18, .15, 2.05), 330, '#FF8A1F', 540, 90); big(Q, q, 1376, 1387, 'LA HONTE !', 330, 160, '#FF5A4A'); big(Q, q, 1400, 1430, 'PLUS JAMAIS !', 330, 136, '#8DF0A0')
# ---- Fi: your turn
@uma
def _fi(): return [A_('rose', (.25, .15), {1430: dict(r=0, D=(.42, .10), E=(-.44, .5)), 1447: dict(E=(-.62, -.45), D=(.55, -.2), pula=.12, ramp=3), 1457: dict(pula=0), 1468: dict(r=40, D=(.5, .1), E=(-.42, .5), cab=-6), 1478: dict(r=60, cab=4)}, [(1430, 'feliz'), (1447, 'furia'), (1468, 'duvida')], 1430, 1484, U=.66, sem=3, frente=acc.phone)]
def Fi(Q, q):
    lit = q >= 1466                                                         # the neighbour's window
    def w(c):
        c.save(); c.clipPath(ret(-.52, -.52, .52, .52)); [c.drawPath(el(x, y, .012, .012), F('#FFFFFF')) for x, y in ((-.4, -.4), (.1, -.44), (.36, -.3), (-.2, -.25))]; h = pol([(-.42, .52), (-.42, -.02), (0, -.36), (.42, -.02), (.42, .52)]); c.drawPath(h, F('#8FA4F0')); c.drawPath(h, S(.03)); r = ret(-.26, .02, .26, .38, .02); c.drawPath(r, F(TRAIL[(q // 4) % 5] if lit else '#26305E')); c.drawPath(r, S(.03))
        if lit: t = ret(-.12, .14, .14, .32, .02); c.drawPath(t, F('#20163A')); c.drawPath(ret(-.09, .17, .08, .29), F('#FFFFFF')); p = el(-.20, .24, .05, .055); c.drawPath(p, F('#20163A'))
        c.restore()
    parede(Q, q, (1.30, 2.33, 2.05), 1.02, w, (-.55, .55, -.55, .55)); wifi(Q, q, (1.35, .7, 1.50), q < 1447, .8); pinta(Q, q, _fi()); star(Q, q, (1.35, .6, 1.4), 1447, 260); big(Q, q, 1447, 1466, 'COUPÉ !', 330, 180, '#FF5A4A'); digi(Q, q, 1467, 1484, '7 H 00')
# ---- Fz: back to the first picture of the hook
@uma
def _fz(): return [A_('moovo', (.62, .16, .10), {1484: dict(r=-20, E=(-.46, .5), D=(.44, .90)), 1496: dict(wE=1, wD=0, r=-55, inc=-4, D=(.44, .90))}, [(1484, 'calmo'), (1500, 'esperto')], 1484, 1523, U=.66, chao=.10, sombra=.5, sem=3, liE=acc.press(9999))]
def Fz(Q, q): village(Q, q, lambda j: 9999); acc.show(Q, q, 9999); pinta(Q, q, _fz()); tag(Q, q, 1488, 1512, 'TON VOISIN ?', (.62, .1, 2.08), -260, -300, 110)
