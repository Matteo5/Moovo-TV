# Characters of the full "mannequin" story.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/commun'))
from moovo2d import *
import acc, plano
from acc import elmer_face, loose_arm, RED
from plano import *
simp = lambda *k, **o: (lambda *a: simples(*a, cor=k, **o))
BR = ('#B88A5E', '#8E6240', '#6E4A30', '#4A301E')
EL['bandit'] = D(EL['elmer'], chapeu='aba')
cast('croque', ('#5A6690', '#2C3560', '#1E2648', '#0E1430'), '#C8C6D8', '#A8A6BE', 'cartola', botoes='#F3F5FF')
cast('forain1', ('#FF8AC8', '#FF3EA5', '#CC2480', '#8A1458'), '#2E2A40', '#1C1830', 'palheta')
cast('forain2', ('#FFC08A', '#FF8A1F', '#D86A0C', '#8E4206'), '#7A2E1E', '#4A1810', 'palheta')
cast('noir1', ('#5A5E74', '#33374E', '#24273A', '#121424'), '#2E2A40', '#1C1830', 'coco')
cast('noir2', ('#5A5E74', '#33374E', '#24273A', '#121424'), '#7A2E1E', '#4A1810', 'coco')
cast('doc', ('#FFFFFF', '#F3F5FF', '#C8D4F8', '#8A94C8'), '#5A3A2A', '#3A2418', botoes='#1EC8FF')
cast('sherif', ('#8FE6FF', '#1E8CFF', '#1468C8', '#0C3E80'), '#5A3A2A', '#3A2418', 'aba', botoes='#FFD23F')
N_ = dict(E=(-.44, .92), D=(.44, .92))
def A_(n, P, K, C, q0, q1, U=.62, **k):
    P = P if isinstance(P, list) else [(q0, P)]; k.setdefault('sombra', .55); return Ator2(n, P, K, C if isinstance(C, list) else [(q0, C)], q0, q1, U=U, **k)
def mask(c, s, q):
    n = pol([(-.47, .13), (.47, .13), (.36, .38), (0, .64), (-.36, .38)]); c.drawPath(n, F('#E8322E', 1, gl((0, .13), (0, .6), ['#FF5A4A', '#C02028'], None))); c.drawPath(n, S(.045)); [c.drawPath(el(x, y, .024, .024), F('#FFFFFF')) for x, y in ((-.25, .24), (0, .27), (.25, .24), (-.13, .40), (.13, .40))]
def bottle(c, h, txt, cor='#8DF0A0', ang=0, k=1.):
    c.save(); c.translate(float(h[0]), float(h[1])); c.rotate(ang); c.scale(k, k); b = cur([(-.17, .30), (-.18, -.10), (-.07, -.26), (-.07, -.44), (.07, -.44), (.07, -.26), (.18, -.10), (.17, .30)], True, .5); c.drawPath(b, S(.075)); c.drawPath(b, F(cor)); c.drawPath(ret(-.09, -.52, .09, -.41, .02), S(.05)); c.drawPath(ret(-.09, -.52, .09, -.41, .02), F('#C88A54')); l = ret(-.185, -.08, .185, .20, .02); c.drawPath(l, F('#FFFFFF')); c.drawPath(l, S(.025)); word(c, txt, 0, .06, .115, '#E0202C', .33); c.restore(); hand(c, h)
def rifle(c, s, q):
    e, d = np.array(s.J['E'], float), np.array(s.J['D'], float); v = d - e; a = math.degrees(math.atan2(v[1], v[0])); c.save(); c.translate(*map(float, (e + d) / 2)); c.rotate(a); 
    for w, cr in ((.15, TR), (.08, '#8E6240')): c.drawLine(-.75, .05, .05, 0, S(w, cr))
    for w, cr in ((.11, TR), (.05, '#A9B6E8')): c.drawLine(.05, 0, .95, -.02, S(w, cr))
    c.restore(); hand(c, e); hand(c, d)
def cross(c, x, y, k=.062, cor=TR): [c.drawLine(x - k, y - k * u, x + k, y + k * u, S(.036, cor)) for u in (-1, 1)]
def tears(c, s, q):
    for sx in (-1, 1):
        for i in range(2): t = ((q * 1.0 + i * 8 + 4 * sx) % 16) / 16.; x, y = sx * (.30 + .30 * t), .02 - .22 * math.sin(3.1 * t) + .45 * t; p = el(x, y, .045, .06); c.drawPath(p, S(.035, TR, 1 - t)); c.drawPath(p, F('#8DE4FF', 1 - t))
