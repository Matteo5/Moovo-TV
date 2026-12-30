import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
import plano
from suite3d import *
def day(rot=200, f=2.5): mundo('ceu4_dia', rot=rot, amb='#9CBCFF', forca=1.1, chao='#8A90C8'); sol((-.45, .70, -.55), f, '#FFF0D0')
ORA = lambda: mat('btc', '#FF9A1F', rug=.30, met=.25, esp=.7, emi=.08)
def coin3(p, r=.17, rot=(0, 0, 0)): cil('c3', r, .05, p, ORA(), rot=rot, bis=.012, n=22); cil('c3i', r * .72, .056, p, mat('btc2', '#FFC24A', rug=.35, met=.2), rot=rot, n=22)
def heap(x, y, R, H_, n, seed=1, r=.17):
    g = np.random.RandomState(seed); torno('core', [(.001, H_ * .90), (R * .35, H_ * .58), (R * .7, H_ * .24), (R * .90, 0)], (x, y, 0), mat('core', '#F0901A', rug=.5, emi=.05), n=30)
    for i in range(n):
        a = i * 2.39996 + g.uniform(-.2, .2); u = math.sqrt((i + .5) / n); d = R * u; slope = -math.atan2(H_, R) * .9; coin3((x + d * math.cos(a), y + d * math.sin(a), H_ * (1 - u) * .97 + .07 + g.uniform(-.02, .05)), r, (slope * -math.sin(a) * -1 + g.uniform(-.35, .35), -slope * math.cos(a) + g.uniform(-.35, .35), 0))
def stage(): pink(); floor('tabuas', '#A050B0', 1.3, .8); wall('#8A2E8A', '#742478', 2.7, 5.4, .45); spots((-1.6, 1.6), y=.6, z=4.2); key(fa=70, fb=60, fc_=20)
def court(pk=False):
    (pink if pk else night)(); room(*(('#8A2E8A', '#742478', '#B060C0') if pk else ('#5A4AC0', '#4E40AE', '#7A6AC8')), y=2.6); w = boards('jw', '#A8683A'); caixa('jb', (2.2, .8, 1.35), (0, 1.75, .67), w, eixo=2, bis=.05); caixa('jt', (2.4, .95, .10), (0, 1.75, 1.40), boards('jt', '#C88A54'), eixo=0, bis=.03); cil('je', .30, .05, (0, 1.32, .85), mat('je', '#FFD23F', rug=.35, met=.2), rot=(math.pi / 2, 0, 0), bis=.01)
    [cil('jc', .11, 3.8, (x, 2.3, 1.9), mat('jc', '#F3EBD8', rug=.6)) for x in (-1.75, 1.75)]; malha('jp', [(-2.1, 2.2, 3.8), (2.1, 2.2, 3.8), (0, 2.2, 4.6)], [(0, 1, 2)], mat('jc', '#F3EBD8', rug=.6)); caixa('jl', (4.2, .3, .14), (0, 2.25, 3.80), mat('je', '#FFD23F', rug=.35, met=.2), bis=.03); key(fc_=20)
TR3 = lambda c, r=.7, **k: mat('tr' + c, c, rug=r, **k)
BAG = ('#2E3A78', '#4A3E8A', '#1E6A78', '#6A3A8A'); BOXC = ('#D89A5E', '#C88A54', '#E0B030')
def item(k, p, s, g):
    """one piece of rubbish"""
    x, y, z = p; a = g.uniform(0, 6.28); b_ = g.uniform(-.5, .5)
    if k == 0: torno('bag', [(.001, .62 * s), (.07 * s, .60 * s), (.05 * s, .50 * s), (.26 * s, .38 * s), (.36 * s, .14 * s), (.28 * s, -.10 * s), (.001, -.14 * s)], p, TR3(BAG[g.randint(4)], .35, esp=.5), n=14)
    elif k == 1: caixa('bx', (.52 * s, .44 * s, .40 * s), p, TR3(BOXC[g.randint(3)], .9), r=(b_, b_ * .6, a), bis=.02)
    elif k == 2: JO.anel(.24 * s, .10 * s, p, TR3('#1B2547', .8), rot=(1.2 + b_, b_, a))
    elif k == 3: cil('can', .11 * s, .34 * s, p, TR3(('#FF3EA5', '#1EC8FF', '#FFD23F', '#F2303A')[g.randint(4)], .3, met=.2), rot=(1.3 + b_, b_, a), bis=.01, n=16)
    else: caixa('tv', (.50 * s, .36 * s, .40 * s), p, TR3('#5A6690', .5), r=(b_ * .7, b_ * .5, b_), bis=.04); caixa('tvs', (.38 * s, .38 * s, .28 * s), p, TR3('#8DE4FF', .2, emi=.25), r=(b_ * .7, b_ * .5, b_), bis=.02)
