# Moovo TV look test: a city roof at night, one old TV set showing colour bars in the logo colours.
from kit import *
import natureza as N, joias as JO

TRAIL = ('#1EC8FF', '#9B6BFF', '#FF3EA5', '#FF8A1F', '#FFD23F')

def rg(s): return np.random.default_rng(s)

def city(wall, lit, seed=4):
    """blocks with lit windows, far enough to stay a backdrop"""
    r = rg(seed); m = mat('wall', wall, rug=.9); w = [mat('win%d' % i, c, emi=1.3) for i, c in enumerate(lit)]
    x = -34.
    while x < 34:
        for depth, h0 in ((17, 3.2), (30, 6.5)):
            wd = r.uniform(3.6, 5.6); h = h0 + r.uniform(-1.4, 2.6); d = depth + r.uniform(-1.5, 1.5); base = -9.
            caixa('block', (wd, 4, h - base), (x, d + 2, (h + base) / 2), m, bis=.02)
            for zz in np.arange(h - .9, 0, -1.25):
                for xx in np.arange(-wd / 2 + .6, wd / 2 - .3, .85):
                    if r.random() < .42: caixa('win', (.42, .04, .62), (x + xx, d - .02, zz), w[r.integers(len(w))], bis=0)
            if r.random() < .8: aerial((x + r.uniform(-1, 1), d + .6, h), r.uniform(.8, 1.3))
        x += r.uniform(4.2, 5.8)

def aerial(p, s=1., cor='#8FA2D6'):
    """classic rake TV antenna"""
    m = mat('aerial', cor, rug=.45, met=.4); x, y, z = p
    tubo('mast', [(x, y, z), (x, y, z + 1.7 * s)], .022 * s, m)
    tubo('boom', [(x - .55 * s, y, z + 1.62 * s), (x + .55 * s, y, z + 1.62 * s)], .016 * s, m)
    for i, k in enumerate(np.linspace(-.5, .5, 6)):
        L = (.42 - .045 * i) * s; tubo('rod', [(x + k * s, y, z + 1.62 * s - L), (x + k * s, y, z + 1.62 * s + L)], .012 * s, m)

def tv(p, colours, glow=1.15):
    """old wooden TV set: bars of light in the logo colours"""
    x, y, z = p; wood = mtex('tvwood', 'tabuas', (1.3, 1.3), alt='tabuas', fb=.25, rug=.45, esp=.4, tinta='#C8794A', cor_mul=1.25)
    dark = mat('tvdark', '#141B36', rug=.4, esp=.5); knob = mat('knob', '#F3F5FF', rug=.3)
    caixa('set', (1.20, .62, .92), (x, y, z + .53), wood, bis=.06)
    caixa('bezel', (.86, .05, .72), (x - .12, y - .31, z + .54), dark, bis=.05)
    W, H = .74, .60; n = len(colours)
    for i, c in enumerate(colours):
        caixa('bar', (W / n, .03, H), (x - .12 - W / 2 + W / n * (i + .5), y - .335, z + .54), mat('bar' + c, c, emi=glow), bis=0)
    for k in (.70, .50): cil('knob', .055, .05, (x + .455, y - .325, z + k), knob, rot=(math.pi / 2, 0, 0), bis=.008)
    for k in range(4): caixa('grill', (.15, .02, .016), (x + .455, y - .315, z + .22 + k * .05), dark, bis=0)
    for sx in (-1, 1):
        for sy in (-1, 1): cil('leg', .03, .10, (x + sx * .48, y + sy * .22, z + .03), dark)
        tubo('ear', [(x, y + .05, z + .99), (x + sx * .42, y + .1, z + 1.62)], .013, knob); cil('tip', .028, .05, (x + sx * .42, y + .1, z + 1.62), knob)
    luz((x - .12, y - .95, z + .55), 26, colours[len(colours) // 2], .30)

def roof(tint):
    fl = mtex('roof', 'zinco', (.35, .35), alt='zinco', fb=.4, rug=.6, esp=.35, tinta=tint, cor_mul=1.1)
    caixa('floor', (16, 9, .2), (0, 1.0, -.1), fl, bis=0)
    br = mtex('ledge', 'tijolo', (.5, .5), alt='tijolo', fb=.4, rug=.85, esp=.15, tinta=tint, cor_mul=1.15)
    caixa('ledge', (16, .35, .62), (0, 5.2, .31), br, eixo=0, bis=.02); caixa('cap', (16.1, .48, .10), (0, 5.2, .67), mat('cap', tint, rug=.7), bis=.02)

def props():
    N.caixote((-.72, .75, 0), (1.10, .66, .52), .05)
    aerial((2.0, 3.4, 0), 1.5); aerial((-2.7, 4.2, 0), 1.25)
    JO.rolo_corda((-1.05, -1.15, 0), .20)

def A():
    mundo('ceu4_noite', amb='#4A6AF0', forca=.95, rot=150, chao='#1C2D5E')
    sol((-.62, .50, -.62), 2.3, '#A9C4FF')
    city('#1A2A5C', ('#FFC24A', '#FF9A4A', '#5AB8FF')); roof('#7C90D0'); props()
    tv((-.72, .75, .52), TRAIL); luz((1.6, -1.6, 2.6), 34, '#FFE2AE', .5)

def B():
    mundo('ceu4_por', amb='#8A4AE0', forca=.85, rot=40, chao='#8A2A6E')
    sol((-.62, .50, -.62), 3.4, '#FFA878')
    city('#4A1E62', ('#FFD23F', '#FF8A1F', '#FF3EA5')); roof('#B070B8'); props()
    tv((-.72, .75, .52), ('#F3F5FF', '#FF3D6E', '#F3F5FF', '#FF3D6E', '#F3F5FF'), 1.3); luz((1.6, -1.6, 2.6), 26, '#FFD0A0', .5)
