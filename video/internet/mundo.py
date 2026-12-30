import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'commun'))
import plano
from moovo3d import *

def house(x, y, s, wallc, roofc, z=0.):
    W, D_, H = 1.15 * s, 1.0 * s, 1.0 * s; caixa('hw', (W, D_, H + .5), (x, y, z + H / 2 - .25), mat('hw' + wallc, wallc, rug=.9), bis=.02); a, b, h = W / 2 + .12 * s, D_ / 2 + .10 * s, .72 * s; z0 = z + H - .02
    malha('roof', [(x - a, y - b, z0), (x + a, y - b, z0), (x + a, y + b, z0), (x - a, y + b, z0), (x, y - b, z0 + h), (x, y + b, z0 + h)], [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5), (0, 3, 2, 1)], mat('ro' + roofc, roofc, rug=.8))
    caixa('chim', (.16 * s, .16 * s, .46 * s), (x + .32 * s, y + .1, z0 + h * .62), mat('chim', '#8A5A6A', rug=.9), bis=.01); caixa('door', (.24 * s, .06, .50 * s), (x + .30 * s, y - D_ / 2, z + .25 * s), mat('hd', '#5A2E4A', rug=.8), bis=.01)
WC = ('#8FA4F0', '#B8A0F0', '#7FC0E8', '#A0B0F4', '#C4A4E8', '#8CB4F0', '#B0A8F4'); RC = ('#C23A8C', '#FF8A1F', '#7648D8', '#E0B030', '#C23A8C', '#FF8A1F', '#7648D8')
def village(gcol, wmul=None):
    floor('terra', gcol, 1.35, .5, (24, 8)); g = mtex('hill' + gcol, 'terra', (.5, .5), rug=.95, tinta=gcol, cor_mul=1.35)
    malha('hill', [(-14, 2.2, -.01), (14, 2.2, -.01), (14, 16, .42 * 13.8), (-14, 16, .42 * 13.8)], [(0, 1, 2, 3)], g, uv=None)
    for i, (x, y, s) in enumerate(plano.HOUSES): house(x, y, s, wmul or WC[i], RC[i], plano.SL(y))
    for x, y, s in ((-3.0, 3.6, .7), (3.1, 3.9, .8), (-.75, 5.2, .7), (2.0, 4.9, .6)): z = plano.SL(y); cil('trunk', .07 * s, .6 * s, (x, y, z + .3 * s), mat('trunk', '#6A4A5A')); cil('pine', .52 * s, 1.5 * s, (x, y, z + 1.2 * s), mat('pine' + gcol, gcol, rug=.95), r2=.02)
def porch(so):
    caixa('deck', (3.6, 1.7, .10), (0, .15, .05), boards('dk', so), eixo=0, bis=.02); N.caixote((plano.TVP[0], plano.TVP[1], .10), (1.15, .60, .42), 0); tv(plano.TVP, ('#20263A',), .3, plano.TVS)
def A():
    mundo('ceu4_noite', amb='#5A78F4', forca=1.05, rot=150, chao='#1C2D5E'); sol(plano.SOL, 2.0, '#B8CCFF'); village('#4A66D0'); porch('#8A5A3A')
    luz((-1.5, -1.6, 2.6), 60, '#FFE2AE', .5); luz((1.6, -1.8, 2.3), 44, '#CFE0FF', .5); luz((0, 2.2, 3.6), 70, '#CFE0FF', .6)
def C():
    mundo('ceu4_por', amb='#A04AE0', forca=.95, rot=40, chao='#8A2A6E'); sol(plano.SOL, 2.3, '#FFB890'); village('#A840A0', '#D890D8'); porch('#B06A3A')
    luz((-1.5, -1.6, 2.6), 60, '#FFE2AE', .5); luz((1.6, -1.8, 2.3), 44, '#FFC0E0', .5); luz((0, 2.2, 3.6), 70, '#FFC0E0', .6)
