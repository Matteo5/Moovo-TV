# Shared 2D kit of the Moovo TV stories: recurring cast, labels, TV screen, stocking, wifi.
from ajuda import *
from ator25 import Ator2, parede
import elenco, bonecos
from bonecos import EL, D, simples

bonecos.HAT['bone'] = lambda c, p: bonecos.bone(c, p, ('#1C2D5E', '#F3F5FF', '#111F4A'))
def cast(n, cor, cab, cab2, chapeu=None, **k): EL[n] = D(EL['pal'], cab=cab, cab2=cab2, chapeu=chapeu, roupa=lambda *a: simples(*a, cor=cor, **k))
cast('moovo', ('#FFEFA0', '#FFD23F', '#F0B424', '#B07A10'), '#5A3A2A', '#3A2418', 'bone', botoes='#F3F5FF')
cast('bleu', ('#8FE6FF', '#1EC8FF', '#129CD0', '#0C6A94'), '#2E2A40', '#1C1830')
cast('violet', ('#C9B0FF', '#9B6BFF', '#7648D8', '#4C2A98'), '#C8642E', '#8A3E18', 'plana')
cast('rose', ('#FF8AC8', '#FF3EA5', '#CC2480', '#8A1458'), '#7A2E1E', '#4A1810')
cast('orange', ('#FFC08A', '#FF8A1F', '#D86A0C', '#8E4206'), '#3A2A20', '#201610', 'coco')
cast('gris', ('#8A94B8', '#5A6690', '#404A72', '#28304E'), '#B8BCCC', '#8A8EA4')

def suav(t): t = min(max(t, 0.), 1.); return t * t * (3 - 2 * t)
def word(c, t, x, y, size, cor, larg=None, alfa=1.):
    c.save(); c.translate(x, y); c.scale(size / 100., size / 100.); letra(c, t, 0, 0, 100, cor, cor, 0, larg=larg and larg * 100. / size, alfa=alfa); c.restore()
def hand(c, h): c.drawPath(el(float(h[0]), float(h[1]), .078, .078), F('#FFFFFF')); c.drawPath(el(float(h[0]), float(h[1]), .078, .078), S(.026))
def shake_lines(Q, q, P, q0, n=9, r0=.18, r1=.55, cor='#FFFFFF'):
    t = q - q0
    if 0 <= t < 9:
        p, z, f = proj(q, P); e = f / z; Q.pinta(lambda c: [c.drawLine(float(p[0] + math.cos(a) * e * (r0 + t * .03)), float(p[1] + math.sin(a) * e * (r0 + t * .03)), float(p[0] + math.cos(a) * e * (r1 + t * .04)), float(p[1] + math.sin(a) * e * (r1 + t * .04)), S(10, cor, 1 - t / 9)) for a in np.linspace(0, 2 * math.pi, n, False) + .3])
def star(Q, q, P, q0, r=360, dur=7, cor='#FFF6D0'):
    if q0 <= q < q0 + dur: w = proj(q, P)[0]; Q.estrela(float(w[0]), float(w[1]), r * (1 - (q - q0) / dur), cor, 1, q * 8, 9)
