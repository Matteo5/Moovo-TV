# Shared sets gathered from the first stories.
import os, sys; sys.path.insert(0, os.path.expanduser("~/shorts/longs/commun"))
from suite3d import *
def day(rot=200, f=2.5): mundo('ceu4_dia', rot=rot, amb='#9CBCFF', forca=1.1, chao='#8A90C8'); sol((-.45, .70, -.55), f, '#FFF0D0')
def stage(): pink(); floor('tabuas', '#A050B0', 1.3, .8); wall('#8A2E8A', '#742478', 2.7, 5.4, .45); spots((-1.6, 1.6), y=.6, z=4.2); key(fa=70, fb=60, fc_=20)
def court(pk=False):
    (pink if pk else night)(); room(*(('#8A2E8A', '#742478', '#B060C0') if pk else ('#5A4AC0', '#4E40AE', '#7A6AC8')), y=2.6); w = boards('jw', '#A8683A'); caixa('jb', (2.2, .8, 1.35), (0, 1.75, .67), w, eixo=2, bis=.05); caixa('jt', (2.4, .95, .10), (0, 1.75, 1.40), boards('jt', '#C88A54'), eixo=0, bis=.03); cil('je', .30, .05, (0, 1.32, .85), mat('je', '#FFD23F', rug=.35, met=.2), rot=(math.pi / 2, 0, 0), bis=.01)
    [cil('jc', .11, 3.8, (x, 2.3, 1.9), mat('jc', '#F3EBD8', rug=.6)) for x in (-1.75, 1.75)]; malha('jp', [(-2.1, 2.2, 3.8), (2.1, 2.2, 3.8), (0, 2.2, 4.6)], [(0, 1, 2)], mat('jc', '#F3EBD8', rug=.6)); caixa('jl', (4.2, .3, .14), (0, 2.25, 3.80), mat('je', '#FFD23F', rug=.35, met=.2), bis=.03); key(fc_=20)
TR3 = lambda c, r=.7, **k: mat('tr' + c, c, rug=r, **k)
def ground(c='#8A78C0', t=1.3): floor('terra', c, t, .5, (30, 20))
def conveyor(): caixa('cv', (6., .8, .16), (0, 1.1, .95), TR3('#1B2547', .8), bis=.05); caixa('cvs', (6., .84, .07), (0, 1.1, .88), TR3('#FFD23F', .5), bis=.02); [cil('cvl', .06, .9, (x, 1.1, .45), TR3('#5A6690', .4)) for x in (-2, -1, 0, 1, 2)]
def immeub(x, w, h, c, y=2.7):
    caixa('im', (w, 1., h), (x, y + .5, h / 2), mat('im' + c, c, rug=.85), bis=.03); g = np.random.RandomState(int(abs(x) * 10) + 3)
    for a in np.arange(-w / 2 + .22, w / 2 - .1, .34):
        for z in np.arange(.5, h - .2, .42): k = ('#FFD98A', '#8DE4FF', '#2A3270', '#FF9AD0', '#2A3270')[g.randint(5)]; caixa('iw', (.20, .05, .24), (x + a, y - .01, z), mat('iw' + k, k, emi=0 if k == '#2A3270' else 1.1), bis=0)
def bigphone(y=1.15, z=1.95):
    caixa('ph', (1.62, .18, 2.90), (0, y, z), mat('ph', '#141B36', rug=.30, esp=.6), bis=.12); caixa('phs', (1.46, .02, 2.70), (0, y - .10, z), mat('phs', '#1E50D8', emi=.35), bis=.02); cil('php', .85, .16, (0, y + .05, .08), mat('php', '#FFD23F', rug=.5), bis=.03); cil('php2', .60, .32, (0, y + .05, .20), mat('php2', '#7648D8', rug=.5), bis=.03)
def vault(pk=False):
    (pink if pk else night)(); floor('xadrez', '#C070D0' if pk else '#8A9CF0', 1.2, .5); wall(*(('#8A2E8A', '#742478') if pk else ('#3E4EA8', '#36449A')), 2.6, 5., .55, 24); m = mat('steel', '#A9B8E0', rug=.30, met=.4, esp=.6); d = mat('dks', '#141B36', rug=.6)
    cil('vf', 1.42, .30, (0, 2.55, 1.75), m, rot=(math.pi / 2, 0, 0), bis=.04, n=48); cil('vh', 1.18, .34, (0, 2.54, 1.75), d, rot=(math.pi / 2, 0, 0), n=48); [cil('bolt', .07, .10, (1.30 * math.cos(a), 2.38, 1.75 + 1.30 * math.sin(a)), mat('bolt', '#FFD23F', rug=.3), rot=(math.pi / 2, 0, 0)) for a in np.linspace(0, 6.283, 16, False)]
    v = vazio('door', (1.55, 2.30, 1.75)); v.rotation_euler = (0, 0, -1.05); cil('vd', 1.15, .26, (1.15, 0, 0), m, rot=(math.pi / 2, 0, 0), bis=.05, pai=v, n=48); JO.anel(.42, .05, (1.15, -.24, 0), mat('bolt', '#FFD23F', rug=.3), rot=(math.pi / 2, 0, 0), pai=v); [tubo('spk', [(1.15 - .42 * math.cos(a), -.24, -.42 * math.sin(a)), (1.15 + .42 * math.cos(a), -.24, .42 * math.sin(a))], .035, mat('bolt', '#FFD23F', rug=.3), pai=v) for a in (0, 1.047, 2.094)]; key(fc_=20)
