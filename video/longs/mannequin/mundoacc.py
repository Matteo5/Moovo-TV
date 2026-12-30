# "Le mannequin" sets: a ghost-train corridor used as a TV location, and a plank wall with a wanted poster.
from kit import *
import natureza as N, joias as JO, planoacc as plano
from pecas3 import letreiro

TRAIL = ('#1EC8FF', '#9B6BFF', '#FF3EA5', '#FF8A1F', '#FFD23F')

def tv(p, colours, glow=1.0, s=1.):
    """old wooden TV set: bars of light in the logo colours"""
    v = vazio('tvset', p); v.scale = (s,) * 3
    wood = mtex('tvwood', 'tabuas', (1.3, 1.3), alt='tabuas', fb=.25, rug=.45, esp=.4, tinta='#C8794A', cor_mul=1.25)
    dark = mat('tvdark', '#141B36', rug=.4, esp=.5); knob = mat('knob', '#F3F5FF', rug=.3)
    caixa('set', (1.20, .62, .92), (0, 0, .53), wood, bis=.06, pai=v); caixa('bezel', (.86, .05, .72), (-.12, -.31, .54), dark, bis=.05, pai=v)
    W, H = .74, .60; n = len(colours)
    for i, c in enumerate(colours): caixa('bar', (W / n, .03, H), (-.12 - W / 2 + W / n * (i + .5), -.335, .54), mat('bar' + c, c, emi=glow), bis=0, pai=v)
    for k in (.70, .50): cil('knob', .055, .05, (.455, -.325, k), knob, rot=(math.pi / 2, 0, 0), bis=.008, pai=v)
    for sx in (-1, 1): tubo('ear', [(0, .05, .99), (sx * .42, .1, 1.50)], .013, knob, pai=v)

def tv_camera(p, rot):
    """chunky studio camera on a tripod, no brand"""
    v = vazio('tvcam', p); v.rotation_euler = (0, 0, rot)
    b = mat('cambody', '#3E5AA8', rug=.45, esp=.5); d = mat('camdark', '#17203F', rug=.4, esp=.5); w = mat('camw', '#E8EDFF', rug=.4)
    caixa('body', (.40, .78, .44), (0, 0, 1.38), b, bis=.05, pai=v); caixa('band', (.42, .10, .46), (0, .12, 1.38), w, bis=.02, pai=v)
    cil('lens', .13, .30, (0, -.52, 1.38), d, rot=(math.pi / 2, 0, 0), bis=.01, pai=v); cil('glass', .10, .02, (0, -.68, 1.38), mat('glass', '#6FD0FF', rug=.08, esp=1., emi=.35), rot=(math.pi / 2, 0, 0), pai=v)
    caixa('finder', (.16, .34, .14), (0, .10, 1.68), d, bis=.02, pai=v); cil('tally', .035, .04, (0, -.12, 1.68), mat('tally', '#FF3D3D', emi=2.2), pai=v)
    for x, y in ((-.42, -.34), (.42, -.34), (0, .50)): tubo('tri', [(x * .15, y * .15, 1.16), (x, y, 0)], .026, d, pai=v)

def spot(p, alvo_x):
    d = mat('spotd', '#1B2547', rug=.5); x, y, z = p
    tubo('stand', [(x, y, 0), (x, y, z)], .025, d); [tubo('foot', [(x, y, .22), (x + a, y + b, 0)], .02, d) for a, b in ((.3, 0), (-.18, .26), (-.18, -.26))]
    v = vazio('spot', p); v.rotation_euler = (0, 0, math.atan2(alvo_x - x, 1.6)); caixa('can', (.34, .30, .34), (0, 0, 0), d, bis=.04, pai=v); cil('face', .14, .03, (0, -.17, 0), mat('spotf', '#FFF2C8', emi=2.4), rot=(math.pi / 2, 0, 0), pai=v)
    for s in (-1, 1): caixa('flap', (.02, .20, .32), (s * .20, -.22, 0), d, r=(0, 0, -s * .5), bis=0, pai=v)

