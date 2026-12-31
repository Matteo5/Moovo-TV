# Shared drawings gathered from the first stories: judge, coins, bills, sparkles.
import os, sys; sys.path.insert(0, os.path.expanduser("~/shorts/longs/commun"))
from suite2d import *
RED, GRN, GLD, WHT = '#FF5A4A', '#8DF0A0', '#FFD23F', '#FFFFFF'
cast('juge', ('#7A5AE0', '#4A2AA8', '#361E84', '#20104E'), '#F3F5FF', '#C8D0EC', botoes='#FFD23F', bolso=False)
bonecos.YH['casque'] = bonecos.YH['coco']; bonecos.HAT['casque'] = lambda c, p: bonecos.redondo(c, p, ('#F3F5FF', '#FFFFFF', '#B8C4E8'), faixa='#C8D4F4', ab=.555, cp=.445, h=.31)
def specs(c, p):
    """glasses drawn as a hat, so they follow the eyes when the head turns"""
    if p.costas: return
    m = (p.vira or 0) + (p.dex or 0); sep = .285 * (1 - .55 * abs(p.vira or 0)); y = .035 + (p.sobe or 0) + (p.dey or 0); c.save(); c.translate(-(p.vira or 0) * .55, 0); c.rotate(p.dang or 0); [(c.drawPath(el(m + i * .165, y, .148, .148), S(.036, '#1B2547')), c.drawArc(skia.Rect.MakeLTRB(m + i * .165 - .10, y - .10, m + i * .165 + .10, y + .10), 200, 50, False, S(.022, '#FFFFFF', .8))) for i in (-1, 1)]; c.drawLine(m - .02, y - .01, m + .02, y - .01, S(.036, '#1B2547')); c.restore()
bonecos.YH['specs'] = 0.; bonecos.HAT['specs'] = specs
def glint(Q, q, P, q0, per=16, r=120):
    t = (q - q0) % per
    if q >= q0 and t < 7: w = proj(q, P)[0]; Q.estrela(float(w[0]), float(w[1]), r * math.sin(math.pi * t / 7.), '#FFFFFF', 1, 20, 4)
def bgd(c, a, b, w=1.3, h=.95): c.drawPath(ret(-w, -h, w, h), F(a, 1, gl((-w, -h), (w, h), [a, b], None)))
def euros(q, q0, q1, top): return '{:,}'.format(int(top * suav((q - q0) / float(q1 - q0)))).replace(',', ' ')
def confete(Q, q, Q0):
    R = np.random.RandomState(3); L = [(R.uniform(0, 1080), R.uniform(-600, 0), R.uniform(24, 40), TRAIL[i % 5], R.uniform(0, 6)) for i in range(46)]
    Q.pinta(lambda c: [(c.save(), c.translate(x + 26 * math.sin(q * .2 + o), y + v * (q - Q0)), c.rotate(q * 11 + o * 50), c.drawPath(ret(-13, -8, 13, 8, 2), F(k)), c.restore()) for x, y, v, k, o in L])
def gavel(c, x, y, a): c.save(); c.translate(x, y); c.rotate(a); [c.drawLine(0, 0, .55, 0, S(w, k)) for w, k in ((.13, TR), (.07, '#A8683A'))]; b = ret(.42, -.24, .72, .24, .04); c.drawPath(b, F('#C88A54')); c.drawPath(b, S(.045)); [c.drawPath(ret(.40, y0, .74, y0 + .07), F(GLD)) for y0 in (-.17, .10)]; c.restore()
def wig(c): [(c.drawPath(el(x, y, r, r), S(.05)), ) for x, y, r in WG]; [c.drawPath(el(x, y, r, r), F('#F3F5FF')) for x, y, r in WG]
WG = [(-.50, -.05, .13), (-.52, .18, .13), (.50, -.05, .13), (.52, .18, .13), (-.40, -.28, .16), (.40, -.28, .16), (-.18, -.42, .18), (.18, -.42, .18)]
def J_(K, C, a, b, hit=9999):
    def f(c, s, q): wig(c); h = s.J['D']; H = hit if isinstance(hit, tuple) else (hit,); t = q - ([x for x in H if q >= x - 6] or [9999])[-1]; an = -80 if t < -4 else (-80 + 95 * suav((t + 4) / 4.) if t < 0 else (15 - 60 * suav((t - 5) / 10.) if t > 5 else 15)); gavel(c, float(h[0]), float(h[1]), an); hand(c, h)
    return A_('juge', (0, 2.05), K, C, a, b, U=.78, sem=11, frente=f, base=lambda q: (0, 0, .62), chao=False, sombra=0)
def stripes(c, full=1):
    [(c.drawPath(ret(-.255, y, .255, y + .11, .02), F('#F6FAFF')), c.drawPath(ret(-.255, y, .255, y + .11, .02), S(.018))) for y in (.86, 1.14)]
def dollar(c, x, y, k, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); b = ret(-.5, -.26, .5, .26, .04); c.drawPath(b, F('#8DF0A0')); c.drawPath(b, S(.06)); c.drawPath(ret(-.42, -.19, .42, .19, .03), S(.025, '#249A66')); c.drawPath(el(0, 0, .15, .15), F('#249A66')); word(c, '$', 0, 0, .24, WHT, .2); c.restore()
def fly(A, B, u, h): return tuple(np.array(A) * (1 - u) + np.array(B) * u + np.array([0, 0, 4 * h * u * (1 - u)]))
def burst(Q, q, P, q0, n=16, life=26, fn=None):
    t = q - q0
    if 0 <= t < life:
        R = np.random.RandomState(5)
        for i in range(n): a, v, sp = R.uniform(-1.1, 1.1), R.uniform(.10, .19), R.uniform(-14, 14); w = (P[0] + math.sin(a) * v * .8 * t, P[1] - .02 * t, P[2] + math.cos(a) * v * t - .0045 * t * t); parede(Q, q, w, 1., lambda c: (fn or dollar)(c, 0, 0, .50, sp * t), (-.6, .6, -.6, .6))