def coin(c, x, y, r, txt=None, g=0.):
    c.save(); c.translate(x, y); c.scale(max(.12, abs(math.cos(g))), 1); c.drawPath(el(0, 0, r, r), S(r * .22)); c.drawPath(el(0, 0, r, r), F('#FFD23E', 1, gl((-r, -r), (r, r), ['#FFF0A0', '#FFC828', '#C8821A'], None))); c.drawPath(el(0, 0, r * .8, r * .8), S(r * .06, '#A86A10'))
    if txt: word(c, txt, 0, r * .05, r * .62, '#8A4E08', r * 1.45)
    c.restore()
def onscreen(Q, q, q0, q1, fn):
    if q0 <= q < q1: k = salta(q - q0, 1., .3, .5); Q.pinta(lambda c: fn(c, k), alfa=min(1, (q1 - q) / 5))

# ---- I: the question, in the ghost train
@uma
def _i():
    dm = Ator2('dummy', lambda q: (-.72 + .05 * math.sin(q * .09), .05, .22), {0: dict(E=(-.44, .95), D=(.44, .95), r=0, cab=8), 40: dict(cab=-6)}, [(0, 'neutro')], 0, 81, U=.70, pes='livre', tras=lambda c, s, q: None, frente=lambda c, s, q: dface(c), extra=dict(semrosto=1), sombra=.5, chao=0., sem=2, pisca=False)
    h = A_('moovo', (.62, -.05), {0: dict(E=(-.72, -.05), D=(.72, -.05), r=-10, cab=-6), 14: dict(E=(-.74, -.18), D=(.74, -.18), cab=6), 31: dict(E=(-.70, -.40), D=(.44, .85), r=-34, cab=-4), 52: dict(E=(-.44, .85), D=(.62, -.42), r=10, cab=5), 68: dict(D=(.72, -.05), E=(-.72, -.05), cab=-6)}, [(0, 'confuso'), (31, 'susto'), (50, 'confuso')], 0, 81, U=.68, fala=(0, 74), sem=3)
    return [dm, h]
def dface(c, dead=True):
    h = el(0, 0, .5, .5); c.save(); c.clipPath(h, doAntiAlias=True); f = F('#FF4A3E', 1); f.setBlendMode(skia.BlendMode.kMultiply); c.drawPath(h, f); c.restore()
    for sx in (-1, 1):
        if dead: cross(c, sx * .165, 0, cor='#3A0A12')
        else: c.drawPath(el(sx * .165, 0, .088, .088), F('#FFFFFF')); c.drawPath(el(sx * .165, 0, .088, .088), S(.026)); c.drawPath(el(sx * .165, .01, .030, .030), F('#3A0A12'))
    c.drawLine(-.15, .235, .15, .235, S(.034, '#3A0A12')); [c.drawLine(u, .195, u, .275, S(.022, '#3A0A12')) for u in (-.10, 0, .10)]
def I(Q, q):
    acc.ghosts(Q, q); pinta(Q, q, _i()); star(Q, q, (-.72, .0, 1.75), 31, 300); tag(Q, q, 32, 79, 'BRAQUEUR MORT', (-.70, 0, 2.20), 230, -270, 100)
    if q >= 62: exclama(Q, q, (.66, 0, 2.30), 62, '#FFFFFF', '?', 1.1, 26)

# ---- R1: the plan
@uma
def _r1():
    return [A_('bandit', [(81, (-1.4, .35)), (104, (-.15, .35)), (165, (-.15, .35))], {81: dict(r=70), 106: dict(r=0, E=(-.52, .55), D=(.60, -.40)), 119: dict(E=(-.70, -.55), D=(.70, -.55), pula=.12), 128: dict(pula=0), 142: dict(E=(-.30, .30), D=(.30, .30), cab=6), 152: dict(cab=-6)}, [(81, 'foco'), (106, 'esperto')], 81, 165, U=.70, frente=mask, sem=4)]
def dream(c, k, q):
    c.save(); c.translate(560, 420); c.scale(k, k); b = cur([(-400, 20), (-370, -110), (-190, -165), (40, -190), (260, -160), (390, -70), (410, 50), (270, 130), (20, 145), (-230, 130)], True, .9); [(c.drawPath(z, S(20))) for z in (b, el(-70, 215, 34, 28), el(-105, 280, 20, 17))]; [c.drawPath(z, F('#FFFFFF')) for z in (b, el(-70, 215, 34, 28), el(-105, 280, 20, 17))]; letra(c, '400 000 $', 0, -40, 142, '#FF8A1F', TR, .10); [saco(c, x, 88, 78., 6 * math.sin(q * .2 + x)) for x in (-150, 0, 150)]; c.restore()
