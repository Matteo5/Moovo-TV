# Sound of the diamond heist.
import os, sys; sys.path.insert(0, os.path.expanduser("~/shorts/longs/commun"))
from suite_som import *
PANCADAS = ((20, 8, .8), (117, 7, .7), (200, 4, .4), (219, 4, .4), (249, 6, .6), (399, 7, .7), (449, 5, .5), (467, 5, .5), (489, 5, .5), (508, 5, .5), (753, 5, .5), (832, 9, .8), (880, 5, .5), (1104, 5, .5), (1203, 6, .6), (1290, 6, .6), (1378, 5, .5), (1420, 5, .5), (1456, 8, .8), (1600, 7, .7), (1645, 8, .8), (1722, 6, .6), (1836, 5, .5))
CAM = -13
def efeitos(X):
    coins = lambda a, b, st, v=-19: [X(tinido(1700 + 210 * (i * 7 % 6), .14, i), a + st * i, v, (-.4, .3, 0, .4, -.2)[i % 5]) for i in range(int((b - a) / st))]
    crunch = lambda q, v=-8: [X(madeira(500 + 260 * (i % 3), .04, i), q + 1.3 * i, v - i) for i in range(5)]
    X.amb(norm(gente_(2.2, 22, 5)), 275, 342, -29); X.amb(norm(vento(3.4, 4)), 1048, 1152, -24); X.amb(norm(vento(2.5, 5)), 1152, 1229, -26); X.amb(norm(vento(4.0, 6)), 1229, 1349, -31); X.amb(norm(gente_(1.1, 20, 7)), 1529, 1564, -30); X.amb(norm(vento(2.2, 8)), 981, 1048, -28)
    X(pop(500, 1300), 1, -12); [X(tinido(900 + 45 * i, .08, i), 2 + 1.4 * i, -17) for i in range(13)]; X(baque(.8, 42, 6), 20, -5); X(brilho_(), 20, -8); coins(24, 80, 4); X(viva(.8, 5, 10), 26, -17)
    X(brilho_(('C6', 'E6', 'G6')), 90, -14); X(corta_(4), 116, -9); X(baque(.6, 48, 6), 117, -6); [X(passo(i, 210), 119 + 5 * i, -17, .3) for i in range(3)]; X(boing(.5, 140, 5), 148, -14)
    X(pop(400, 1200), 173, -13); [(X(pop(500 + 60 * i, 1300), a, -10), X(tinido(1100 + 200 * i, .25, i), a, -13)) for i, a in enumerate((198, 219, 249))]; X(baque(.6, 48, 5), 249, -8)
    X(tinido(780, .9, 4), 278, -14); X(tinido(780, .9, 4), 296, -16); [X(passo(i, 210), 280 + 8 * i, -19, -.3 + .1 * i) for i in range(7)]; X(pop(400, 1200), 306, -14)
    X(norm(zunido(.9, 90, 130, 3)), 345, -16); X(baque(.8, 40, 6), 399, -4); X(madeira(200, .22, 5), 399, -7); X(tinido(300, 1.0, 5), 400, -14)
    [(X(madeira(240, .12, 3 + i), a, -8), X(baque(.4, 54, 4), a, -9)) for i, a in enumerate((442, 467, 489, 508))]; [X(tinido(1300, .07, 3), 470 + 3 * i, -15) for i in range(4)]; [X(norm(zunido(.18, 900, 1300, i)), 491 + 6 * i, -18) for i in range(2)]; X(corta_(4), 510, -12)
    X(boing(.4, 200, 4), 533, -14); X(norm(zunido(.4, 300, 900, 3)), 556, -15); X(brilho_(), 563, -10); X(viva(.7, 4, 11), 564, -18); [X(passo(i, 200), 564 + 5 * i, -16) for i in range(4)]
    X(pop(300, 900), 588, -14); X(madeira(700, .06, 3), 604, -13); X(tinido(1900, .3, 5), 626, -11); X(pop(500, 1300), 627, -14); [X(passo(i, 200), 665 + 6 * i, -17, -.4 + .07 * i) for i in range(9)]; X(pop(500, 1200), 697, -12); X(pop(400, 1000), 709, -12)
    X(tinido(2200, .3, 6), 731, -13); X(madeira(900, .05, 4), 745, -11); X(baque(.5, 50, 5), 753, -8); X(brilho_(('E6', 'G6', 'B6')), 754, -12)
    [X(passo(i, 230), 780 + 4 * i, -17, (-.4, .0, .4)[i % 3]) for i in range(9)]; [X(madeira(1200 + 130 * (i % 3), .04, i), 818 + 3 * i, -13) for i in range(5)]; X(baque(.9, 40, 6), 832, -3); X(madeira(260, .2, 5), 833, -7); coins(836, 926, 2.5, -17); X(viva(.9, 6, 12), 838, -16); X(brilho_(), 880, -10); X(tinido(600, .4, 3), 899, -11); X(brilho_(('E6', 'G6', 'B6')), 911, -11)
    X(pop(300, 900), 930, -14); [X(norm(zunido(.55, 90, 60, i)), 938 + 22 * i, -17) for i in range(2)]; X(boing(.7, 100, 7), 954, -13)
    X(brilho_(('C6', 'E6', 'G6')), 985, -13); X(viva(.7, 4, 13), 1006, -18); X(pop(500, 1300), 1021, -12)
    X(norm(zunido(3.3, 80, 110, 5)), 1050, -17); X(norm(zunido(.6, 300, 120, 6)), 1066, -15); X(boing(.5, 130, 5), 1104, -12); X(baque(.4, 56, 4), 1104, -10); X(norm(zunido(.6, 500, 900, 7)), 1130, -13)
    X(espanto(.8, 4), 1158, -13); [X(passo(i, 230), 1166 + 5 * i, -16, -.3) for i in range(5)]; X(norm(zunido(.5, 400, 1100, 4)), 1201, -12); X(baque(.7, 44, 6), 1216, -5); X(tinido(400, .3, 5), 1217, -14)
    [X(passo(i, 200), 1231 + 6 * i, -16, -.3) for i in range(4)]; X(madeira(420, .1, 4), 1256, -10); X(baque(.7, 44, 5), 1288, -6); X(boing(.6, 120, 6), 1290, -13); [X(tinido(1000 + 130 * (i % 4), .06, i), 1320 + 2.5 * i, -15) for i in range(6)]
    [X(madeira(1300 - 90 * i, .05, i), 1352 + 4 * i, -14) for i in range(5)]; X(pop(500, 1300), 1378, -11); X(brilho_(('C6', 'E6', 'G6')), 1379, -13); X(pop(550, 1400), 1420, -11); X(tinido(1500, .3, 3), 1421, -13)
    X(baque(.9, 40, 6), 1456, -3); X(brilho_(), 1456, -8); X(viva(.9, 6, 14), 1458, -15); crunch(1496); X(boing(.6, 120, 6), 1502, -13)
    X(tinido(1700, .10, 3), 1531, -14); X(corta_(4), 1545, -9); X(espanto(.5, 3), 1546, -13); [X(tinido(1300 + 150 * i, .08, i), 1578 + 2.5 * i, -15) for i in range(7)]; X(baque(.7, 44, 6), 1600, -5); X(brilho_(), 1600, -9)
    [X(madeira(240, .20, 3 + i), 1645 + 5 * i, -4 - 2 * i) for i in range(2)]; X(baque(.7, 44, 6), 1645, -5); X(espanto(.7, 5), 1648, -14)
    X(brilho_(('E6', 'G6', 'B6')), 1670, -13); X(boing(.6, 140, 5), 1696, -15); X(baque(.6, 46, 5), 1722, -8); X(tinido(400, .9, 5), 1722, -13)
    X(pop(300, 900), 1750, -13); X(pop(500, 1300), 1791, -11); crunch(1836, -7); [X(madeira(420, .05, i), 1846 + 5 * i, -15) for i in range(4)]
