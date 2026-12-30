# Sets of the full "mannequin" story.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/commun'))
import plano, mundoacc as MA
from moovo3d import *
NUIT = dict(amb='#5A78F4', forca=1.05, chao='#1C2D5E'); MAG = dict(amb='#A04AE0', forca=.95, chao='#8A2A6E')
def key(a='#FFE2AE', b='#CFE0FF', c='#FF7AC0', y=-1.7, fa=60, fb=44, fc_=30):
    luz((-1.6, y, 2.7), fa, a, .5); luz((1.7, y, 2.4), fb, b, .5); luz((0, 2.0, 3.0), fc_, c, .4)
def I(): MA.A()
Cr = Re = Fi = I
def Ou():
    MA.A(); [caixa('web', (.02, .02, .9), (x, 2.4, 3.2), mat('web', '#8FA4E0')) for x in (-1.1, .9)]

# ---- railway
def wheel(x, y, r, v): cil('wh', r, .12, (x, y, r), mat('wh', '#17203F', rug=.5), rot=(math.pi / 2, 0, 0), bis=.02, pai=v); cil('hub', r * .45, .14, (x, y - .01, r), mat('hub', '#FFD23F', rug=.4), rot=(math.pi / 2, 0, 0), pai=v)
def loco3(v, x, body, trim):
    b = mat('lb' + body, body, rug=.45, esp=.5); t = mat('lt' + trim, trim, rug=.45); k = mat('lk', '#17203F', rug=.5)
    cil('boil', .62, 2.5, (x - .9, 0, 1.35), b, rot=(0, math.pi / 2, 0), bis=.04, pai=v); [cil('ring', .65, .10, (x - .9 + d, 0, 1.35), t, rot=(0, math.pi / 2, 0), pai=v) for d in (-.9, 0, .9)]
    caixa('cab', (1.2, 1.3, 1.9), (x + .95, 0, 1.55), b, bis=.05, pai=v); caixa('croof', (1.5, 1.5, .14), (x + .95, 0, 2.55), t, bis=.04, pai=v); caixa('cwin', (.62, .06, .56), (x + .95, -.66, 1.95), mat('win', '#FFC860', emi=.7), bis=.02, pai=v)
    cil('stack', .16, .7, (x - 1.7, 0, 2.2), k, r2=.30, pai=v); cil('dome', .22, .34, (x - .7, 0, 2.05), t, bis=.08, pai=v); cil('lampl', .20, .20, (x - 2.25, 0, 1.75), mat('lampl', '#FFF2C8', emi=2.4), rot=(0, math.pi / 2, 0), pai=v)
    caixa('frame', (3.6, 1.1, .22), (x - .3, 0, .62), k, bis=.03, pai=v); [wheel(x + d, -.62, r, v) for d, r in ((-1.6, .30), (-.8, .46), (.25, .46), (1.2, .34))]
def coach(v, x, col, win, L=3.6):
    c = mat('cc' + col, col, rug=.5, esp=.4); caixa('coach', (L, 1.3, 1.75), (x, 0, 1.55), c, bis=.06, pai=v); caixa('crf', (L + .2, 1.5, .18), (x, 0, 2.52), mat('crf', '#1B2547', rug=.6), bis=.06, pai=v); caixa('cst', (L + .02, 1.33, .12), (x, 0, 1.12), mat('cst', '#FFD23F', rug=.5), pai=v)
    [caixa('w', (.52, .06, .62), (x - L / 2 + .55 + i * .83, -.65, 1.85), mat('win' + win, win, emi=.55), bis=.02, pai=v) for i in range(int(L / .83))]; caixa('cfr', (L, 1.0, .18), (x, 0, .58), mat('lk', '#17203F'), pai=v); [wheel(x + d, -.60, .30, v) for d in (-L / 2 + .5, -L / 2 + 1.15, L / 2 - 1.15, L / 2 - .5)]
