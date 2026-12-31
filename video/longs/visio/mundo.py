import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
import plano
from suite3c import *
def office(pk=False): (pink if pk else night)(); room(*(('#8A2E8A', '#742478', '#B060C0') if pk else ('#2C3FA0', '#26378E', '#5A6AD0')), y=2.5)
def wallscreen(y=2.25, z=2.10, w=2.86, h=2.56): caixa('mon', (w, .16, h), (0, y, z), mat('mf', '#141B36', rug=.4, esp=.5), bis=.06); caixa('monl', (w + .10, .06, h + .10), (0, y + .08, z), mat('monl', '#1EC8FF', emi=1.2), bis=.06)
def A1(): office(); wallscreen(); key(fc_=20)
def D1(): office(True); wallscreen(); key(fc_=20)
def D3(): office(); wallscreen(); key(fc_=20)
def work(pk=False): office(pk); lamp((1.6, 1.8, 0), 1.6); picture(-1.15, 2.42, 2.75, .8, .6, '#FF3EA5', '#1EC8FF')
def laptop(x, y, z=.96, c='#C8D4F0'): caixa('lpb', (.62, .42, .03), (x, y, z), mat('lp' + c, c, rug=.3), bis=.01); caixa('lps', (.62, .03, .42), (x, y + .23, z + .21), mat('lp' + c, c, rug=.3), r=(-.18, 0, 0), bis=.01)
def A2(): work(); key(fc_=20)
def A3(): stage()
def B1():
    night(150, 1.5); caixa('sea', (40, 6, .1), (0, -1.0, -.05), mat('sea', '#2A3EA8', rug=.15, esp=.8)); [immeub(x, w, h, c, y) for x, w, h, c, y in ((-3.9, 1.3, 4.4, '#7648D8', 2.6), (-2.7, 1.0, 5.6, '#2E6AC8', 3.0), (-1.7, .9, 3.9, '#C2388A', 2.4), (-.75, .8, 5.0, '#1E8CB8', 2.8), (1.05, .9, 4.6, '#6A4AC8', 2.6), (2.0, 1.0, 5.9, '#C2388A', 3.1), (3.1, 1.1, 4.2, '#2E6AC8', 2.6), (4.2, 1.1, 5.2, '#7648D8', 3.0))]
    w = mat('tw', '#BFD8FF', rug=.25, esp=.7); caixa('tw', (.85, .8, 5.6), (.12, 2.9, 2.8), w, bis=.03); [tubo('twx', [(.12 - s * .42, 2.48, z), (.12 + s * .42, 2.48, z + 1.1)], .035, mat('twl', '#FFFFFF', emi=1.2)) for z in (.4, 1.5, 2.6, 3.7) for s in (-1, 1)]; [tubo('twa', [(x, 2.9, 5.6), (x, 2.9, 6.7)], .04, w) for x in (-.05, .3)]
    for x, c, z in ((-3.6, '#FF3EA5', 1.9), (-1.7, '#1EC8FF', 1.8), (1.05, '#FFD23F', 2.0), (3.1, '#8DF0A0', 1.9)): caixa('neo', (.26, .12, 1.1), (x, 2.05, z), mat('neo' + c, c, emi=1.6), bis=.03)
    key(y=-2.4, fa=60, fb=50)
def B2(): work(); desk((-.45, .95, 0), 1.7, '#FF8A1F', '#F3F5FF', .82); key(fc_=20)
def B3(): night(150, 1.6); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#3548B8', '#2C3CA4', 2.6, 5.2, .45); bigphone(); frame_bulbs(0, 2.50, 2.45, 3.6, 4.0, 40); key(fa=66, fb=52)
def B4(): stage()
def C1(): office(); caixa('mon', (2.5, .16, 1.75), (0, 2.25, 2.55), mat('mf', '#141B36', rug=.4, esp=.5), bis=.06); desk((0, 1.35, 0), 2.6, '#7648D8', '#F3F5FF', .80); key(fc_=20)
def C2(): day(60, 1.9); room('#7A4AC8', '#6E40BC', '#8A9AE0'); key(fc_=20)
def D2(): night(60, 1.5); room('#2C3FA0', '#26378E', '#5A6AD0'); conveyor(); caixa('ai', (1.35, .5, 1.05), (0, 1.55, 2.55), TR3('#F3F5FF', .35, esp=.5), bis=.12); [cil('aip', .06, 1.4, (s * .55, 1.75, 1.6), TR3('#A9B8E0', .4, met=.3)) for s in (-1, 1)]; caixa('ait', (1.0, .1, .26), (0, 1.40, 3.24), TR3('#1B2547', .5), bis=.04); letreiro('I.A.', (0, 1.33, 3.24), .60, '#8DF0FF'); key(fc_=20)
SAFE = [(-1.25 + .625 * i, 1.75) for i in range(5)]
def E1():
    night(150, 1.6); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#3548B8', '#2C3CA4', 2.7, 5.2, .45); caixa('shf', (3.4, .8, .75), (0, 1.8, .37), TR3('#1B2547', .5), bis=.05); caixa('sht', (3.5, .9, .08), (0, 1.8, .78), TR3('#FFD23F', .4), bis=.03)
    for i, (x, y) in enumerate(SAFE): c = TRAIL[i]; caixa('sf', (.54, .55, .62), (x, y, 1.13), TR3(c, .4, esp=.5), bis=.06); JO.anel(.12, .025, (x, y - .30, 1.10), TR3('#FFFFFF', .3), rot=(math.pi / 2, 0, 0))
    key(fa=66, fb=52)