def dump(x, y, R, H_, n, seed=1, s=1.):
    g = np.random.RandomState(seed); torno('dcore', [(.001, H_ * .93), (R * .35, H_ * .62), (R * .7, H_ * .27), (R * .97, 0)], (x, y, 0), TR3('#7A5A7A', 1.), n=30)
    for i in range(n): a = i * 2.39996 + g.uniform(-.2, .2); u = math.sqrt((i + .5) / n); d = R * u; item(int(g.choice(5, p=(.38, .26, .10, .16, .10))), (x + d * math.cos(a), y + d * math.sin(a), H_ * (1 - u) * .97 + .06), s * g.uniform(.8, 1.2), g)
def bin3(x, y, k=1.): cil('bn', .52 * k, .95 * k, (x, y, .50 * k), TR3('#249A66', .5, esp=.4), r2=.62 * k, bis=.03, n=36); cil('bnr', .68 * k, .10 * k, (x, y, .98 * k), TR3('#3CC88A', .4, esp=.4), bis=.03, n=36); cil('bni', .56 * k, .02, (x, y, 1.035 * k), TR3('#0E2A30', 1.), n=36); [cil('bnl', .02, .75 * k, (x + .56 * k * math.sin(a), y - .56 * k * math.cos(a), .50 * k), TR3('#3CC88A', .4), rot=(-.10 * math.cos(a), .10 * math.sin(a), 0)) for a in (-.7, -.35, 0, .35, .7)]
def fence(x0, x1, y, h=1.5):
    m = TR3('#A9B8E0', .4, met=.3); [cil('fp', .045, h, (x, y, h / 2), m) for x in np.arange(x0, x1 + .01, 1.0)]; [tubo('fr', [(x0, y, z), (x1, y, z)], .025, m) for z in (h - .05, .15)]; n = int((x1 - x0) / .22); [tubo('fw', [(x0 + .22 * i, y, .15), (min(x1, x0 + .22 * i + .7), y, h - .05)], .008, m) for i in range(n)]; [tubo('fw', [(x0 + .22 * i, y, h - .05), (min(x1, x0 + .22 * i + .7), y, .15)], .008, m) for i in range(n)]
def ground(c='#8A78C0', t=1.3): floor('terra', c, t, .5, (30, 20))
def A1(): night(150, 1.6); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#3548B8', '#2C3CA4', 2.4, 5.2, .45); bin3(.62, .75, 1.05); key(fa=66, fb=52)
def C3(): stage(); bin3(.62, .75, 1.05)
def A2(): pink(); ground('#A060A0'); dump(0, 4.2, 3.4, 3.1, 170, 3, 1.25); fence(-4, -.8, 1.35); fence(.8, 4, 1.45); key(y=-2.2, fa=66, fb=54)
def pc(x=.0, y=.9, z=.92): caixa('mn', (1.15, .14, .82), (x, y, z + .62), mat('mf', '#E8E0CC', rug=.5), bis=.05); cil('mnp', .07, .25, (x, y + .02, z + .10), mat('mf', '#E8E0CC')); caixa('mnb', (.5, .3, .04), (x, y, z + .02), mat('mf', '#E8E0CC'), bis=.01); caixa('twr', (.34, .5, .86), (x + .95, y, z + .43), mat('mf', '#E8E0CC', rug=.5), bis=.03); [caixa('tws', (.24, .02, .05), (x + .95, y - .26, z + .70 - .11 * i), mat('tws', '#5A6690')) for i in range(3)]
def bedroom(): night(60, 1.6); room('#2E6AC8', '#285EB8', '#8A9AE0'); lamp((-1.6, 1.7, 0), 1.5); picture(-.85, 2.33, 2.75, .8, .6, '#FF3EA5', '#FF8A1F')
def B1(): bedroom(); desk((.25, .95, 0), 2.5, '#FF8A1F', '#F3F5FF', .84); pc(.10); key(fc_=20)
def B2(): night(150, 1.6); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#3548B8', '#2C3CA4', 2.6, 5.2, .45); heap(.45, 1.55, 1.35, 1.35, 170, 4, .18); key(fa=66, fb=52)
def B3():
    day(60, 1.9); room('#1E9AA8', '#1A8C9A', '#8A9AE0'); desk((0, .75, 0), 2.7, '#FF3EA5', '#F3F5FF', .85); caixa('sgn', (2.2, .08, .50), (0, 2.28, 3.05), mat('sgn', '#1B2A66', rug=.6), bis=.05); letreiro('SANDWICHS', (0, 2.20, 3.05), 1.75, '#FFD23F')
