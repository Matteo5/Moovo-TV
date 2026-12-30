# "Le mannequin": sneaky funhouse music, silence before the bone, western sting on the poster.
from sons import *
PANCADAS = ((71, 7, .5), (139, 7, .5), (181, 5, .4), (230, 3, .3), (244, 6, .4))      # (frame, dB the music ducks, seconds)
CAM = -13

def efeitos(X):                                                             # X(sound, frame, dB, pan)
    X.amb(norm(vento(6.6, 1)), 0, 200, -31); X.amb(norm(vento(3.4, 4)), 190, 278, -29)
    for q, g in ((2, -20), (24, -17), (48, -14)): X(gemido(.55, 150 + q, 1.25, q, .6), q, g, -.1)          # wood strain, three pulls
    for q in (24, 48, 60, 66): X(fibra(.22, q), q, -17, -.1)
    X(corta_(3), 71, -5, -.05); X(baque(.6, 55, 2), 71, -5); X(fibra(.4, 9), 72, -9); X(zunido(.35, 1500, 500), 74, -17, .3); X(boing(.6, 150, 12), 80, -16, -.4)
    X(passo(1, 200), 82, -18, .4); X(passo(2, 180), 87, -20, .4); X(pop(500, 1300), 99, -17, .3); X(pop(300, 700), 116, -20)
    X(tinido(2100, .8, 3), 139, -11, .1); X(baque(.7, 46, 5), 139, -4); X(espanto(.8, 4), 140, -14)
    X(passa(.4, .25, 400, 2400, .6, 3), 156, -17, -.3); X(sino(38, 2.0), 179, -12, -.2); X(espanto(1.0, 8, 30), 181, -11); X(pop(500, 1300), 182, -16)
    [X(passo(i, 190), 184 + i * 3, -19, .1 + .12 * i) for i in range(5)]
    X(papel(.35, 2), 206, -20); [X(tiro(i), q, -10, p) for i, (q, p) in enumerate(((230, -.2), (235, .2), (240, -.1)))]; X(assobio_cai(.7, 1500, 420), 233, -21, .3)
    X(baque(.5, 62, 7), 244, -4); X(madeira(240, .3, 4), 244, -10); X(tinido(900, .5, 6), 245, -20)

def musica(Mu):
    m = Mu(12, 0); t = m.toca                                               # 12 frames a beat = 150 BPM
    line = 'A2 E3 G#2 E3 G2 E3 F#2 D#3'.split()
    for i in range(11):                                                     # tiptoe, frames 0-136
        t('sopro', fagote, i, line[i % 8], .45, .9, g=-10, pan=-.15); m.ac('dedo', pizz, i + .5, ('C4 E4', 'B3 E4', 'A#3 E4', 'A3 D#4')[(i % 8) // 2], .3, .8, g=-13, pan=.2)
        if i % 2 == 0: t('perc', bloco, i, None, None, .7, g=-19, pan=.35, hz=1100)
    m.ac('cordas', arco, m.b(46), 'A3 D#4 F#4', 2.0, .9, g=-17, trem=12, at=1.0, so=.03, corte=3200); m.mudo.append((71, 84))
    m.ac('cordas', arco, m.b(112), 'E4 A#4', 2.2, .8, g=-17, trem=12, at=.9, so=.03, corte=3400); m.mudo.append((132, 139))
    m.ac('sopro', metal_, m.b(139), 'E2 B2 F3 A#3 E4', 1.2, 1.2, g=-9); t('perc', timpano, m.b(139), 'E2', 1.6, 1.2, g=-6)
    for i in range(4): t('perc', timpano, m.b(154) + i * .5, 'A1', .6, .4 + .12 * i, g=-12)
    m.ac('cordas', arco, m.b(156), 'F4 B4 E5', 1.8, .8, g=-18, trem=12, at=.8, so=.05, corte=3600)
    m.ac('sopro', metal_, m.b(181), 'A1 A2 D#3 G3 C4', 1.0, 1.2, g=-9); t('perc', timpano, m.b(181), 'A1', 1.6, 1.2, g=-6)
    b = m.b(200)                                                            # western banjo
    for i, n_ in enumerate(('A3', 'E4', 'A4', 'E4', 'G4', 'E4')): t('dedo', banjo, b + i * .4, n_, .4, .9, g=-11, pan=.15)
    m.mel('sopro', assobio, b, 'A4:.5 E5:1.5', oit=1, g=-20, rev=-8)
    m.ac('sopro', metal_, m.b(244), 'A2 E3 A3 C4 E4', 1.4, 1.1, g=-10, rev=-8); t('perc', timpano, m.b(244), 'A1', 1.6, 1.1, g=-7)
    for i, n_ in enumerate(('A3', 'E4', 'A4', 'C5')): t('dedo', banjo, m.b(262) + i * .4, n_, .5, .9, g=-12, pan=.15)
    return m
