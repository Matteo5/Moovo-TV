import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
import plano, mundoacc as MA
from suite3d import *
def _k(z=2.7): luz((-1.5, -1.6, z), 60, '#FFE2AE', .5); luz((1.6, -1.8, 2.3), 44, '#CFE0FF', .5); luz((0, 2.2, 3.6), 70, '#CFE0FF', .6)
def V1(): night(); MA.village('#4A66D0'); _k()
def V2(): day(); MA.village('#7A94EC'); _k()
def Te(): MA.B()
def Re(): MA.B()
def Ca():
    day(); hill('#7A94EC'); [house(x, y, s, WC[i], RC[i]) for i, (x, y, s) in enumerate(((-2.3, 4.2, 1.), (.3, 4.8, 1.), (2.7, 4.3, 1.05)))]; d = mat('trench', '#3A2438', rug=1.); caixa('tr', (9, .62, .04), (0, .15, .02), d); t = mtex('mound', 'terra', (.8, .8), rug=1., tinta='#B87A5A', cor_mul=1.4)
    for i, x in enumerate(np.arange(-4, 4.1, .62)): torno('md', [(.001, -.1)] + [(.46 * math.cos(a), (.30 + .06 * (i % 3)) * math.sin(a)) for a in np.linspace(0, 1.5, 7)] + [(.001, .30)], (x, .78, 0), t, n=14)
    for x, y, c in ((-1.75, 1.75, '#1EC8FF'), (1.80, 1.75, '#1EC8FF')):         # cable drums
        w = boards('drum', '#D89A5A'); [cil('dr', .74, .09, (x + s * .34, y, .74), w, rot=(0, math.pi / 2, 0), bis=.02) for s in (-1, 1)]; cil('drc', .52, .60, (x, y, .74), mat('cb' + c, c, rug=.5), rot=(0, math.pi / 2, 0)); [tubo('dw', [(x + k, y + .54 * math.cos(a), .74 + .54 * math.sin(a)) for a in np.linspace(0, 6.28, 24)], .035, mat('cb2', '#1596D8', rug=.5)) for k in np.arange(-.26, .27, .075)]
    tubo('cabt', [(x, .15 + .06 * math.sin(3 * x), .09) for x in np.linspace(-5, 5, 40)], .055, mat('cbl', '#1EC8FF', rug=.4)); [caixa('stk', (.06, .06, .9), (x, -.35, .45), mat('stk', '#FF8A1F', rug=.6), bis=.01) for x in (-2.2, 2.2)]
    key(y=-2., fa=60, fb=44, fc_=30)
def Eq():
    pink(); floor('tabuas', '#A050B0', 1.3, .8); wall('#8A2E8A', '#742478', 2.4, 5., .45); spots((-1.3, 0, 1.3)); luz((0, 1.7, 1.4), 120, '#FF9AD0', .5); key(fa=70, fb=54)
def rainv(): night(150, 1.4); MA.village('#3E58BE')
def Pl(): rainv(); _k(); luz((0, -1.6, 2.6), 30, '#CFE0FF', .5)
def At(): Pl()
def Bo(): pink(); MA.village('#A840A0', '#D890D8'); _k()
def street(doorx=2.7):
    floor('terra', '#A840A0', 1.35, .5, (28, 14)); caixa('pav', (16, 1.5, .08), (0, .5, .04), mtex('pav', 'tabuas', (.6, .6), rug=.9, tinta='#C878C0', cor_mul=1.3), bis=.02)
    for i, x in enumerate((-4.2, -2.4, -.6, 1.0, 2.9, 4.8)):
        a = WC[i]; h = 2.5 + .18 * (i % 3); caixa('fa', (1.72, .6, h), (x, 1.75, h / 2), mat('fa' + a, a, rug=.9), bis=.03); malha('fr', [(x - .98, 1.35, h), (x + .98, 1.35, h), (x + .98, 2.2, h), (x - .98, 2.2, h), (x - .7, 1.75, h + .75), (x + .7, 1.75, h + .75)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4), (0, 3, 2, 1)], mat('ro' + RC[i], RC[i], rug=.8))
        dx = -.20 if i == 4 else .42; caixa('dd', (.74, .08, 1.72), (x + dx, 1.44, .92), mat('dd%d' % (i == 4), '#FFD23F' if i == 4 else '#5A2E4A', rug=.7), bis=.02); cil('kn', .045, .06, (x + dx + .26, 1.38, .92), mat('kn', '#F3F5FF', rug=.3)); i != 4 and caixa('wn', (.52, .06, .56), (x - .38, 1.44, 1.42), mat('wn', '#FFD98A', emi=.9), bis=.02)
    lampx = mat('lp', '#1B2547', rug=.5); [(cil('lpost', .045, 2.6, (x, .95, 1.3), lampx), cil('lh', .16, .24, (x, .95, 2.70), mat('lh', '#FFE9A0', emi=2.0), r2=.10)) for x in (-3.3, .2)]