def R1(Q, q): pinta(Q, q, _r1()); onscreen(Q, q, 118, 165, lambda c, k: dream(c, k, q))

# ---- K: nitro and the safe
def nitro(c, s, q):
    mask(c, s, q); h = s.J['D']; a = 0 if q < 226 else 118 * suav((q - 232) / 12.)
    if q < BOOM: bottle(c, h, 'NITRO', ang=a, k=1.25)
    if q >= BOOM:
        for i in range(9): r = np.random.RandomState(i); c.drawPath(el(r.uniform(-.42, .42), r.uniform(-.4, .4), .05, .04), F('#1B1626', .75))
@uma
def _k():
    return [A_('bandit', [(165, (-.50, .15)), (222, (-.50, .15)), (236, (.12, .15)), (307, (.12, .15))], {165: dict(E=(-.44, .85), D=(.42, .30), r=0), 188: dict(D=(.52, -.12), cab=6), 205: dict(cab=-6), 224: dict(r=50), 238: dict(r=30, D=(.62, -.10), inc=5), 246: dict(D=(.66, -.25)), BOOM: dict(E=(-.75, -.45), D=(.75, -.45), r=0, inc=-12, pula=.25, ramp=2), 286: dict(pula=0, inc=0, E=(-.60, .40), D=(.60, .40)), 296: dict(cab=8)}, [(165, 'esperto'), (232, 'foco'), (257, 'sorri'), (BOOM, 'susto'), (290, 'triste')], 165, 307, U=.70, frente=nitro, sem=4)]
def K(Q, q):
    pinta(Q, q, _k())
    if 240 <= q < BOOM:                                                     # far too many drops
        for i in range(12):
            t = q - 240 - i * 2.6
            if 0 <= t < 14: p, z, f = proj(q, (.86, .35, 1.62 - .008 * t * t)); e = f / z; Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), .05 * e, .07 * e), S(.03 * e)), c.drawPath(el(float(p[0]), float(p[1]), .05 * e, .07 * e), F('#8DF0A0'))))
    tag(Q, q, 188, 222, 'NITROGLYCÉRINE', (-.05, .1, 1.95), 120, -330, 92); tag(Q, q, 247, 274, 'BEAUCOUP TROP', (.86, .3, 1.75), -160, -330, 100, '#FF8A1F')
    if BOOM <= q < BOOM + 3: Q.pinta(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), F('#FFF6D0', (.85, .6, .3)[q - BOOM])))
    star(Q, q, (.95, .6, 1.2), BOOM, 720, 9); shake_lines(Q, q, (.95, .6, 1.2), BOOM, 18, .5, 1.5, '#FFD23F'); [poeira(Q, q, (x, .3, .3), 1.1, BOOM + 1) for x in (.4, 1.3)]; titulo(Q, q, BOOM, 294, 'BOUM !', P=(.3, .4, 2.7), t=230, cor='#FFD23F'); tag(Q, q, 290, 307, 'ARGENT FONDU', (.8, .2, .35), -260, -760, 100)

# ---- R2: wrong train
def loot(c, s, q):
    mask(c, s, q)
    if q >= 365:
        e, d = s.J['E'], s.J['D']; saco(c, float(e[0]), float(e[1]) + .22, .48, 0, '46 $' if False else '$'); hand(c, e)
        if q >= 402: bottle(c, d, 'WHISKY', '#E8A040', 8, 1.4)
@uma
def _r2():
    return [A_('bandit', (.0, .20), {307: dict(E=(-.66, -.50), D=(.66, -.50), r=0, pula=.1), 316: dict(pula=0), 338: dict(cab=6), TRAINQ: dict(E=(-.40, .60), D=(.40, .60), r=165, ramp=4), 365: dict(r=0, E=(-.58, .18), D=(.44, .85), ramp=4), 402: dict(D=(.58, .0), cab=8), 410: dict(cab=-5)}, [(307, 'furia'), (365, 'triste'), (402, 'duvida')], 307, 418, U=.70, frente=loot, sem=4)]
