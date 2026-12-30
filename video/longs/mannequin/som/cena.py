# Sound of the full "mannequin" story.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite_som import *
PANCADAS = ((31, 4, .3), (276, 8, .8), (348, 6, .4), (440, 7, .8), (690, 4, .3), (784, 7, .5), (1069, 7, .5), (1132, 4, .3), (1236, 4, .4), (1364, 4, .8))
CAM = -13
def efeitos(X):
    X.amb(norm(vento(2.7, 1)), 0, 81, -31); X.amb(norm(vento(2.8, 2)), 81, 165, -28); X.amb(norm(vento(3.8, 3)), 307, 418, -28); X.amb(norm(vento(2., 4)), 418, 476, -26); X.amb(norm(gente_(3.2, 26, 5)), 829, 924, -27); X.amb(norm(vento(6., 6)), 1251, 1431, -28)
    X(espanto(.7, 4), 31, -15); X(baque(.4, 60, 3), 32, -9); X(pop(500, 1200), 62, -18, .3)
    X(apito(.9), 84, -17, .5); X(vapor(1.6, 2), 90, -20, .4); X(freada(.8, 3), 108, -24, .4); X(brilho_(), 119, -17); X(pop(400, 1100), 118, -15)
    X(tinido(2300, .6, 2), 188, -15); X(pop(500, 1200), 188, -17); [X(bolinha(.12, i), 242 + 3 * i, -17, .3) for i in range(9)]; X(assobio_cai(.4, 1800, 900), 262, -21, .3)
    X(explode(1.7, 3), 276, -3); X(baque(.9, 42, 4), 276, -4); X(tinido(900, .9, 5), 290, -14, .4); X(boing(.6, 140, 11), 296, -16)
    X(apito(.6), 309, -15, -.4); X(roda(3, 1.), 312, -20, -.2); X(freada(.6, 5), 330, -21); X(corta_(5), 348, -9); X(baque(.6, 50, 5), 348, -5); X(moeda(.6, 3000, 1), 381, -14, -.2); X(moeda(.5, 3300, 2), 385, -16, -.2); X(tinido(1500, .5, 3), 402, -15, .3)
    [X(tiro(i), 440 + 6 * i, -7, (-.3, .3, 0)[i]) for i in range(3)]; X(baque(.6, 50, 7), 456, -7); X(zunido(.4, 900, 400), 458, -18)
    [X(vapor(.2, i), q, -15, .2) for i, q in enumerate((484, 490, 496))]; X(pop(700, 300), 508, -15)
    X(madeira(240, .3, 4), 566, -11); X(tinido(2100, .8, 3), 574, -14); [X(passo(i, 190), 594 + 6 * i, -20, -.4 + .05 * i) for i in range(6)]; [X(moeda(.5, 3000 + 150 * i, i), 640 + 5 * i, -15, -.2) for i in range(4)]
    X(zunido(.3, 500, 1500), 664, -17); X(moeda(.7, 3150, 3), 676, -12); X(pop(700, 160), 690, -8); X(baque(.3, 80, 4), 691, -9)
    [X(passo(i, 180), 718 + 5 * i, -19, .4 * (-1) ** i) for i in range(5)]; X(gemido(.8, 260, .8, 2, .5), 754, -17, -.3); X(gemido(.8, 230, .8, 3, .5), 765, -18, .3)
    X(corta_(3), 784, -5); X(baque(.7, 46, 5), 784, -4); X(risada(1.0, 3, 170), 792, -16, -.2); X(pop(500, 1200), 807, -15, .3)
    X(roda(5, 1.), 832, -21); X(viva(1.0, 3, 20), 866, -21); [X(pop(420 + 120 * i, 900 + 100 * i), q, -17, (-.3, 0, .3)[i]) for i, q in enumerate((876, 888, 903))]
    [X(moeda(.5, 2900 + 200 * i, i), q, -14, (-.3, .3, -.3)[i]) for i, q in enumerate((926, 948, 968))]; X(zunido(.4, 400, 1600), 956, -17); X(sino(38, 2.), 1000, -14)
    X(madeira(900, .10, 3), 1038, -8); X(corta_(4), 1038, -9)
    X(fibra(.25, 2), 1057, -13); X(corta_(3), 1069, -4); X(baque(.6, 55, 2), 1069, -4); X(fibra(.4, 9), 1070, -9); X(boing(.6, 150, 12), 1077, -17, -.4)
    X(tinido(1700, .5, 4), 1092, -16, .2); X(gemido(.4, 170, 1.3, 1, .7), 1101, -15); X(pop(200, 900), 1132, -9); X(moeda_gira(.55, 2), 1134, -14); X(moeda(.8, 3150, 3), 1144, -13); [X(papel(.2, i), 1178 + 6 * i, -13, (.3, -.3, .2)[i]) for i in range(3)]
    X(papel(.3, 5), 1213, -16); X(brilho_(), 1236, -14); X(baque(.4, 70, 6), 1236, -10)
    X(sino(40, 2.6), 1253, -12); X(sino(40, 2.2), 1300, -17); X(baque(.4, 60, 7), 1257, -9); X(rolar(1.2, 4), 1362, -14, .3); X(vapor(1.0, 5), 1364, -18, .3); [X(baque(.25, 90, i), 1370 + 10 * i, -15, .2) for i in range(3)]; X(baque(.5, 50, 9), 1396, -8); X(pop(500, 1200), 1402, -14)
    [X(passo(i, 200), 1442 + i * 5, -18, .4 - .06 * i) for i in range(5)]; X(corta_(6), 1470, -12); X(baque(.35, 70, 8), 1471, -11); X(fibra(.3, 7), 1498, -13); X(gemido(.5, 170, 1.3, 1, .7), 1499, -13)
def musica(Mu):
    m = Mu(12, 0); tiptoe(m, 0, 76); western(m, 84, 160); tiptoe(m, 168, 240); tension(m, 243, 274); m.mudo.append((268, 276)); hit(m, 276, 1)
    western(m, 310, 346); hit(m, 348); organ(m, 366, 416, -1); tension(m, 419, 440, 2, 'D4 G#4'); organ(m, 478, 538); tiptoe(m, 540, 572); waltz(m, 576, 662); tension(m, 664, 688, 0); m.mudo.append((684, 690)); hit(m, 691, -3, False)
    organ(m, 714, 780); m.mudo.append((779, 784)); hit(m, 784); waltz(m, 800, 922); tiptoe(m, 926, 984); tension(m, 988, 1026); m.mudo.append((1022, 1027)); tension(m, 1040, 1068, 0, 'A3 D#4 F#4'); m.mudo.append((1065, 1069))
    tiptoe(m, 1086, 1118); tension(m, 1108, 1131, -2); hit(m, 1132, -2, False); tiptoe(m, 1146, 1206); tension(m, 1212, 1235); hit(m, 1236, -1, False)
    organ(m, 1255, 1360); western(m, 1364, 1398); hit(m, 1402, -2, False); tiptoe(m, 1434, 1494); tension(m, 1494, 1512, 2, 'A3 D#4 F#4 A4'); return m