def eye(c, q):
    c.drawPath(ret(-.52, -.32, .52, .32, .12), F('#141B36')); x = .22 * math.sin(q * .16); [(c.drawPath(el(sx * .22 + x * .3, 0, .13, .13), F('#8DF0FF')), c.drawPath(el(sx * .22 + x * .5, 0, .055, .055), F('#141B36'))) for sx in (-1, 1)]; hit_ = (q - 1012) % 24 < 5; c.drawPath(ret(-.16, .19, .16, .24, .02), F('#8DF0A0' if hit_ else '#FF5A4A'))
def cup(c, x, y, k=1., half=False, q=0):
    c.save(); c.translate(x, y); c.scale(k, k)
    if half: c.save(); c.clipPath(ret(-.6, -.9, 0, .5))
    c.drawPath(el(.27, .02, .14, .15), S(.14)); c.drawPath(el(.27, .02, .14, .15), S(.07, WHT)); b = cur([(-.28, -.22), (-.25, .18), (-.12, .30), (.12, .30), (.25, .18), (.28, -.22)], True, .5); c.drawPath(b, F(WHT)); c.drawPath(b, S(.045)); c.drawPath(ret(-.27, -.08, .27, .04), F('#FF3EA5')); t = el(0, -.22, .28, .07); c.drawPath(t, F('#6A3A20')); c.drawPath(t, S(.04)); [c.drawPath(cur([(a, -.34), (a + .05 * math.sin(q * .3 + a * 9), -.46), (a, -.58)]), S(.035, WHT, .8)) for a in (-.14, .10)]
    if half: c.restore(); c.drawLine(0, -.26, 0, .31, S(.05)); c.drawPath(ret(-.03, -.17, .0, .27), F('#6A3A20'))
    c.restore()
def mask(c):
    p = skia.Path(); p.addPath(ret(-.47, -.17, .47, .17, .10)); [p.addPath(el(sx * .17, 0, .135, .135)) for sx in (-1, 1)]; p.setFillType(skia.PathFillType.kEvenOdd); c.save(); c.clipPath(el(0, 0, .5, .5), doAntiAlias=True); c.drawPath(p, F('#1B1E38')); c.restore(); [c.drawPath(el(sx * .17, 0, .135, .135), S(.022)) for sx in (-1, 1)]
def gem(c, x, y, k, cor, kind=0):
    c.save(); c.translate(x, y); c.scale(k, k)
    if kind == 0: z = pol([(-.5, -.2), (-.25, -.5), (.25, -.5), (.5, -.2), (0, .5)]); c.drawPath(z, F(cor)); c.drawPath(z, S(.09)); c.drawPath(pol([(-.25, -.5), (0, -.2), (.25, -.5)]), S(.05, '#FFFFFF')); c.drawLine(-.5, -.2, .5, -.2, S(.05, '#FFFFFF'))
    elif kind == 1: c.drawPath(el(0, 0, .45, .45), S(.20)); c.drawPath(el(0, 0, .45, .45), S(.10, '#FFC93A')); [(c.drawPath(el(.45 * math.cos(a), .45 * math.sin(a), .11, .11), F(cor)), c.drawPath(el(.45 * math.cos(a), .45 * math.sin(a), .11, .11), S(.05))) for a in np.linspace(.3, 2.8, 5)]
    else: z = cur([(-.55, .25), (-.3, -.15), (0, -.45), (.3, -.15), (.55, .25)]); c.drawPath(z, S(.24)); c.drawPath(z, S(.13, '#FFC93A')); [(c.drawPath(el(a, b, .10, .10), F(cor)), c.drawPath(el(a, b, .10, .10), S(.05))) for a, b in ((-.3, -.15), (0, -.45), (.3, -.15))]
    c.restore()
JEW = (('#3A7BFF', 1), ('#1FE08A', 2), ('#FF3EA5', 0), ('#3A7BFF', 2), ('#EAF8FF', 0), ('#1FE08A', 1), ('#9B6BFF', 0), ('#EAF8FF', 1), ('#FFD23F', 2))
def rays(c, r, q, cor='#FFE9A8', n=12): [c.drawPath(pol([(0, 0), (r * math.cos(a - .09), r * math.sin(a - .09)), (r * math.cos(a + .09), r * math.sin(a + .09))]), F(cor, .34)) for a in np.linspace(0, 6.283, n, False) + q * .012]
def sparks(Q, q, P, q0, q1, n=22):
    if q0 <= q < q1:
        R = np.random.RandomState(q); p, z, f = proj(q, P); e = f / z; x0, y0 = float(p[0]), float(p[1]); Q.pinta(lambda c: [c.drawLine(x0, y0, x0 + e * r * math.cos(a), y0 + e * r * math.sin(a), S(w, k)) for a, r, w, k in [(R.uniform(-.6, 3.6), R.uniform(.15, .75), R.choice([5, 9, 13]), R.choice(['#FFD23F', '#FFFFFF', '#FF8A1F'])) for _ in range(n)]]); Q.estrela(x0, y0, 90 + 40 * (q % 2), '#FFFFFF', 1, q * 30, 8)
