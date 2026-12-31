import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
import plano
from suite3c import *
def diam(p, s=.2, rot=(0, 0, 0), c='#BFF0FF'): torno('dm', [(.001, -.62 * s), (.55 * s, 0), (.36 * s, .24 * s), (.001, .24 * s)], p, mat('dm' + c, c, rug=.08, esp=.9, emi=.35), n=8)
def dheap(x, y, R, H_, n, seed=1, s=.24):
    g = np.random.RandomState(seed); torno('dcore', [(.001, H_ * .88), (R * .35, H_ * .56), (R * .7, H_ * .22), (R * .9, 0)], (x, y, 0), mat('dcore', '#7FC8F0', rug=.3, emi=.25), n=30)
    for i in range(n): a = i * 2.39996 + g.uniform(-.2, .2); u = math.sqrt((i + .5) / n); d = R * u; diam((x + d * math.cos(a), y + d * math.sin(a), H_ * (1 - u) * .97 + .12 + g.uniform(-.03, .05)), s * g.uniform(.8, 1.25), c=('#BFF0FF', '#EAF8FF', '#9ADCFF', '#D8C8FF')[g.randint(4)])
def boxes(pk=False, op=False):
    """wall of numbered deposit boxes"""
    (pink if pk else night)(); floor('xadrez', '#C070D0' if pk else '#8A9CF0', 1.2, .5); wall(*(('#8A2E8A', '#742478') if pk else ('#3E4EA8', '#36449A')), 2.7, 5., .55, 24); m = mat('steel', '#A9B8E0', rug=.30, met=.4, esp=.6); d = mat('dks', '#141B36', rug=.7); g = np.random.RandomState(5); caixa('bk', (4.5, .2, 3.6), (0, 2.6, 2.0), mat('bkk', '#5A6AA8', rug=.4, met=.3), bis=.03)
    for i in range(9):
        for j in range(8):
            x, z = -1.96 + .49 * i, .45 + .44 * j; o = op and g.uniform() < .62
            if o: caixa('hole', (.42, .06, .37), (x, 2.48, z), d); caixa('dr', (.03, .36, .36), (x - .22, 2.30, z), m, r=(0, 0, g.uniform(-.5, .1)), bis=.01)
            else: caixa('bx', (.44, .10, .39), (x, 2.46, z), m, bis=.02); cil('kh', .035, .03, (x + .10, 2.40, z), mat('khl', '#FFD23F', rug=.3), rot=(math.pi / 2, 0, 0))
    key(fc_=20)
def A1(): night(150, 1.6); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#3548B8', '#2C3CA4', 2.9, 5.2, .45); dheap(.35, 1.65, 1.5, 1.35, 150, 3); key(fa=66, fb=52); luz((.3, .2, 2.6), 40, '#E8F8FF', .4)
def A2(): stage(); [caixa('stp', (.16, .34, .02), (-.9 + .42 * i, .05 + .18 * (i % 2) + .2 * i, .015), mat('stp', '#2A1040', rug=1.), r=(0, 0, -.5), bis=.0) for i in range(5)]
def A3():
    stage()
    for x, c in ((-1.02, '#1EC8FF'), (0, '#FFD23F'), (1.02, '#FF3EA5')): cil('pd', .42, .95, (x, 1.1, .47), TR3(c, .5), bis=.04, n=36); cil('pdt', .48, .09, (x, 1.1, .98), TR3('#F3F5FF', .4), bis=.03, n=36)
def gable(x, w, h, c, y=2.7):
    """stepped gable house of the old town"""
    m = TR3(c, .9); caixa('gh', (w, 1., h), (x, y + .5, h / 2), m, bis=.02); n = 4; [caixa('gs', (w * (1 - .22 * (k + 1)), .30, .26), (x, y + .12, h + .13 + .26 * k), m, bis=.02) for k in range(n)]; [caixa('gc', (w * (1 - .22 * (k + 1)) + .08, .36, .05), (x, y + .12, h + .27 + .26 * k), TR3('#FFF6E0', .7), bis=.01) for k in range(n)]
    for i in range(3):
        for z in np.arange(1.55, h - .1, .75): caixa('gw', (w * .20, .08, .46), (x - w / 3.2 + w / 3.2 * i, y - .01, z), TR3('#FFF6E0', .7), bis=.01); caixa('gl', (w * .15, .10, .38), (x - w / 3.2 + w / 3.2 * i, y - .02, z), TR3('#3A56C0', .2, emi=.2))
    caixa('gd', (w * .3, .08, .95), (x, y - .02, .48), TR3('#5A2E4A', .8), bis=.02)