def tag(Q, q, q0, q1, txt, P, dx, dy, t=116, cor='#F2303A'):
    """label with an arrow to a point of the world, kept inside the frame"""
    if not q0 <= q < q1: return
    while skia.Font(fonte(), t).measureText(txt) + 68 > 820: t -= 2
    p = proj(q, P)[0]; k = salta(q - q0, 1., .3, .5); a = min(1, (q1 - q) / 5); w = skia.Font(fonte(), t).measureText(txt) / 2 + 34; y = max(float(p[1] + dy), 190); x = min(max(float(p[0] + dx), w * 1.25 + 24), 1050 - w * 1.25)
    x0, y0 = x + (-60 if dx > 0 else 60), y + 58; ux, uy = float(p[0]) - x0, float(p[1]) - y0; n = math.hypot(ux, uy); vx, vy = ux / n, uy / n; x1, y1 = x0 + vx * (n - 20) * k, y0 + vy * (n - 20) * k; h = [(x1, y1), (x1 - vx * 70 - vy * 46, y1 - vy * 70 + vx * 46), (x1 - vx * 70 + vy * 46, y1 - vy * 70 - vx * 46)]
    Q.pinta(lambda c: (c.drawLine(x0, y0, x1 - vx * 24, y1 - vy * 24, S(44)), c.drawPath(pol(h), S(26)), c.drawLine(x0, y0, x1 - vx * 24, y1 - vy * 24, S(26, cor)), c.drawPath(pol(h), F(cor)), c.save(), c.translate(x, y), c.scale(k, k), c.rotate(-4), c.drawPath(ret(-w, -t * .68, w, t * .68, 22), S(16)), c.drawPath(ret(-w, -t * .68, w, t * .68, 22), F(cor)), letra(c, txt, 0, 0, t, '#FFFFFF', '#5A0A14', .08), c.restore()), alfa=a)
def stamp(c, x, y, txt, q, q0, w=.62, h=.24, size=.36, ang=-9, cor='#E0202C', paper='#FFF0C4'):
    t = q - q0
    if t < 0: return
    k = 1 + 1.6 * math.exp(-t * .75) if t < 14 else 1; a = min(1, (t + 1) / 3); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); b = ret(-w, -h, w, h, .04); c.drawPath(b, F(paper, .94 * a)); c.drawPath(b, S(.050, cor, a)); word(c, txt, 0, 0, size, cor, w * 1.8, alfa=a); c.restore()

# ---- the old TV: screen contents, in metres, for a set placed at p with scale s
TRAIL = ('#1EC8FF', '#9B6BFF', '#FF3EA5', '#FF8A1F', '#FFD23F')
def screen(Q, q, p, s, fn):
    W, H = .37 * s, .30 * s
    def d(c): c.save(); c.clipPath(ret(-W, -H, W, H, .05 * s), doAntiAlias=True); fn(c, W, H); c.drawPath(pol([(-W, -H), (-W * .3, -H), (-W * .75, H), (-W, H)]), F('#FFFFFF', .10)); c.restore(); c.drawPath(ret(-W, -H, W, H, .05 * s), S(.022 * s))
    parede(Q, q, (p[0] - .12 * s, p[1] - .352 * s, p[2] + .54 * s), 1., d, (-W * 1.1, W * 1.1, -H * 1.1, H * 1.1))
def bars(c, W, H, C=TRAIL, a=1.):
    n = len(C); [c.drawPath(ret(-W + 2 * W * i / n, -H, -W + 2 * W * (i + 1) / n + .004, H), F(k, a)) for i, k in enumerate(C)]
def anchor(c, W, H, q, talk=1., laugh=0., grey=True, props=None):
    """TV presenter, drawn in shades of grey for a black and white set"""
    k = H / .45; G_ = (lambda a, b: a) if grey else (lambda a, b: b); c.save(); c.scale(k, k); j = laugh * .02 * math.sin(q * 1.5)
    c.drawPath(cur([(-.34, .50), (-.28, .22), (0, .12), (.28, .22), (.34, .50)]), F(G_('#4A4F5E', '#7648D8'))); c.drawPath(cur([(-.34, .50), (-.28, .22), (0, .12), (.28, .22), (.34, .50)]), S(.020)); c.drawPath(pol([(-.08, .15), (.08, .15), (0, .34)]), F('#FFFFFF')); c.drawPath(pol([(-.03, .17), (.03, .17), (.045, .36), (0, .42), (-.045, .36)]), F(G_('#15171F', '#FF3EA5')))
    c.translate(0, j); h = el(0, -.07, .205, .205); c.drawPath(h, F('#FFFFFF')); c.save(); c.clipPath(h, doAntiAlias=True); c.drawPath(cur([(-.30, -.12), (-.10, -.22), (.10, -.17), (.30, -.15), (.3, -.4), (-.3, -.4)], True), F(G_('#23262F', '#3A2418'))); c.restore(); c.drawPath(h, S(.020))
    for x in (-.075, .075):
        if laugh: c.drawPath(cur([(x - .035, -.055), (x, -.09), (x + .035, -.055)]), S(.016))
        else: c.drawPath(el(x, -.07, .030, .036), F('#15171F'))
        c.drawPath(el(x, -.07, .054, .054), S(.010))
    m = (.055 if laugh else .012 + .040 * talk * abs(math.sin(q * .85))); mw = .085 if laugh else .050; b = el(0, .045, mw, m); c.drawPath(b, F('#15171F')); c.drawPath(b, S(.012)); c.restore()
    if props: props(c, k)
