# "Le mannequin": hero in yellow, a red-painted dummy that was a real body, a two-person TV crew, a wanted poster.
from ajuda import *
from ator25 import Ator2, parede
import elenco, plano, bonecos
from bonecos import EL, D, simples, contorno
from plano import SNAP, BONE, DEAD, SHOT, YEAR, UD, dummy, grip, heave

bonecos.HAT['bone'] = lambda c, p: bonecos.bone(c, p, ('#1C2D5E', '#F3F5FF', '#111F4A'))
EL['moovo'] = D(EL['pal'], cab='#5A3A2A', cab2='#3A2418', chapeu='bone', roupa=lambda *a: simples(*a, cor=('#FFEFA0', '#FFD23F', '#F0B424', '#B07A10'), botoes='#F3F5FF'))
RED = ('#FF8A78', '#F2453A', '#C92B2B', '#8A1620')
EL['dummy'] = D(EL['pal'], cab='#A81E22', cab2='#7A1018', chapeu=None, roupa=lambda *a: simples(*a, cor=RED, botoes='#FFD0B0', bolso=False))
EL['crew1'] = D(EL['pal'], cab='#2E2A40', cab2='#1C1830', chapeu=None, roupa=lambda *a: simples(*a, cor=('#8FE6FF', '#1EC8FF', '#129CD0', '#0C6A94')))
EL['crew2'] = D(EL['pal'], cab='#C8642E', cab2='#8A3E18', chapeu='plana', roupa=lambda *a: simples(*a, cor=('#C9B0FF', '#9B6BFF', '#7648D8', '#4C2A98')))

def bone_end(c, L):
    """classic cartoon bone sticking out of the broken end, axis = +x"""
    b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(L - .10, -.055, L + .30, .055)); k = [el(L + .32, -.065, .085, .085), el(L + .32, .065, .085, .085)]
    [c.drawPath(p, S(.075)) for p in [b] + k]; [c.drawPath(p, F('#FFF7E4')) for p in [b] + k]; c.drawLine(L + .02, -.022, L + .26, -.022, S(.022, '#FFFFFF')); c.drawLine(L + .02, .034, L + .30, .034, S(.016, '#DCC8A8'))

def loose_arm(c, x, y, ang, k=1.):
    """the broken forearm: hand at the origin, bone at the far end"""
    c.save(); c.translate(float(x), float(y)); c.rotate(ang); c.scale(k, k); L = .78; bone_end(c, L)
    q = pol([(-.02, -.105), (L - .02, -.125), (L + .05, -.075), (L - .03, -.03), (L + .06, .02), (L - .02, .06), (L + .04, .125), (-.02, .105)]); c.drawPath(q, S(.080)); c.drawPath(q, F(RED[1], 1, gl((0, -.12), (0, .12), [RED[0], RED[1], RED[2]], [0, .45, 1])))
    c.drawLine(.10, -.055, L - .14, -.068, S(.026, '#FFFFFF', .55)); h = el(-.09, 0, .125, .115); c.drawPath(h, S(.075)); c.drawPath(h, F(RED[1])); [c.drawLine(-.20, dy, -.10, dy * .8, S(.022, RED[3])) for dy in (-.045, .0, .045)]; t = el(-.03, -.12, .045, .075); c.drawPath(t, S(.045)); c.drawPath(t, F(RED[1])); c.restore()

def word(c, t, x, y, size, cor, larg=None, alfa=1.):
    c.save(); c.translate(x, y); c.scale(size / 100., size / 100.); letra(c, t, 0, 0, 100, cor, cor, 0, larg=larg and larg * 100. / size, alfa=alfa); c.restore()

def hand(c, h): c.drawPath(el(float(h[0]), float(h[1]), .078, .078), F('#FFFFFF')); c.drawPath(el(float(h[0]), float(h[1]), .078, .078), S(.026))

# ------------------------------------------------------------------ the dummy
class Dummy(Ator2):
    """hangs from a strap at its back; the right arm disappears when it breaks"""
    def desenho(s, q):
        m, p, Hc = super().desenho(q)
        if q >= SNAP: p.bracos = [g for g in p.bracos if g['s'] < 0]
        return m, p, Hc
def strap(c, s, q):
    """two puppet straps on the shoulders, nothing near the neck"""
    for sx in (-1, 1):
        a = s.L(np.array([-.60 + sx * .62, .05, 3.25]) / s.U); b = (sx * .25, .66)
        for w, cr in ((.085, TR), (.045, '#FFD23F')): c.drawLine(float(a[0]), float(a[1]), b[0], b[1], S(w, cr))
