# "La tele qui coupait Internet": click, blackout wave, church bell at seven, off again, identity parade.
from sons import *
PANCADAS = ((7, 6, .4), (109, 6, .5), (189, 7, .5), (266, 7, .5), (342, 5, .4))
CAM = -13

def efeitos(X):                                                             # X(sound, frame, dB, pan)
    X.amb(norm(vento(3.4, 1)), 0, 100, -32); X.amb(norm(vento(3.4, 4)), 90, 190, -31); X.amb(norm(vento(5., 7)), 188, 366, -36)
    X(corta_(3), 7, -5, -.1); X(baque(.4, 70, 2), 7, -7); X(tinido(1800, .5, 8), 8, -15, -.1); X(zunido(.6, 300, 1700), 9, -14, -.1)
    [X(pop(760 - 60 * i, 300), 17 + 4 * i, -13, -.4 + .13 * i) for i in range(7)]; X(baque(.5, 55, 7), 30, -9); X(gente_(1.2, 9, 5), 36, -24)
    X(tinido(1900, .5, 8), 62, -15, .2); X(baque(.35, 70, 8), 63, -13, .1); [X(pop(420, 760), q, -21, p) for q, p in ((76, -.4), (86, .4))]
    [X(madeira(900 if i % 2 else 700, .08, i), 90 + 5 * i, -20, -.2) for i in range(4)]
    X(sino(52, 2.2), 109, -5, -.2); X(sino(52, 1.6), 124, -8, -.2); X(sino(52, 1.4), 139, -11, -.2); X(espanto(.7, 4), 111, -15, .1); [X(pop(600, 260), 112 + 3 * i, -15) for i in range(3)]
    X(zunido(.3, 500, 1500), 153, -17, .3); X(corta_(5), 162, -8, .3); X(tinido(2300, .7, 5), 163, -13, .3); [X(pop(500, 1100), 178 + 3 * i, -17) for i in range(3)]
    X(corta_(3), 189, -5); X(baque(.7, 46, 5), 189, -4); [X(pop(700 - 60 * i, 260), 191 + 2 * i, -14, -.3 + .1 * i) for i in range(7)]; X(espanto(.9, 8, 30), 192, -12, -.3)
    [X(passo(i, 190), 224 + i * 6, -21, -.3) for i in range(3)]; [X(tinido(1500, .12, 3), 233 + int(i * 26 / (1 + .09 * i) * .25), -17, -.2) for i in range(12)]
    X(tinido(2100, .8, 3), 266, -10); X(baque(.6, 50, 5), 266, -5); X(corta_(8), 266, -9); X(viva(.9, 3, 10), 269, -19, -.2)
    [X(passo(i, 200), 301 + i * 4, -18, .4 - .05 * i) for i in range(4)]; X(pop(500, 1200), 321, -17, .3); X(baque(.5, 58, 7), 342, -7); X(boing(.6, 150, 12), 346, -15, .3)

def musica(Mu):
    m = Mu(12, 0); t = m.toca
    m.ac('cordas', arco, 0, 'A3 D#4 F#4 A4', .5, 1., g=-14, trem=14, at=.03, so=.02, corte=3400); m.mudo.append((6, 14))
    line = 'A2 E3 G#2 E3 G2 E3 F#2 D#3 A2 E3 G#2 E3 G2 E3'.split(); H_ = ('C4 E4', 'B3 E4', 'A#3 E4', 'A3 D#4', 'C4 E4', 'B3 E4', 'A#3 E4')
    b = m.b(36)
    for i in range(6): t('sopro', fagote, b + i, line[i], .45, .9, g=-12, pan=-.15); m.ac('dedo', pizz, b + i + .5, H_[i // 2], .3, .8, g=-14, pan=.2)
    b = m.b(146)
    for i, n_ in enumerate(('C4', 'G4', 'C5', 'G4', 'E4', 'G4', 'C5')): t('dedo', banjo, b + i * .5, n_, .4, .9, g=-12, pan=.15)
    m.mudo.append((183, 189)); m.ac('sopro', metal_, m.b(189), 'E2 B2 F3 A#3 E4', 1.2, 1.2, g=-9); t('perc', timpano, m.b(189), 'E2', 1.4, 1.2, g=-6)
    b = m.b(214)
    for i in range(3): t('sopro', fagote, b + i, line[i], .45, .9, g=-11, pan=-.15); m.ac('dedo', pizz, b + i + .5, H_[i // 2], .3, .8, g=-13, pan=.2)
    m.ac('cordas', arco, m.b(248), 'E4 A#4', 1.3, .8, g=-15, trem=12, at=.5, so=.03, corte=3400); m.mudo.append((262, 266))
    m.ac('sopro', metal_, m.b(266), 'C3 G3 C4 E4 G4', 1.4, 1.1, g=-9, rev=-8); t('perc', timpano, m.b(266), 'C2', 1.2, 1.1, g=-7)
    b = m.b(292)
    for i in range(4): t('sopro', fagote, b + i, line[i], .45, .9, g=-12, pan=-.15); m.ac('dedo', pizz, b + i + .5, H_[i // 2], .3, .8, g=-14, pan=.2)
    m.ac('sopro', metal_, m.b(342), 'A2 D#3 F#3 C4', 1.0, 1., g=-11, rev=-8)
    return m