def E2(): stage()
def E3(): pink(); floor('terra', '#A840A0', 1.35, .5, (30, 20)); g = np.random.RandomState(4); [caixa('bil', (.62, .32, .16), (x + g.uniform(-.05, .05), y, .08 + .165 * k), TR3(('#8DF0A0', '#5AD888')[k % 2], .7), r=(0, 0, g.uniform(-.12, .12)), bis=.02) for i in range(11) for x in (-3.3 + .66 * i,) for y in (2.3, 2.7) for k in range(int(3 + 13 * math.exp(-((x) / 1.5) ** 2)))]; key(y=-2.2, fa=70, fb=56)
def E4(): day(60, 1.9); room('#1E9AA8', '#1A8C9A', '#8A9AE0'); key(fc_=20)
def F1(): work(True); key(fc_=20)
def F2(): day(60, 1.9); room('#3E6AD8', '#365EC8', '#9AA8F0'); desk((0, .95, 0), 2.6, '#FF3EA5', '#F3F5FF', .84); caixa('sgn', (2.0, .08, .50), (0, 2.38, 3.0), mat('sgn', '#1B2A66', rug=.6), bis=.05); letreiro('LE SIÈGE', (0, 2.30, 3.0), 1.5, '#FFD23F'); key(fc_=20)
def G1():
    day(200, 2.8); caixa('sea', (40, 26, .1), (0, 10, -.05), mat('sea', '#2E8CE8', rug=.15, esp=.8)); caixa('dock', (14, 2.0, .20), (0, -.3, -.10), TR3('#E8D0B8', .9), bis=.02); caixa('pod', (5.0, 1.8, .55), (0, 3.4, .25), TR3('#E0B8A0', .9), bis=.05)
    key(y=-2.2, fa=50, fb=44)
def G2():
    night(60, 1.5); floor('terra', '#6A74B8', 1.2, .5); wall('#4A5AA8', '#42509A', 2.2, 5., .60, 18); [caixa('jl', (12, .04, .05), (0, 2.13, .6 * i), mat('jl', '#2C3876')) for i in range(9)]; b = mat('bar', '#8A9AD8', rug=.3, met=.3, esp=.6); [cil('bar', .045, 4.4, (-2.4 + .40 * i, .95, 2.2), b) for i in range(13)]; [caixa('bh', (6, .10, .10), (0, .95, z), b, bis=.02) for z in (.25, 3.35)]
    caixa('bnk', (1.7, .55, .12), (0, 1.75, .62), boards('bnk', '#8A5A3A'), eixo=0, bis=.02); key(fc_=20)
def H1(): work(True); caixa('mon', (1.9, .14, 1.45), (.35, 1.75, 2.35), mat('mf', '#141B36', rug=.4, esp=.5), bis=.06); desk((.35, 1.55, 0), 2.0, '#FF8A1F', '#F3F5FF', .82); caixa('mst', (.2, .14, .9), (.35, 1.8, 1.3), mat('mf', '#141B36')); key(fc_=20)
def H2(): day(60, 1.9); room('#7A4AC8', '#6E40BC', '#8A9AE0'); lamp((1.6, 1.8, 0), 1.6); key(fc_=20)
def Z1(): night(150, 1.4); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#2A3A9A', '#223088', 2.4, 5.2, .45); d = mat('trd', '#141B36', rug=.4); cil('mcs', .035, 1.35, (.62, .30, .67), d); cil('mcb', .24, .05, (.62, .30, .03), d, bis=.01); frame_bulbs(0, 2.30, 2.45, 3.4, 3.4, 36); key(fa=60, fb=48)
