import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
import plano
from suite3c import *
YEL = '#FFD23F'
def nana3(p, s=.3, ang=0, c=YEL):
    """3D banana: a bent tapered tube"""
    P = [(p[0] + s * (.9 * math.cos(a) * math.cos(ang)), p[1] + s * .9 * math.cos(a) * math.sin(ang), p[2] + s * .55 * (1 + math.sin(a))) for a in np.linspace(math.pi * 1.05, math.pi * 1.95, 7)]; tubo('nn', P, .20 * s, mat('nn' + c, c, rug=.5, emi=.12)); cil('nt', .07 * s, .16 * s, P[0], mat('nt', '#6A4A1A')); cil('nt', .09 * s, .10 * s, P[-1], mat('nt', '#6A4A1A'))
def salle(c=('#F3F5FF', '#E4E8FA', '#C88A54'), dayt=True): (day if dayt else night)(60, 2.0); room(*c, y=2.5); caixa('pli', (6, .08, .22), (0, 2.18, .11), TR3('#FFFFFF', .5), bis=.02)
def expo(): salle(('#7A5AE0', '#7050D4', '#E0C8F0')); caixa('pan', (2.5, .10, 2.3), (0, 2.22, 2.08), TR3('#F6F3FF', .6), bis=.03); key(fc_=20)
def A1(): expo()
def A2(): stage()
def A3(): day(60, 2.0); room('#1E9AA8', '#1A8C9A', '#8A9AE0'); lamp((1.6, 1.8, 0), 1.6); key(fc_=20)
def B1():
    night(150, 1.6); floor('terra', '#4A5CC8', 1.2, .5, (30, 20)); [immeub(x, w, h, c, y) for x, w, h, c, y in ((-3.8, 1.3, 5.0, '#7648D8', 2.6), (-2.6, 1.0, 6.4, '#2E6AC8', 3.0), (-1.6, .9, 4.4, '#C2388A', 2.4), (1.1, .9, 5.2, '#1E8CB8', 2.6), (2.1, 1.0, 6.6, '#C2388A', 3.1), (3.2, 1.1, 4.8, '#7648D8', 2.6))]
    e = TR3('#C8D4F0', .4, esp=.5); [caixa('es', (w, w * .9, h), (-.25, 3.3, z + h / 2), e, bis=.02) for w, h, z in ((1.3, 3.6, 0), (.95, 1.4, 3.6), (.62, .8, 5.0))]; cil('esp', .16, 1.3, (-.25, 3.3, 6.4), e, r2=.01)
    for i in range(3):
        for z in np.arange(1.0, 4.9, .36): caixa('esw', (.12, .05, .20), (-.25 - .32 + .32 * i, 2.70 if z < 3.5 else 2.86, z), mat('esw', '#FFE08A', emi=1.6), bis=0)
    caixa('tx', (1.5, .7, .34), (.9, 1.2, .40), TR3(YEL, .3, esp=.5), bis=.10); caixa('txc', (.85, .62, .34), (.86, 1.2, .72), TR3(YEL, .3, esp=.5), bis=.10); caixa('txw', (.74, .64, .20), (.86, 1.19, .74), TR3('#1B2547', .2, esp=.6), bis=.04); caixa('txs', (.30, .14, .12), (.86, 1.2, .95), TR3('#FFFFFF', .3, emi=1.5), bis=.02); [cil('w', .18, .12, (x, .85, .20), TR3('#141B36', .6), rot=(math.pi / 2, 0, 0)) for x in (.45, 1.38)]; key(y=-2.4, fa=60, fb=50)