def R2(Q, q):
    for i in range(2):                                                      # astonished passengers
        for j, c_ in enumerate(('#5A3A2A', '#C8642E', '#2E2A40')):
            x = .35 + 3.4 * max(0, 1 - max(0, q - 306) / 34.) * .9 - .4 + 3.9 * i - 1.8 + .55 + .83 * (j + (i == 0))
            def d(c, c_=c_): c.save(); c.clipPath(ret(-.25, -.30, .25, .30)); h = el(0, .06, .19, .19); c.drawPath(h, F('#FFFFFF')); c.save(); c.clipPath(h, doAntiAlias=True); c.drawPath(ret(-.3, -.3, .3, -.02), F(c_)); c.restore(); c.drawPath(h, S(.022)); [c.drawPath(el(sx * .06, .08, .022, .028), F(TR)) for sx in (-1, 1)]; c.drawPath(el(0, .17, .03, .025), F(TR)); c.restore()
            if q >= 341: parede(Q, q, (x, 1.55, 1.95), 1., d, (-.3, .3, -.35, .35))
    pinta(Q, q, _r2()); star(Q, q, (.1, .3, 2.2), TRAINQ, 420); tag(Q, q, TRAINQ, 366, 'MAUVAIS TRAIN !', (.3, 1.5, 2.45), 120, -250, 108)
    def lab(c, k): c.save(); c.translate(540, 400); c.scale(k, k); letra(c, '46 $', 0, 0, 230, '#FFD23F', TR, .12); c.restore()
    onscreen(Q, q, 379, 418, lab)

# ---- the barn
@uma
def _gr():
    return [A_('sherif', (-1.15 + 1.15 * i, .15 - .35 * (i % 2)), {418: dict(E=(-.40, .30), D=(.40, .10), r=170 + 8 * (1 - i)), 440 + 6 * i: dict(inc=-5, ag=.2, ramp=2), 446 + 6 * i: dict(inc=0, ag=0)}, 'foco', 418, 476, U=.60, sem=5 + i) for i in range(3)]
def Gr(Q, q):
    pinta(Q, q, _gr())
    for i, (x, z) in enumerate(((-.5, 1.3), (.55, 1.0), (.0, 1.7))): star(Q, q, (x, 2.3, z), 440 + 6 * i, 300, 7, '#FFD23F')
    titulo(Q, q, 440, 472, 'PAN ! PAN !', P=(.0, 2.0, 4.1), t=200, cor='#FF5A4A')
    if q >= 456:                                                            # a white flag of a hat: it is over
        t = q - 456; z = 3.35 + .5 * math.sin(min(t, 16) / 16. * 3.1); x = .15 + .05 * min(t, 16)
        def d(c): c.save(); c.rotate(12 * t * (t < 16)); br = cur([(-.42, 0), (0, .08), (.42, 0), (0, -.05)], True); cp = pol([(-.2, .0), (-.18, -.26), (.18, -.26), (.2, .0)]); [(c.drawPath(z_, S(.05)), c.drawPath(z_, F('#8E6240'))) for z_ in (cp, br)]; c.drawLine(-.19, -.04, .19, -.04, S(.05, '#E8322E')); c.restore()
        parede(Q, q, (x, 1.9, z), 1., d, (-.6, .6, -.6, .6))

# ---- the undertaker
def spray(c, s, q):
    d = s.J['D']; bottle(c, d, 'POF POF', '#8DB4FF', 20, 1.0)
@uma
def _corpse(q0, q1, gun, red=0):
    return A_('elmer', (0, 1.28, .22), {q0: dict(E=(-.30, .62) if gun else (-.36, .95), D=(.42, .18) if gun else (.36, .95), r=0)}, 'neutro', q0, q1, U=.68, sombra=.3, sem=2, pisca=False, extra=dict(semrosto=1), frente=lambda c, s, q: (elmer_face(c, s, q), rifle(c, s, q) if gun else None, mouthcoin(c, s, q)))
@uma
def _p1():
    return [A_('croque', [(476, (.95, .45)), (504, (.95, .45)), (516, (1.08, .1)), (538, (1.08, .1))], {476: dict(D=(.40, .90), E=(-.70, -.20), r=-35), 484: dict(E=(-.72, -.36)), 490: dict(E=(-.70, -.18)), 496: dict(E=(-.72, -.36)), 506: dict(r=0, E=(-.40, .40), D=(.40, .40)), 520: dict(E=(-.72, -.05), D=(.72, -.05), cab=8), 530: dict(cab=-6)}, [(476, 'foco'), (506, 'duvida'), (520, 'confuso')], 476, 538, U=.68, sem=4, frente=lambda c, s, q: bottle(c, s.J['E'], 'FORMOL' if False else 'POF', '#8DF0FF', -25, 1.) if q < 505 else None)]