def ghost_train(wall, wall2, cloth, sign, floor):
    fl = mtex('floor', 'xadrez', (.55, .55), alt='xadrez', fb=.2, rug=.35, esp=.45, tinta=floor, cor_mul=1.15); caixa('floor', (18, 14, .2), (0, 1.5, -.1), fl, bis=0)
    a = mtex('pa' + wall, 'tabuado9', (.6, .6), alt='tabuado9_alt', fb=.5, rug=.75, tinta=wall, cor_mul=1.7); b = mtex('pb' + wall2, 'tabuado9', (.6, .6), alt='tabuado9_alt', fb=.5, rug=.75, tinta=wall2, cor_mul=1.7)
    for i in range(20): caixa('plank', (.60, .10, 7.2), (-5.7 + i * .60, 3.4, 3.6), a if i % 2 else b, eixo=2, bis=.02)
    caixa('skirt', (13, .16, .34), (0, 3.32, .17), mat('skirt', '#141B3C', rug=.6), bis=.03); caixa('beam', (13, .26, .24), (0, .05, 3.35), mtex('beam', 'dormente', (.8, .8), alt='dormente_alt', rug=.8, tinta='#7A5A9A', cor_mul=1.2), eixo=0, bis=.03)
    c = mat('cloth' + cloth, cloth, rug=.85, esp=.1); c2 = mat('cloth2' + cloth, cloth, rug=.95, esp=.05)
    for sx in (-1, 1):                                                     # stage curtains
        for k in range(7): cil('fold', .13 - .008 * k, 7.0, (sx * (2.15 + .20 * k), 2.75 + .06 * (k % 2), 3.5), c if k % 2 else c2, n=20)
        tubo('tie', [(sx * 2.0, 2.58, 1.35), (sx * 2.7, 2.55, 1.28), (sx * 3.4, 2.6, 1.35)], .06, mat('tie', '#FFD23F', rug=.5))
    letreiro('FRISSONS', (.25, 3.18, 3.98), 3.0, sign)
    for i in range(15):                                                    # light bulbs in the logo colours
        t = i / 14.; ang = math.pi * (1 - t); k = TRAIL[i % 5]; ico_ = torno('bulb', [(.001, -.07), (.05, -.05), (.07, 0), (.05, .05), (.001, .07)], (.25 + 1.95 * math.cos(ang), 3.16, 3.62 + 1.05 * math.sin(ang)), mat('bulb' + k, k, emi=2.0), n=16)
    N.caixote((-1.75, 1.75, 0), (1.0, .66, .52), .06); N.caixote((2.25, .9, 0), (.7, .5, .44), -.2); JO.rolo_corda((-1.55, -.75, 0), .20)

def A():
    mundo('ceu4_noite', amb='#5A78F4', forca=1.0, rot=150, chao='#1C2D5E'); sol(plano.SOL, 2.0, '#B8CCFF')
    ghost_train('#3A55B0', '#2A3F8C', '#C23A8C', '#FFD23F', '#8FA4E0'); tv((-1.75, 1.75, .52), TRAIL, .55)
    tv_camera((2.05, 2.05, 0), -.95); spot((-2.25, .2, 2.0), -.2)
    luz((-1.5, -1.6, 2.6), 60, '#FFE2AE', .5); luz((1.7, -1.8, 2.3), 40, '#CFE0FF', .5); luz((0, 2.3, 2.8), 26, '#FF7AC0', .4); luz((.25, 2.2, 4.1), 34, '#FFE9B0', .3)

def B():
    mundo('ceu4_por', amb='#A04AE0', forca=.95, rot=40, chao='#8A2A6E'); sol(plano.SOL, 2.4, '#FFB890')
    ghost_train('#7A2E92', '#5E2078', '#FF8A1F', '#FFFFFF', '#C888D0'); tv((-1.75, 1.75, .52), ('#F3F5FF', '#FF3D6E', '#F3F5FF', '#FF3D6E', '#F3F5FF'), .6)
    tv_camera((2.05, 2.05, 0), -.95); spot((-2.25, .2, 2.0), -.2)
    luz((-1.5, -1.6, 2.6), 60, '#FFE2AE', .5); luz((1.7, -1.8, 2.3), 44, '#FFC0E0', .5); luz((0, 2.3, 2.8), 40, '#FF3EA5', .4)