def dummy_front(c, s, q):
    [(c.drawPath(ret(sx * .25 - .055, .60, sx * .25 + .055, .72, .02), F('#FFD23F')), c.drawPath(ret(sx * .25 - .055, .60, sx * .25 + .055, .72, .02), S(.026))) for sx in ((-1, 1) if q < SNAP else (-1,))]
    p = D(vira=0); head = el(0, 0, .5, .5); c.save(); c.clipPath(head, doAntiAlias=True); f = F('#FF4A3E', 1); f.setBlendMode(skia.BlendMode.kMultiply); c.drawPath(head, f); c.restore()
    dead = q >= DEAD + 2; vx = .02 * math.sin(q * .1)
    for sx in (-1, 1):
        x = sx * .165 + vx; k = .062
        if dead: [c.drawLine(x - k, .0 - k * u, x + k, .0 + k * u, S(.036, '#3A0A12')) for u in (-1, 1)]
        else: c.drawPath(el(x, .0, .088, .088), F('#FFFFFF')); c.drawPath(el(x, .0, .088, .088), S(.026)); c.drawPath(el(x + .012 * sx, .012, .030, .030), F('#3A0A12'))
    c.drawLine(-.15 + vx, .235, .15 + vx, .235, S(.034, '#3A0A12')); [c.drawLine(u + vx, .195, u + vx, .275, S(.022, '#3A0A12')) for u in (-.10, 0, .10)]
    if q >= SNAP:                                                           # empty sleeve
        a = np.array([.25, .60]); g = pol([(a[0] - .09, a[1] - .10), (a[0] + .10, a[1] - .02), (a[0] + .04, a[1] + .05), (a[0] + .12, a[1] + .10), (a[0] + .02, a[1] + .12), (a[0] + .02, a[1] + .20), (a[0] - .10, a[1] + .12)]); c.drawPath(g, S(.060)); c.drawPath(g, F(RED[2]))

@uma
def _dummy():
    K = {0: dict(E=(-.44, .95), D=(.7, .1), wD=1, r=0, inc=5, cab=8), 20: dict(inc=0, cab=2), 30: dict(inc=9, cab=14), 44: dict(inc=1, cab=2), 54: dict(inc=13, cab=20), SNAP: dict(wD=0, inc=-15, cab=-16, ramp=3, E=(-.62, .70)), 84: dict(inc=9, cab=10), 98: dict(inc=-6, cab=-8), 114: dict(inc=3, cab=5, E=(-.44, .95)), 139: dict(inc=-2, cab=-4), 160: dict(inc=2, cab=4), DEAD + 2: dict(cab=20, inc=-3, ramp=3), 192: dict(cab=16)}
    return Dummy('dummy', dummy, K, [(0, 'neutro')], 0, 205, U=UD, pes='livre', liD=grip, tras=strap, frente=dummy_front, extra=dict(semrosto=1), sombra=.5, chao=0., sem=2, pisca=False)

# ------------------------------------------------------------------ the hero
def hero_x(q): return .98 + .07 * heave(q)
def hero_front(c, s, q):
    if q < SNAP: return
    e, d = np.array(s.J['E'], float), np.array(s.J['D'], float); v = d - e; a = -92 + 7 * math.sin(q * .35) * math.exp(-max(0, q - 118) / 30.) if q >= 104 else 178 + (q - SNAP) * 2.7
    m = (e + d) / 2; loose_arm(c, m[0], m[1] + (.08 if q >= 104 else 0), a - (8 if q >= 104 else 0), 1.0); hand(c, e); hand(c, d)
