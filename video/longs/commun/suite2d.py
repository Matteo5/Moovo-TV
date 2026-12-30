# Shared 2D blocks of the long stories.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/commun'))
from moovo2d import *
cast('savant', ('#A9B2D8', '#6A76A8', '#4A5688', '#2C3560'), '#C8C6D8', '#A8A6BE', botoes='#6A76A8', bolso=False)
cast('jaune2', ('#FFE08A', '#E8B020', '#B8860C', '#7A5608'), '#7A2E1E', '#4A1810')
cast('vert', ('#A8F0C8', '#3CC88A', '#249A66', '#145A3C'), '#3A2A20', '#201610', 'coco')
cast('tech', ('#FFC08A', '#FF8A1F', '#D86A0C', '#8E4206'), '#2E2A40', '#1C1830', botoes='#F3F5FF')
cast('tech2', ('#FFC08A', '#FF8A1F', '#D86A0C', '#8E4206'), '#C8642E', '#8A3E18', botoes='#F3F5FF')
def A_(n, P, K, C, q0, q1, U=.62, **k):
    P = P if isinstance(P, list) else [(q0, P)]; k.setdefault('sombra', .55); return Ator2(n, P, K, C if isinstance(C, list) else [(q0, C)], q0, q1, U=U, **k)
def grey(Q, k=1.):
    y = (Q.a @ np.array([.3, .59, .11], np.float32))[..., None]; Q.a = (Q.a * (1 - k) + (y * np.array([.96, .98, 1.06], np.float32)) * k).astype(np.float32)
def onscreen(Q, q, q0, q1, fn):
    if q0 <= q < q1: k = salta(q - q0, 1., .3, .5); Q.pinta(lambda c: fn(c, k), alfa=min(1, (q1 - q) / 5))
def big(Q, q, q0, q1, txt, y=400, t=170, cor='#FFD23F'):
    while skia.Font(fonte(), t).measureText(txt) > 900: t -= 2
    onscreen(Q, q, q0, q1, lambda c, k: (c.save(), c.translate(540, y), c.scale(k, k), letra(c, txt, 0, 0, t, cor, TR, .12), c.restore()))
def bubble(Q, q, q0, q1, txt, P, y=430, cor='#9B6BFF', x=540, t=104):
    """speech bubble at a fixed height, its tail follows the head"""
    if not q0 <= q < q1: return
    while skia.Font(fonte(), t).measureText(txt) > 780: t -= 2
    p = proj(q, P)[0]; k = salta(q - q0, 1., .3, .5); w = skia.Font(fonte(), t).measureText(txt) / 2 + 60; tx = min(max(float(p[0]) - x, -w * .8), w * .8)
    def d(c): c.save(); c.translate(x, y); c.scale(k, k); b = ret(-w, -t * .95, w, t * .85, 60); z = pol([(tx * .7 - 50, t * .7), (tx * .7 + 50, t * .7), (tx, t * .85 + 90)]); [c.drawPath(v, S(20)) for v in (z, b)]; [c.drawPath(v, F('#FFFFFF')) for v in (z, b)]; letra(c, txt, 0, -4, t, cor, TR, .10); c.restore()
    Q.pinta(d, alfa=min(1, (q1 - q) / 4))
def cloud(Q, q, q0, q1, fn, P, y=470, w=410, h=200):
    """thought cloud: fn(c) draws inside, in pixels around the centre"""
    if not q0 <= q < q1: return
    k = salta(q - q0, 1., .3, .5); p = proj(q, P)[0]
    def d(c):
        dots = [el(float(p[0]) + (540 - float(p[0])) * u, float(p[1]) - 60 + (y + h + 20 - float(p[1]) + 60) * u, r, r * .8) for u, r in ((.15, 16), (.6, 30))]; [(c.drawPath(z, S(18)), c.drawPath(z, F('#FFFFFF'))) for z in dots]
        c.save(); c.translate(540, y); c.scale(k, k); b = cur([(-w, .1 * h), (-w * .9, -h * .6), (-w * .45, -h * .92), (.1 * w, -h), (.65 * w, -h * .85), (.97 * w, -h * .35), (w, .3 * h), (.7 * w, .85 * h), (.05 * w, h), (-.6 * w, .85 * h)], True, .9); c.drawPath(b, S(20)); c.drawPath(b, F('#FFFFFF')); c.save(); c.clipPath(b, doAntiAlias=True); fn(c); c.restore(); c.restore()
    Q.pinta(d, alfa=min(1, (q1 - q) / 4))
def tears(c, s, q):
    for sx in (-1, 1):
        for i in range(2): t = ((q + i * 8 + 4 * sx) % 16) / 16.; x, y = sx * (.30 + .30 * t), .02 - .22 * math.sin(3.1 * t) + .45 * t; p = el(x, y, .045, .06); c.drawPath(p, S(.035, TR, 1 - t)); c.drawPath(p, F('#8DE4FF', 1 - t))
def glasses(c, cor='#1B2547'): [c.drawPath(el(sx * .17, .0, .15, .15), S(.038, cor)) for sx in (-1, 1)]; c.drawLine(-.03, 0, .03, 0, S(.038, cor))
def tie(c, cor='#E0202C'): z = pol([(-.055, .62), (.055, .62), (.095, 1.02), (0, 1.16), (-.095, 1.02)]); c.drawPath(z, S(.045)); c.drawPath(z, F(cor))
def savant(c, s, q): tie(c); glasses(c); m = cur([(-.17, .24), (-.07, .17), (0, .19), (.07, .17), (.17, .24), (.0, .25)], True); c.drawPath(m, F('#C8C6D8')); c.drawPath(m, S(.024))
def sock(c, x, y, k=1., cor='#D88A5E'): z = cur([(x - .07 * k, y), (x - .10 * k, y + .40 * k), (x - .05 * k, y + .62 * k), (x - .26 * k, y + .74 * k), (x - .24 * k, y + .84 * k), (x + .06 * k, y + .82 * k), (x + .10 * k, y + .42 * k), (x + .07 * k, y)], True, .8); c.drawPath(z, F(cor, .95)); c.drawPath(z, S(.034))
def held(fn): return lambda c, s, q: (fn(c, s, q))
def sockhand(side='E'): return lambda c, s, q: (sock(c, float(s.J[side][0]), float(s.J[side][1])), hand(c, s.J[side]))
def hathead(c, s, q): sock_hat(c, q)
def sock_hat(c, q): f = cur([(-.36, -.34), (-.30, -.62), (-.10, -.88), (.24, -.98), (.60, -.82), (.64, -.68), (.36, -.68), (.24, -.58), (.36, -.34), (0, -.46)], True, .8); c.drawPath(f, F('#D88A5E', .95)); c.drawPath(f, S(.045))