def office(): day(60, 1.9); room('#7A4AC8', '#6E40BC', '#8A9AE0'); picture(1.15, 2.33, 2.6, .8, .6, '#1EC8FF', '#FF3EA5'); lamp((-1.6, 1.8, 0), 1.5)
def C1(): office(); drawers((.0, .95, 0), out=(.0, .0, .34)); key(fc_=20)
def D2(): night(60, 1.6); room('#3A3E9A', '#33378C', '#6A78C8'); drawers((.0, .95, 0), out=(.0, .0, .34)); key(fc_=20)
def Z1(): office(); drawers((-.35, 1.15, 0), out=(.0, .0, .34)); bin3(1.0, .75, .72); key(fc_=20)
def C2(): night(150, 1.6); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#3548B8', '#2C3CA4', 2.4, 5.2, .45); [(cil('pd', .52, .80, (x, 1.0, .40), TR3(c, .5), bis=.04, n=36), cil('pdt', .60, .10, (x, 1.0, .84), TR3('#F3F5FF', .4), bis=.03, n=36)) for x, c in ((-.85, '#5A6690'), (.85, '#FF8A1F'))]; key(fa=66, fb=52)
def D1(): stage(); caixa('bb', (3.0, .16, 2.2), (0, 2.25, 2.75), mat('bbf', '#141B36', rug=.4), bis=.06); frame_bulbs(0, 2.14, 2.75, 3.05, 2.25, 36)
def E1(): night(150, 1.9); ground('#5A5AB0'); dump(0, 3.4, 3.4, 4.1, 230, 7, 1.15); [dump(s * 4.4, 5.2, 2.4, 2.6, 60, 8 + s, 1.3) for s in (-1, 1)]; key(y=-2.4, fa=70, fb=60); luz((0, -1., 4.), 70, '#CFE0FF', .8)
def E2(): day(); ground('#B8A0D8', 1.45); dump(.6, 3.2, 2.7, 2.5, 140, 9, 1.1); fence(-4, -1.6, 2.2); key(y=-2.2, fa=50, fb=44)
def conveyor(): caixa('cv', (6., .8, .16), (0, 1.1, .95), TR3('#1B2547', .8), bis=.05); caixa('cvs', (6., .84, .07), (0, 1.1, .88), TR3('#FFD23F', .5), bis=.02); [cil('cvl', .06, .9, (x, 1.1, .45), TR3('#5A6690', .4)) for x in (-2, -1, 0, 1, 2)]
def F1(): night(60, 1.5); room('#2C3FA0', '#26378E', '#5A6AD0'); conveyor(); caixa('ai', (1.35, .5, 1.05), (0, 1.55, 2.55), TR3('#F3F5FF', .35, esp=.5), bis=.12); [cil('aip', .06, 1.4, (s * .55, 1.75, 1.6), TR3('#A9B8E0', .4, met=.3)) for s in (-1, 1)]; caixa('ait', (1.0, .1, .26), (0, 1.40, 3.24), TR3('#1B2547', .5), bis=.04); letreiro('I.A.', (0, 1.33, 3.24), .60, '#8DF0FF'); key(fc_=20)
def F2(): pink(); ground('#A060A0'); dump(0, 3.8, 3.1, 2.6, 150, 11, 1.15); key(y=-2.2, fa=66, fb=54)
def hall():
    w = TR3('#F6E2B4', .8); caixa('th', (4.4, 1.2, 2.5), (0, 3.2, 1.25), w, bis=.04); [cil('thc', .13, 2.0, (x, 2.35, 1.2), TR3('#FFFFFF', .6), n=24) for x in (-1.5, -.75, .75, 1.5)]; malha('thp', [(-1.95, 2.2, 2.35), (1.95, 2.2, 2.35), (0, 2.2, 3.15), (-1.95, 2.7, 2.35), (1.95, 2.7, 2.35), (0, 2.7, 3.15)], [(0, 1, 2), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], TR3('#FFFFFF', .7)); caixa('thl', (4.0, .6, .16), (0, 2.4, 2.28), TR3('#FFD23F', .5), bis=.02); [caixa('ths', (3.6 - .3 * i, .3, .12), (0, 2.0 + .2 * i, .06 + .12 * i), TR3('#E8E4FF', .8), bis=.01) for i in range(3)]; caixa('thd', (.8, .1, 1.5), (0, 2.58, .95), TR3('#5A2E4A', .7), bis=.03); caixa('tw', (.9, .9, 1.6), (0, 3.2, 3.6), w, bis=.03); cil('ck', .30, .06, (0, 2.72, 3.85), TR3('#FFFFFF', .5), rot=(math.pi / 2, 0, 0), n=30); [tubo('ckh', [(0, 2.67, 3.85), p], .02, TR3('#1B2547')) for p in ((0, 2.67, 4.05), (.14, 2.67, 3.85))]; torno('twr', [(.001, 1.0), (.72, 0)], (0, 3.2, 4.4), TR3('#5A78D0', .7), n=4); [caixa('thw', (.4, .08, .7), (x, 2.58, 1.3), TR3('#4A66D0', .3, emi=.2), bis=.01) for x in (-1.12, 1.12)]; letreiro('MAIRIE', (0, 2.08, 2.31), .42, '#1B2547') if False else None
