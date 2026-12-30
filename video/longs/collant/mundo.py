import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
import plano, mundoacc as MA
from suite3d import *
def Q1(): MA.C()
def N1():
    night(); hill('#4A66D0')
    for i, (x, y, s) in enumerate(((-2.6, 2.9, .95), (2.5, 3.1, .95), (-1.35, 4.3, .8), (1.35, 4.4, .8), (-3.6, 5.2, .9), (3.6, 5.4, .9), (.0, 1.2, .0))): s and house(x, y, s, WC[i], RC[i], '#FFD98A')
    [pine(x, y, s) for x, y, s in ((-1.9, 2.3, .6), (3.3, 2.5, .7), (-3.4, 3.6, .8), (2.3, 5.2, .8))]; m = mat('mast', '#F3F5FF', rug=.4); r = mat('mastr', '#FF3040', rug=.5); z0 = slope(3.6)
    for k in range(6):                                                      # the only transmitter
        a, b = .62 * (1 - k / 6.5), .62 * (1 - (k + 1) / 6.5); z, w = z0 + k * .62, z0 + (k + 1) * .62; mm = r if k % 2 else m
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): tubo('mt', [(sx * a, 3.6 + sy * a * .6, z), (sx * b, 3.6 + sy * b * .6, w)], .045, mm)
        tubo('mx', [(-a, 3.6 - a * .6, z), (b, 3.6 - b * .6, w)], .025, mm); tubo('mx', [(a, 3.6 - a * .6, z), (-b, 3.6 - b * .6, w)], .025, mm)
    tubo('mtop', [(0, 3.6, z0 + 3.6), (0, 3.6, z0 + 4.4)], .04, r); torno('mball', [(.001, -.12), (.09, -.08), (.12, 0), (.09, .08), (.001, .12)], (0, 3.6, z0 + 4.45), mat('mball', '#FF3040', emi=2.4)); key(y=-2., fa=80, fb=60, fc_=60)
def studio(tvset):
    night(60, 1.4); floor('tabuas', '#5A6AC8', 1.3, .8); wall('#2E48B0', '#283F9E', 2.4, 5., .45); caixa('sg', (2.9, .10, .70), (0, 2.18, 3.05), mat('signb', '#141B4A', rug=.6), bis=.05); letreiro('CHAÎNE 1', (0, 2.10, 3.05), 2.2, '#FFD23F'); frame_bulbs(0, 2.10, 3.05, 2.9, .70, 28)
    desk((0 if not tvset else .35, .72, 0), 2.1 if not tvset else 2.5); spots((-1.35, 1.35)); luz((0, -.4, 3.1), 80, '#FFF0D0', .4); key(fa=44, fb=40, fc_=16)
    if tvset: tv((.98, .72, .99), ('#20263A',), .3, .80, ears=False)
    else: tv_camera((-1.75, -.55, 0), math.pi - .75 + .1); tv_camera((1.85, .2, 0), -2.2 + math.pi * 2)
def S1(): studio(False)
def S2(): studio(True)
def salon(cal=False):
    MA.A(); s = plano
    caixa('couch', (1.3, .7, .30), (1.0, -.05, .30), mat('sofaV', '#FF8A1F', rug=.9), bis=.10) if cal is None else None
def L1(): MA.A()
def L2(): MA.A()
def Fi(): MA.A()
def Av(): MA.B()
def Pa():
    night(60, 1.6); room('#6A46C0', '#5E3CB0', '#7A6AC8'); w = boards('arm', '#C88A54', 1.6, .8); bed((-1.65, 1.0, 0), '#1EC8FF'); drawers((1.65, 1.75, 0), out=(.10, .34, .22))
    caixa('ward', (1.3, .08, 2.5), (.25, 2.18, 1.25), boards('wardi', '#5A2E4A', 1.4), eixo=2, bis=.02); [caixa('ws', (.08, .60, 2.5), (.25 + s * .66, 1.92, 1.25), w, eixo=2, bis=.02) for s in (-1, 1)]; caixa('wt', (1.45, .66, .10), (.25, 1.92, 2.52), w, eixo=0, bis=.02); [caixa('wd', (.62, .06, 2.4), (.25 + s * 1.0, 1.42, 1.22), w, r=(0, 0, -s * .75), eixo=2, bis=.02) for s in (-1, 1)]; tubo('rod', [(-.40, 1.9, 2.15), (.90, 1.9, 2.15)], .02, mat('rod', '#FFD23F'))
    for i, c in enumerate(('#FF3EA5', '#FFD23F', '#3CC88A')): caixa('cl', (.10, .38, .85), (-.10 + i * .30, 1.9, 1.68), mat('cl' + c, c, rug=.9), bis=.03)
    lamp((-2.55, 1.6, 0), 1.4); key(fc_=20)