def B1():
    day(200); floor('terra', '#C8B0E0', 1.5, .5, (30, 20)); [gable(x, 1.25, h, c) for x, h, c in ((-3.4, 2.7, '#F4A878'), (-2.1, 3.1, '#E8788A'), (-.8, 2.8, '#F6D890'), (1.6, 3.0, '#E89868'), (2.9, 2.7, '#C8A0E8'), (4.2, 3.0, '#F6D890'))]; s = TR3('#E8DCC8', .8); caixa('cat', (1.1, 1.1, 4.2), (.45, 4.2, 2.1), s, bis=.03); caixa('ca2', (.8, .8, 1.3), (.45, 4.2, 4.8), s, bis=.03); cil('ca3', .36, 1.7, (.45, 4.2, 6.2), TR3('#5A78D0', .6), r2=.02); [cil('ca4', .07, .9, (.45 + a * .42, 4.2 - .4, 4.6), s, r2=.01) for a in (-1, 1)]; cil('clk', .28, .06, (.45, 3.62, 3.7), TR3('#FFD23F', .3), rot=(math.pi / 2, 0, 0)); key(y=-2.2, fa=52, fb=44)
    cil('fp', .03, 2.9, (-1.30, 1.6, 1.45), TR3('#1B2547')); [caixa('fl%d' % i, (.30, .03, .62), (-1.12 + .30 * i, 1.6, 2.55), TR3(c, .7)) for i, c in enumerate(('#1B1E38', '#FFD23F', '#F2303A'))]
def B2(): vault(); caixa('sg', (2.1, .08, .42), (0, 2.35, 3.55), mat('sgn', '#1B2A66', rug=.6), bis=.04); letreiro('CHAMBRE FORTE', (0, 2.28, 3.55), 1.8, '#FFD23F')
def B3(): vault()
def hallway(dayt=True):
    day(60, 2.0) if dayt else night(); room('#C2388A', '#B03080', '#E0C8F0', y=2.6); caixa('gdf', (1.9, .12, 2.75), (0, 2.52, 1.37), TR3('#FFD23F', .35), bis=.04); caixa('gdo', (1.6, .16, 2.55), (0, 2.50, 1.27), TR3('#BFE8FF', .3, emi=.8), bis=.02); [caixa('gdp', (.78, .08, 2.5), (s * 1.22, 2.20, 1.25), TR3('#7A2E1E', .6), r=(0, 0, s * .9), bis=.03) for s in (-1, 1)]; caixa('car', (1.3, 4.5, .02), (0, .6, .012), TR3('#E0202C', .95)); caixa('sg', (2.3, .08, .42), (0, 2.45, 3.15), mat('sgn', '#1B2A66', rug=.6), bis=.04); letreiro('DIAMANTS', (0, 2.38, 3.15), 1.6, '#FFD23F'); key(fc_=20)
