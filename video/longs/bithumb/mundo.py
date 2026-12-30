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
def bigphone(y=1.15, z=1.95):
    caixa('ph', (1.62, .18, 2.90), (0, y, z), mat('ph', '#141B36', rug=.30, esp=.6), bis=.12); caixa('phs', (1.46, .02, 2.70), (0, y - .10, z), mat('phs', '#1E50D8', emi=.35), bis=.02); cil('php', .85, .16, (0, y + .05, .08), mat('php', '#FFD23F', rug=.5), bis=.03); cil('php2', .60, .32, (0, y + .05, .20), mat('php2', '#7648D8', rug=.5), bis=.03)
def A1(): night(150, 1.6); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#3548B8', '#2C3CA4', 2.6, 5.2, .45); bigphone(); frame_bulbs(0, 2.50, 2.45, 3.6, 4.0, 40); key(fa=66, fb=52); luz((0, .2, 2.0), 20, '#8DB0FF', .4)
def A2():
    night(60, 1.4); floor('terra', '#4A5AB0', 1.2, .5, (30, 20)); caixa('bld', (4.6, 1., 5.6), (0, 2.6, 2.8), mat('bld', '#4A58C0', rug=.9), bis=.05); caixa('bldt', (4.9, 1.2, .22), (0, 2.55, 5.65), mat('bldt', '#FF3EA5', rug=.6), bis=.04)
    for i in range(4):
        for j in range(4): x, z = -1.62 + 1.08 * i, 1.15 + 1.12 * j; caixa('wfr', (.92, .10, .90), (x, 2.09, z), mat('wfr', '#F3F5FF', rug=.6), bis=.02); caixa('wli', (.78, .12, .76), (x, 2.08, z), mat('wli', '#FFD98A', emi=.55)); caixa('wsl', (1.0, .22, .07), (x, 2.02, z - .48), mat('wfr', '#F3F5FF'), bis=.01)
    [immeub(x, w, h, c) for x, w, h, c in ((-4.0, 2.4, 4.0, '#6A4AC8'), (4.0, 2.4, 4.6, '#2E6AC8'))]; key(y=-2.2, fa=60, fb=50)
def immeub(x, w, h, c, y=2.7):
    caixa('im', (w, 1., h), (x, y + .5, h / 2), mat('im' + c, c, rug=.85), bis=.03); g = np.random.RandomState(int(abs(x) * 10) + 3)
    for a in np.arange(-w / 2 + .22, w / 2 - .1, .34):
        for z in np.arange(.5, h - .2, .42): k = ('#FFD98A', '#8DE4FF', '#2A3270', '#FF9AD0', '#2A3270')[g.randint(5)]; caixa('iw', (.20, .05, .24), (x + a, y - .01, z), mat('iw' + k, k, emi=0 if k == '#2A3270' else 1.1), bis=0)
def stage(): pink(); floor('tabuas', '#A050B0', 1.3, .8); wall('#8A2E8A', '#742478', 2.7, 5.4, .45); spots((-1.6, 1.6), y=.6, z=4.2); key(fa=70, fb=60, fc_=20)
def button(y=.5): cil('bbs', .95, .55, (0, y, .27), mat('bbs', '#1B2547', rug=.5), bis=.05); cil('bbr', .80, .10, (0, y, .60), mat('bbr', '#FFD23F', rug=.4), bis=.02)
def A3(): stage(); button()
def C4(): stage(); button()
def B1():
    night(150, 1.5); floor('terra', '#3E4CA8', 1.2, .5, (30, 20)); [immeub(x, w, h, c, y) for x, w, h, c, y in ((-3.9, 1.5, 3.6, '#7648D8', 2.6), (-2.3, 1.2, 4.6, '#2E6AC8', 3.0), (-1.05, 1.1, 2.9, '#C2388A', 2.4), (1.2, 1.2, 3.4, '#1E8CB8', 2.5), (2.5, 1.3, 5.0, '#6A4AC8', 3.0), (4.0, 1.5, 3.9, '#C2388A', 2.6))]
    w = mat('tw', '#F3F5FF', rug=.5); cil('tw', .16, 4.6, (.05, 4.2, 3.2), w, r2=.10); cil('tw2', .52, .34, (.05, 4.2, 5.1), w, r2=.62, bis=.03); cil('tw3', .44, .26, (.05, 4.2, 5.42), mat('twl', '#1EC8FF', emi=1.4)); cil('tw4', .56, .12, (.05, 4.2, 5.6), w, bis=.02); cil('tw5', .07, 1.5, (.05, 4.2, 6.4), mat('twr', '#FF3040', emi=.8), r2=.02); torno('hillk', [(.001, 1.5), (1.2, 1.1), (2.4, .4), (3.2, 0)], (.05, 4.6, 0), mat('hillk', '#2E6A78', rug=1.), n=40)
    for x, c, z in ((-3.6, '#FF3EA5', 1.9), (-1.05, '#1EC8FF', 1.8), (1.25, '#FFD23F', 2.0), (3.6, '#8DF0A0', 1.9)): caixa('neo', (.26, .12, 1.1), (x, 2.2, z), mat('neo' + c, c, emi=1.6), bis=.03)
    key(y=-2.4, fa=60, fb=50)