def P1(Q, q):
    pinta(Q, q, [_corpse(476, 538, False)] + _p1())
    if 484 <= q < 505: [poeira(Q, q, (.25, .9, 1.7), .5, q0) for q0 in (484, 490, 496)]
    tag(Q, q, 508, 538, 'FAMILLE : 0', (.0, 1.0, 2.45), 60, -250, 116, '#1E8CFF')
@uma
def _p2():
    c = A_('croque', (1.10, .55), {538: dict(E=(-.70, -.10), D=(.44, .90), r=-25), 574: dict(E=(-.44, .9), D=(.60, -.40), r=0), 615: dict(E=(-.60, -.45), D=(.70, -.50), pula=.08), 626: dict(pula=0), 640: dict(E=(-.44, .5), D=(.5, .5))}, [(538, 'foco'), (574, 'esperto'), (615, 'grita'), (640, 'feliz')], 538, 712, U=.66, sem=4, fala=(615, 648))
    v = [A_(n, [(538, (x - 2.2, y)), (590 + 6 * i, (x - 2.2, y)), (622 + 6 * i, (x, y)), (712, (x, y))], {538: dict(r=80), 624 + 6 * i: dict(r=150, D=(.6, -.35)), 640 + 5 * i: dict(D=(.5, .2)), 652: dict(D=(.62, -.42))}, 'uau', 538, 712, U=.60, sem=8 + i) for i, (n, x, y) in enumerate((('rose', -1.05, .15), ('orange', -1.55, -.35)))]
    return v + [c]
def mouthcoin(c, s, q):
    """the nickel goes into the mouth, in head units"""
    if not 660 <= q < 712: return
    o = suav((q - 668) / 8.) * (1 - suav((q - 692) / 5.)); t = suav((q - 674) / 16.)
    if o > .02: b = el(0, .245, .17, .02 + .12 * o); c.drawPath(b, F('#2A0A18')); c.drawPath(b, S(.034))
    if q < 691: c.save(); c.clipPath(ret(-3, -3, 3, .27 if t > .96 else 4)); coin(c, 1.15 * (1 - t), .62 - .38 * t, .17, '5¢', 0); c.restore()
def P2(Q, q):
    pinta(Q, q, [_corpse(538, 712, True)] + ([a for a in _p2()] if q < 660 else []))
    if q >= 660: titulo(Q, q, 690, 712, 'GLOUPS !', P=(.0, .9, 2.25), t=170, cor='#FFD23F'); star(Q, q, (0, .9, 1.6), 690, 260)
    for q0 in (640, 650): moedas(Q, q, q0, (-1.0, .1, 1.5), (0, .9, 1.2), n=3, dt=3, dur=16, arco=.5, r=.06, seed=q0)

# ---- the fake brothers
def hanky(c, s, q): tears(c, s, q); e = s.J['D']; b = cur([(float(e[0]) - .16, float(e[1]) - .12), (float(e[0]) + .14, float(e[1]) - .16), (float(e[0]) + .20, float(e[1]) + .16), (float(e[0]) - .12, float(e[1]) + .22)], True, .4); c.drawPath(b, S(.045)); c.drawPath(b, F('#A8E8FF')); hand(c, e)
@uma
def _p3():
    return [A_(n, [(712, (x + 3.0 * sg, .2)), (741, (x, .2)), (784, (x, .2))], {712: dict(r=-80 * sg), 742: dict(r=-8 * sg, D=(.24, .20), E=(-.44, .8), cab=7), 756: dict(cab=-7), 768: dict(cab=7)}, [(712, 'triste')], 712, 784, U=.68, sem=5 + i, frente=hanky) for i, (n, x, sg) in enumerate((('noir1', -.62, -1), ('noir2', .62, 1)))]
def P3(Q, q): pinta(Q, q, [_corpse(712, 784, True)] + _p3()); tag(Q, q, 757, 784, 'SES FRÈRES', (-.62, .2, 2.12), 330, -230, 116, '#1E8CFF')
@uma
def _fx():
    return [A_(n, [(784, (x, .2)), (812, (x, .2)), (829, (x * 1.15, .2))], {784: dict(E=(-.70, -.50), D=(.70, -.50), pula=.14, r=0, ramp=2), 793: dict(pula=0), 805: dict(E=(-.44, .5), D=(.66, -.42), cab=6 * sg), 816: dict(cab=-6 * sg)}, [(784, 'feliz'), (805, 'esperto')], 784, 829, U=.68, sem=5 + i) for i, (n, x, sg) in enumerate((('forain1', -.62, -1), ('forain2', .62, 1)))]