def G1(): day(); ground('#B8A8E8', 1.45); hall(); [pine(x, 3.2, .8, '#3CA88A') for x in (-3.1, 3.1)]; key(y=-2.2, fa=52, fb=44)
def G2(): pink(); ground('#A060A0'); dump(0, 2.7, 2.3, 2.0, 130, 13, 1.05); key(y=-2.2, fa=66, fb=54)
def H1(): court()
def I1(): night(60, 1.9); ground('#5A5AB0'); dump(.5, 3.4, 2.8, 2.5, 140, 15, 1.1); [cil('avp', .05, 2.1, (x, 1.25, 1.05), TR3('#C88A54')) for x in (.35, 1.35)]; caixa('av', (1.5, .08, .70), (.85, 1.18, 2.0), TR3('#F3F5FF', .6), bis=.04); letreiro('À VENDRE ?', (.85, 1.12, 2.0), 1.35, '#F2303A'); key(y=-2.2, fa=62, fb=54)
def I2():
    day(200, 2.8); ground('#6ACB7A', 1.2); torno('mound', [(.001, 1.3), (1.4, 1.1), (2.8, .5), (3.8, 0)], (0, 4.4, 0), TR3('#4CB86A', .95), n=40)
    for r in range(4):
        for i in range(5): x, y, z = -2.3 + 1.15 * i, 1.9 + .85 * r, .55 + .34 * r; caixa('pv', (1.02, .70, .05), (x, y, z), TR3('#1E3AA8', .15, esp=.9, emi=.08), r=(.62, 0, 0), bis=.01); caixa('pvf', (1.08, .76, .03), (x, y + .015, z - .02), TR3('#F3F5FF', .4), r=(.62, 0, 0), bis=.01); cil('pvp', .03, z, (x, y + .1, z / 2), TR3('#A9B8E0', .4)); [caixa('pvl', (.015, .70, .056), (x + d, y, z), TR3('#8DB0FF', .4), r=(.62, 0, 0)) for d in (-.25, 0, .25)]
    key(y=-2.2, fa=50, fb=44)
def J1(): pink(); floor('terra', '#A840A0', 1.35, .5, (30, 20)); heap(0, 2.8, 2.5, 2.7, 330, 3, .25); [heap(s * 3.0, 3.2, 1.3, 1.2, 70, 5 + s, .24) for s in (-1, 1)]; key(y=-2.2, fa=70, fb=56); luz((0, -.6, 2.6), 50, '#FFE2AE', .5)
def J2(): bedroom(); desk((.0, 1.2, 0), 2.3, '#7648D8', '#F3F5FF', .80); key(fc_=20)
def K1(): pink(); ground('#A060A0'); dump(.4, 3.6, 3.0, 2.8, 160, 17, 1.15); fence(-4, -1.8, 2.0); key(y=-2.2, fa=66, fb=54)
def K2():
    night(150, 1.2); floor('terra', '#6A4A8A', 1.2, .5, (30, 20)); caixa('sw', (12, .4, 8), (0, 2.6, 3.), TR3('#4A3A7A', 1.)); g = np.random.RandomState(21)
    for i in range(130): x, z = g.uniform(-2.8, 2.8), g.uniform(0, 4.6); (x * x * .8 + (z - 1.75) ** 2 < .62) or item(int(g.choice(5, p=(.36, .28, .10, .16, .10))), (x, 2.15 + g.uniform(-.15, .2), z), g.uniform(.9, 1.35), g)
    luz((0, .8, 1.9), 40, '#8DF0FF', .3); key(fa=44, fb=36, fc_=10)