def So():
    MA.A(); sofa((0, .35, 0), '#C23A8C', 1.6)
def Co(): MA.A()
def Sp():
    day(); floor('terra', '#5AA0D0', 1.35, .5, (28, 16)); y_ = mat('spag', '#FFE27A', rug=.6); g = [mat('leaf%d' % i, c, rug=.95) for i, c in enumerate(('#2FAE8E', '#38C09C', '#279A7E'))]; t = mat('ttr', '#7A4A5A', rug=.9); R = np.random.RandomState(4)
    for j, (x, y, k) in enumerate(((-1.35, 1.6, 1.), (1.45, 1.9, 1.05), (-3.2, 3.4, 1.1), (.15, 4.0, 1.1), (3.4, 4.0, 1.15), (-1.6, 6.0, 1.2), (2.0, 6.4, 1.2))):
        tubo('tk', [(x, y, 0), (x + .06, y, 1.0 * k), (x, y, 1.9 * k)], .10 * k, t)
        for dx, dy, dz, r in ((0, 0, 2.55, .62), (-.55, .1, 2.25, .46), (.55, .05, 2.28, .48), (0, -.3, 2.2, .42)): torno('lf', [(.001, -r)] + [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(-1.3, 1.3, 8)] + [(.001, r)], (x + dx * k, y + dy * k, dz * k), g[int(R.randint(3))], n=18)
        for i in range(34 if j < 3 else 16):
            a = x + R.uniform(-.92, .92) * k; b = y - .42 * k + R.uniform(-.2, .15); z = R.uniform(1.85, 2.25) * k; L = R.uniform(.45, .85) * k; s = R.uniform(-.05, .05); tubo('sp', [(a, b, z), (a + s, b - .02, z - L * .5), (a - s, b, z - L)], .018, y_, n=6)
    bk = mtex('bask', 'tabuas', (2, 2), rug=.8, tinta='#C88A54', cor_mul=1.5); cil('bask', .34, .36, (.10, .35, .18), bk, r2=.42, bis=.02); [tubo('sb', [(.10 + .3 * math.cos(a), .35 + .3 * math.sin(a), .34), (.10 + .1 * math.cos(a + 1), .35 + .1 * math.sin(a + 1), .50 + .06 * math.sin(3 * a)), (.10 + .36 * math.cos(a + 2), .35 + .36 * math.sin(a + 2), .30)], .018, y_, n=6) for a in np.linspace(0, 6.2, 22)]
    N.cerca((-7, 7.6, 0), (7, 7.6, 0), 1.2); key(y=-2., fa=60, fb=44, fc_=20)
    cil('tin', .17, .30, (1.12, -.55, .72), mat('tin', '#E8322E', rug=.35), bis=.01); cil('tinl', .172, .12, (1.12, -.55, .72), mat('tinl', '#FFF0C4', rug=.6)); cil('tins', .155, .02, (1.12, -.55, .87), mat('sauce', '#B81E1E', rug=.3)); caixa('stool', (.7, .5, .08), (1.12, -.50, .53), boards('stl', '#C88A54'), eixo=0, bis=.02); [caixa('sl', (.07, .07, .5), (1.12 + a, -.50 + b, .25), boards('stl', '#C88A54'), bis=.01) for a in (-.28, .28) for b in (-.18, .18)]
    u = vazio('sprig', (1.12, -.55, .86)); [setattr(tubo('sg', [(dx * .02, 0, 0), (dx * .05, 0, .3), (dx * .16, 0, .46 + .05 * dx)], .016, y_, n=8), 'parent', u) for dx in (-1, 0, 1)]; chaves(u, 'scale', [(1251, (.001,) * 3), (1400, (.001,) * 3), (1407, (1, 1, 1.))])
