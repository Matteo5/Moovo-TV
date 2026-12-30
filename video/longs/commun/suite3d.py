# Shared 3D blocks of the long stories.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/commun'))
from moovo3d import *
NUIT = dict(amb='#5A78F4', forca=1.05, chao='#1C2D5E'); MAG = dict(amb='#A04AE0', forca=.95, chao='#8A2A6E'); JOUR = dict(amb='#7A90F8', forca=1.05, chao='#3A4A9E')
def key(a='#FFE2AE', b='#CFE0FF', c='#FF7AC0', y=-1.7, fa=60, fb=44, fc_=30):
    luz((-1.6, y, 2.7), fa, a, .5); luz((1.7, y, 2.4), fb, b, .5); luz((0, 2.0, 3.0), fc_, c, .4)
def night(rot=150, f=2.0): mundo('ceu4_noite', rot=rot, **NUIT); sol((-.50, .55, -.66), f, '#B8CCFF')
def pink(rot=40, f=2.3): mundo('ceu4_por', rot=rot, **MAG); sol((-.50, .55, -.66), f, '#FFB890')
def day(rot=200, f=2.8): mundo('ceu4_por', rot=rot, **JOUR); sol((-.45, .70, -.55), f, '#FFD8A8')
def room(wa, wb, fl, rail='#FFD23F', y=2.4): floor('tabuas', fl, 1.3, .8); wall(wa, wb, y, 5., .30); caixa('ski', (14, .16, .30), (0, y - .08, .15), mat('ski', '#1B2547', rug=.6), bis=.03); rail and caixa('rl', (14, .10, .08), (0, y - .07, 1.15), mat('rlg' + rail, rail, rug=.5))
def slope(y): return max(0., .42 * (y - 2.2))
def hill(gcol, tex=1.35):
    floor('terra', gcol, tex, .5, (28, 8)); g = mtex('hill' + gcol, 'terra', (.5, .5), rug=.95, tinta=gcol, cor_mul=tex); malha('hill', [(-16, 2.2, -.01), (16, 2.2, -.01), (16, 16, .42 * 13.8), (-16, 16, .42 * 13.8)], [(0, 1, 2, 3)], g, uv=None)
def house(x, y, s, wallc, roofc, lit=None):
    z = slope(y); W, D_, H = 1.15 * s, 1.0 * s, 1.0 * s; caixa('hw', (W, D_, H + .5), (x, y, z + H / 2 - .25), mat('hw' + wallc, wallc, rug=.9), bis=.02); a, b, h = W / 2 + .12 * s, D_ / 2 + .10 * s, .72 * s; z0 = z + H - .02
    malha('roof', [(x - a, y - b, z0), (x + a, y - b, z0), (x + a, y + b, z0), (x - a, y + b, z0), (x, y - b, z0 + h), (x, y + b, z0 + h)], [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5), (0, 3, 2, 1)], mat('ro' + roofc, roofc, rug=.8))
    caixa('chim', (.16 * s, .16 * s, .46 * s), (x + .32 * s, y + .1, z0 + h * .62), mat('chim', '#8A5A6A', rug=.9), bis=.01); caixa('door', (.24 * s, .06, .50 * s), (x + .30 * s, y - D_ / 2, z + .25 * s), mat('hd', '#5A2E4A', rug=.8), bis=.01)
    if lit: caixa('hwin', (.34 * s, .06, .32 * s), (x - .20 * s, y - D_ / 2, z + .55 * s), mat('hwin' + lit, lit, emi=1.0), bis=.02)