def nylon(c, W, H, cov, q, foot=1.):
    """a stocking pulled down over the set: W, H half sizes of the cabinet, cov 0..1"""
    y0, y1 = -H * 1.06, -H * 1.06 + 2.12 * H * cov; w = W * 1.05; wob = .02 * math.sin(q * .9) * (1 - cov)
    Z = [(-w * .93, y0)] + [(-w - .015 * math.sin(i * 2.), y0 + (y1 - y0) * i / 6) for i in range(1, 7)] + [(-w * .5, y1 + .05 + wob), (0, y1 + .02), (w * .5, y1 + .06 - wob)] + [(w + .015 * math.sin(i * 2.), y0 + (y1 - y0) * i / 6) for i in range(6, 0, -1)] + [(w * .93, y0)]
    b = cur(Z, True, .6); c.drawPath(b, F('#D88A5E', .40)); c.save(); c.clipPath(b, doAntiAlias=True); [c.drawLine(x, y0, x * 1.06, y1 + .1, S(.007, '#FFE2C4', .30)) for x in np.linspace(-w, w, 19)]; c.drawPath(ret(-w * 1.2, y1 - .10, w * 1.2, y1 + .2), F('#8A4A2E', .55)); c.restore(); c.drawPath(b, S(.030))
    if foot:                                                                # the empty foot flops over the top like a hat
        s_ = .05 * math.sin(q * .25); f = cur([(-w * .30, y0 + .03), (-w * .26, y0 - .22), (-w * .10, y0 - .40), (w * .22 + s_, y0 - .46), (w * .62 + s_, y0 - .34), (w * .66 + s_, y0 - .22), (w * .36 + s_, y0 - .22), (w * .16, y0 - .14), (w * .20, y0 + .03)], True, .8); c.drawPath(f, F('#D88A5E', .92)); c.drawPath(f, S(.032)); c.drawPath(cur([(w * .48 + s_, y0 - .385), (w * .52 + s_, y0 - .30), (w * .50 + s_, y0 - .22)]), S(.018, '#8A4A2E'))
def wifi(Q, q, P, on, k=1., cor='#8DF0FF'):
    """signal above a roof: arcs when on, red cross when off"""
    p, z, f = proj(q, P); e = f / z * k; x, y = float(p[0]), float(p[1])
    def d(c):
        c.save(); c.translate(x, y); c.scale(e, e)
        for i in range(3):
            r = .13 + .13 * i; a = 1 if on else .35; [c.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), -135, 90, False, S(w, cr, a)) for w, cr in ((.115, TR), (.062, cor if on else '#8A8EA4'))]
        c.drawPath(el(0, 0, .055, .055), S(.05)); c.drawPath(el(0, 0, .055, .055), F(cor if on else '#8A8EA4'))
        if not on: [(c.drawLine(-.2, -.40 * (u > 0) + .02 * (u < 0) , .2, -.40 * (u < 0) + .02 * (u > 0), S(w, cr))) for w, cr in ((.16, TR), (.095, '#FF3040')) for u in (-1, 1)]
        c.restore()
    Q.pinta(d)