def rails(gcol):
    floor('terra', gcol, 1.35, .5, (34, 14)); st = mat('rail', '#A9B6E8', rug=.3, met=.4); [caixa('rl', (34, .09, .11), (0, y, .13), st, bis=.01) for y in (1.65, 2.85)]; [caixa('sl', (.24, 1.75, .09), (-12 + i * .62, 2.25, .06), mat('sl', '#5A3A4A', rug=.9), bis=.02) for i in range(40)]
    for x, y, h, r in ((-4.5, 9, 3.6, 2.4), (-1.6, 11, 4.8, 2.2), (2.6, 10, 3.4, 2.0), (6., 9, 4.4, 2.6)): cil('mesa', r, h, (x, y, h / 2), mat('mesa' + gcol, gcol, rug=.95), r2=r * .72, n=9)
    for x, y, s in ((-2.6, .9, 1.), (3.0, .7, .8)):                         # cactus
        g = mat('cact', '#2FAE8E', rug=.8); cil('ca', .15 * s, 1.5 * s, (x, y, .75 * s), g, bis=.10 * s); tubo('cb', [(x, y, .7 * s), (x + .38 * s, y, .72 * s), (x + .40 * s, y, 1.15 * s)], .09 * s, g); tubo('cb', [(x, y, .5 * s), (x - .34 * s, y, .52 * s), (x - .36 * s, y, .9 * s)], .08 * s, g)
def R1():
    mundo('ceu4_noite', rot=150, **NUIT); sol(plano.SOL, 2.1, '#B8CCFF'); rails('#4A66D0'); v = vazio('train', (0, 2.25, .1)); loco3(v, .2, '#C23A8C', '#FFD23F'); coach(v, 4.4, '#7648D8', '#FFE2A0'); coach(v, 8.3, '#7648D8', '#FFE2A0')
    chaves(v, 'location', [(80, (4.6, 2.25, .1)), (124, (1.4, 2.25, .1)), (165, (.6, 2.25, .1))]); key()
def R2():
    mundo('ceu4_por', rot=40, **MAG); sol(plano.SOL, 2.3, '#FFB890'); rails('#A840A0'); v = vazio('train', (0, 2.25, .1)); loco3(v, -4.3, '#1EA0E0', '#FFFFFF'); [coach(v, -.4 + 3.9 * i, '#1E78C8', '#FFF0B0') for i in range(3)]
    chaves(v, 'location', [(306, (3.4, 2.25, .1)), (340, (.35, 2.25, .1)), (418, (.35, 2.25, .1))]); key('#FFE2AE', '#FFC0E0', '#FF3EA5')