GOLD = lambda: mat('gold', '#FFC93A', rug=.28, met=.35, esp=.7, emi=.10)
STONE, STONE2, SLATE = '#F6E2B4', '#E6CC98', '#5A78D0'
def plinth(x, y, h=1.05, w=.86, cushion=True):
    caixa('pl', (w, w * .8, h), (x, y, h / 2), mat('pl', '#2A2F8A', rug=.45, esp=.5), bis=.04); caixa('plt', (w + .10, w * .8 + .10, .07), (x, y, h + .02), GOLD(), bis=.02); caixa('plb', (w + .10, w * .8 + .10, .10), (x, y, .05), GOLD(), bis=.02)
    if cushion: caixa('cush', (w * .74, w * .56, .12), (x, y, h + .11), mat('cush', '#C2185B', rug=.9), bis=.05)
    luz((x, y - .5, h + 1.1), 14, '#FFF0C0', .2)
def gallery(wa='#3548B8', wb='#2C3CA4', fl='#8A9CF0', panel='#5A3AC8'):
    floor('xadrez', fl, 1.25, .5); y = 2.5; caixa('gw', (12, .12, 6), (0, y, 3), mat('gw' + wa, wa, rug=.85), bis=0); g = GOLD()
    for x in (-2.7, -1.35, 1.35, 2.7): caixa('pil', (.26, .16, 4.6), (x, y - .10, 2.3), mat('pil', '#F3EBD8', rug=.6), bis=.03); caixa('cap', (.40, .22, .16), (x, y - .12, 4.55), g, bis=.03); caixa('bas', (.38, .22, .22), (x, y - .12, .11), g, bis=.03)
    for x in (-2.02, 0, 2.02): w_ = 1.0 if x else 2.1; caixa('pf', (w_, .06, 2.5), (x, y - .07, 2.6), g, bis=.03); caixa('pi', (w_ - .16, .08, 2.34), (x, y - .08, 2.6), mat('pi' + panel, panel, rug=.8), bis=.01)
    caixa('corn', (12, .3, .22), (0, y - .1, 4.75), g, bis=.05); caixa('skt', (12, .16, .34), (0, y - .08, .17), mat('skt' + wb, wb, rug=.6), bis=.03)
    [torno('sc', [(.001, -.09), (.07, -.05), (.09, 0), (.07, .05), (.001, .09)], (x, y - .28, 3.0), mat('sc', '#FFE9A8', emi=2.2), n=14) for x in (-1.35, 1.35)]; key(fc_=26)
def rope(x0, x1, y=.25):
    n = 3; g = GOLD(); X = np.linspace(x0, x1, n)
    for x in X: cil('post', .035, .85, (x, y, .42), g); cil('pb', .13, .05, (x, y, .025), g); torno('pk', [(.001, -.06), (.05, 0), (.001, .06)], (x, y, .88), g, n=12)
    for a, b in zip(X, X[1:]): tubo('rop', [(a + (b - a) * t, y, .80 - .75 * t * (1 - t)) for t in np.linspace(0, 1, 9)], .035, mat('rop', '#E0202C', rug=.8))
def immeuble(x, y, w, h, c, n=3):
    caixa('im', (w, 1., h), (x, y + .5, h / 2), mat('im' + c, c, rug=.9), bis=.03); caixa('imr', (w + .1, 1.1, .14), (x, y + .48, h), mat('st2', STONE2, rug=.9), bis=.03); malha('imm', [(x - w / 2, y, h + .06), (x + w / 2, y, h + .06), (x + w / 2 - .2, y + .7, h + .9), (x - w / 2 + .2, y + .7, h + .9)], [(0, 1, 2, 3)], mat('mans', SLATE, rug=.7))
    for i in range(n):
        for z in np.arange(1.75, h - .3, 1.0): caixa('iw', (w / n * .45, .08, .62), (x - w / 2 + w / n * (i + .5), y - .01, z), mat('iw', '#4A66D0', rug=.2, emi=.2), bis=.01); caixa('ib', (w / n * .6, .16, .05), (x - w / 2 + w / n * (i + .5), y - .06, z - .36), mat('bs', '#1B2547'))
    caixa('aw', (w * .8, .5, .10), (x, y - .22, 1.22), mat('aw' + c, '#E0202C', rug=.8), r=(.35, 0, 0), bis=.02); caixa('sh', (w * .7, .06, .95), (x, y - .01, .55), mat('sh', '#FFE9A8', emi=.4), bis=.02)
def street(rot=200):
    day(rot); floor('terra', '#A8A0E8', 1.45, .5, (30, 20)); [immeuble(x, 2.7, 1.9, h, c) for x, h, c in ((-3.9, 4.2, '#E8B8D0'), (-1.95, 4.8, '#F0D8A8'), (0, 4.4, '#C8C0F4'), (1.95, 5.0, '#F4C8A0'), (3.9, 4.3, '#D0D8F8'))]
    caixa('trot', (14, 1.2, .12), (0, 2.1, .06), mat('trot', '#E0D4F4', rug=.9), bis=.03); caixa('ligne', (.9, .12, .02), (-1.5, .1, .01), mat('lig', '#FFFFFF')); caixa('ligne', (.9, .12, .02), (.9, .1, .01), mat('lig', '#FFFFFF')); cil('lmp', .05, 3.0, (-1.05, 1.65, 1.5), mat('bs', '#1B2547')); torno('lmg', [(.001, -.18), (.12, -.10), (.16, .06), (.001, .22)], (-1.05, 1.65, 3.15), mat('lmg', '#FFE9A8', emi=1.2), n=12); key(y=-2.2, fa=60, fb=50)