def B2():
    stage(); cil('whb', 1.18, .10, (0, 2.10, 2.65), mat('whb', '#1B2547', rug=.4), rot=(math.pi / 2, 0, 0), bis=.03); [torno('bulb', [(.001, -.06), (.06, 0), (.001, .06)], (1.12 * math.cos(a), 2.02, 2.65 + 1.12 * math.sin(a)), mat('bulb' + TRAIL[i % 5], TRAIL[i % 5], emi=2.), n=12) for i, a in enumerate(np.linspace(0, 6.283, 20, False))]; [tubo('whp', [(s * .15, 2.3, 1.6), (s * .75, 2.2, 0)], .07, mat('whb', '#1B2547')) for s in (-1, 1)]
def B3():
    night(60, 1.5); room('#1E9AA8', '#1A8C9A', '#8A9AE0'); desk((0, .55, 0), 2.7, '#7648D8', '#F3F5FF', .85); caixa('sgn', (1.7, .08, .50), (0, 2.28, 3.05), mat('sgn', '#1B2A66', rug=.6), bis=.05); letreiro('CAFÉ', (0, 2.20, 3.05), .95, '#FFD23F'); frame_bulbs(0, 2.20, 3.05, 1.75, .55, 24)
    caixa('mc', (.75, .5, .80), (-1.15, 1.75, 1.35), mat('mc', '#E0202C', rug=.35, esp=.6), bis=.06); caixa('mct', (.60, .52, .16), (-1.15, 1.74, 1.55), mat('mct', '#F3F5FF', rug=.3), bis=.03); caixa('mcb', (2.8, .5, .95), (0, 1.95, .47), mat('mcb', '#26408E', rug=.7), bis=.03); [cil('cup', .09, .16, (.35 + .24 * i, 1.8, 1.03), mat('cup' + TRAIL[i], TRAIL[i], rug=.4), bis=.01) for i in range(4)]; key(fc_=20)
def office(pk=False):
    (pink if pk else night)(); room(*(('#8A2E8A', '#742478', '#B060C0') if pk else ('#2C3FA0', '#26378E', '#5A6AD0')), y=2.5)
def bigscreen(): caixa('mon', (2.70, .16, 1.95), (0, 2.25, 3.02), mat('mf', '#141B36', rug=.4, esp=.5), bis=.06)
def C1(): office(); bigscreen(); desk((-.55, .95, 0), 1.6, '#FF8A1F', '#F3F5FF', .80); caixa('kbd', (.70, .26, .05), (-.55, .82, .90), mat('kbd', '#1B2547', rug=.5), bis=.02); cil('mug', .08, .18, (-1.1, .85, .97), mat('mug', '#FF3EA5', rug=.4), bis=.01); key(fc_=20)
def C2(): office(); bigscreen(); key(fc_=20)
def C3(): office(True); bigscreen(); key(fc_=20)
def D1(): night(150, 1.6); floor('tabuas', '#4A5CC8', 1.3, .8); wall('#3548B8', '#2C3CA4', 2.4, 5.2, .45); [coin3((x, y, .06 + .05 * k), .17, (.1 * k, .1, 0)) for x, y, k in ((-1.5, .1, 0), (-1.35, .2, 1), (1.45, .15, 0), (1.3, .25, 1), (.1, -.1, 0), (-.25, 1.6, 0), (.5, 1.5, 0), (-.6, -.3, 0), (.8, -.35, 0))]; key(fa=66, fb=52)
def D2(): pink(); floor('terra', '#A840A0', 1.35, .5, (30, 20)); heap(0, 2.8, 2.5, 2.6, 330, 3, .25); [heap(s * 3.0, 3.2, 1.3, 1.2, 70, 5 + s, .24) for s in (-1, 1)]; key(y=-2.2, fa=70, fb=56); luz((0, -.6, 2.6), 50, '#FFE2AE', .5)
def D3(): day(); floor('terra', '#B8A8E8', 1.45, .5, (30, 20)); [immeubd(x, w, h, c) for x, w, h, c in ((-2.9, 2., 4.2, '#F6E2B4'), (-.9, 2., 4.9, '#E8B8D0'), (1.1, 2., 4.4, '#C8C0F4'), (3.1, 2., 5., '#F4C8A0'))]; key(y=-2.2, fa=56, fb=46)
def immeubd(x, w, h, c, y=2.6):
    caixa('im', (w - .04, 1., h), (x, y + .5, h / 2), mat('im' + c, c, rug=.9), bis=.03)
    for i in range(3):
        for z in np.arange(1.6, h - .3, .95): caixa('iw', (.34, .08, .56), (x - w / 2 + w / 3 * (i + .5), y - .01, z), mat('iw', '#4A66D0', rug=.2, emi=.2), bis=.01)
    caixa('aw', (w * .8, .5, .10), (x, y - .22, 1.12), mat('aw', '#E0202C', rug=.8), r=(.35, 0, 0), bis=.02)
