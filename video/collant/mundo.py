import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'commun'))
import plano
from moovo3d import *

def room(wa, wb, fl, so, sign):
    floor('tabuas', fl, 1.3, .8); wall(wa, wb, 2.35); caixa('skirt', (12, .14, .26), (0, 2.27, .13), mat('sk' + wb, '#141B3C', rug=.6), bis=.02)
    x, y, z = plano.TVP; s = plano.TVS; caixa('stand', (2.05, .95, .10), (x, y, .37), boards('st', '#8A5A3A'), eixo=0, bis=.03); [caixa('leg', (.10, .10, .34), (x + a, y + b, .17), boards('st', '#8A5A3A'), eixo=2, bis=.02) for a in (-.9, .9) for b in (-.36, .36)]
    tv(plano.TVP, ('#20263A',), .3, s, ears=False); lamp((1.75, 1.85, 0), 1.75, forca=34); cil('rug', 1.55, .03, (.1, -.15, .015), mat('rug' + so, so, rug=.95), n=48); cil('rug2', 1.25, .036, (.1, -.15, .018), mat('rug2', '#F3E9FF', rug=.95), n=48); cil('rug3', 1.02, .042, (.1, -.15, .021), mat('rug' + so, so, rug=.95), n=48)
def A():
    mundo('ceu4_noite', amb='#5A78F4', forca=1.05, rot=150, chao='#1C2D5E'); sol(plano.SOL, 1.9, '#B8CCFF'); room('#3A4FB4', '#30429A', '#7A6AE0', '#C23A8C', 1)
    picture(-1.75, 2.28, 2.55, .62, .78, '#FFD23F', '#1EC8FF'); picture(1.05, 2.28, 2.70, .74, .56, '#FFD23F', '#FF8A1F')
    luz((-1.5, -1.6, 2.6), 60, '#FFE2AE', .5); luz((1.6, -1.8, 2.3), 40, '#CFE0FF', .5); luz((-.55, .0, 1.3), 10, '#DDE8FF', .3)
A2 = A
def B():
    mundo('ceu4_por', amb='#A04AE0', forca=.95, rot=40, chao='#8A2A6E'); sol(plano.SOL, 2.3, '#FFB890'); room('#8A2E9A', '#74248A', '#C060B0', '#FF8A1F', 0)
    luz((-1.5, -1.6, 2.6), 60, '#FFE2AE', .5); luz((1.6, -1.8, 2.3), 44, '#FFC0E0', .5); luz((.3, 1.2, 3.2), 34, '#FFE9D0', .4)
def C():
    mundo('ceu4_noite', amb='#5A78F4', forca=1.05, rot=60, chao='#1C2D5E'); sol((-.45, .70, -.55), 2.2, '#C4D2FF')
    floor('terra', '#5A74D8', 1.3, .5); caixa('pave', (12, 1.5, .10), (0, .75, .05), mat('pave', '#4A5AA8', rug=.85), bis=.02)
    w = [boards('fa', t) for t in ('#4A5AC8', '#3E4EBC', '#5868D8')]; [caixa('brick', (5.0, .3, .30), (0, 1.75 + .01 * (i % 2), .15 + i * .305), w[i % 3], eixo=0, bis=.02) for i in range(15)]
    f = mat('wf', '#F3E9FF', rug=.6)
    for x, z in plano.WIN: caixa('win', (.98, .12, .98), (x, 1.58, z), f, bis=.03); caixa('wini', (.84, .13, .84), (x, 1.57, z), mat('wini', '#FFC868', emi=.55), bis=0); caixa('sill', (1.10, .28, .08), (x, 1.50, z - .52), f, bis=.02)
    caixa('door', (.86, .12, 1.55), (.62, 1.58, .85), boards('door', '#B8402E'), eixo=2, bis=.03); cil('kn', .04, .06, (.90, 1.48, .82), mat('kn', '#FFD23F'), rot=(math.pi / 2, 0, 0))
    caixa('roof', (5.4, .6, .22), (0, 1.70, 4.66), mat('roof', '#C23A8C', rug=.7), bis=.04); caixa('sign', (3.3, .12, .74), (0, 1.36, 4.98), mat('signb', '#141B4A', rug=.6), bis=.05); letreiro('CHAÎNE 1', (0, 1.28, 4.98), 2.6, '#FFD23F'); frame_bulbs(0, 1.27, 4.98, 3.3, .74, 30)
    luz((-1.6, -2., 2.6), 60, '#CFE0FF', .5); luz((1.7, -1.6, 2.2), 50, '#FFD0A0', .5); luz((0, .4, 3.0), 40, '#FFE2AE', .5)
W1 = C