# ---- inside the train, the safe
def K():
    mundo('ceu4_noite', rot=60, **NUIT); sol(plano.SOL, 1.4, '#B8CCFF'); floor('tabuas', '#8A6AC8', 1.3, .8); w = [boards('kw', c, 1.6, .5) for c in ('#5A4AB8', '#4C3EA4')]
    for i in range(22): caixa('kp', (.42, .10, 4.4), (-4.6 + i * .42, 2.0, 2.2), w[i % 2], eixo=2, bis=.015)
    [caixa('rib', (.16, .20, 4.4), (x, 1.9, 2.2), mat('rib', '#2A2460', rug=.6), bis=.02) for x in (-2.3, 0, 2.3)]; caixa('kwin', (.9, .06, .7), (-1.15, 1.93, 2.35), mat('kwin', '#5A84E8', emi=.35), bis=.03); caixa('kwf', (1.06, .05, .86), (-1.15, 1.95, 2.35), mat('kwf', '#FFD23F', rug=.5), bis=.03)
    s = mat('safe', '#4A5A8E', rug=.35, esp=.6); d = mat('safed', '#6A7CB8', rug=.35, esp=.6); g = mat('gold', '#FFD23F', rug=.3); p = (.95, 1.05)
    caixa('sback', (1.25, .10, 1.45), (p[0], p[1] + .42, .80), s, bis=.03); [caixa('sside', (.12, .9, 1.45), (p[0] + x * .57, p[1], .80), s, bis=.03) for x in (-1, 1)]; [caixa('stop', (1.25, .9, .12), (p[0], p[1], z), s, bis=.03) for z in (.13, 1.47)]; caixa('sin', (1.0, .05, 1.2), (p[0], p[1] + .35, .8), mat('sin', '#1B2547'))
    v = vazio('door', (p[0], p[1] - .47, .80)); caixa('sdoor', (1.22, .10, 1.42), (0, 0, 0), d, bis=.03, pai=v); caixa('sdin', (.96, .04, 1.14), (0, -.06, 0), s, bis=.02, pai=v); cil('dial', .17, .08, (-.12, -.10, .12), g, rot=(math.pi / 2, 0, 0), bis=.02, pai=v); [tubo('hdl', [(-.12, -.14, .12), (-.12 + .27 * math.cos(a), -.14, .12 + .27 * math.sin(a))], .022, g, pai=v) for a in (.5, 2.6, 4.7)]
    B = plano.BOOM; chaves(v, 'location', [(164, (p[0], p[1] - .47, .80)), (B, (p[0], p[1] - .47, .80)), (B + 5, (1.9, -.2, 2.1)), (B + 11, (2.45, -.9, 1.6)), (B + 16, (2.3, -.9, .55))]); chaves(v, 'rotation_euler', [(164, (0, 0, 0)), (B, (0, 0, 0)), (B + 16, (1.2, 1.4, .8))])
    sv = mat('silver', '#E8F0FF', rug=.12, met=.7, emi=.25); m = torno('melt', [(.001, .05), (.45, .045), (.62, .03), (.70, 0)], (0, 0, 0), sv); u = vazio('mv', (p[0] - .1, p[1] - .62, .02)); m.parent = u; chaves(u, 'scale', [(164, (.001,) * 3), (B + 3, (.001,) * 3), (B + 22, (1.2, .85, 1.))])
    for i, (x, h) in enumerate(((-.32, .42), (-.08, .72), (.16, .50), (.36, .28))): o = cil('drip', .055, h, (0, 0, -h / 2), sv, bis=.03); u = vazio('dv', (p[0] + x, p[1] - .46, .72)); o.parent = u; chaves(u, 'scale', [(164, (.001,) * 3), (B + 2, (.001,) * 3), (B + 14 + 3 * i, (1, 1, 1))])
    N.caixote((-1.9, 1.35, 0), (.9, .6, .6), .1); N.caixote((-1.8, 1.4, .6), (.6, .5, .42), -.2); JO.lampiao((-1.85, 1.2, 1.02), s=1.4, luz_=24); JO.rolo_corda((2.1, 1.3, 0), .26); key(fc_=18)

# ---- the barn
def Gr():
    mundo('ceu4_noite', rot=150, **NUIT); sol(plano.SOL, 2.0, '#B8CCFF'); floor('terra', '#4A66D0', 1.35, .5, (24, 16)); w = [boards('gw', c, 1.7, .5) for c in ('#C23A6C', '#A82E5C')]; t = mat('gt', '#F3E9FF', rug=.7)
    for i in range(14):
        x = -2.6 + i * .4; h = 3.0 + 1.7 * (1 - abs(x) / 2.8); caixa('gp', (.40, .12, h), (x, 2.6, h / 2), w[i % 2], eixo=2, bis=.015)
    for sx in (-1, 1): tubo('gr', [(0, 2.45, 4.95), (sx * 1.75, 2.45, 3.95), (sx * 3.05, 2.45, 2.75)], .13, mat('groof', '#2A2460', rug=.8)); caixa('gd', (.95, .08, 2.1), (sx * .49, 2.48, 1.05), boards('gdo', '#8A2450', 1.6), eixo=2, bis=.02); [tubo('gx', [(sx * .06 if s > 0 else sx * .92, 2.41, .1), (sx * .92 if s > 0 else sx * .06, 2.41, 2.0)], .045, t) for s in (-1, 1)]; [caixa('gb', (.95, .06, .09), (sx * .49, 2.41, z), t) for z in (.08, 2.04)]
    caixa('hl', (.95, .06, .85), (0, 2.50, 3.25), mat('hl', '#FFB84A', emi=1.6), bis=.02); [caixa('hf', d, p, t, bis=.01) for d, p in (((1.15, .08, .10), (0, 2.46, 3.72)), ((1.15, .08, .10), (0, 2.46, 2.78)), ((.10, .08, 1.0), (-.53, 2.46, 3.25)), ((.10, .08, 1.0), (.53, 2.46, 3.25)))]
    hy = mat('hay', '#FFD23F', rug=.95); [cil('hay', .42, .8, (x, y, .42), hy, rot=(0, math.pi / 2, .2), bis=.04) for x, y in ((-2.2, 1.6), (2.5, 1.9))]; N.cerca((-6, 3.2, 0), (-3, 2.7, 0), 1.2); N.cerca((3.1, 2.7, 0), (6, 3.2, 0), 1.2); JO.lampiao((1.25, 2.1, 0), s=1.8, luz_=36); luz((0, 1.4, 3.2), 26, '#FFB84A', .3); key(y=-2.2, fa=80, fb=60)