def C1(): hallway()
def C2(): night(); room('#2E6AC8', '#285EB8', '#8A9AE0'); desk((0, .95, 0), 2.4, '#A8683A', '#C88A54', .84); caixa('pl', (1.3, .08, .26), (0, .52, .52), TR3('#FFD23F', .4), bis=.03); letreiro('DIAMANTS', (0, .46, .52), 1.05, '#1B2547'); lamp((1.6, 1.8, 0), 1.6); picture(-1.1, 2.33, 2.7, .8, .6, '#FF3EA5', '#1EC8FF'); [diam((x, .75, 1.06), .22, c=c) for x, c in ((.75, '#EAF8FF'), (.95, '#BFF0FF'))]; key(fc_=20)
def C3(): day(60, 2.0); room('#1E9AA8', '#1A8C9A', '#8A9AE0'); [(caixa('od', (.95, .10, 2.3), (x, 2.36, 1.15), TR3(c, .6), bis=.03), cil('ok', .05, .06, (x + .32, 2.26, 1.1), TR3('#FFD23F', .3), rot=(math.pi / 2, 0, 0))) for x, c in ((-1.35, '#FF8A1F'), (0, '#FF3EA5'), (1.35, '#7648D8'))]; key(fc_=20)
def C4(): boxes(True); caixa('mine', (.52, .06, .47), (0, 2.39, 1.77 + .44), TR3('#FFD23F', .3, emi=.6), bis=.02); caixa('mine2', (.40, .08, .35), (0, 2.37, 1.77 + .44), TR3('#FF3EA5', .4), bis=.02)
def D1(): vault()
def D2(): boxes(True, True); dheap(0, 1.75, .95, .55, 70, 6, .20)
def D3(): night(60, 1.4); room('#2C3FA0', '#26378E', '#5A6AD0'); caixa('al', (1.5, .22, 1.2), (0, 1.6, 2.15), TR3('#F3F5FF', .4), bis=.12); caixa('alp', (.24, .2, 1.6), (0, 1.75, .8), TR3('#5A6690', .5)); cil('alb', .30, .12, (0, 1.6, 2.80), TR3('#1B2547', .5)); torno('alr', [(.30, 0), (.29, .22), (.18, .38), (.001, .44)], (0, 1.6, 2.86), TR3('#7A2030', .3, esp=.6), n=26); key(fc_=20)
def E1(): day(); caixa('sea', (40, 26, .1), (0, 12, -.05), mat('sea', '#1EA8E8', rug=.15, esp=.8)); caixa('snd', (14, 3.6, .12), (0, .2, .0), TR3('#FFE0A0', 1.), bis=.05); [tubo('plt', [(x, y, 0), (x + .12 * s, y, 1.1), (x + .36 * s, y, 2.3)], .10, boards('ptr', '#A8683A')) for x, y, s in ((-1.55, 1.2, 1), (1.75, 1.6, -1))]; [malha('leaf', [(x, y, 2.3), (x + 1.1 * math.cos(a) * .5, y - .1, 2.3 + .42 + .2 * math.sin(a)), (x + 1.1 * math.cos(a), y, 2.1 + .5 * math.sin(a)), (x + 1.1 * math.cos(a) * .5, y + .25, 2.3 + .2 + .2 * math.sin(a))], [(0, 1, 2, 3)], TR3('#2EB86A', .8)) for x, y in ((-1.19, 1.2), (1.39, 1.6)) for a in np.linspace(-.4, 3.5, 8)]; caixa('trk', (1.0, .6, .55), (.95, .75, .32), boards('tk', '#8A5A3A'), eixo=0, bis=.03); dheap(.95, .72, .40, .42, 22, 5, .17); key(y=-2.2, fa=50, fb=44)
def pines(L): [pine(x, y, s, c) for x, y, s, c in L]
def E2():
    night(150, 1.7); hill('#3E4CA8', 1.2); caixa('rd', (30, 2.4, .04), (0, .9, .0), TR3('#2A2E4A', .9)); [caixa('rl', (.8, .10, .02), (-6 + 1.6 * i, .15, .03), TR3('#FFFFFF', .6, emi=.4)) for i in range(9)]; pines([(x, 3.0 + .5 * (i % 2), 1.0 + .2 * (i % 3), ('#2E6A78', '#3A5AC0')[i % 2]) for i, x in enumerate(np.arange(-5.2, 5.4, .85))]); [tubo('gr', [(-8, 2.25, z), (8, 2.25, z)], .05, TR3('#A9B8E0', .4, met=.3)) for z in (.55, .75)]
    r = TR3('#FF8A1F', .3, esp=.6); d = TR3('#141B36', .6); caixa('cb', (2.5, 1.05, .55), (0, 1.0, .55), r, bis=.14); caixa('cc', (1.45, .95, .52), (-.10, 1.0, 1.02), r, bis=.16); caixa('cw', (1.25, .98, .32), (-.10, .985, 1.05), TR3('#1B2547', .15, esp=.8), bis=.05); caixa('cp', (.07, 1.0, .36), (-.08, .98, 1.05), r); [(cil('wh', .27, .18, (x, .48, .27), d, rot=(math.pi / 2, 0, 0), bis=.03), cil('hb', .12, .20, (x, .475, .27), TR3('#C8D4F0', .3), rot=(math.pi / 2, 0, 0))) for x in (-.80, .80)]; caixa('hl', (.08, .3, .14), (1.24, .75, .62), TR3('#FFF6D0', .3, emi=3.), bis=.02); caixa('tl', (.06, .3, .12), (-1.24, .75, .62), TR3('#FF3040', .3, emi=2.), bis=.02)
    key(y=-2.2, fa=62, fb=54)