def C():
    mundo('ceu4_noite', amb='#5A78F4', forca=1.05, rot=60, chao='#3A2A6E'); sol((-.45, .70, -.55), 2.4, '#C4D2FF')
    gr_ = mtex('dirt', 'terra', (.5, .5), rug=.95, tinta='#6A7AD8', cor_mul=1.3); caixa('ground', (18, 12, .2), (0, 1.5, -.1), gr_, bis=0)
    w = [mtex('w%d' % i, 'tabuado9', (.5, .5), alt='tabuado9_alt', fb=.5, rug=.85, tinta=t, cor_mul=1.7) for i, t in enumerate(('#3A5AD8', '#2E4CC4', '#4A6AE6'))]
    for i in range(12): caixa('plank', (11, .10, .335), (0, 1.0 + .012 * (i % 2), .17 + i * .345), w[i % 3], eixo=0, bis=.018)
    for x in (-1.75, 1.85): caixa('post', (.24, .22, 4.4), (x, .88, 2.2), mtex('post', 'dormente', (.8, .8), alt='dormente_alt', rug=.85, tinta='#5A6AC8', cor_mul=1.3), eixo=2, bis=.03)
    JO.lampiao((-1.32, .30, .44), s=1.7, luz_=46); N.caixote((-1.32, .32, 0), (.72, .52, .43), .12); JO.moedas((-.92, -.35, 0), s=1.6); JO.rolo_corda((1.55, .2, 0), .24)
    luz((-1.5, -.6, 1.1), 16, '#FFC060', .3) ; luz((1.1, -1.9, 2.5), 50, '#E4EAFF', .5)

def G():
    mundo('ceu4_noite', amb='#5A78F4', forca=1.0, rot=120, chao='#1C2D5E'); sol(plano.SOL, 2.0, '#B8CCFF')
    gd = mtex('grass', 'terra', (.5, .5), rug=.95, tinta='#5A74D8', cor_mul=1.3); caixa('ground', (20, 16, .2), (0, 2.5, -.1), gd, bis=0)
    a, b = mat('strA', '#C23A8C', rug=.85), mat('strB', '#F3E9FF', rug=.85)
    for i in range(18): cil('stripe', .16, 5.4, (-2.72 + i * .32, 2.35 + .04 * (i % 2), 2.7), a if i % 2 else b, n=18)      # striped tent wall
    wd = mtex('crateA', 'tabuado9', (.8, .8), alt='tabuado9_alt', fb=.5, rug=.7, tinta='#C88A54', cor_mul=1.7); wi = mtex('crateB', 'tabuado9', (.8, .8), alt='tabuado9_alt', fb=.5, rug=.8, tinta='#7A4E3A', cor_mul=1.4)
    caixa('step', (1.7, 1.2, .28), (0, .95, .14), wd, eixo=0, bis=.03); caixa('back', (1.10, .08, 2.25), (0, 1.40, 1.42), wi, eixo=2, bis=.02)          # upright display box
    for sx in (-1, 1): caixa('side', (.10, .62, 2.25), (sx * .58, 1.12, 1.42), wd, eixo=2, bis=.03)
    caixa('top', (1.36, .70, .12), (0, 1.10, 2.60), wd, eixo=0, bis=.03)
    caixa('sign', (1.95, .10, .62), (0, .86, 3.02), mat('signb', '#1B2A66', rug=.6), bis=.05); letreiro('5 CENTS', (0, .78, 3.02), 1.62, '#FFD23F')
    for i in range(26):                                                    # bulbs around the sign
        t = i / 26. * 2 * (1.95 + .62); L_ = [(1.95, 1, 0), (.62, 0, -1), (1.95, -1, 0), (.62, 0, 1)]; x, z = -.975, 3.33
        for d, ux, uz in L_:
            m_ = min(t, d); x += ux * m_; z += uz * m_; t -= m_
            if t <= 0: break
        k = TRAIL[i % 5]; torno('bulb', [(.001, -.05), (.04, -.035), (.055, 0), (.04, .035), (.001, .05)], (x, .78, z), mat('bulb' + k, k, emi=2.0), n=14)
    cil('bucket', .20, .30, (0, .45, .17), mat('bucket', '#FF8A1F', rug=.5), r2=.25, bis=.01); JO.moedas((0, .42, .30), s=1.2); JO.moedas((.55, .10, 0), s=1.3)
    N.caixote((-1.75, .95, 0), (.9, .6, .5), .1); JO.lampiao((-1.75, .95, .50), s=1.5, luz_=30)
    luz((0, -.3, 2.9), 40, '#FFE2AE', .4); luz((-1.6, -2.0, 2.6), 50, '#CFE0FF', .5); luz((1.7, -1.9, 2.4), 40, '#FFC0E0', .5)
