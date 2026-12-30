# Sound of the full "Internet" story.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite_som import *
PANCADAS = ((43, 5, .5), (204, 7, .8), (369, 7, .7), (461, 4, .3), (523, 5, .4), (823, 9, 1.0), (888, 5, .4), (976, 4, .3), (1005, 6, .6), (1086, 4, .4), (1114, 7, .7), (1170, 4, .3), (1311, 7, .7), (1411, 5, .4), (1447, 5, .4))
CAM = -13
def buzz(d, f=90, s=1):
    n = int(d * SR); t = np.arange(n) / SR; r = np.random.RandomState(s); x = np.sign(np.sin(2 * np.pi * f * t + 3 * np.sin(2 * np.pi * 13 * t))) * .5 + r.uniform(-1, 1, n) * .5; return norm(x * np.exp(-t * 2.2 / d) * np.minimum(1, t * 200))
def bip(f, d=.09): t = np.arange(int(d * SR)) / SR; return norm(np.sin(2 * np.pi * f * t) * np.minimum(1, np.minimum(t, d - t) * 300))
def pluie(d, s=1): r = np.random.RandomState(s); x = r.uniform(-1, 1, int(d * SR)); y = np.concatenate([[0], np.diff(x)]) * .5 + x * .3; return norm(y)
def alarme(X, q, g=-15): [X(bip(1900), q + 4 * i, g) for i in range(4)]
def efeitos(X):
    X.amb(norm(vento(7.6, 2)), 0, 231, -31); X.amb(norm(vento(8.2, 3)), 231, 480, -30); X.amb(norm(cigarra(7.6, 3)), 87, 320, -41); X.amb(pluie(7.4, 4), 576, 795, -28); X.amb(pluie(4.0, 5), 795, 915, -31); X.amb(norm(vento(2.4, 6)), 915, 990, -29); X.amb(norm(vento(2.6, 7)), 1160, 1238, -30)
    [X(pop(700 - 60 * i, 260), 43 + 3 * i, -16, .4 - .12 * i) for i in range(7)]; X(assobio_cai(.6, 900, 200), 45, -14); X(espanto(.8, 4, 30), 50, -16); X(pop(300, 900), 72, -17)
    X(pop(500, 1200), 97, -15); X(pop(300, 800), 144, -17); alarme(X, 178, -14); X(baque(.6, 50, 5), 204, -6); [X(pop(700 - 60 * i, 260), 206 + 2 * i, -16, .3 - .1 * i) for i in range(6)]; X(espanto(.9, 8, 60), 208, -12)
    [X(passo(i, 200), 233 + 5 * i, -18, .4) for i in range(3)]; [X(tinido(1700 + 250 * i, .3, 2), 257 + 7 * i, -14) for i in range(3)]; X(brilho_(('C6', 'E6', 'G6')), 300, -13); X(pop(300, 900), 328, -15); [X(passo(i, 200), 328 + 5 * i, -17, .3 + .1 * i) for i in range(4)]
    X(pop(300, 800), 350, -17); [X(madeira(900 if i % 2 else 700, .08, i), 351 + 6 * i, -17) for i in range(3)]; [X(tinido(420, 1.6, 7), 369 + 9 * i, -9, -.2) for i in range(2)]; X(baque(.6, 50, 5), 369, -8); X(espanto(.9, 5), 391, -11)
    [X(baque(.22, 90 + 8 * i, i), 418 + 10 * i, -13, .3) for i in range(4)]; [X(fibra(.25, i), 422 + 9 * i, -15, -.3) for i in range(4)]; X(pop(500, 1200), 432, -15); X(assobio_cai(.6, 700, 240), 461, -14); X(boing(.5, 130, 7), 466, -19)
    [X(corta_(3 + i % 3), 480 + 1.5 * i, -21, .3 * (-1) ** i) for i in range(18)]; X(baque(.6, 52, 5), 501, -8); X(corta_(5), 523, -8); X(brilho_(), 524, -12); [X(passo(i, 150), 530 + 7 * i, -13) for i in range(5)]; X(viva(.9, 4, 10), 553, -18)
    alarme(X, 576, -17); [X(passo(i, 180), 584 + 8 * i, -18, -.4 + .06 * i) for i in range(13)]; X(pop(500, 1200), 666, -15); [X(bip(700 + 40 * (i % 3), .05), 684 + 7 * i, -21, .2) for i in range(16)]
    alarme(X, 705, -17); alarme(X, 740, -17); [X(madeira(900 if i % 2 else 700, .08, i), 746 + 6 * i, -17) for i in range(8)]; X(gemido(.6, 170, 1.2, 1, .6), 783, -15)
    [X(tinido(420, 1.4, 7), 795 + 9 * i, -9) for i in range(2)]; X(baque(.9, 42, 5), 823, -3); X(corta_(8), 823, -6); X(buzz(.9, 90, 3), 824, -14); X(viva(.9, 3, 10), 830, -18); [X(bip(900 + 260 * (i % 4), .05), 842 + 4 * i, -17, .2) for i in range(12)]; X(buzz(.8, 70, 5), 865, -16); X(baque(.5, 58, 4), 888, -7); X(pop(500, 1200), 888, -14); X(viva(.8, 6, 14), 892, -19)
    [X(passo(i, 210), 917 + 4 * i, -17, -.5 + .08 * i) for i in range(12)]; [X(bip(600 + 60 * i, .05), 919 + 5 * i, -19) for i in range(11)]; [X(corta_(3 + i), 943 + 6 * i, -13) for i in range(3)]; [X(madeira(210, .3, i), 976 + 5 * i, -10, .2) for i in range(2)]
    X(assobio_cai(.4, 240, 900), 992, -17); X(corta_(5), 1005, -6); X(baque(.6, 48, 5), 1005, -6); X(espanto(.8, 4, 20), 1007, -13); X(boing(.4, 240, 9), 1013, -17); X(brilho_(('E6', 'G6', 'B6')), 1036, -14); X(pop(400, 1100), 1037, -14)
    X(madeira(700, .1, 3), 1086, -7); X(baque(.4, 70, 3), 1086, -9); X(buzz(1.1, 80, 3), 1114, -11); X(baque(.6, 48, 5), 1114, -6); X(zunido(.8, 300, 1800), 1116, -16); X(pop(300, 800), 1140, -17)
    [X(buzz(.6, 80 + 10 * i, 4 + i), q, -17) for i, q in enumerate((1160, 1190, 1214))]; X(baque(.5, 52, 6), 1170, -8); [X(pop(700 - 60 * i, 260), 1172 + 6 * i, -16, .3 - .1 * i) for i in range(7)]; X(espanto(.8, 8, 40), 1186, -14); X(baque(.5, 52, 6), 1198, -9)
    [X(corta_(3 + i % 3), 1247 + 6.4 * i, -13, .2 * (-1) ** i) for i in range(5)]; [X(passo(i, 190), 1240 + 6 * i, -19, .3) for i in range(4)]; alarme(X, 1270, -17); X(madeira(700, .1, 3), 1282, -7); X(buzz(.5, 80, 3), 1284, -15)
    X(baque(.7, 46, 5), 1311, -5); X(espanto(.9, 5, 60), 1312, -11); X(corta_(5), 1311, -10)
    X(pop(300, 900), 1337, -14); X(espanto(.5, 4), 1352, -16, .3); X(assobio_cai(.7, 800, 180), 1366, -13, .3); X(boing(.6, 110, 7), 1378, -13, .3); [X(tinido(1300 + 90 * (i % 3), .1, i), 1405 + i, -17) for i in range(6)]; X(tinido(900, .3, 2), 1411, -9); X(baque(.35, 80, 3), 1411, -8); X(brilho_(), 1414, -14)
    X(pop(700, 240), 1447, -12); X(baque(.5, 55, 4), 1447, -8); X(gemido(.5, 170, 1.3, 1, .7), 1449, -14); alarme(X, 1467, -15); X(corta_(4), 1484, -10); X(pop(500, 1200), 1488, -14); X(risada(.8, 3, 150), 1500, -15, .3)
