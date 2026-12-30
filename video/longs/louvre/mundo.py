import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
import plano
from suite3d import *
def day(rot=200, f=2.5): mundo('ceu4_dia', rot=rot, amb='#9CBCFF', forca=1.1, chao='#8A90C8'); sol((-.45, .70, -.55), f, '#FFF0D0')
GOLD = lambda: mat('gold', '#FFC93A', rug=.28, met=.35, esp=.7, emi=.10)
STONE, STONE2, SLATE = '#F6E2B4', '#E6CC98', '#5A78D0'
def crown(p, s=1., squash=1., tilt=(0, 0, 0)):
    """the lost crown: band, eight leaf arches, orb and cross, emeralds and diamonds"""
    v = vazio('crown', p); v.scale = (s, s, s * squash); v.rotation_euler = tilt; g = GOLD(); em = mat('emer', '#1FE08A', rug=.1, emi=.9); di = mat('dia', '#EAF8FF', rug=.05, emi=1.5)
    cil('band', .30, .13, (0, 0, .065), g, bis=.02, pai=v); JO.anel(.305, .022, (0, 0, .01), g, pai=v); JO.anel(.305, .022, (0, 0, .125), g, pai=v)
    for i in range(8):
        a = math.pi / 4 * i + .2; cx, sy = math.cos(a), math.sin(a); tubo('arch', [(.29 * cx, .29 * sy, .12), (.36 * cx, .36 * sy, .27), (.30 * cx, .30 * sy, .42), (.14 * cx, .14 * sy, .47), (.03 * cx, .03 * sy, .43)], .030, g, pai=v)
        torno('em', [(.001, -.045), (.040, -.02), (.045, 0), (.040, .02), (.001, .045)], (.305 * cx, .305 * sy, .066), em, n=10, pai=v); b = a + math.pi / 8; torno('di', [(.001, -.03), (.028, 0), (.001, .03)], (.305 * math.cos(b), .305 * math.sin(b), .066), di, n=8, pai=v); torno('di', [(.001, -.034), (.032, 0), (.001, .034)], (.385 * cx, .385 * sy, .28), di, n=8, pai=v)
    torno('orb', [(.001, -.07), (.05, -.05), (.07, 0), (.05, .05), (.001, .07)], (0, 0, .52), em, n=16, pai=v); caixa('cr1', (.035, .035, .16), (0, 0, .66), di, bis=.005, pai=v); caixa('cr2', (.12, .035, .035), (0, 0, .67), di, bis=.005, pai=v); return v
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
def pal(x, w, h, y=3.0, n=4):
    """a wing of the palace: stone, tall windows, slate roof"""
    s = mat('st', STONE, rug=.9); s2 = mat('st2', STONE2, rug=.9); caixa('pw', (w, 1., h), (x, y + .5, h / 2), s, bis=.03); [caixa('pc', (w + .16, 1.1, .14), (x, y + .48, z), s2, bis=.03) for z in (h * .36, h)]
    malha('mans', [(x - w / 2 - .05, y, h + .06), (x + w / 2 + .05, y, h + .06), (x + w / 2 - .15, y + .7, h + 1.0), (x - w / 2 + .15, y + .7, h + 1.0)], [(0, 1, 2, 3)], mat('mans', SLATE, rug=.7))
    for i in range(n):
        xx = x - w / 2 + w / n * (i + .5); ww = w / n * .46
        for z, hh in ((h * .18, h * .24), (h * .66, h * .40)): caixa('wf', (ww + .14, .08, hh + .14), (xx, y - .02, z), s2, bis=.02); caixa('wi', (ww, .10, hh), (xx, y - .03, z), mat('wi', '#3A56C0', rug=.2, emi=.12), bis=.0); caixa('wc', (.03, .12, hh), (xx, y - .03, z), mat('wcx', '#FFF6E0')); caixa('wc', (ww, .12, .03), (xx, y - .03, z), mat('wcx', '#FFF6E0'))