def etal(nt=False):
    """street fruit stand with a striped awning"""
    [caixa('po', (.07, .07, 2.6), (x, 1.75, 1.3), TR3('#C8D4F0', .4)) for x in (-1.6, 1.6)]
    for i in range(10): caixa('aw', (.36, 1.0, .06), (-1.62 + .36 * i, 1.35, 2.72), TR3(('#F2303A', '#FFFFFF')[i % 2], .8), r=(.38, 0, 0), bis=.01); caixa('awf', (.36, .05, .24), (-1.62 + .36 * i, .88, 2.44), TR3(('#F2303A', '#FFFFFF')[i % 2], .8), bis=.02)
    caixa('st', (3.3, .95, .78), (0, 1.25, .39), boards('st', '#A8683A'), eixo=0, bis=.02); caixa('sl', (3.4, 1.0, .06), (0, 1.22, .82), boards('sl', '#C88A54'), eixo=0, r=(.10, 0, 0), bis=.02)
    g = np.random.RandomState(3); [torno('or', [(.001, -.10), (.09, -.04), (.10, .03), (.05, .09), (.001, .10)], (x0 + g.uniform(-.32, .32), .95 + g.uniform(-.1, .35), .95 + .05 * g.uniform(0, 2)), TR3(c, .5), n=14) for x0, c in ((-1.15, '#FF8A1F'), (1.15, '#F2303A')) for _ in range(18)]; [nana3((-.5 + .25 * i, .85 + .22 * j, .90 + .05 * j), .26, .2 * (i % 2)) for i in range(5) for j in range(2)]
def B2(): day(); street(); etal(); key(y=-2.2, fa=52, fb=44)
def B3(): day(60, 2.0); room('#C2388A', '#B03080', '#8A9AE0'); key(fc_=20)
def C1(): salle(('#F3F5FF', '#E4E8FA', '#C88A54')); key(fc_=20)
def C2(): salle(('#1EC8FF', '#18B8EC', '#C88A54')); [picture(x, 2.32, 2.45, 1.0, 1.15, a, b) for x, a, b in ((-1.35, '#FF3EA5', YEL), (1.35, '#7648D8', '#8DF0A0'))]; key(fc_=20)
def C3(): stage()
def sale(): night(60, 1.6); room('#8A2440', '#7A1E38', '#8A5A3A', y=2.6); [malha('cur', [(s * 1.5, 2.35, 0), (s * 2.6, 2.35, 0), (s * 2.6, 2.35, 4.5), (s * 1.5, 2.35, 4.5)], [(0, 1, 2, 3)], TR3('#C8243A', .9)) for s in (-1, 1)]; key(fc_=20)
def pupitre(x=0, y=.75): caixa('pu', (.95, .55, 1.02), (x, y, .51), boards('pu', '#A8683A'), eixo=2, bis=.03); caixa('put', (1.08, .66, .08), (x, y, 1.05), boards('put', '#C88A54'), eixo=0, bis=.03); JO.anel(.20, .03, (x, y - .30, .58), TR3(YEL, .3), rot=(math.pi / 2, 0, 0))
def D1(): sale(); pupitre()
def D2(): sale(); pupitre(-.72, 1.35); caixa('eb', (1.7, .12, 1.0), (.55, 2.2, 2.55), mat('mf', '#141B36', rug=.4, esp=.5), bis=.05)
def D3(): pink(); room('#8A2E8A', '#742478', '#B060C0'); key(fc_=20)
def D4(): sale(); pupitre(-.45)
def D5(): pink(); expo2()
def expo2(): room('#8A2E8A', '#742478', '#E0C8F0', y=2.5); caixa('pan', (2.4, .10, 2.2), (0, 2.12, 2.05), TR3('#F6F3FF', .6), bis=.03); frame_bulbs(0, 2.05, 2.05, 2.7, 2.5, 34); key(fc_=20)
def E1(): day(60, 2.0); room('#2E6AC8', '#285EB8', '#E0C8F0'); [plinth(x, 1.1) for x in (-1.0, 0, 1.0)]; key(fc_=20)
def E2(): night(60, 1.7); room('#5A4AC0', '#5040B0', '#8A9AE0', y=2.5); caixa('pan', (1.7, .10, 1.7), (.35, 2.22, 2.15), TR3('#F6F3FF', .6), bis=.03); key(fc_=20)
def E3(): day(60, 2.0); room('#FF8A1F', '#F07A12', '#8A9AE0'); key(fc_=20)
def F1(): night(60, 1.6); room('#C2388A', '#B03080', '#8A9AE0'); desk((0, .95, 0), 2.6, '#7648D8', '#F3F5FF', .82); [(tubo('mk', [(x, .75, .86), (x * .75, .70, 1.12)], .02, TR3('#141B36')), torno('mkh', [(.001, -.05), (.05, -.02), (.05, .05), (.001, .08)], (x * .72, .68, 1.17), TR3('#5A6690', .4), n=12)) for x in (-.6, -.3, .3, .6)]; key(fc_=20)
def F2(): stage()
def F3(): expo()
def G1(): night(150, 1.7); street(True) if 0 else floor('terra', '#4A5CC8', 1.2, .5, (30, 20)); [immeub(x, w, h, c, y) for x, w, h, c, y in ((-2.9, 1.3, 5.0, '#7648D8', 3.0), (-1.5, 1.2, 5.6, '#2E6AC8', 3.2), (-.1, 1.2, 5.2, '#C2388A', 3.0), (1.3, 1.2, 5.8, '#1E8CB8', 3.2), (2.8, 1.3, 5.0, '#7648D8', 3.0))]; etal(); luz((0, .3, 2.3), 40, '#FFE0A0', .3); key(y=-2.4, fa=64, fb=54)
def G2():
    day(); floor('terra', '#E8C890', 1.5, .5, (30, 20)); torno('hc', [(.001, 2.75), (.5, 2.3), (1.15, 1.35), (1.85, .5), (2.4, 0)], (0, 3.2, 0), TR3('#E8B020', .9), n=30); g = np.random.RandomState(8); [nana3((r * math.cos(a), 3.2 + r * math.sin(a), z + .02), .42, g.uniform(0, 3.1), ('#FFD23F', '#FFE066', '#F8C020')[g.randint(3)]) for _ in range(150) for z in (2.75 * (1 - g.uniform(0, 1) ** .7),) for r in (2.4 * (1 - z / 2.75) ** 1.0 + .03,) for a in (g.uniform(math.pi, 2 * math.pi),)]; key(y=-2.2, fa=52, fb=44)