@uma
def _hero():
    P = [(0, (1.02, 0)), (SNAP, (1.04, 0)), (80, (1.22, .02)), (205, (1.22, .02))]
    K = {0: dict(wE=1, wD=1, r=-52, inc=17, ag=.24), 20: dict(inc=7, ag=.06), 30: dict(inc=23, ag=.34), 44: dict(inc=8, ag=.06), 54: dict(inc=28, ag=.42), SNAP: dict(wE=0, wD=0, E=(-.86, .02), D=(-.52, .16), inc=24, ag=.55, r=-30, ramp=3), 84: dict(inc=-4, ag=.30, E=(-.86, .24), D=(-.60, .34)), 98: dict(inc=0, ag=.05, r=-14), 106: dict(E=(-.66, .42), D=(-.46, .52), cab=5), 122: dict(cab=9), BONE: dict(E=(-.70, .44), D=(-.50, .54), pula=.10, cab=9, s=-.02, r=-6, ramp=3), 146: dict(pula=0), 160: dict(r=-40)}
    return Ator2('moovo', P, K, [(0, 'foco'), (18, 'bravo'), (46, 'furia'), (SNAP, 'susto'), (88, 'confuso'), (112, 'duvida'), (BONE, 'grita'), (162, 'medo')], 0, 205, U=UD, sombra=.6, sem=3, liE=grip, liD=lambda q: tuple(np.array(grip(q)) + (.10, -.02, .03)), frente=hero_front, olhar=[(0, (-.6, 0, 1.4)), (SNAP, None), (90, (.72, -.4, 1.75)), (BONE, (.80, -.5, 1.80)), (160, (-.6, 0, 1.6))], anda=False)

# ------------------------------------------------------------------ the TV crew
def slate(c, s, q):
    e, d = np.array(s.J['E'], float), np.array(s.J['D'], float); m = (e + d) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .02); c.rotate(-5); b = ret(-.50, -.16, .50, .46, .03); c.drawPath(b, S(.075)); c.drawPath(b, F('#1B2547')); word(c, '1976', 0, .15, .345, '#FFFFFF'); t = ret(-.52, -.34, .52, -.18, .02); c.drawPath(t, S(.07)); c.drawPath(t, F('#F3F5FF')); c.save(); c.clipPath(t); [c.drawPath(pol([(x, -.34), (x + .12, -.34), (x + .04, -.18), (x - .08, -.18)]), F('#1B2547')) for x in np.arange(-.5, .6, .24)]; c.restore(); c.restore(); hand(c, (float(e[0]), float(e[1]))); hand(c, (float(d[0]), float(d[1])))
@uma
def _crew():
    a = Ator2('crew1', [(0, (.12, 1.35)), (DEAD + 3, (.12, 1.35)), (205, (1.5, 2.2))], {0: dict(E=(-.40, .42), D=(.40, .42), r=-4, ag=.80), 60: dict(cab=6), SNAP + 3: dict(ag=.30, cab=-6, ramp=3), 84: dict(ag=.45), DEAD: dict(ag=0), BONE + 4: dict(ag=.15, inc=4), DEAD + 4: dict(E=(-.6, -.6), D=(.6, -.6), pula=.25, ramp=3), 190: dict(pula=0)}, [(0, 'neutro'), (30, 'duvida'), (SNAP + 2, 'susto'), (BONE, 'medo'), (DEAD + 3, 'grita')], 0, 205, U=.64, sem=5, frente=lambda c, s, q: slate(c, s, q) if q < DEAD + 3 else None, olhar=[(0, (0, 0, 1.4)), (90, (1.1, 0, 1.2)), (165, (-.6, 0, 1.6))])
    b = Ator2('crew2', [(0, (1.72, 2.55)), (DEAD + 5, (1.72, 2.55)), (205, (2.9, 2.4))], {0: dict(E=(-.40, .20), D=(.45, .90), r=-35), SNAP + 5: dict(cab=10, ag=.12), DEAD + 5: dict(E=(-.6, -.5), D=(.6, -.5), ramp=3)}, [(0, 'foco'), (SNAP + 4, 'uau'), (BONE, 'medo'), (DEAD + 5, 'grita')], 0, 205, U=.64, sem=8, olhar=[(0, (0, 0, 1.4)), (165, (-.6, 0, 1.6))])
    return [a, b]

def ghosts(Q, q):
    def g(c, k, cr):
        b = cur([(-.42, .55), (-.40, -.10), (0, -.62), (.40, -.10), (.42, .55), (.28, .40), (.14, .56), (0, .40), (-.14, .56), (-.28, .40)], True, .8); c.save(); c.scale(k, 1); c.drawPath(b, F(cr, .92)); c.drawPath(b, S(.035, '#141B3C', .8)); [c.drawPath(el(x, -.12, .075, .11), F('#141B3C')) for x in (-.14, .14)]; c.drawPath(el(0, .14, .09, .13), F('#141B3C')); c.restore()
    for x, k in ((-1.05, 1), (1.45, -1)): parede(Q, q, (x, 3.33, 2.55), .92, lambda c, k=k: g(c, k, '#A9BCFF' if q < BONE else '#FFB0E0'), (-.6, .6, -.8, .7))

