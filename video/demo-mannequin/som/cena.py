# "Le mannequin", hook v2: crack at 0.6 s, whisper bed, stop before the bone, banjo on the poster, fair waltz at the end.
from sons import *
PANCADAS = ((18, 7, .5), (143, 7, .5), (166, 5, .4), (223, 3, .3), (237, 6, .35), (306, 3, .3))      # (frame, dB the music ducks, seconds)
CAM = -13

def efeitos(X):                                                             # X(sound, frame, dB, pan)
    X.amb(norm(vento(6.3, 1)), 0, 184, -31); X.amb(norm(vento(2.6, 4)), 176, 252, -29); X.amb(gente_(3.3, 22, 5), 246, 344, -27)
    X(gemido(.5, 170, 1.3, 1, .7), 1, -12, -.1); X(fibra(.25, 2), 6, -13, -.1); X(fibra(.2, 5), 12, -12, -.1)
    X(corta_(3), 18, -4, -.05); X(baque(.6, 55, 2), 18, -4); X(fibra(.4, 9), 19, -9); X(zunido(.35, 1500, 500), 21, -17, .3); X(boing(.6, 150, 12), 27, -17, -.4)
    X(tinido(1800, .5, 8), 42, -16, -.2); X(baque(.35, 70, 8), 43, -13, -.2); X(pop(500, 1200), 80, -18, .3); X(pop(300, 700), 117, -17, .3)
    X(tinido(2100, .8, 3), 143, -11, .1); X(baque(.7, 46, 5), 143, -4); X(espanto(.8, 4), 144, -14)
    X(passa(.35, .2, 400, 2400, .6, 3), 160, -17, -.3); X(sino(38, 1.8), 165, -12, -.2); X(espanto(.9, 8, 30), 167, -12)
    [X(passo(i, 190), 170 + i * 3, -19, .1 + .12 * i) for i in range(4)]; X(papel(.35, 2), 190, -20)
    [X(tiro(i), q, -10, p) for i, (q, p) in enumerate(((223, -.2), (227, .2), (231, -.1)))]; X(assobio_cai(.6, 1500, 420), 226, -22, .3)
    X(baque(.5, 62, 7), 237, -4); X(madeira(240, .3, 4), 237, -10)
    for i, q in enumerate((272, 278, 290, 296, 312, 316, 320, 324, 328, 332)): X(moeda(.6, 2900 + 180 * (i % 4), i), q, -16 if q < 306 else -13, -.4 + .09 * i)
    X(viva(1.1, 3, 24), 307, -17)

def musica(Mu):
    m = Mu(12, 0); t = m.toca                                               # 12 frames a beat = 150 BPM
    m.ac('cordas', arco, 0, 'A3 D#4 F#4 A4', 1.5, 1., g=-14, trem=14, at=.05, so=.02, corte=3400); m.mudo.append((18, 34))
    line = 'A2 E3 G#2 E3 G2 E3 F#2 D#3'.split(); b = m.b(50)
    for i in range(7):                                                      # tiptoe under the whisper
        t('sopro', fagote, b + i, line[i], .45, .9, g=-11, pan=-.15); m.ac('dedo', pizz, b + i + .5, ('C4 E4', 'B3 E4', 'A#3 E4', 'A3 D#4')[i // 2], .3, .8, g=-13, pan=.2)
    m.ac('cordas', arco, m.b(114), 'E4 A#4', 1.9, .8, g=-17, trem=12, at=.7, so=.03, corte=3400); m.mudo.append((137, 143))
    m.ac('sopro', metal_, m.b(143), 'E2 B2 F3 A#3 E4', 1.2, 1.2, g=-9); t('perc', timpano, m.b(143), 'E2', 1.4, 1.2, g=-6)
    m.ac('sopro', metal_, m.b(166), 'A1 A2 D#3 G3 C4', .9, 1.2, g=-10); t('perc', timpano, m.b(166), 'A1', 1.4, 1.2, g=-7)
    b = m.b(184)
    for i, n_ in enumerate(('A3', 'E4', 'A4', 'E4', 'G4', 'E4', 'A4', 'E4')): t('dedo', banjo, b + i * .4, n_, .4, .9, g=-11, pan=.15)
    m.ac('sopro', metal_, m.b(237), 'A2 E3 A3 C4 E4', .9, 1.1, g=-10, rev=-8); t('perc', timpano, m.b(237), 'A1', 1.2, 1.1, g=-7)
    b = m.b(253)                                                            # fairground waltz
    for i, (r_, c) in enumerate((('C3', 'E4 G4'), ('G2', 'F4 B4'), ('C3', 'E4 G4'))):
        t('baixo', baixo, b + i * 2.4, r_, .6, 1., g=-11); [m.ac('dedo', pizz, b + i * 2.4 + k, c, .3, .8, g=-13, pan=.2) for k in (.8, 1.6)]
    m.mel('sopro', assobio, b, 'G4:.8 E4:.8 G4:.8 B4:.8 G4:.8 F4:.8 E4:.8 G4:.8 C5:1.6', oit=1, g=-18, rev=-8, pan=.15)
    return m