def D4():
    day(); [caixa('pel%d' % (i % 2), (14, 1., .1), (0, -1.5 + i, -.05), mat('pel%d' % (i % 2), ('#4CC86A', '#3CB45A')[i % 2], rug=.95)) for i in range(5)]; w = mat('gw', '#FFFFFF', rug=.4, emi=.1); caixa('lin', (14, .08, .02), (0, .9, .01), w); [cil('gp', .06, 2.0, (s * 1.55, 2.0, 1.0), w) for s in (-1, 1)]; cil('gb', .06, 3.2, (0, 2.0, 2.0), w, rot=(0, math.pi / 2, 0)); [tubo('net', [(x, 2.05, 2.0), (x, 2.6, 0)], .010, w) for x in np.linspace(-1.5, 1.5, 13)]; [tubo('net', [(-1.5, 2.05 + .55 * t, 2.0 * (1 - t)), (1.5, 2.05 + .55 * t, 2.0 * (1 - t))], .010, w) for t in np.linspace(0, 1, 8)]
    g = np.random.RandomState(4)
    for r in range(5): caixa('grad', (14, .6, .5), (0, 3.6 + .55 * r, .5 + .5 * r), mat('grad', '#5A6AB8', rug=.9)); [torno('fan', [(.001, -.13), (.11, -.07), (.13, 0), (.11, .07), (.001, .13)], (-5.2 + .42 * i + g.uniform(-.08, .08), 3.45 + .55 * r, .95 + .5 * r), mat('fan%d' % k, ('#FFFFFF', '#FFD23F', '#FF3EA5', '#1EC8FF')[k], rug=.8), n=10) for i in range(26) for k in (g.randint(4),)]
    key(y=-2.2, fa=50, fb=44)
def vault(pk=False):
    (pink if pk else night)(); floor('xadrez', '#C070D0' if pk else '#8A9CF0', 1.2, .5); wall(*(('#8A2E8A', '#742478') if pk else ('#3E4EA8', '#36449A')), 2.6, 5., .55, 24); m = mat('steel', '#A9B8E0', rug=.30, met=.4, esp=.6); d = mat('dks', '#141B36', rug=.6)
    cil('vf', 1.42, .30, (0, 2.55, 1.75), m, rot=(math.pi / 2, 0, 0), bis=.04, n=48); cil('vh', 1.18, .34, (0, 2.54, 1.75), d, rot=(math.pi / 2, 0, 0), n=48); [cil('bolt', .07, .10, (1.30 * math.cos(a), 2.38, 1.75 + 1.30 * math.sin(a)), mat('bolt', '#FFD23F', rug=.3), rot=(math.pi / 2, 0, 0)) for a in np.linspace(0, 6.283, 16, False)]
    v = vazio('door', (1.55, 2.30, 1.75)); v.rotation_euler = (0, 0, -1.05); cil('vd', 1.15, .26, (1.15, 0, 0), m, rot=(math.pi / 2, 0, 0), bis=.05, pai=v, n=48); JO.anel(.42, .05, (1.15, -.24, 0), mat('bolt', '#FFD23F', rug=.3), rot=(math.pi / 2, 0, 0), pai=v); [tubo('spk', [(1.15 - .42 * math.cos(a), -.24, -.42 * math.sin(a)), (1.15 + .42 * math.cos(a), -.24, .42 * math.sin(a))], .035, mat('bolt', '#FFD23F', rug=.3), pai=v) for a in (0, 1.047, 2.094)]; key(fc_=20)