def Fx(Q, q):
    pinta(Q, q, [_corpse(784, 829, True)] + _fx()); star(Q, q, (-.62, .1, 1.7), 784, 330); star(Q, q, (.62, .1, 1.7), 784, 330); titulo(Q, q, 784, 806, 'FAUX !!', P=(0, .3, 2.55), t=230, cor='#FFD23F'); tag(Q, q, 807, 829, 'DES FORAINS', (.62, .2, 2.15), -260, -230, 116)

# ---- on tour
def cartx(q): return float(np.interp(q, [828, 862, 888, 903, 924], [-4.3, -3.4, .15, 1.4, 3.9]))
@uma
def _to():
    e = Ator2('elmer', lambda q: (cartx(q), .9, .56), {829: dict(E=(-.36, .95), D=(.36, .95), r=0), 850: dict(cab=9), 866: dict(cab=-9), 882: dict(cab=9), 898: dict(cab=-9), 914: dict(cab=9)}, [(829, 'neutro')], 829, 924, U=.60, pes='livre', sombra=.0, chao=0., sem=2, pisca=False, extra=dict(semrosto=1), frente=elmer_face)
    f = A_('forain1', [(q, (cartx(q) + 1.42, .55)) for q in (829, 862, 875, 888, 903, 924)], {829: dict(r=80, E=(-.62, .30), D=(.5, .1), inc=8)}, 'feliz', 829, 924, U=.62, sem=6)
    pub = [A_(n, (x, y), {829: dict(r=170, D=(.55, -.35)), 850 + 9 * i: dict(D=(.6, -.6), pula=.1), 858 + 9 * i: dict(pula=0)}, 'uau', 829, 924, U=.56, sem=10 + i) for i, (n, x, y) in enumerate((('bleu', -5.1, -.5), ('violet', -1.0, -.6), ('orange', .9, -.6), ('rose', 2.7, -.5)))]
    return [e, f] + pub
def To(Q, q): pinta(Q, q, _to())

# ---- it changes hands and gets painted
SELL = ((924, 946, 'forain2', 'violet', 'VENDU !'), (946, 966, 'bleu', 'rose', 'REVENDU !'), (966, 986, 'gris', 'orange', 'RE-REVENDU !'))
@uma
def _own(i):
    a, b, n1, n2, _ = SELL[i]; return [A_(n, (x, .0), {a: dict(E=(-.44, .8), D=(.44, .8), r=-20 * sg, pula=.08, ramp=2), a + 6: dict(pula=0, **({'D': (.70, -.10)} if sg < 0 else {'E': (-.70, -.10)}))}, 'feliz' if sg < 0 else 'sorri', a, b + 6, U=.62, sem=9 + i) for n, x, sg in ((n1, -1.02, -1), (n2, 1.02, 1))]
def paintk(q): return suav((q - 930) / 60.)
@uma
def _ou():
    def fr(c, s, q):
        a = paintk(q); elmer_face(c, s, q); h = el(0, 0, .5, .5); c.save(); c.clipPath(h, doAntiAlias=True); f = F('#FF4A3E', a); f.setBlendMode(skia.BlendMode.kMultiply); c.drawPath(ret(-.6, -.6, .6, -.6 + 1.2 * a, 0), f); c.restore()
    k = dict(pes='livre', sombra=.5, chao=0., sem=2, pisca=False, extra=dict(semrosto=1), frente=fr); K_ = {924: dict(E=(-.40, .95), D=(.40, .95), r=0, cab=5), 960: dict(cab=-5), 1000: dict(cab=4)}
    return [Ator2(n, lambda q: (.03 * math.sin(q * .1), .05, .10), K_, [(924, 'neutro')], 924, 1027, U=.72, **k) for n in ('elmer', 'dummy')]