# ---- the undertaker's parlour
def parlour(A_, B_, mood, sign=False, empty=False):
    mundo('ceu4_noite' if mood is NUIT else 'ceu4_por', rot=60, **mood); sol(plano.SOL, 1.5, '#FFE0B8'); floor('tabuas', '#A86AA0' if mood is MAG else '#7A6AC8', 1.3, .8); wall(A_, B_, 2.4, 5., .30); caixa('ski', (12, .16, .30), (0, 2.32, .15), mat('ski', '#1B2547', rug=.6), bis=.03); caixa('rl', (12, .10, .08), (0, 2.33, 1.15), mat('rlg', '#FFD23F', rug=.5))
    wd = boards('cof', '#C88A54', 1.7, .8); wi = boards('cofi', '#7A2E5A', 1.4, .8)
    caixa('stp', (1.7, 1.1, .22), (0, 1.25, .11), wd, eixo=0, bis=.03); O = [(-.42, .22), (.42, .22), (.66, 1.75), (.40, 2.62), (-.40, 2.62), (-.66, 1.75)]     # upright coffin
    malha('cb', [(x, 1.75, z) for x, z in O], [tuple(range(6))[::-1], tuple(range(6))], wi)
    for a, b in zip(O, O[1:] + O[:1]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); caixa('cs', (L + .06, .55, .08), ((a[0] + b[0]) / 2, 1.50, (a[1] + b[1]) / 2), wd, r=(0, -math.atan2(b[1] - a[1], b[0] - a[0]), 0), bis=.015)
    if sign: caixa('sgn', (1.95, .10, .56), (0, 1.30, 3.12), mat('signb', '#1B2A66', rug=.6), bis=.05); letreiro('5 CENTS', (0, 1.22, 3.12), 1.55, '#FFD23F'); frame_bulbs(0, 1.22, 3.12, 1.95, .56)
    else: picture(-1.55, 2.30, 2.5, .8, 1.0, '#FFD23F', '#3A2A6E'); picture(1.55, 2.30, 2.5, .8, 1.0, '#FFD23F', '#3A2A6E')
    lamp((-1.75, 1.5, 0), 1.5); [cil('vase', .16, .34, (x, 1.35, .17), mat('vase', '#1EC8FF', rug=.4), r2=.22, bis=.02) for x in (1.45,)]; [JO.flor((1.45 + dx, 1.35, .34), 1.5, c, i) for i, (dx, c) in enumerate(((-.12, '#FF3EA5'), (.02, '#FFD23F'), (.14, '#FF8A1F')))]
    key(b='#CFE0FF' if mood is NUIT else '#FFC0E0', fc_=16)
def P1(): parlour('#3A4AA8', '#33429A', NUIT)
def P2(): parlour('#3A4AA8', '#33429A', NUIT, True)
P3 = P1
def Fx(): parlour('#A8308C', '#942678', MAG)