def pyramid(y=2.0, r=1.9, h=2.3):
    g = mat('pyg', '#7FD0FF', rug=.12, esp=.9, emi=.25); malha('pyr', [(-r, y - r * .7, 0), (r, y - r * .7, 0), (r, y + r * .7, 0), (-r, y + r * .7, 0), (0, y, h)], [(0, 1, 4), (1, 2, 4), (3, 0, 4)], g); m = mat('pyl', '#F3F8FF', rug=.4, emi=.2); A, B, C_ = np.array([-r, y - r * .7, 0]), np.array([r, y - r * .7, 0]), np.array([0, y, h])
    for t in np.linspace(0, 1, 7):
        for a, b in ((A + (B - A) * t, A + (C_ - A) * t if 0 else C_ + (B - C_) * t), (A + (B - A) * t, C_ + (A - C_) * (1 - t))): tubo('ln', [tuple(a + [0, -.02, .01]), tuple(b + [0, -.02, .01])], .014, m)
    tubo('ln', [tuple(A), tuple(C_)], .03, m); tubo('ln', [tuple(B), tuple(C_)], .03, m)
def cour(): day(200); floor('terra', '#C8B0E0', 1.5, .5, (30, 20)); pal(-3.4, 3.6, 3.4); pal(3.4, 3.6, 3.4); pal(0, 3.0, 4.0, 3.4, 3); key(y=-2.2, fa=60, fb=50)
def P1(): cour(); pyramid()
def P2(): cour(); pyramid(2.2, 1.5, 1.9); caixa('dg', (1.5, .10, .40), (1.15, 1.0, 2.30), mat('dg', '#1B2A66', rug=.6), bis=.04); letreiro('OUVERT', (1.15, .93, 2.30), 1.1, '#8DF0A0'); [tubo('dgp', [(1.15 + s * .6, 1.0, 0), (1.15 + s * .6, 1.0, 2.3)], .035, mat('pst', '#1B2547')) for s in (-1, 1)]
BAL = (1.35, 2.35, 3.05)
def quay(truck=True, lift=True):
    day(200); floor('terra', '#A8A0E8', 1.45, .5, (30, 20)); s = mat('st', STONE, rug=.9); s2 = mat('st2', STONE2, rug=.9); y = 2.9; caixa('qw', (14, .5, 6.2), (0, y + .25, 3.1), s, bis=0); [caixa('ql', (14, .04, .035), (0, y - .01, .45 + .42 * i), s2) for i in range(13)]; caixa('qc', (14, .7, .2), (0, y + .05, 6.2), s2, bis=.04); caixa('qb', (14, .64, .16), (0, y + .05, BAL[2] - .15), s2, bis=.04)
    for x in (-2.6, -.6, 1.35, 3.3):
        for z, hh in ((1.35, 1.2), (4.15, 1.9)): caixa('wf', (.98, .10, hh + .2), (x, y - .02, z), s2, bis=.03); caixa('wi', (.76, .12, hh), (x, y - .03, z), mat('wi', '#3A56C0', rug=.2, emi=.15)); caixa('wc', (.04, .14, hh), (x, y - .03, z), mat('wcx', '#FFF6E0')); caixa('wc', (.76, .14, .04), (x, y - .03, z), mat('wcx', '#FFF6E0'))
    caixa('bf', (1.5, .75, .12), (BAL[0], y - .35, BAL[2] - .06), s2, bis=.03); caixa('br', (1.5, .08, .07), (BAL[0], y - .70, BAL[2] + .55), GOLD(), bis=.02); [cil('bs', .025, .55, (BAL[0] - .7 + .14 * i, y - .70, BAL[2] + .28), mat('bs', '#1B2547')) for i in range(11)]
    if truck:
        w = mat('trk', '#F3F5FF', rug=.35, esp=.5); d = mat('trd', '#1B2547', rug=.5); caixa('bed', (2.1, .95, .18), (-.75, 1.25, .62), d, bis=.03); caixa('cab', (.80, .95, 1.10), (-2.0, 1.25, 1.02), w, bis=.10); caixa('cwi', (.46, .97, .40), (-2.0, 1.24, 1.25), mat('cwi', '#3A56C0', rug=.15, emi=.2), bis=.03); caixa('cst', (.82, .97, .10), (-2.0, 1.24, .82), mat('cst', '#FF8A1F', rug=.5)); caixa('gir', (.20, .16, .12), (-2.0, 1.25, 1.63), mat('gir', '#FF9A2A', emi=2.), bis=.03)
        for x in (-2.0, -.95, -.35): cil('whl', .27, .18, (x, .78, .27), d, rot=(math.pi / 2, 0, 0), bis=.03); cil('hub', .12, .19, (x, .775, .27), mat('hub', '#C8D4F0', rug=.3), rot=(math.pi / 2, 0, 0))
        caixa('mbox', (.7, .8, .55), (-1.0, 1.25, .98), mat('mbox', '#FF8A1F', rug=.6), bis=.04)
    if lift:
        a, b = np.array([-.35, 1.35, .85]), np.array([1.05, 2.15, BAL[2] + .15]); al = mat('alu', '#DCE6FF', rug=.25, met=.3); n = np.array([.0, .30, .0]); [tubo('rail', [tuple(a + k * n), tuple(b + k * n)], .040, al) for k in (-.5, .5)]; [tubo('rung', [tuple(a + (b - a) * t - .5 * n), tuple(a + (b - a) * t + .5 * n)], .022, al) for t in np.linspace(.03, 1, 15)]; cil('lb', .22, .30, (-.35, 1.35, .82), mat('trd', '#1B2547'))
    for x, yy in ((-1.7, .15), (.55, .55), (1.9, .25)): cone(x, yy)
    key(y=-2.2, fa=60, fb=50)
