# "En direct par erreur": on air sting, polite waiting room, grabbed by mistake, confident nonsense, refused.
from sons import *
PANCADAS = ((14, 7, .5), (52, 3, .3), (189, 7, .5), (344, 7, .5))
CAM = -13

def efeitos(X):                                                             # X(sound, frame, dB, pan)
    X.amb(norm(gente_(3.1, 12, 5)), 0, 92, -36); X.amb(norm(vento(4.7, 1)), 86, 228, -38); X.amb(norm(gente_(2.6, 12, 8)), 222, 298, -36); X.amb(norm(vento(2.6, 4)), 292, 368, -34)
    [X(pop(900, 900), q, -17) for q in (1, 7)]; X(tinido(1900, .8, 3), 14, -10); X(baque(.6, 52, 2), 14, -4); X(espanto(.8, 4), 16, -13, .3); X(zunido(.35, 1500, 500), 23, -17)
    X(tinido(1800, .5, 8), 52, -15, .2); X(baque(.35, 70, 8), 53, -13, .2); [X(pop(420, 760), q, -21, .3) for q in (40, 58, 74)]
    X(papel(.3, 2), 92, -19, .3); X(tinido(1500, .5, 6), 100, -18, .3); [X(madeira(900 if i % 2 else 700, .08, i), 104 + 10 * i, -22, -.2) for i in range(4)]
    X(madeira(240, .3, 4), 139, -13, -.5); [X(passo(i, 200), 142 + i * 4, -18, -.6 + .05 * i) for i in range(5)]; X(tinido(1700, .5, 8), 164, -15, -.1)
    X(tinido(2100, .8, 3), 189, -11); X(baque(.7, 46, 5), 189, -4); X(fibra(.3, 5), 190, -11); X(espanto(.8, 8, 30), 191, -13); X(papel(.4, 2), 192, -15, .4); [X(passo(i, 190), 194 + i * 4, -17, .1 - .1 * i) for i in range(7)]
    X(pop(300, 700), 233, -17, .3); [X(pop(420 + 140 * i, 900 + 90 * i), 258 + 12 * i, -16, .2) for i in range(3)]; X(viva(.7, 3, 6), 282, -22)
    X(tinido(1500, .6, 6), 318, -16, .3); X(corta_(3), 344, -7, -.1); X(baque(.7, 50, 7), 344, -4, -.1); X(madeira(240, .3, 4), 344, -9); X(assobio_cai(.7, 900, 300), 350, -20, .3)

def musica(Mu):
    m = Mu(12, 0); t = m.toca
    m.ac('cordas', arco, 0, 'A3 D#4 F#4 A4', 1.0, 1., g=-15, trem=14, at=.05, so=.02, corte=3400)
    m.ac('sopro', metal_, m.b(14), 'C3 G3 C4 E4 G4', .9, 1.1, g=-10, rev=-8)
    line = 'A2 E3 G#2 E3 G2 E3 F#2 D#3 A2 E3'.split(); H_ = ('C4 E4', 'B3 E4', 'A#3 E4', 'A3 D#4', 'C4 E4'); b = m.b(32)
    for i in range(4): t('sopro', fagote, b + i, line[i], .45, .9, g=-12, pan=-.15); m.ac('dedo', pizz, b + i + .5, H_[i // 2], .3, .8, g=-14, pan=.2)
    b = m.b(88)                                                             # lift music
    for i, (r_, c) in enumerate((('C3', 'E4 G4 B4'), ('A2', 'E4 G4 C5'), ('F2', 'F4 A4 C5'), ('G2', 'F4 A4 B4'))): t('baixo', baixo, b + i * 2, r_, .9, .9, g=-13); [m.ac('dedo', pizz, b + i * 2 + k, c, .3, .7, g=-15, pan=.2) for k in (.5, 1.5)]
    m.mel('sopro', assobio, b, 'E4:1 G4:.5 B4:.5 A4:1 G4:1 F4:1 A4:.5 C5:.5 B4:2', oit=1, g=-20, rev=-8, pan=.15)
    m.mudo.append((183, 189)); m.ac('sopro', metal_, m.b(189), 'E2 B2 F3 A#3 E4', 1.2, 1.2, g=-9); t('perc', timpano, m.b(189), 'E2', 1.4, 1.2, g=-6)
    m.ac('cordas', arco, m.b(220), 'E4 A#4', 2.4, .8, g=-17, trem=12, at=.4, so=.03, corte=3400)
    b = m.b(253)
    for i, n_ in enumerate(('C4', 'G4', 'C5', 'G4', 'E4', 'G4', 'C5', 'E5')): t('dedo', banjo, b + i * .4, n_, .4, .9, g=-12, pan=.15)
    b = m.b(298)
    for i in range(3): t('sopro', fagote, b + i, line[i], .45, .9, g=-12, pan=-.15); m.ac('dedo', pizz, b + i + .5, H_[i // 2], .3, .8, g=-14, pan=.2)
    m.mudo.append((337, 344)); m.ac('sopro', metal_, m.b(344), 'A1 A2 D#3 G3 C4', .9, 1.1, g=-10); t('perc', timpano, m.b(344), 'A1', 1.3, 1.1, g=-7)
    return m
