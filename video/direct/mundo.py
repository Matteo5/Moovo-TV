import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'commun'))
import plano
from moovo3d import *

def studio():
    mundo('ceu4_noite', amb='#5A78F4', forca=1.05, rot=150, chao='#1C2D5E'); sol(plano.SOL, 1.9, '#B8CCFF'); floor('tabuas', '#4A5CC8', 1.3, .8)
    for i in range(16): caixa('panel', (.56, .12, 4.6), (-4.2 + i * .56, 2.5 + .05 * (i % 2), 2.3), mat('pn%d' % (i % 2), ('#2C3FA0', '#3A50C0')[i % 2], rug=.7), bis=.02)
    caixa('screen', (2.5, .10, 1.25), (0, 2.30, 2.55), mat('scr', '#141B4A', rug=.5), bis=.04); caixa('scr2', (2.34, .11, 1.09), (0, 2.29, 2.55), mat('scr2', '#2A6CF0', emi=.45), bis=.0)
    caixa('live', (1.9, .12, .52), (0, 2.22, 3.72), mat('live', '#E0202C', emi=.35), bis=.05); letreiro('EN DIRECT', (0, 2.14, 3.72), 1.6, '#FFFFFF'); frame_bulbs(0, 2.12, 3.72, 1.9, .52, 22)
    caixa('desk', (3.0, .70, .74), (0, -.02, .50), mat('desk', '#F3F5FF', rug=.5), bis=.08); caixa('desk2', (2.86, .02, .34), (0, -.385, .52), mat('desk2', '#FF3EA5', rug=.5), bis=.01); caixa('dtop', (3.2, .86, .08), (0, -.02, .90), mat('dtop', '#141B4A', rug=.3, esp=.6), bis=.03)
    for x in (-.75, .75): cil('mug', .065, .15, (x + .42, -.14, 1.015), mat('mug', '#FFD23F', rug=.4), bis=.008); tubo('mic', [(x - .28, -.22, .94), (x - .26, -.24, 1.10), (x - .18, -.20, 1.20)], .014, mat('micb', '#141B36')); torno('micb', [(.001, -.05), (.035, -.03), (.04, 0), (.035, .03), (.001, .05)], (x - .16, -.19, 1.23), mat('micb', '#141B36'))
    for sx in (-1, 1):                                                     # light stands in the logo colours
        [cil('glow', .05, .42, (sx * 1.95, 1.9, .5 + i * .52), mat('gl' + TRAIL[i], TRAIL[i], emi=1.6)) for i in range(5)]
    luz((-1.3, -1.9, 2.8), 70, '#FFE9C8', .5); luz((1.5, -1.9, 2.6), 60, '#FFF0DC', .5); luz((0, 1.4, 3.2), 40, '#8DB0FF', .5)
def A(): studio()
def G(): studio()
def hall(wa, wb, fl):
    floor('xadrez', fl, 1.2, .55); wall(wa, wb, 2.0, 5., .42, 26); caixa('skirt', (12, .14, .26), (0, 1.92, .13), mat('sk' + wb, '#141B3C', rug=.6), bis=.02)
    for x, cor in ((-1.0, '#1EC8FF'), (-.05, '#FF8A1F'), (.95, '#1EC8FF')):
        m = mat('ch' + cor, cor, rug=.6); caixa('seat', (.62, .56, .09), (x, 1.05, .50), m, bis=.04); caixa('back', (.62, .09, .62), (x, 1.34, .92), m, bis=.04); [caixa('leg', (.05, .05, .48), (x + a, 1.05 + b, .24), mat('leg', '#141B36'), bis=.01) for a in (-.25, .25) for b in (-.22, .22)]
    caixa('sgn', (1.75, .08, .50), (.55, 1.90, 2.95), mat('sgn', '#1B2A66', rug=.6), bis=.05); letreiro('ENTRETIENS', (.55, 1.83, 2.95), 1.5, '#FFD23F')
    caixa('dfr', (1.12, .10, 2.30), (-2.05, 1.93, 1.15), mat('dfr', '#F3F5FF'), bis=.02); caixa('door', (.94, .12, 2.18), (-2.05, 1.91, 1.09), boards('door', '#C23A3A'), eixo=2, bis=.03); caixa('dl', (.84, .10, .34), (-2.05, 1.86, 2.58), mat('dl', '#E0202C', emi=.4), bis=.04); letreiro('STUDIO', (-2.05, 1.80, 2.58), .68, '#FFFFFF')
    cil('pot', .19, .34, (1.75, 1.45, .17), mat('pot', '#FF8A1F', rug=.7), r2=.24, bis=.02); [tubo('lf', [(1.75, 1.45, .3), (1.75 + .20 * math.cos(a), 1.45 + .16 * math.sin(a), .85), (1.75 + .46 * math.cos(a), 1.45 + .30 * math.sin(a), 1.12 + .1 * (i % 2))], .035, mat('lf', '#3AB08A', rug=.8)) for i, a in enumerate(np.linspace(0, 6.28, 8, endpoint=False))]
def B():
    mundo('ceu4_noite', amb='#8A9CF8', forca=1.25, rot=100, chao='#3A4A9E'); sol((-.45, .70, -.55), 2.5, '#FFE4C0'); hall('#5A74DC', '#4E66D0', '#B8C4F4')
    luz((-1.5, -1.6, 2.8), 60, '#FFE2AE', .5); luz((1.6, -1.8, 2.5), 50, '#CFE0FF', .5)
def C():
    mundo('ceu4_por', amb='#A04AE0', forca=1.0, rot=40, chao='#8A2A6E'); sol((-.45, .70, -.55), 2.3, '#FFB890'); hall('#A03AA8', '#8A2E9A', '#E0A0E0')
    luz((-1.5, -1.6, 2.8), 60, '#FFE2AE', .5); luz((1.6, -1.8, 2.5), 50, '#FFC0E0', .5)
def I():
    mundo('ceu4_noite', amb='#5A78F4', forca=1.05, rot=60, chao='#3A2A6E'); sol((-.45, .70, -.55), 2.2, '#C4D2FF'); floor('terra', '#5A74D8', 1.3, .5)
    w = [boards('w', t, 1.7) for t in ('#4A5AC8', '#3E4EBC', '#5868D8')]; [caixa('brick', (9, .14, .34), (0, 1.0 + .012 * (i % 2), .17 + i * .345), w[i % 3], eixo=0, bis=.018) for i in range(14)]
    JO.lampiao((-1.50, .35, .44), s=1.5, luz_=40); N.caixote((-1.50, .37, 0), (.72, .52, .43), .12); luz((1.1, -1.9, 2.5), 56, '#E4EAFF', .5); luz((-.9, -1.6, 2.6), 46, '#FFE2AE', .5)