def Su(): pink(); street(); key(y=-2., fa=70, fb=50); luz((-3.2, -1.8, 2.6), 60, '#FFE2AE', .5); luz((3.4, -1.6, 2.6), 60, '#CFE0FF', .5)
def home(win=None):
    p = plano; room('#6A46C0', '#5E3CB0', '#7A6AC8'); cil('rug', 1.5, .02, (.1, .5, .012), mat('rug', '#FF8A1F', rug=1.)); cil('rug2', 1.15, .022, (.1, .5, .014), mat('rug2', '#FFD23F', rug=1.)); N.caixote((p.TV2[0], p.TV2[1], 0), (1.3, .70, .62), 0); tv(p.TV2, ('#20263A',), .3, p.TS2); lamp((-1.75, 1.7, 0), 1.6); picture(.55, 2.33, 2.45, .62, .48, '#1EC8FF', '#1EC8FF')
    caixa('dgap', (.95, .04, 1.95), (1.75, 2.36, .97), mat('dgap', '#141B3A', rug=1.)); w = boards('dleaf', '#FFD23F', 1.3); caixa('dleaf', (.90, .07, 1.92), (2.28, 1.98, .97), w, r=(0, 0, .95), eixo=2, bis=.02); [caixa('dfr', s, c, mat('dfr', '#F3F5FF', rug=.6), bis=.02) for s, c in (((.10, .12, 2.05), (1.25, 2.32, 1.02)), ((.10, .12, 2.05), (2.25, 2.32, 1.02)), ((1.1, .12, .10), (1.75, 2.32, 2.02)))]
def Po(): night(60, 1.6); home(); key(fc_=20)
def De(): Po()
def Br(): MA.C()
def Ow(): day(60, 1.8); home(); key(fc_=20)
def Vs(): pink(); MA.village('#A840A0', '#D890D8'); _k()
def Ho(): Po()
def Fi():
    night(60, 1.6); room('#2E8AB8', '#267CA8', '#5A6AC8'); sofa((-.35, .95, 0), '#C23A8C', 1.9); lamp((-1.85, 1.6, 0), 1.6); caixa('ws', (1.15, .05, 1.15), (1.30, 2.36, 2.05), mat('wsky', '#141B4A', rug=1.)); [caixa('wf', s, c, mat('wf', '#F3F5FF', rug=.6), bis=.02) for s, c in (((1.30, .10, .10), (1.30, 2.32, 2.66)), ((1.40, .20, .10), (1.30, 2.28, 1.44)), ((.10, .10, 1.2), (.68, 2.32, 2.05)), ((.10, .10, 1.2), (1.92, 2.32, 2.05)))]
    cil('tbl', .34, .06, (1.35, .75, .72), boards('tblt', '#C88A54'), bis=.02); cil('tbll', .05, .7, (1.35, .75, .35), mat('tbll', '#5A2E4A')); caixa('rt', (.46, .26, .10), (1.35, .75, .80), mat('rt', '#F3F5FF', rug=.4), bis=.03); [tubo('ant', [(1.35 + s * .15, .80, .84), (1.35 + s * .20, .80, 1.18)], .018, mat('antd', '#1B2547')) for s in (-1, 1)]; key(fc_=20)
def Fz(): MA.A()
