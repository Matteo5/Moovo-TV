import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
import plano, mundoacc as MA
from suite3d import *
def A1(): MA.studio()
def S1(): MA.studio()
def S2(): MA.studio(); tv_camera((-1.22, -1.05, 0), math.pi - .45); tv_camera((1.30, -1.0, 0), math.pi + .42)
def S3(): MA.studio()
def S4(): MA.studio()
def Fz(): MA.studio()
def Lo():
    pink(); floor('terra', '#A840A0', 1.35, .5, (30, 20)); b = [boards('bt', c, 1.7) for c in ('#E0A050', '#D09044')]; y = 3.2
    [caixa('bt', (1.45, 1.3, .42), (0, y, .21 + i * .42), b[i % 2], eixo=0, bis=.02) for i in range(12)]; [caixa('bp', (.16, .12, 5.0), (x, y - .66, 2.5), mat('bp', '#FFD23F', rug=.6), bis=.02) for x in (-.72, 0, .72)]
    caixa('bh', (1.75, 1.5, 1.7), (0, y, 5.7), mat('bh', '#F0B860', rug=.7), bis=.03); [caixa('bl', (1.95, 1.7, .14), (0, y, z), mat('bl', '#FFD23F', rug=.5), bis=.02) for z in (4.86, 6.56)]
    malha('bs', [(-.95, y - .85, 6.6), (.95, y - .85, 6.6), (.95, y + .85, 6.6), (-.95, y + .85, 6.6), (0, y, 8.6)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat('bs', '#2C3FA0', rug=.6))
    [house(x, yy, s, WC[i], RC[i], '#FFD98A') for i, (x, yy, s) in enumerate(((-3.0, 2.1, 1.25), (-1.75, 2.15, 1.0), (1.85, 2.1, 1.1), (3.3, 2.15, 1.3)))]
    r = mat('bus', '#E8202C', rug=.35, esp=.5); w = mat('busw', '#CFF0FF', emi=.5); caixa('bus', (2.0, .8, 1.35), (-1.45, .55, .92), r, bis=.08); [caixa('bw', (.32, .04, .34), (-1.45 - .78 + i * .39, .14, z), w, bis=.02) for i in range(5) for z in (.80, 1.32)]; caixa('bb', (2.0, .03, .10), (-1.45, .14, 1.06), mat('bb', '#F3F5FF')); [cil('wh', .19, .10, (-1.45 + s * .62, .16, .20), mat('wh', '#141B36'), rot=(math.pi / 2, 0, 0)) for s in (-1, 1)]
    caixa('pb', (.62, .62, 1.75), (1.55, .5, .88), r, bis=.05); [caixa('pg', (.17, .04, .26), (1.55 - .19 + .19 * i, .185, .55 + .32 * j), w, bis=.01) for i in range(3) for j in range(4)]; key(y=-2.2, fa=70, fb=56); luz((0, .6, 5.4), 90, '#FFE2AE', .5)
def H1(): MA.B()
def Pr(): MA.B()
def H3(): MA.B()
def Em(): MA.C()
def lounge():
    day(60, 1.9); room('#7A4AC8', '#6E40BC', '#8A9AE0'); sofa((-.75, 1.15, 0), '#1EA8D8', 1.6); lamp((-1.95, 1.7, 0), 1.6); m = plano.MON; drawers((m[0], m[1] + .1, 0), out=(0, 0, 0)); tv((m[0], m[1], 1.28), ('#20263A',), .3, plano.MS, ears=False); picture(-.75, 2.33, 2.35, .9, .55, '#FF8A1F', '#FF8A1F'); key(fc_=20)
def H2(): lounge()
def X1(): lounge()
def Me():
    pink(); floor('tabuas', '#A050B0', 1.3, .8)
    for s, c, d in ((-1, '#1E8CD8', '#1A7CC4'), (1, '#8A4AE0', '#7C40D0')): [caixa('mw', (.42, .12, 5.), (s * (.21 + .42 * i), 2.4, 2.5), mat('mw' + (c, d)[i % 2], (c, d)[i % 2], rug=.8), bis=.01) for i in range(14)]
    caixa('ml', (.09, .16, 5.), (0, 2.34, 2.5), mat('ml', '#FFD23F', emi=.6)); spots((-.85, .85)); key(fa=70, fb=60, fc_=10); luz((0, 1.6, 1.2), 60, '#FFB0E0', .5)
def Mk():
    night(60, 1.5); room('#C23A8C', '#B03280', '#7A6AC8'); caixa('mir', (1.9, .06, 1.35), (0, 2.30, 2.05), mat('mir', '#6FA8F0', rug=.25, emi=.25), bis=.03); frame_bulbs(0, 2.24, 2.05, 1.95, 1.40, 24); w = boards('mkd', '#7648D8'); caixa('mkd', (2.6, .6, .85), (0, 1.75, .42), w, eixo=0, bis=.03); caixa('mkt', (2.7, .68, .07), (0, 1.75, .88), mat('mkt', '#F3F5FF', rug=.4), bis=.02)
    for i, (x, c, h) in enumerate(((-1.05, '#1EC8FF', .26), (-.85, '#FFD23F', .18), (.85, '#FF8A1F', .28), (1.05, '#3CC88A', .20))): cil('pot', .07, h, (x, 1.62, .92 + h / 2), mat('pot' + c, c, rug=.35), bis=.01)
    cil('sts', .30, .10, (0, .62, .62), mat('sts', '#141B36', rug=.5), bis=.03); cil('stp', .05, .6, (0, .62, .30), mat('stp', '#C8D4F0', rug=.3)); cil('stb', .28, .05, (0, .62, .03), mat('sts', '#141B36')); key(fc_=20)
def J1():
    night(60, 1.5); room('#2E8AB8', '#267CA8', '#7A6AC8'); desk((-.75, .75, 0), 1.7, '#FF8A1F'); caixa('lap', (.5, .34, .03), (-.55, .70, 1.03), mat('lap', '#C8D4F0', rug=.3), bis=.01); caixa('laps', (.5, .03, .32), (-.55, .54, 1.19), mat('laps', '#AAB8E0', rug=.3), r=(.25, 0, 0), bis=.01); lamp((-2.0, 1.7, 0), 1.6); picture(-.9, 2.33, 2.5, .7, .5, '#FF3EA5', '#FF3EA5')
    caixa('sgn', (1.55, .08, .46), (.70, 2.28, 2.85), mat('sgn', '#1B2A66', rug=.6), bis=.05); letreiro('RECRUTEMENT', (.70, 2.20, 2.85), 1.32, '#FFD23F'); key(fc_=20)
def Vu():
    pink(); floor('tabuas', '#A050B0', 1.3, .8); wall('#8A2E8A', '#742478', 2.6, 5., .45); caixa('ph', (1.72, .20, 3.0), (0, 1.35, 1.62), mat('ph', '#141B36', rug=.35, esp=.6), bis=.12); caixa('phs', (1.54, .02, 2.66), (0, 1.24, 1.64), mat('phs', '#F3F5FF', emi=.2), bis=.01); cil('php', .62, .14, (0, 1.4, .07), mat('php', '#FFD23F', rug=.5), bis=.02); spots((-1.5, 1.5), y=.6, z=3.9); key(fa=70, fb=60, fc_=20)