def E1(): vault(); heap(0, 1.35, .72, .45, 60, 2, .14)
def E2(): vault(True)
def G2(): vault(); heap(-.1, 1.65, 1.25, 1.15, 150, 6, .18)
def F1(): day(60, 1.9); room('#7A4AC8', '#6E40BC', '#8A9AE0'); sofa((-.9, 1.35, 0), '#1EA8D8', 1.7); lamp((1.55, 1.7, 0), 1.6); picture(.55, 2.33, 2.6, .9, .6, '#FF8A1F', '#FF8A1F'); key(fc_=20)
def F2(): stage(); caixa('bb', (3.0, .16, 2.2), (0, 2.25, 2.75), mat('bbf', '#141B36', rug=.4), bis=.06); frame_bulbs(0, 2.14, 2.75, 3.05, 2.25, 36)
def G1(): office(True); bigscreen(); [desk((x, 1.35, 0), 1.3, '#FF8A1F', '#F3F5FF', .80) for x in (-1.15, 1.15)]; [caixa('lap', (.5, .03, .34), (x, 1.20, 1.05), mat('lap', '#C8D4F0', rug=.3), r=(.2, 0, 0), bis=.01) for x in (-1.15, 1.15)]; key(fc_=20)
def court(pk=False):
    (pink if pk else night)(); room(*(('#8A2E8A', '#742478', '#B060C0') if pk else ('#5A4AC0', '#4E40AE', '#7A6AC8')), y=2.6); w = boards('jw', '#A8683A'); caixa('jb', (2.2, .8, 1.35), (0, 1.75, .67), w, eixo=2, bis=.05); caixa('jt', (2.4, .95, .10), (0, 1.75, 1.40), boards('jt', '#C88A54'), eixo=0, bis=.03); cil('je', .30, .05, (0, 1.32, .85), mat('je', '#FFD23F', rug=.35, met=.2), rot=(math.pi / 2, 0, 0), bis=.01)
    [cil('jc', .11, 3.8, (x, 2.3, 1.9), mat('jc', '#F3EBD8', rug=.6)) for x in (-1.75, 1.75)]; malha('jp', [(-2.1, 2.2, 3.8), (2.1, 2.2, 3.8), (0, 2.2, 4.6)], [(0, 1, 2)], mat('jc', '#F3EBD8', rug=.6)); caixa('jl', (4.2, .3, .14), (0, 2.25, 3.80), mat('je', '#FFD23F', rug=.35, met=.2), bis=.03); key(fc_=20)
def H1(): court()
def H2(): court(True)
def Z1(): day(60, 2.); room('#3E6AD8', '#365EC8', '#9AA8F0'); bed((.0, 1.15, 0)); lamp((-1.35, 1.8, 0), 1.3); picture(1.2, 2.33, 2.4, .8, .6, '#FFD23F', '#FF8A1F'); caixa('win', (1.1, .06, 1.0), (-1.1, 2.33, 2.6), mat('win', '#8DE4FF', emi=.7), bis=.02); caixa('winf', (.05, .10, 1.0), (-1.1, 2.30, 2.6), mat('wcx', '#FFF6E0')); key(fc_=20)
def Z2():
    day(); caixa('sea', (40, 26, .1), (0, 10, -.05), mat('sea', '#2E8CE8', rug=.15, esp=.8)); caixa('dock', (14, 2.2, .20), (0, -.2, .0), boards('dock', '#C88A54'), eixo=0, bis=.02); [cil('pil', .10, .9, (x, .75, .25), boards('pilw', '#8A5A3A')) for x in (-1.9, 1.9)]
    w = mat('yw', '#FFFFFF', rug=.25, esp=.7); b = mat('yb', '#1B2A66', rug=.3, esp=.6); malha('hull', [(-2.6, 2.4, 1.25), (2.2, 2.4, 1.25), (3.5, 3.0, 1.45), (2.2, 3.6, 1.25), (-2.6, 3.6, 1.25), (-2.3, 2.55, 0), (1.9, 2.55, 0), (2.7, 3.0, 0), (1.9, 3.45, 0), (-2.3, 3.45, 0)], [(0, 1, 6, 5), (1, 2, 7, 6), (2, 3, 8, 7), (3, 4, 9, 8), (4, 0, 5, 9), (0, 4, 3, 2, 1)], w); caixa('yl', (4.6, .05, .16), (-.2, 2.42, .85), mat('yl', '#FF3EA5', rug=.4))
    caixa('c1', (3.2, .95, .70), (-.6, 3.0, 1.62), w, bis=.12); caixa('c1w', (2.8, .97, .30), (-.55, 2.99, 1.66), b, bis=.05); caixa('c2', (2.0, .85, .60), (-.75, 3.0, 2.25), w, bis=.12); caixa('c2w', (1.7, .87, .26), (-.70, 2.99, 2.28), b, bis=.05); caixa('c3', (1.2, .8, .08), (-.9, 3.0, 2.75), mat('yo', '#FF8A1F', rug=.5), bis=.03); cil('mst', .03, 1.2, (-.9, 3.0, 3.3), w); key(y=-2.2, fa=50, fb=44)