# ---- on tour: three stands side by side
def To():
    mundo('ceu4_noite', rot=120, **NUIT); sol(plano.SOL, 2.0, '#B8CCFF'); floor('terra', '#5A74D8', 1.3, .5, (30, 14))
    for x0, a, b, txt, L in ((-4.2, '#FF8A1F', '#FFF0D8', 'FOIRE', 1.7), (0, '#7648D8', '#E8DCFF', 'MUSÉE DU CRIME', 2.6), (4.0, '#C23A8C', '#F3E9FF', 'TRAIN FANTÔME', 2.6)):
        m = (mat('ta' + a, a, rug=.85), mat('tb' + b, b, rug=.85)); [cil('ts', .165, 3.3, (x0 - 1.49 + i * .33, 2.6 + .03 * (i % 2), 1.65), m[i % 2], n=16) for i in range(10)]
        for i in range(10): u, v_ = x0 - 1.8 + i * .36, x0 - 1.8 + (i + 1) * .36; malha('tr', [(u, 2.3, 3.3), (v_, 2.3, 3.3), (x0 + (v_ - x0) * .12, 2.5, 4.7), (x0 + (u - x0) * .12, 2.5, 4.7)], [(0, 1, 2, 3)], m[i % 2])
        cil('mast', .05, .7, (x0, 2.5, 4.95), mat('mast', '#FFD23F')); caixa('sg', (3.0, .10, .62), (x0, 2.18, 3.18), mat('signb', '#1B2A66', rug=.6), bis=.05); letreiro(txt, (x0, 2.10, 3.18), L, '#FFD23F'); frame_bulbs(x0, 2.10, 3.18, 3.0, .62, 28); caixa('op', (1.1, .10, 2.0), (x0, 2.38, 1.0), mat('op', '#141B3C', rug=.9), bis=.03)
        luz((x0, .2, 2.9), 50, '#FFE2AE', .4); luz((x0 - 1.2, -1.8, 2.5), 44, '#CFE0FF', .5)
    w = boards('cart', '#C88A54', 1.7, .8); v = vazio('cart', (-4.2, .9, 0)); caixa('cb', (1.5, .8, .12), (0, 0, .50), w, eixo=0, bis=.03, pai=v); [caixa('cs', (1.5, .06, .22), (0, y, .66), w, eixo=0, bis=.02, pai=v) for y in (-.40, .40)]; [wheel(x, y, .26, v) for x in (-.5, .5) for y in (-.44, .44)]; tubo('hd', [(.75, 0, .55), (1.35, 0, .95)], .03, w, pai=v)
    chaves(v, 'location', [(828, (-4.3, .9, 0)), (862, (-3.4, .9, 0)), (888, (.15, .9, 0)), (903, (1.4, .9, 0)), (924, (3.9, .9, 0))])

# ---- the lab
def Au():
    mundo('ceu4_noite', rot=60, **NUIT); sol(plano.SOL, 1.4, '#CFE0FF'); floor('xadrez', '#9AB0E8', 1.15, .55); a, b = mat('tl1', '#6A86D8', rug=.35, esp=.5), mat('tl2', '#5F7ACC', rug=.35, esp=.5)
    [caixa('tile', (.56, .10, .56), (-5 + i * .58, 2.3, .28 + j * .58), a if (i + j) % 2 else b, bis=.02) for i in range(18) for j in range(9)]
    d = mat('trol', '#C8D4F8', rug=.25, esp=.7); caixa('tb', (.9, .55, .06), (1.30, .55, .92), d, bis=.02); [tubo('tl', [(1.30 + x, .55 + y, 0), (1.30 + x, .55 + y, .92)], .025, d) for x in (-.38, .38) for y in (-.2, .2)]
    for i, (x, c) in enumerate(((1.05, '#FF3EA5'), (1.30, '#1EC8FF'), (1.55, '#FFD23F'))): cil('jar', .08, .24 + .05 * i, (x, .55, 1.08 + .025 * i), mat('jar' + c, c, rug=.15, emi=.4), bis=.02)
    caixa('shelf', (1.8, .3, .07), (1.7, 2.1, 2.1), mat('shelf', '#F3F5FF', rug=.5), bis=.02); [cil('jr', .11, .34, (1.1 + i * .32, 2.05, 2.31), mat('jr%d' % i, TRAIL[i % 5], rug=.2, emi=.25), bis=.03) for i in range(4)]
    cil('dish', .52, .20, (-.1, .1, 3.35), mat('dish', '#F3F5FF', rug=.4), r2=.30, bis=.03); cil('dl', .46, .03, (-.1, .1, 3.24), mat('dl', '#FFF6DC', emi=2.2)); tubo('da', [(-.1, .1, 3.4), (-.1, .3, 5)], .05, d); luz((-.1, -.1, 3.0), 70, '#FFF2D8', .4); key(fa=50, fc_=14)