def cone(x, y): cil('cn', .17, .50, (x, y, .28), mat('cn', '#FF6A1F', rug=.6), r2=.03); cil('cnw', .125, .10, (x, y, .30), mat('cnw', '#FFFFFF', rug=.6), r2=.10); caixa('cnb', (.40, .40, .05), (x, y, .025), mat('cn', '#FF6A1F', rug=.6), bis=.02)
def T1(): quay()
def T2(): quay()
def T3(): quay()
def A3(): quay(True, True)
def W1():
    day(200); s = mat('st', STONE, rug=.9); s2 = mat('st2', STONE2, rug=.9); floor('tabuas', '#E8D0A0', 1.2, .8); caixa('ww', (12, .4, 6), (0, 1.9, 3), s, bis=0); [caixa('wl', (12, .04, .04), (0, 1.69, .35 + .5 * i), s2) for i in range(11)]; caixa('wfr', (2.5, .16, 3.5), (0, 1.66, 1.75), s2, bis=.05); caixa('wgl', (2.1, .18, 3.1), (0, 1.64, 1.70), mat('wgl', '#4A6AE0', rug=.12, esp=.8, emi=.2)); m = mat('wcx', '#FFF6E0'); caixa('wv', (.09, .22, 3.1), (0, 1.62, 1.7), m, bis=.01); [caixa('wh', (2.1, .22, .07), (0, 1.62, z), m, bis=.01) for z in (1.1, 2.2)]
    caixa('rl', (6, .08, .08), (0, -.55, .62), GOLD(), bis=.02); [cil('rb', .03, .6, (-2.9 + .24 * i, -.55, .31), mat('bs', '#1B2547')) for i in range(25)]; key(y=-1.9, fa=60, fb=50, fc_=5)