WC = ('#8FA4F0', '#B8A0F0', '#7FC0E8', '#A0B0F4', '#C4A4E8', '#8CB4F0', '#B0A8F4'); RC = ('#C23A8C', '#FF8A1F', '#7648D8', '#E0B030', '#C23A8C', '#FF8A1F', '#7648D8')
def pine(x, y, s, c='#3A5AC0'): z = slope(y); cil('trunk', .07 * s, .6 * s, (x, y, z + .3 * s), mat('trunk', '#6A4A5A')); cil('pine', .52 * s, 1.5 * s, (x, y, z + 1.2 * s), mat('pine' + c, c, rug=.95), r2=.02)
def tv_camera(p, rot):
    v = vazio('tvcam', p); v.rotation_euler = (0, 0, rot); b = mat('cambody', '#3E5AA8', rug=.45, esp=.5); d = mat('camdark', '#17203F', rug=.4, esp=.5); w = mat('camw', '#E8EDFF', rug=.4)
    caixa('body', (.40, .78, .44), (0, 0, 1.38), b, bis=.05, pai=v); caixa('band', (.42, .10, .46), (0, .12, 1.38), w, bis=.02, pai=v); cil('lens', .13, .30, (0, -.52, 1.38), d, rot=(math.pi / 2, 0, 0), bis=.01, pai=v); cil('glass', .10, .02, (0, -.68, 1.38), mat('glass', '#6FD0FF', rug=.08, esp=1., emi=.35), rot=(math.pi / 2, 0, 0), pai=v)
    caixa('finder', (.16, .34, .14), (0, .10, 1.68), d, bis=.02, pai=v); cil('tally', .035, .04, (0, -.12, 1.68), mat('tally', '#FF3D3D', emi=2.2), pai=v); [tubo('tri', [(x * .15, y * .15, 1.16), (x, y, 0)], .026, d, pai=v) for x, y in ((-.42, -.34), (.42, -.34), (0, .50))]
def spots(xs, y=.3, z=3.5):
    for x in xs: cil('can', .13, .30, (x, y, z), mat('can', '#141B36'), rot=(.5, 0, 0), bis=.02); cil('lens', .11, .02, (x, y - .08, z - .15), mat('lens', '#FFF2C8', emi=2.), rot=(.5, 0, 0))
def desk(p, w=2.4, c='#7648D8', top='#F3F5FF', h=.95): x, y, z = p; caixa('dk', (w, .7, h), (x, y, z + h / 2), mat('dk' + c, c, rug=.5), bis=.06); caixa('dkt', (w + .16, .84, .09), (x, y, z + h + .03), mat('dkt' + top, top, rug=.4), bis=.03); caixa('dkb', (w - .3, .02, .12), (x, y - .36, z + h * .55), mat('dkb', '#FFD23F', rug=.4))
def bed(p, c='#FF3EA5'): x, y, z = p; w = boards('bw', '#8A5A3A'); caixa('bf', (1.5, 2.0, .30), (x, y, z + .25), w, bis=.04); caixa('bm', (1.44, 1.9, .24), (x, y, z + .48), mat('bm', '#F3F5FF', rug=.9), bis=.08); caixa('bc', (1.52, 1.25, .28), (x, y - .33, z + .49), mat('bc' + c, c, rug=.9), bis=.09); caixa('bh', (1.6, .12, 1.0), (x, y + 1.0, z + .6), w, bis=.05); caixa('bp', (.9, .4, .18), (x, y + .72, z + .68), mat('bm', '#F3F5FF', rug=.9), bis=.08)
def drawers(p, c='#C88A54', out=(.0, .32, .14)):
    x, y, z = p; w = boards('dr', c, 1.6, .8); k = mat('kn', '#FFD23F', rug=.3); caixa('db', (1.3, .55, 1.25), (x, y, z + .62), w, bis=.03)
    for i, o in enumerate(out): zz = z + .24 + i * .38; caixa('d1', (1.12, .50, .32), (x, y - .06 - o, zz), boards('dr2', '#E0A468', 1.6, .8), bis=.02); [cil('dk', .035, .05, (x + s * .3, y - .33 - o, zz), k, rot=(math.pi / 2, 0, 0)) for s in (-1, 1)]
