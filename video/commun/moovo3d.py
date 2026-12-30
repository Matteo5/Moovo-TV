# Shared 3D kit: old TV set, floors, plank walls, light bulbs in the logo colours.
from kit import *
import natureza as N, joias as JO
from pecas3 import letreiro
TRAIL = ('#1EC8FF', '#9B6BFF', '#FF3EA5', '#FF8A1F', '#FFD23F')

def tv(p, colours=('#20263A',), glow=.4, s=1., rot=0, ears=True):
    v = vazio('tvset', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot)
    wood = mtex('tvwood', 'tabuas', (1.3, 1.3), alt='tabuas', fb=.25, rug=.45, esp=.4, tinta='#C8794A', cor_mul=1.25); dark = mat('tvdark', '#141B36', rug=.4, esp=.5); knob = mat('knob', '#F3F5FF', rug=.3)
    caixa('set', (1.20, .62, .92), (0, 0, .53), wood, bis=.06, pai=v); caixa('bezel', (.86, .05, .72), (-.12, -.31, .54), dark, bis=.05, pai=v); n = len(colours)
    for i, c in enumerate(colours): caixa('bar', (.74 / n, .03, .60), (-.12 - .37 + .74 / n * (i + .5), -.335, .54), mat('bar' + c, c, emi=glow), bis=0, pai=v)
    for k in (.70, .50): cil('knob', .055, .05, (.455, -.325, k), knob, rot=(math.pi / 2, 0, 0), bis=.008, pai=v)
    if ears: [tubo('ear', [(0, .05, .99), (sx * .42, .1, 1.50)], .013, knob, pai=v) for sx in (-1, 1)]
    return v
def boards(nome, cor, mul=1.7, esc=.6): return mtex(nome + cor, 'tabuado9', (esc, esc), alt='tabuado9_alt', fb=.5, rug=.75, tinta=cor, cor_mul=mul)
def floor(tex, cor, mul=1.2, esc=.55, size=(18, 14)): caixa('floor', (*size, .2), (0, 1.5, -.1), mtex('floor' + cor, tex, (esc, esc), rug=.5, esp=.3, tinta=cor, cor_mul=mul), bis=0)
def wall(cA, cB, y=2.4, h=5., w=.30, n=36):
    a, b = mat('wA' + cA, cA, rug=.9), mat('wB' + cB, cB, rug=.9)
    for i in range(n): caixa('strip', (w, .10, h), (-w * n / 2 + w * (i + .5), y, h / 2), a if i % 2 else b, eixo=2, bis=.004)
def bulbs(pts, r=.055, emi=2.0):
    for i, P in enumerate(pts): k = TRAIL[i % 5]; torno('bulb', [(.001, -r), (r * .75, -r * .65), (r, 0), (r * .75, r * .65), (.001, r)], P, mat('bulb' + k, k, emi=emi), n=14)
def frame_bulbs(x, y, z, W, H, n=26):
    out = []
    for i in range(n):
        t = i / n * 2 * (W + H); a, b = x - W / 2, z + H / 2
        for d, ux, uz in ((W, 1, 0), (H, 0, -1), (W, -1, 0), (H, 0, 1)):
            m = min(t, d); a += ux * m; b += uz * m; t -= m
            if t <= 0: break
        out.append((a, y, b))
    bulbs(out)
def lamp(p, h=1.5, cor='#FFD9A0', forca=30):
    x, y, z = p; m = mat('lampm', '#1B2547', rug=.5); cil('base', .17, .05, (x, y, z + .025), m, bis=.01); tubo('stem', [(x, y, z), (x, y, z + h)], .022, m); cil('shade', .30, .34, (x, y, z + h + .10), mat('shade' + cor, cor, rug=.8, emi=1.1), r2=.18, bis=.01); luz((x, y - .25, z + h), forca, cor, .3)
def sofa(p, cor, w=1.7):
    x, y, z = p; m = mat('sofa' + cor, cor, rug=.9); caixa('seat', (w, .75, .42), (x, y, z + .25), m, bis=.10); caixa('back', (w, .26, .75), (x, y + .36, z + .62), m, bis=.12); [caixa('arm', (.24, .78, .62), (x + s * w / 2, y, z + .33), m, bis=.10) for s in (-1, 1)]
def picture(x, y, z, w, h, cor, ci): caixa('fr', (w, .06, h), (x, y, z), mat('fr', '#FFD23F', rug=.5), bis=.02); caixa('fi', (w - .12, .07, h - .12), (x, y - .01, z), mat('fi' + ci, ci, rug=.8), bis=0)