def A1(): night(150, 1.5); gallery(); plinth(0, .55); crown((0, .55, 1.22), 1.0)
def A2(): pink(); gallery('#9A2E8A', '#742478', '#D88AE0', '#C23A8C'); plinth(0, .75)
def G1(): night(150, 1.5); gallery(); plinth(-.52, 1.35); plinth(.52, 1.35); crown((-.52, 1.35, 1.22), .8); necklace(.52, 1.35)
def necklace(x, y): v = vazio('nk', (x, y, 1.42)); v.rotation_euler = (1.1, 0, 0); JO.anel(.22, .022, (0, 0, 0), GOLD(), pai=v); [torno('sp', [(.001, -.05), (.045, 0), (.001, .05)], (.22 * math.cos(a), .22 * math.sin(a), 0), mat('sapp', '#3A7BFF', rug=.1, emi=1.), n=10, pai=v) for a in np.linspace(0, 6.28, 11)[:-1]]
def G2(): pink(); gallery('#9A2E8A', '#742478', '#D88AE0', '#C23A8C'); plinth(0, .55); crown((0, .55, 1.22), .9)
def G3(): pink(); gallery('#9A2E8A', '#742478', '#D88AE0', '#C23A8C'); plinth(-1.25, 1.5, cushion=False); plinth(1.25, 1.5, cushion=False)
def J2(): night(150, 1.5); gallery(); [plinth(x, y) for x, y in ((-1.05, 1.0), (1.05, 1.0))]; rope(-1.9, 1.9, .2)
def Z1(): night(150, 1.5); gallery(); plinth(0, 1.35); crown((0, 1.35, 1.22), 1.0)
def immeuble(x, y, w, h, c, n=3):
    caixa('im', (w, 1., h), (x, y + .5, h / 2), mat('im' + c, c, rug=.9), bis=.03); caixa('imr', (w + .1, 1.1, .14), (x, y + .48, h), mat('st2', STONE2, rug=.9), bis=.03); malha('imm', [(x - w / 2, y, h + .06), (x + w / 2, y, h + .06), (x + w / 2 - .2, y + .7, h + .9), (x - w / 2 + .2, y + .7, h + .9)], [(0, 1, 2, 3)], mat('mans', SLATE, rug=.7))
    for i in range(n):
        for z in np.arange(1.75, h - .3, 1.0): caixa('iw', (w / n * .45, .08, .62), (x - w / 2 + w / n * (i + .5), y - .01, z), mat('iw', '#4A66D0', rug=.2, emi=.2), bis=.01); caixa('ib', (w / n * .6, .16, .05), (x - w / 2 + w / n * (i + .5), y - .06, z - .36), mat('bs', '#1B2547'))
    caixa('aw', (w * .8, .5, .10), (x, y - .22, 1.22), mat('aw' + c, '#E0202C', rug=.8), r=(.35, 0, 0), bis=.02); caixa('sh', (w * .7, .06, .95), (x, y - .01, .55), mat('sh', '#FFE9A8', emi=.4), bis=.02)
def street(rot=200):
    day(rot); floor('terra', '#A8A0E8', 1.45, .5, (30, 20)); [immeuble(x, 2.7, 1.9, h, c) for x, h, c in ((-3.9, 4.2, '#E8B8D0'), (-1.95, 4.8, '#F0D8A8'), (0, 4.4, '#C8C0F4'), (1.95, 5.0, '#F4C8A0'), (3.9, 4.3, '#D0D8F8'))]
    caixa('trot', (14, 1.2, .12), (0, 2.1, .06), mat('trot', '#E0D4F4', rug=.9), bis=.03); caixa('ligne', (.9, .12, .02), (-1.5, .1, .01), mat('lig', '#FFFFFF')); caixa('ligne', (.9, .12, .02), (.9, .1, .01), mat('lig', '#FFFFFF')); cil('lmp', .05, 3.0, (-1.05, 1.65, 1.5), mat('bs', '#1B2547')); torno('lmg', [(.001, -.18), (.12, -.10), (.16, .06), (.001, .22)], (-1.05, 1.65, 3.15), mat('lmg', '#FFE9A8', emi=1.2), n=12); key(y=-2.2, fa=60, fb=50)