def shake_lines(Q, q, P, q0, n=9, r0=.18, r1=.55, cor='#FFFFFF'):
    t = q - q0
    if 0 <= t < 9:
        p, z, f = proj(q, P); e = f / z; Q.pinta(lambda c: [c.drawLine(float(p[0] + math.cos(a) * e * (r0 + t * .03)), float(p[1] + math.sin(a) * e * (r0 + t * .03)), float(p[0] + math.cos(a) * e * (r1 + t * .04)), float(p[1] + math.sin(a) * e * (r1 + t * .04)), S(10, cor, 1 - t / 9)) for a in np.linspace(0, 2 * math.pi, n, False) + .3])

def A(Q, q):
    ghosts(Q, q); pinta(Q, q, _crew() + [_dummy(), _hero()])
    for q0 in (24, 48, 62): shake_lines(Q, q, (.02, -.1, 1.40), q0, 5, .10, .24)
    if SNAP <= q < SNAP + 7: w, z, f = proj(q, (.0, -.15, 1.5)); Q.estrela(float(w[0]), float(w[1]), 330 * (1 - (q - SNAP) / 7), '#FFF6D0', 1, q * 8, 9)
    shake_lines(Q, q, (.0, -.15, 1.5), SNAP, 12, .25, .80); titulo(Q, q, SNAP, SNAP + 22, 'CRAC !', P=(.20, -.2, 2.62), t=180, cor='#FFD23F')
    if 98 <= q < 134: exclama(Q, q, (1.22, 0, 2.42), 99, '#FFFFFF', '?', 1.0, 34)

def B(Q, q):
    ghosts(Q, q); pinta(Q, q, _crew() + [_dummy(), _hero()]); shake_lines(Q, q, (1.18, -.2, 1.72), BONE, 14, .22, .62, '#FFF6D0')
    if q >= DEAD + 3: exclama(Q, q, (-.10, 0, 2.35), DEAD + 4, '#FFD23F', '!', 1.3, 30)

# ------------------------------------------------------------------ the poster
def loco(c, x, y, k):
    c.save(); c.translate(x, y); c.scale(k, k); T = '#4A2C1E'; f = F(T)
    [c.drawPath(p, f) for p in (ret(-.46, -.16, .22, .10, .04), ret(.12, -.42, .46, .10, .03), ret(-.36, -.40, -.24, -.14), pol([(-.42, -.40), (-.18, -.40), (-.24, -.30), (-.36, -.30)]), el(-.05, -.18, .08, .09), ret(-.52, .06, .50, .14), pol([(-.52, .06), (-.72, .26), (-.50, .26)]))]; c.drawPath(ret(.20, -.34, .38, -.18, .02), F('#F2D8A0')); [(c.drawPath(el(a, .19, r, r), F(T)), c.drawPath(el(a, .19, r * .5, r * .5), F('#F2D8A0'))) for a, r in ((-.34, .09), (-.08, .12), (.20, .12))]; [c.drawPath(el(-.24 + i * .17, -.54 - i * .06, .09 + .025 * i, .07 + .02 * i), F(T, .55 - .1 * i)) for i in range(4)]; c.restore()
def portrait(c, q):
    p = D(vira=0, q=q); hit = q >= SHOT; c.save(); c.translate(0, -.28); c.scale(.50, .50)
    if hit: c.rotate(7 * math.sin((q - SHOT) * .9) * math.exp(-(q - SHOT) / 9.))
    b = cur([(-.62, 1.05), (-.50, .62), (0, .48), (.50, .62), (.62, 1.05)]); b.lineTo(-.62, 1.05); c.drawPath(b, F('#7A4A30')); c.drawPath(b, S(.05)); h = el(0, 0, .5, .5); c.drawPath(h, F('#FFF3DC')); c.drawPath(h, S(.05))
    for sx in (-1, 1):
        x = sx * .17
        if hit: [c.drawLine(x - .07, .0 - .07 * u, x + .07, .0 + .07 * u, S(.042)) for u in (-1, 1)]
        else: c.drawPath(el(x, .01, .045, .062), F(TR)); c.drawLine(x - sx * .09, -.08, x + sx * .10, -.15, S(.040))
    n = pol([(-.47, .17), (.47, .17), (.36, .40), (0, .66), (-.36, .40)]); c.drawPath(n, F('#E8322E', 1, gl((0, .17), (0, .6), ['#FF5A4A', '#C02028'], None))); c.drawPath(n, S(.045)); [c.drawPath(el(x, y, .024, .024), F('#FFFFFF')) for x, y in ((-.25, .27), (0, .30), (.25, .27), (-.13, .42), (.13, .42))]
    t = max(0, q - SHOT); c.save(); c.translate(.9 * min(t, 20) * .05, -.30 - (.16 * t - .009 * t * t if t < 26 else -1.9)); c.rotate(t * 13)
    if t < 24: br = cur([(-.82, -.02), (-.50, .08), (0, .10), (.50, .08), (.82, -.02), (.50, -.06), (-.50, -.06)], True); cp = cur([(-.40, .02), (-.38, -.34), (-.16, -.46), (0, -.38), (.16, -.46), (.38, -.34), (.40, .02)]); cp.close(); [(c.drawPath(z, S(.055)), c.drawPath(z, F('#8A5A34'))) for z in (cp, br)]; c.drawPath(ret(-.39, -.10, .39, -.01), F('#3A2030'))
    c.restore(); c.restore()
