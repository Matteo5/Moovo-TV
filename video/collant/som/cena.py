# "Le collant sur la tele": stretch, slap, a cheap promise, then the whole town gets fooled.
from sons import *
PANCADAS = ((14, 7, .5), (146, 3, .3), (180, 4, .3), (230, 7, .5), (256, 4, .3), (300, 5, .4))
CAM = -13

def efeitos(X):                                                             # X(sound, frame, dB, pan)
    X.amb(norm(vento(9.0, 1)), 0, 268, -34); X.amb(norm(gente_(2.6, 22, 5)), 256, 332, -28)
    X(fibra(.25, 2), 1, -12, .2); X(gemido(.45, 190, 1.4, 1, .7), 3, -14, .2); X(fibra(.2, 5), 9, -11, .2)
    X(corta_(3), 14, -5, .1); X(baque(.6, 60, 2), 14, -5); X(boing(.6, 170, 12), 17, -14, .2); X(viva(.9, 3, 8), 20, -18, -.4)
    X(pop(500, 1200), 50, -20, .3); X(tinido(1800, .5, 8), 77, -15, .1); X(baque(.35, 70, 8), 78, -13)
    [X(corta_(3 + i), 74 + 3 * i, -13, -.4 + .13 * i) for i in range(7)]
    [X(tinido(1500 + 260 * i, .7, 4), 146 + i * 3, -16, -.2 + .1 * i) for i in range(5)]
    X(zunido(.4, 1500, 300), 179, -12); X(baque(.5, 58, 7), 181, -9); X(pop(300, 700), 206, -17, .3)
    X(tinido(2100, .8, 3), 230, -11, .1); X(baque(.7, 46, 5), 230, -4); X(papel(.35, 2), 231, -14, .2); X(espanto(.8, 4), 256, -13, .2); X(viva(1.0, 6, 14), 257, -17, -.2)
    for i in range(3): X(pop(700, 1100), 300 + 30 * i, -13); X(tinido(1200, .4, 6), 300 + 30 * i, -17)

def musica(Mu):
    m = Mu(12, 0); t = m.toca
    m.ac('cordas', arco, 0, 'A3 D#4 F#4 A4', 1.1, 1., g=-14, trem=14, at=.05, so=.02, corte=3400); m.mudo.append((14, 26))
    b = m.b(28); L_ = 'C3 G2 C3 G2 D3 G2 C3 G2'.split()                      # silly parlour march
    for i in range(7): t('baixo', baixo, b + i, L_[i], .5, .9, g=-12); m.ac('dedo', pizz, b + i + .5, ('E4 G4', 'E4 G4', 'E4 G4', 'E4 G4', 'F4 B4', 'F4 B4', 'E4 G4')[i], .3, .8, g=-13, pan=.2)
    line = 'A2 E3 G#2 E3 G2 E3'.split(); b = m.b(116)
    for i in range(2): t('sopro', fagote, b + i, line[i], .45, .9, g=-12, pan=-.15); m.ac('dedo', pizz, b + i + .5, 'C4 E4', .3, .8, g=-14, pan=.2)
    m.ac('sopro', metal_, m.b(146), 'C3 G3 C4 E4 G4', 2.3, 1., g=-12, rev=-8); m.mudo.append((180, 190))
    m.ac('cordas', arco, m.b(196), 'E4 A#4', 2.2, .8, g=-16, trem=12, at=.7, so=.03, corte=3400); m.mudo.append((225, 230))
    m.ac('sopro', metal_, m.b(230), 'E2 B2 F3 A#3 E4', 1.2, 1.2, g=-9); t('perc', timpano, m.b(230), 'E2', 1.4, 1.2, g=-6)
    b = m.b(259)
    for i, (r_, c) in enumerate((('C3', 'E4 G4'), ('G2', 'F4 B4'), ('C3', 'E4 G4'))): t('baixo', baixo, b + i * 2, r_, .6, 1., g=-11); [m.ac('dedo', pizz, b + i * 2 + k, c, .3, .8, g=-13, pan=.2) for k in (.67, 1.33)]
    m.mel('sopro', assobio, b, 'G4:.67 E4:.67 G4:.67 B4:.67 G4:.67 F4:.67 E4:.67 G4:.67 C5:.67', oit=1, g=-18, rev=-8, pan=.15)
    return m