def wood(n=1): hill('#5A64A8' if n else '#8AC88A', 1.2); pines([(x, y, s, c) for x, y, s, c in ((-3.0, 2.4, 1.3, '#2E6A78'), (-1.9, 3.1, 1.5, '#3A5AC0'), (-.9, 2.7, 1.2, '#2E6A78'), (.3, 3.4, 1.6, '#3A5AC0'), (1.3, 2.6, 1.3, '#2E6A78'), (2.4, 3.0, 1.5, '#3A5AC0'), (3.3, 2.3, 1.2, '#2E6A78'))] if n else [(-3.0, 2.4, 1.3, '#3CA88A'), (-1.9, 3.1, 1.5, '#2E9A6A'), (-.9, 2.7, 1.2, '#3CA88A'), (.3, 3.4, 1.6, '#2E9A6A'), (1.3, 2.6, 1.3, '#3CA88A'), (2.4, 3.0, 1.5, '#2E9A6A'), (3.3, 2.3, 1.2, '#3CA88A')])
def tbag(p, s): torno('tb', [(.001, .62 * s), (.07 * s, .60 * s), (.05 * s, .50 * s), (.26 * s, .38 * s), (.36 * s, .14 * s), (.28 * s, -.10 * s), (.001, -.14 * s)], p, TR3('#2E3A78', .3, esp=.6), n=16)
def E3(): night(150, 1.8); wood(); key(y=-2.2, fa=62, fb=54)
def F1(): day(); wood(0); tbag((.62, .85, .14), 1.25); [caixa('pp', (.2, .15, .02), (x, y, .02), TR3('#FFFFFF', .8), r=(0, 0, a)) for x, y, a in ((.1, .6, .3), (1.2, .5, .9), (.9, .2, 1.4), (-.1, .95, .2))]; key(y=-2.2, fa=52, fb=44)
def F2(): day(); wood(0); key(y=-2.2, fa=52, fb=44)
def F3(): night(60, 1.6); room('#3A3E9A', '#33378C', '#6A78C8'); desk((0, 1.0, 0), 3.0, '#5A6690', '#F3F5FF', .84); lamp((-1.75, 1.8, 0), 1.6); tbag((-.95, 1.0, 1.05), .95); key(fc_=20)
def F4(): stage(); cil('pd', .85, .85, (0, 1.0, .42), TR3('#FFD23F', .4), bis=.05, n=40); cil('pdt', .95, .10, (0, 1.0, .88), TR3('#F3F5FF', .4), bis=.03, n=40); luz((0, .2, 3.2), 60, '#FFF6D0', .3)
def G1():
    day(60, 2.0); room('#1E9AA8', '#1A8C9A', '#E0C8F0'); [caixa('shv', (4.6, .45, .07), (0, 2.2, z), boards('shv', '#C88A54'), eixo=0, bis=.01) for z in (.9, 1.6, 2.3, 3.0)]; g = np.random.RandomState(3); [caixa('prd', (.24, .22, .34), (x + g.uniform(-.02, .02), 2.12, z + .21), TR3(TRAIL[g.randint(5)], .5), bis=.03) for z in (.9, 1.6, 2.3) for x in np.arange(-2.1, 2.15, .32)]; caixa('cam', (.42, .30, .24), (1.05, 1.3, 3.0), TR3('#F3F5FF', .4), r=(.35, 0, -.4), bis=.04); cil('cml', .09, .12, (1.0, 1.12, 2.93), TR3('#141B36', .3), rot=(math.pi / 2 - .35, 0, -.2)); key(fc_=20)
def G2(): night(60, 1.6); room('#2C3FA0', '#26378E', '#5A6AD0'); desk((-.35, 1.0, 0), 2.1, '#1EC8FF', '#F3F5FF', .84); [cil('fl', .07, .24, (x, .85, 1.05), TR3(c, .2, emi=.6), r2=.03) for x, c in ((-1.15, '#8DF0A0'), (-.95, '#FF3EA5'))]; key(fc_=20)
def H1(): court(True)
def H2(): night(150, 1.5); gallery(); [plinth(x, y, cushion=True) for x, y in ((-1.05, 1.2), (1.05, 1.2))]; plinth(0, .9)
def Z1(): day(60, 2.0); room('#7A4AC8', '#6E40BC', '#8A9AE0'); lamp((1.6, 1.8, 0), 1.6); picture(-1.1, 2.42, 2.75, .8, .6, '#1EC8FF', '#FF3EA5'); key(fc_=20)