# ---- the cemetery
def Ci():
    mundo('ceu4_noite', rot=150, **NUIT); sol(plano.SOL, 2.2, '#B8CCFF'); floor('terra', '#4A74C8', 1.35, .5, (26, 16)); s = mat('stone', '#A9B6E8', rug=.85); s2 = mat('stone2', '#8494D0', rug=.9)
    def tomb(x, y, k, m=s): caixa('tb', (.95 * k, .22 * k, 1.0 * k), (x, y, .5 * k), m, bis=.03); cil('tt', .475 * k, .19 * k, (x, y + .005, 1.0 * k), m, rot=(math.pi / 2, 0, 0), bis=.02)
    tomb(0, 1.7, 1.5); [tomb(x, y, k, s2) for x, y, k in ((-2.4, 3.2, .9), (2.5, 3.4, 1.), (-1.2, 5., .9), (1.4, 5.4, 1.), (3.9, 4.6, .9), (-3.9, 4.8, 1.))]; N.cerca((-7, 6.4, 0), (7, 6.4, 0), 1.2)
    for x, y, k in ((-3.0, 4.2, 1.2), (3.3, 6.0, 1.5)): cil('tk', .10 * k, 2.4 * k, (x, y, 1.2 * k), mat('tk', '#3A2A5E', rug=.9), r2=.05 * k); [tubo('br', [(x, y, z * k), (x + dx * k, y, (z + .5) * k), (x + dx * 1.5 * k, y, (z + 1.0) * k)], .03 * k, mat('tk', '#3A2A5E')) for z, dx in ((1.2, .5), (1.5, -.5), (1.9, .35), (2.1, -.3))]
    e = mat('earth', '#6A4A7A', rug=.95); [caixa('rim', d_, p, e, bis=.05) for d_, p in (((1.9, .20, .16), (0, -.55, .08)), ((1.9, .20, .16), (0, 1.25, .08)), ((.20, 1.8, .16), (-.90, .35, .08)), ((.20, 1.8, .16), (.90, .35, .08)))]; caixa('pit', (1.7, 1.7, .02), (0, .35, .015), mat('pit', '#1A1238', rug=1.))
    c = mat('conc', '#C8CEE4', rug=.8); v = vazio('cv', (0, .35, .02)); caixa('conc', (1.62, 1.62, .16), (0, 0, .08), c, bis=.03, pai=v); chaves(v, 'scale', [(1250, (.001,) * 3), (1364, (.001,) * 3), (1366, (.35, .35, .3)), (1396, (1, 1, 1.))])
    m = vazio('mix', (2.05, .9, 0)); cil('drum', .55, .9, (0, 0, 1.45), mat('drum', '#FF8A1F', rug=.5), rot=(0, -.75, 0), r2=.34, bis=.06, pai=m); cil('db', .57, .16, (.12, 0, 1.33), mat('db', '#F3F5FF', rug=.5), rot=(0, -.75, 0), pai=m); [tubo('leg', [(.1, y * .3, 1.2), (dx, y * .45, .05)], .05, mat('lk', '#17203F'), pai=m) for y in (-1, 1) for dx in (-.35, .55)]; wheel(.3, -.45, .24, m)
    tubo('chute', [(1.62, .8, 1.62), (1.15, .6, 1.10), (.72, .45, .75)], .11, mat('chute', '#A9B6E8', rug=.4)); f = mat('flow', '#C8CEE4', rug=.7); o = tubo('flow', [(0, 0, .72), (-.10, -.02, .35), (-.14, -.03, .05)], .08, f); u = vazio('fv', (.72, .45, 0)); o.parent = u; chaves(u, 'scale', [(1250, (.001,) * 3), (1361, (.001,) * 3), (1364, (1, 1, 1)), (1398, (1, 1, 1)), (1402, (.001,) * 3)])
    JO.lampiao((-1.35, 1.2, 0), s=1.7, luz_=36); key(y=-2.2, fa=80, fb=60, fc_=40)