def hole(c, x, y, t):
    if t < 0: return
    if t < 4: Z = [(x + math.cos(a) * r, y + math.sin(a) * r) for i, a in enumerate(np.linspace(0, 2 * math.pi, 16, False)) for r in ((.20 if i % 2 else .09),)]; c.drawPath(pol(Z), F('#FFF6D0'))
    [c.drawLine(x, y, x + math.cos(a) * .10, y + math.sin(a) * .10, S(.012, '#6A4428')) for a in (.4, 1.7, 2.9, 4.2, 5.4)]; c.drawPath(el(x, y, .042, .042), F('#2A1420'))
def poster(c, q):
    c.drawPath(ret(-.80, -1.05, .84, 1.12), SOMB(.5, .05)); Z = torto([(-.80, -1.08), (.80, -1.08), (.80, 1.08), (-.80, 1.08)], .012, .06); z = pol(Z); c.drawPath(z, F('#F2DDA8', 1, gl((-.8, -1), (.8, 1), ['#FFF0C4', '#F2DDA8', '#D8B474'], None))); c.drawPath(z, S(.026))
    word(c, 'RECHERCHÉ', 0, -.90, .24, '#4A2C1E', 1.28); c.drawLine(-.70, -.74, .70, -.74, S(.014, '#4A2C1E')); portrait(c, q); word(c, 'ELMER', 0, .34, .30, '#C02028', 1.3); loco(c, 0, .86, .52)
    [c.drawPath(el(x, y, .028, .028), F('#5A4A6A')) for x in (-.72, .72) for y in (-1.0, 1.0)]; [hole(c, x, y, q - SHOT - d) for x, y, d in ((-.42, -.52, 0), (.46, -.12, 5), (-.50, .12, 10))]
    t = q - YEAR
    if t >= 0: k = 1 + 1.6 * math.exp(-t * .75) if t < 14 else 1; a = min(1, (t + 1) / 3); c.save(); c.translate(.0, .80); c.rotate(-9); c.scale(k, k); b = ret(-.56, -.23, .56, .23, .04); c.drawPath(b, F('#FFF0C4', .94 * a)); c.drawPath(b, S(.050, '#E0202C', a)); word(c, '1911', 0, 0, .385, '#E0202C', alfa=a); c.restore()

def suav(t): t = min(max(t, 0.), 1.); return t * t * (3 - 2 * t)
def pointer(c, s, q):
    e = s.J['E']; loose_arm(c, e[0], e[1], -158 + 6 * math.sin(q * .3) - 98 * suav((q - SHOT) / 9.), .92); hand(c, e)
@uma
def _guide():
    return Ator2('moovo', [(189, (1.00, .10))], {189: dict(E=(-.55, .60), D=(.42, .92), r=-14, inc=-2), 205: dict(E=(-.62, .10), inc=-7), 218: dict(E=(-.66, .20), cab=5), SHOT: dict(ag=.45, E=(-.62, .30), D=(.40, -.30), inc=8, ramp=3), YEAR + 6: dict(ag=.05, E=(-.44, .80), D=(.42, .92), r=0, inc=2)}, [(189, 'esperto'), (SHOT, 'susto'), (YEAR + 8, 'medo')], 189, 277, U=.56, sombra=.6, sem=3, frente=pointer, olhar=[(189, (-.1, .8, 1.8)), (YEAR + 8, None)])
def C(Q, q):
    parede(Q, q, (-.08, .90, 1.86), 1.12, lambda c: poster(c, q), (-1.0, 1.0, -1.8, 1.3)); pinta(Q, q, [_guide()])