def Ou(Q, q):
    acc.ghosts(Q, q); e, d = _ou(); i = 0 if q < 946 else 1 if q < 966 else 2
    pinta(Q, q, [d if q >= 958 else e] + (_own(i) if q < 986 else [])); star(Q, q, (0, 0, 1.3), 958, 420, 6, '#FF8A78')
    if q < 986: a, b = SELL[i][:2]; tag(Q, q, a + 2, b, SELL[i][4], (0, 0, 2.15), 200 - 400 * (i % 2), -260, 130, '#1E8CFF')
    tag(Q, q, 1000, 1027, 'VRAI MORT', (.0, 0, 2.12), 210, -250, 124)

# ---- the shoot
@uma
def _cr():
    return [A_('crew1', (.25, -.1), {1027: dict(E=(-.50, .05), D=(.50, .05), r=0), 1038: dict(pula=.04), 1043: dict(pula=0)}, 'grita', 1027, 1051, U=.72, sem=5, fala=(1027, 1050), frente=acc.slate)]
def Cr(Q, q): acc.ghosts(Q, q); pinta(Q, q, _cr())
def Re(Q, q): acc.ghosts(Q, q)                                              # frames come from the hook render

# ---- the lab
def docstuff(c, s, q):
    for sx in (-1, 1): c.drawPath(el(sx * .17, .0, .14, .14), S(.035, '#1B2547'))
    c.drawLine(-.03, 0, .03, 0, S(.035, '#1B2547')); m = pol([(-.34, .14), (.34, .14), (.28, .42), (-.28, .42)])
    if q < 1210: c.drawPath(m, S(.05)); c.drawPath(m, F('#8DF0FF'))
    if q >= 1212:                                                           # the name found on the file
        e, d = np.array(s.J['E'], float), np.array(s.J['D'], float); o = (e + d) / 2; c.save(); c.translate(float(o[0]), float(o[1])); b = ret(-.46, -.30, .46, .30, .03); c.drawPath(b, S(.07)); c.drawPath(b, F('#FFF0C4')); word(c, 'NOM :', 0, -.16, .13, '#1B2547'); word(c, '? ? ?' if q < 1236 else 'ELMER', 0, .08, .27, '#1B2547' if q < 1236 else '#E0202C', .8); c.restore(); hand(c, e); hand(c, d)
@uma
def _au():
    b = Ator2('dummy', lambda q: (-.15, .45, .12), {1084: dict(E=(-.40, .95), D=(.40, .95), r=0)}, [(1084, 'neutro')], 1084, 1251, U=.74, pes='livre', sombra=.5, chao=0., sem=2, pisca=False, extra=dict(semrosto=1), frente=lambda c, s, q: (dface(c), finds(c, s, q)), box=(-2.6, 2.6, -4.6, 1.2))
    d = A_('doc', [(1084, (1.05, .15)), (1210, (1.05, .15)), (1222, (.72, -.1)), (1251, (.72, -.1))], {1084: dict(E=(-.60, .2), D=(.44, .85), r=-35), 1098: dict(E=(-.74, -.18), inc=-6), 1212: dict(r=0, inc=0, E=(-.47, .40), D=(.47, .40)), 1236: dict(E=(-.47, .05), D=(.47, .05), pula=.08), 1243: dict(pula=0)}, [(1084, 'foco'), (1106, 'duvida'), (1130, 'susto'), (1212, 'foco'), (1236, 'feliz')], 1084, 1251, U=.70, sem=4, frente=docstuff)
    return b, d
def ticket(c, x, y, a, k):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); b = ret(-.44, -.19, .44, .19, .03); c.drawPath(b, S(.05)); c.drawPath(b, F('#FFD0E8')); c.drawPath(ret(-.40, -.15, .40, .15, .02), S(.016, '#C02070')); word(c, 'MUSÉE', 0, -.055, .13, '#C02070', .7); word(c, 'DU CRIME', 0, .07, .12, '#C02070', .7); c.restore()
def finds(c, s, q):
    if not 1100 <= q < 1212: return
    o = suav((q - 1101) / 8.); b = el(0, .25, .20, .02 + .15 * o); c.drawPath(b, F('#2A0A18')); c.drawPath(b, S(.036, '#3A0A12'))
    if q >= 1132: t = suav((q - 1132) / 9.); g = (1 - t) * 9; coin(c, 0, .25 + .62 * t, .08 + .25 * t, '1924' if t > .6 else None, g)
    for i, (x, y, a) in enumerate(((.82, .22, 14), (-.84, .38, -12), (.72, .92, -6))):
        q0 = 1178 + 6 * i
        if q >= q0: t = suav((q - q0) / 9.); ticket(c, x * t, .25 + (y - .25) * t, a * t + 200 * (1 - t), .15 + .75 * t)