def musica(Mu):
    m = Mu(12, 0); bouncy(m, 0, 42); hit(m, 43, -3); tiptoe(m, 54, 86); waltz(m, 88, 174); tension(m, 178, 203); m.mudo.append((200, 204)); hit(m, 204); tiptoe(m, 216, 254, -1); bouncy(m, 256, 346); tension(m, 350, 368); hit(m, 369); m.mudo.append((384, 390)); hit(m, 391, -3)
    western(m, 414, 458); m.mudo.append((461, 476)); tiptoe(m, 480, 500); hit(m, 501, -4); western(m, 523, 575, 1); tiptoe(m, 578, 704, -1); tension(m, 706, 736); tension(m, 740, 794, 2, 'E4 A#4 D5'); m.mudo.append((816, 823)); hit(m, 823, 2); western(m, 841, 914, 1); western(m, 916, 972, 1); hit(m, 976, -5)
    tension(m, 990, 1004, 2); m.mudo.append((1001, 1005)); hit(m, 1005); bouncy(m, 1016, 1076); tiptoe(m, 1078, 1112); hit(m, 1114); tiptoe(m, 1130, 1160); western(m, 1170, 1236); waltz(m, 1240, 1298); tension(m, 1300, 1310); hit(m, 1311); tiptoe(m, 1335, 1364); tension(m, 1366, 1386, 0, 'A3 D#4 F#4'); waltz(m, 1390, 1428); bouncy(m, 1431, 1446); hit(m, 1447, -3); tiptoe(m, 1458, 1484); tension(m, 1486, 1522, 2, 'A3 D#4 F#4 A4'); return m