def G3():
    stage(); m = TR3(YEL, .35, esp=.5); cil('bp', .10, 2.0, (0, 1.4, 1.0), m); cil('bb', .55, .12, (0, 1.4, .06), m, bis=.03); tubo('bm', [(-1.15, 1.4, 1.45), (0, 1.4, 1.98), (1.15, 1.4, 2.50)], .06, m); torno('bt', [(.001, .14), (.12, 0), (.001, -.14)], (0, 1.4, 2.10), m, n=16)
    for x, z in ((-1.15, 1.45), (1.15, 2.50)): [tubo('bc', [(x, 1.4, z), (x + s * .42, 1.4, z - .62)], .014, TR3('#FFF6E0', .4)) for s in (-1, 1)]; torno('bpn', [(.001, -.14), (.28, -.10), (.48, 0), (.50, .02), (.001, .0)], (x, 1.4, z - .64), m, n=30)
def Z1(): day(60, 2.0); room('#7A4AC8', '#6E40BC', '#8A9AE0'); lamp((1.6, 1.8, 0), 1.6); key(fc_=20)
def Z2(): day(60, 2.0); room('#1E9AA8', '#1A8C9A', '#E0C8F0'); [(caixa('pz', (.90, .8, h), (x, 1.2, h / 2), TR3(c, .5), bis=.04), caixa('pzt', (.96, .86, .06), (x, 1.2, h), TR3('#F3F5FF', .5), bis=.02)) for x, h, c in ((-1.02, .55, '#FF3EA5'), (0, .75, '#FF8A1F'), (1.02, .55, '#7648D8'))]; key(fc_=20)