def B():
    mundo('ceu4_por', amb='#7A90F8', forca=1.05, rot=200, chao='#3A4A9E'); sol((-.45, .70, -.55), 2.8, '#FFD8A8'); floor('terra', '#6A84E0', 1.35, .5, (24, 14))
    w = [boards('tw', t, 1.8) for t in ('#8A9AF0', '#7C8CE6')]; [caixa('tower', (1.55, 1.3, .36), (-.85, 2.3, .18 + i * .36), w[i % 2], eixo=0, bis=.02) for i in range(11)]
    z0 = 3.96; malha('spire', [(-1.80, 1.5, z0), (.10, 1.5, z0), (.10, 3.1, z0), (-1.80, 3.1, z0), (-.85, 2.3, z0 + 1.5)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat('spire', '#C23A8C', rug=.8)); caixa('ledge', (1.85, 1.55, .12), (-.85, 2.3, 3.94), mat('ledge', '#FFD23F', rug=.6), bis=.02); caixa('tdoor', (.62, .08, 1.2), (-.85, 1.63, .6), boards('td', '#7A3A5A'), eixo=2, bis=.02)
    for i, (x, y, s) in enumerate(((-3.1, 3.4, 1.), (1.9, 3.6, 1.05), (3.4, 4.6, 1.1), (.7, 5.2, 1.1))): house(x, y, s, WC[i], RC[i + 1])
    p = mtex('pole', 'dormente', (.8, .8), alt='dormente_alt', rug=.85, tinta='#C08A6A', cor_mul=1.4); cil('pole', .10, 4.4, (1.35, 1.1, 2.2), p); caixa('arm', (1.5, .12, .12), (1.35, 1.05, 3.75), p, eixo=0, bis=.02); caixa('box', (.34, .20, .44), (1.35, .93, 2.55), mat('jbox', '#F3F5FF', rug=.5), bis=.03)
    k = mat('wire', '#141B36', rug=.6)
    for dx in (-.6, .6):
        cil('iso', .05, .14, (1.35 + dx, 1.05, 3.88), mat('iso', '#8DF0FF', rug=.2), bis=.01)
        for sgn, ex in ((-1, -4.5), (1, 6.)): tubo('wire', [(1.35 + dx + (ex - 1.35) * t, 1.05 + 1.4 * t, 3.95 - 1.5 * t * (1 - t)) for t in np.linspace(0, 1, 12)], .016, k)
    for sx in (-1, 1): tubo('rail', [(1.10 + sx * .17, .72, 0), (1.10 + sx * .17, .98, 2.75)], .028, mat('lad', '#FFD23F', rug=.5))
    for i in range(9): z = .22 + i * .29; tubo('rung', [(.93, .72 + .0945 * z, z), (1.27, .72 + .0945 * z, z)], .020, mat('lad', '#FFD23F', rug=.5))
    JO.rolo_corda((.25, .1, 0), .30); JO.rolo_corda((.62, -.25, 0), .24); N.caixote((2.1, .4, 0), (.7, .5, .42), .2)
    luz((-1.5, -1.8, 2.8), 60, '#FFE2AE', .5); luz((1.7, -1.8, 2.4), 44, '#CFE0FF', .5)
def G():
    mundo('ceu4_noite', amb='#5A78F4', forca=.85, rot=60, chao='#1C2D5E'); sol((-.40, .60, -.65), 1.6, '#B8CCFF'); floor('tabuas', '#5A6AC8', 1.3, .8)
    for i in range(12): caixa('band', (9, .10, .36), (0, 1.75, .18 + i * .36), mat('band%d' % (i % 2), ('#4A5CC0', '#3C4CAE')[i % 2], rug=.85), eixo=0, bis=.004)
    caixa('pod', (1.75, 1.0, .22), (0, .95, .11), mat('pod', '#F3F5FF', rug=.5), bis=.04); caixa('pod2', (1.77, 1.02, .05), (0, .95, .10), mat('pod2', '#FF3EA5', rug=.5), bis=.02); tv((.14, .95, .22), ('#20263A',), .3, 1.12, ears=False)
    for x in (-1.2, 1.2): cil('can', .13, .30, (x, .2, 3.35), mat('can', '#141B36'), rot=(.5, 0, 0), bis=.02); cil('lens', .11, .02, (x, .12, 3.20), mat('lens', '#FFF2C8', emi=2.), rot=(.5, 0, 0))
    luz((0, -.4, 3.1), 90, '#FFE9C0', .4); luz((-1.6, -1.8, 2.4), 44, '#CFE0FF', .5); luz((1.7, -1.8, 2.3), 44, '#FFD0E8', .5)