def musica(Mu):
    m = Mu(12, 0); tiptoe(m, 0, 17); hit(m, 20, 1); bouncy(m, 26, 86); waltz(m, 90, 110); m.mudo.append((112, 117)); hit(m, 117, 1); tension(m, 123, 168, 1); tiptoe(m, 174, 244); hit(m, 249, -2, False); tiptoe(m, 256, 272)
    waltz(m, 278, 338); organ(m, 344, 394); hit(m, 399, 1); tension(m, 408, 438, 1); western(m, 444, 528, 1); tiptoe(m, 534, 558); hit(m, 563, -2, False); bouncy(m, 568, 722); tiptoe(m, 729, 750); hit(m, 753); western(m, 781, 814, 2); m.mudo.append((824, 832)); hit(m, 832, 2); bouncy(m, 838, 924)
    tiptoe(m, 930, 978); waltz(m, 984, 1044); western(m, 1050, 1148, 2); tension(m, 1156, 1196, 2); hit(m, 1216); tiptoe(m, 1232, 1282); hit(m, 1288); tiptoe(m, 1294, 1346); tension(m, 1352, 1374, 1); tiptoe(m, 1380, 1446); m.mudo.append((1449, 1456)); hit(m, 1456, 2); waltz(m, 1462, 1526)
    tension(m, 1531, 1560, 2, 'A3 D#4 F#4'); tiptoe(m, 1566, 1594); hit(m, 1600, 1); organ(m, 1610, 1638); m.mudo.append((1639, 1645)); hit(m, 1645, 1); waltz(m, 1672, 1714); hit(m, 1722); tiptoe(m, 1730, 1826); m.mudo.append((1829, 1836)); hit(m, 1836, -2, False); bouncy(m, 1842, 1870); return m