def Au(Q, q):
    b, d = _au(); pinta(Q, q, [b, d] if not 1119 <= q < 1206 else [b])
    star(Q, q, (-.15, .1, 1.45), 1132, 300); star(Q, q, (-.15, .1, 1.45), 1178, 260)
    if 1236 <= q: star(Q, q, (.72, -.2, 1.4), 1236, 360)

# ---- the cemetery
@uma
def _ci():
    m = [A_(n, (x, y), {1251: dict(E=(-.20, .55), D=(.20, .55), r=r0, cab=6)}, 'triste', 1251, 1431, U=.58, sem=12 + i) for i, (n, x, y, r0) in enumerate((('bleu', -1.75, 1.9, 60), ('violet', -2.15, 1.2, 60), ('croque', -1.55, .75, 50)))]
    h = A_('moovo', [(1251, (1.35, -.35)), (1398, (1.35, -.35)), (1412, (1.0, -.35)), (1431, (1.0, -.35))], {1251: dict(E=(-.22, .5), D=(.22, .5), r=-25), 1350: dict(cab=6), 1364: dict(E=(-.62, -.2), D=(.44, .8), r=-35), 1393: dict(E=(-.44, .5), D=(.44, .5)), 1414: dict(r=0, E=(-.62, -.35), D=(.62, -.35), cab=-6), 1424: dict(cab=6)}, [(1251, 'triste'), (1362, 'uau'), (1396, 'esperto'), (1412, 'feliz')], 1251, 1431, U=.66, sem=3)
    return m + [h]
def Ci(Q, q):
    def d(c): word(c, 'ELMER', 0, -.30, .30, '#2A3468', 1.15); c.drawLine(-.38, -.08, .38, -.08, S(.022, '#2A3468')); stamp(c, 0, .24, '1977', q, 1256, .50, .20, .34)
    parede(Q, q, (0, 1.52, 1.22), 1., d, (-.75, .75, -.8, .7)); pinta(Q, q, _ci())
    tag(Q, q, 1284, 1322, '66 ANS PLUS TARD', (0, 1.5, 2.1), 40, -270, 100, '#1E8CFF'); tag(Q, q, 1376, 1400, 'BÉTON', (-.2, .1, .2), -330, -330, 130, '#FF8A1F')
    if q >= 1402: titulo(Q, q, 1402, 1431, 'PLUS TOUCHE !', P=(.1, .4, 2.75), t=140, cor='#FFD23F')
    [poeira(Q, q, (.45, .2, .1), .5, q0) for q0 in (1368, 1380, 1392)]

# ---- the last temptation, ends on the first frame of the hook
@uma
def _fi():
    dm = Ator2('dummy', lambda q: (-.62, .05, .22), {1431: dict(E=(-.44, .95), D=(.44, .95), wD=0, r=0, cab=0), 1476: dict(cab=10), 1496: dict(wD=1, D=(.7, .1), inc=8, cab=16)}, [(1431, 'neutro')], 1431, 1513, U=.70, pes='livre', liD=lambda q: acc.grip(0), tras=lambda c, s, q: None, frente=lambda c, s, q: dface(c, False), extra=dict(semrosto=1), sombra=.5, chao=0., sem=2, pisca=False)
    h = A_('moovo', [(1431, (1.75, 0)), (1440, (1.75, 0)), (1466, (.92, 0)), (1494, (.92, 0)), (1504, (1.04, 0)), (1513, (1.04, 0))], {1431: dict(r=-70), 1467: dict(r=-20, E=(-.50, .35), D=(.44, .8), cab=5), 1476: dict(E=(-.86, -.02), r=-48, inc=6, cab=0), 1486: dict(r=10, E=(-.80, .02), cab=-8, inc=0), 1496: dict(r=-52, cab=0, wE=1, wD=1, inc=20, ag=.30)}, [(1431, 'sorri'), (1467, 'duvida'), (1484, 'medo'), (1496, 'furia')], 1431, 1513, U=.70, sem=3, liE=lambda q: acc.grip(0), liD=lambda q: tuple(np.array(acc.grip(0)) + (.10, -.02, .03)))
    return [dm, h]
def Fi(Q, q):
    acc.ghosts(Q, q); pinta(Q, q, _fi())
    if 1468 <= q: tag(Q, q, 1470, 1500, 'PAS LE BRAS !', (-.28, 0, 1.45), 160, -560, 116)