def F1(): street()
def F2(): street(); crown((0, .45, .05), 1.4, .72, (.30, .12, .4))
def S1(): street(160)
def S2(): street()
def K1():
    night(60, .5); floor('terra', '#5A64A8', 1.1, .5, (24, 18)); caixa('kw', (14, .2, 5), (0, 3.0, 2.5), mat('kw', '#3A4488', rug=.95)); caixa('kc', (14, 7, .3), (0, 0.8, 3.9), mat('kc', '#2A3268', rug=.95)); caixa('ks', (14, .04, .30), (0, 2.88, 1.0), mat('ks', '#FFD23F', rug=.7))
    for x in (-1.75, 1.75): caixa('kp', (.42, .42, 3.8), (x, 1.9, 1.9), mat('kp', '#5A68B8', rug=.9), bis=.03); [caixa('kb', (.44, .44, .14), (x, 1.9, .3 + .28 * i), mat('kb%d' % (i % 2), ('#FFD23F', '#1B2547')[i % 2], rug=.7), bis=.01) for i in range(4)]
    caixa('ps', (.80, .06, .80), (.0, 2.85, 2.75), mat('ps', '#1E6CFF', rug=.4, emi=.6), bis=.05); letreiro('P', (.0, 2.78, 2.75), .40, '#FFFFFF')
    for x, c in ((-.95, '#9B6BFF'), (1.05, '#1EC8FF')): caixa('car', (1.2, .9, .42), (x, 2.4, .42), mat('car' + c, c, rug=.3, esp=.6), bis=.10); caixa('cat', (.74, .8, .34), (x, 2.4, .76), mat('car' + c, c, rug=.3), bis=.10); caixa('cag', (.62, .82, .22), (x, 2.38, .76), mat('cag', '#1B2547', rug=.15), bis=.03); [cil('caw', .18, .12, (x + s * .38, 1.95, .19), mat('trd', '#141B36'), rot=(math.pi / 2, 0, 0)) for s in (-1, 1)]
    [caixa('neon', (1.3, .12, .06), (x, .9, 3.70), mat('neon', '#DCE8FF', emi=3.)) for x in (-1.1, 1.1)]; luz((-1.1, .4, 3.2), 50, '#CFE0FF', .4); luz((1.1, .2, 3.2), 40, '#CFE0FF', .4); luz((0, -1.8, 1.8), 26, '#FFD890', .5)
def control(pinkk=False):
    (pink if pinkk else night)(); room(*(('#8A2E8A', '#742478', '#B060C0') if pinkk else ('#2C3FA0', '#26378E', '#5A6AD0')), y=2.5)
def bank():
    f = mat('mf', '#141B36', rug=.4, esp=.5)
    for i in range(3):
        for j in range(2): caixa('mon', (1.05, .14, .74), (-1.12 + 1.12 * i, 2.30, 1.95 + .80 * j), f, bis=.04)
    desk((0, 1.55, 0), 3.4, '#7648D8', '#F3F5FF', .85); [caixa('btn', (.09, .09, .03), (-1.2 + .16 * i, 1.35, .95), mat('btn' + TRAIL[i % 5], TRAIL[i % 5], emi=1.4), bis=.01) for i in range(16)]; key(fc_=20)
def A4(): control(); bank()
def R1(): control(); f = mat('mf', '#141B36', rug=.4, esp=.5); [caixa('mon', (1.60, .16, 1.20), (x, 2.28, 2.95), f, bis=.05) for x in (-.88, .88)]; desk((0, 1.75, 0), 3.4, '#7648D8', '#F3F5FF', .85); [caixa('btn', (.09, .09, .03), (-1.2 + .16 * i, 1.55, .95), mat('btn' + TRAIL[i % 5], TRAIL[i % 5], emi=1.4), bis=.01) for i in range(16)]; key(fc_=20)
def login(): caixa('mon', (2.50, .16, 1.80), (0, 2.20, 2.55), mat('mf', '#141B36', rug=.4, esp=.5), bis=.06); caixa('mst', (.3, .2, 1.2), (0, 2.3, 1.1), mat('mf', '#141B36')); desk((0, 1.75, 0), 3.0, '#7648D8', '#F3F5FF', .85); caixa('kbd', (.95, .30, .05), (0, 1.55, .93), mat('kbd', '#1B2547', rug=.5), bis=.02); key(fc_=20)
def M1(): control(); login()
def M2(): control(True); login()
def C1():
    night(60, 1.5); room('#1E9AA8', '#1A8C9A', '#8A9AE0'); desk((0, .55, 0), 2.6, '#7648D8', '#F3F5FF', .85); crown((.05, .50, .93), .95, .62, (.16, .30, .5)); caixa('sgn', (1.7, .08, .46), (0, 2.28, 2.95), mat('sgn', '#1B2A66', rug=.6), bis=.05); letreiro('ATELIER', (0, 2.20, 2.95), 1.15, '#FFD23F')
    for i, (x, c, h) in enumerate(((-1.05, '#1EC8FF', .26), (-.88, '#FFD23F', .18), (1.05, '#FF8A1F', .28))): cil('pot', .07, h, (x, .60, .93 + h / 2), mat('pot' + c, c, rug=.35), bis=.01)
    luz((0, -.3, 2.2), 26, '#FFF6D8', .2); key(fc_=20)
def B1():
    pink(); floor('tabuas', '#A050B0', 1.3, .8); wall('#8A2E8A', '#742478', 2.7, 5.4, .45); caixa('bb', (2.9, .16, 2.2), (0, 2.25, 3.02), mat('bbf', '#141B36', rug=.4), bis=.06); caixa('bbi', (2.7, .02, 2.0), (0, 2.16, 3.02), mat('bbi', '#FFF6E0', emi=.3)); frame_bulbs(0, 2.14, 3.02, 2.95, 2.25, 34); [tubo('bbp', [(s * 1.0, 2.3, 0), (s * 1.0, 2.3, 2.0)], .07, mat('trd', '#141B36')) for s in (-1, 1)]; cil('pod', .62, .16, (-.78, .50, .08), mat('pod', '#FFD23F', rug=.5), bis=.03); spots((-1.6, 1.6), y=.6, z=4.2); key(fa=70, fb=60, fc_=20)
def J1():
    night(60, 1.5); floor('terra', '#6A74B8', 1.2, .5); wall('#4A5AA8', '#42509A', 2.0, 5., .60, 18); [caixa('jl', (12, .04, .05), (0, 1.93, .6 * i), mat('jl', '#2C3876')) for i in range(9)]; caixa('jw', (.9, .06, .6), (0, 1.94, 3.3), mat('jwn', '#0E1430')); [cil('jb', .03, .6, (-.33 + .165 * i, 1.88, 3.3), mat('alu', '#DCE6FF', rug=.25)) for i in range(5)]
    b = mat('bar', '#8A9AD8', rug=.3, met=.3, esp=.6); [cil('bar', .045, 4.4, (-2.4 + .40 * i, -.15, 2.2), b) for i in range(13)]; [caixa('bh', (6, .10, .10), (0, -.15, z), b, bis=.02) for z in (.25, 3.35)]; key(fc_=20)
def V1():
    street(); w = boards('vt', '#C88A54'); caixa('vtb', (2.5, .75, .10), (0, .55, .92), w, eixo=0, bis=.02); [caixa('vtl', (.10, .6, .9), (s * 1.12, .55, .45), w, bis=.01) for s in (-1, 1)]; [caixa('va', (.42, 1.0, .06), (-1.05 + .42 * i, .55, 3.05), mat('va%d' % (i % 2), ('#E0202C', '#FFFFFF')[i % 2], rug=.8), r=(.25, 0, 0), bis=.02) for i in range(6)]; [cil('vp', .035, 3.0, (s * 1.22, .85, 1.5), mat('pst', '#F3F5FF')) for s in (-1, 1)]
    caixa('vs', (1.7, .06, .40), (0, .02, 2.72), mat('sgn', '#1B2A66', rug=.6), bis=.04); letreiro('À VENDRE', (0, -.03, 2.72), 1.35, '#FFD23F')
