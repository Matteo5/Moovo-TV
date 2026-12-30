# Sound of the billion in the bin.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite_som import *
PANCADAS = ((36, 5, .5), (48, 8, .7), (154, 7, .7), (388, 5, .5), (518, 4, .4), (612, 6, .6), (669, 7, .7), (732, 7, .7), (790, 5, .5), (862, 7, .7), (969, 4, .4), (1037, 5, .5), (1096, 5, .5), (1193, 8, .8), (1342, 6, .6), (1381, 7, .7), (1435, 7, .7), (1488, 5, .5), (1548, 4, .4), (1640, 7, .7), (1713, 7, .7), (1949, 5, .5))
CAM = -13
def efeitos(X):
    bark = lambda q, v=-13, pan=0: (X(corta_(2), q, v - 6, pan), X(pop(900, 260), q, v, pan), X(pop(760, 220), q + 4, v - 1, pan))
    coins = lambda a, b, st, v=-19: [X(tinido(1500 + 170 * (i * 7 % 6), .12, i), a + st * i, v, (-.4, .3, 0, .4, -.2)[i % 5]) for i in range(int((b - a) / st))]
    X.amb(norm(vento(3.4, 2)), 100, 203, -28); X.amb(norm(vento(6.6, 4)), 798, 999, -29); X.amb(norm(gente_(4.5, 20, 5)), 1128, 1264, -31); X.amb(norm(vento(3.3, 6)), 1264, 1364, -30); X.amb(norm(vento(2.2, 7)), 1452, 1520, -30); X.amb(norm(vento(2.0, 8)), 1773, 1832, -27)
    X(norm(zunido(.4, 300, 900, 3)), 22, -14); X(madeira(260, .18, 4), 36, -6); X(baque(.6, 50, 5), 36, -7); X(brilho_(), 48, -9); X(baque(.7, 46, 6), 48, -6); X(espanto(.7, 3), 52, -14, -.3); [X(norm(zunido(.15, 900 + 60 * i, 1500, i)), 48 + 2 * i, -22) for i in range(8)]; X(assobio_cai(.6, 1100, 300), 76, -15)
    X(pop(500, 1300), 108, -13); X(espanto(.5, 2), 126, -17); X(baque(.7, 44, 6), 154, -6); X(corta_(4), 154, -10); X(tinido(300, .8, 5), 155, -14); X(boing(.6, 120, 7), 180, -17)
    X(pop(500, 1200), 204, -15); X(tinido(1500, .4, 3), 246, -13); [X(madeira(1100 + 70 * (i % 3), .04, i), 258 + 3 * i, -17) for i in range(8)]; coins(276, 320, 3.6, -14)
    coins(324, 366, 4, -18); X(brilho_(('C6', 'E6', 'G6')), 332, -12); X(boing(.7, 120, 6), 381, -13); X(baque(.4, 56, 4), 388, -10); X(tinido(1400, .15, 4), 404, -15, -.3); X(pop(400, 1100), 414, -13); X(boing(.5, 150, 5), 424, -15)
    X(pop(500, 1200), 445, -15); [X(madeira(500 + 60 * (i % 4), .08, i), 474 + 7 * i, -14) for i in range(5)]; X(norm(zunido(.4, 160, 240, 4)), 494, -16); [X(tinido(900 + 300 * i, .3, i), 514 + 5 * i, -12, (-.4, .4)[i]) for i in range(2)]; X(boing(.4, 330, 6), 532, -18)
    X(madeira(300, .14, 3), 565, -9, -.4); X(madeira(300, .14, 4), 590, -9, .4); X(brilho_(), 608, -9, .3); X(baque(.4, 58, 4), 612, -10)
    [X(madeira(1400 if i % 2 else 1000, .04, i), 647 + 5 * i, -15) for i in range(3)]; X(norm(zunido(.3, 300, 900, 3)), 660, -13); X(madeira(260, .18, 4), 669, -5); X(baque(.7, 46, 6), 669, -5); X(espanto(.6, 4), 671, -14)
    [X(tinido(600 + 70 * i, .10, i), 688 + 3.2 * i, -17) for i in range(14)]; X(norm(zunido(.9, 300, 1600, 5)), 718, -15); X(brilho_(), 732, -9); X(baque(.6, 50, 5), 732, -8); X(viva(.6, 5, 12), 733, -18)
    [X(passo(i, 230), 750 + 4 * i, -15, -.3 + .1 * i) for i in range(4)]; X(norm(zunido(.35, 160, 240, 4)), 764, -14); X(boing(.7, 130, 7), 788, -12); X(baque(.6, 44, 5), 790, -8)
    X(pop(400, 1200), 808, -15); X(norm(zunido(1.4, 90, 60, 3)), 822, -15); X(baque(1., 36, 7), 862, -4); [X(madeira(300 + 90 * (i % 5), .12, i), 864 + 3.5 * i, -13, (-.4, .4, 0)[i % 3]) for i in range(9)]; X(baque(.8, 40, 6), 886, -7); X(espanto(.8, 5), 890, -15)
    X(pop(500, 1200), 934, -15); X(norm(zunido(.2, 1800, 2600, 4)), 946, -20); X(tinido(1700, .35, 4), 967, -12); X(baque(.4, 58, 4), 969, -11)
    X(pop(500, 1200), 1001, -15); [X(norm(zunido(.5, 130, 140, i)), 1003 + 15 * i, -23) for i in range(5)]; X(brilho_(('E6', 'G6', 'B6')), 1037, -11); [X(tinido(1900, .07, i), 1012 + 24 * i, -16) for i in range(3)]; X(tinido(2300, .12, 5), 1066, -15)
    [X(madeira(900 + 200 * (i % 2), .04, i), 1086 + 3 * i, -17, -.4 + .06 * i) for i in range(13)]; bark(1098, -10, -.2); bark(1110, -11, .3); bark(1120, -13, .1)
    coins(1136, 1160, 6, -15); X(pop(400, 1200), 1136, -15); X(baque(.9, 40, 7), 1193, -4); X(corta_(5), 1193, -8); X(espanto(.5, 3), 1196, -15, -.3); X(pop(500, 1200), 1223, -14); X(boing(.5, 140, 6), 1246, -18)
    X(pop(500, 1200), 1266, -15); X(pop(400, 1100), 1296, -14); X(madeira(240, .2, 4), 1327, -7); X(norm(zunido(.4, 300, 200, 4)), 1328, -18); X(brilho_(), 1342, -10); X(baque(.6, 48, 5), 1342, -7); X(espanto(.6, 5), 1346, -14, -.3)
    X(tinido(280, .9, 5), 1366, -13)
    for q in (1381, 1435): [X(madeira(240, .20, 3 + i), q + 5 * i, -5 - 2 * i) for i in range(2)]; X(baque(.7, 44, 6), q, -5)
    X(boing(.6, 120, 7), 1390, -16, -.3); X(pop(500, 1200), 1408, -15); X(risada(.8, 4, 9), 1440, -18, .3) if 'risada' in globals() else None
    X(pop(300, 900), 1464, -15); coins(1488, 1512, 4, -14); X(baque(.5, 52, 5), 1488, -8); X(viva(.5, 3, 10), 1490, -20)
    X(brilho_(('C6', 'E6', 'G6')), 1524, -14); [X(tinido(1100 + 90 * i, .12, i), 1542 + 2 * i, -15, -.4 + .1 * i) for i in range(9)]; X(boing(.6, 130, 6), 1552, -15, -.3)
    X(pop(500, 1200), 1575, -15); coins(1590, 1636, 5, -20); X(brilho_(), 1640, -8); X(baque(.8, 42, 6), 1640, -5); X(viva(.7, 6, 13), 1641, -18)
    X(pop(300, 900), 1668, -15); [X(tinido(1500, .04, i), 1690 + 2 * i, -18) for i in range(11)]; X(madeira(260, .16, 4), 1713, -6); X(baque(.8, 40, 6), 1713, -5); X(espanto(.7, 5), 1716, -13); X(boing(.7, 110, 7), 1744, -14)
    X(pop(300, 900), 1775, -16); X(tinido(700, .5, 4), 1810, -9, .2); X(madeira(300, .12, 4), 1810, -9, .2); [X(passo(i, 200), 1812 + 5 * i, -15, -.1 - .15 * i) for i in range(4)]
    X(norm(zunido(1.8, 70, 62, 3)), 1834, -19); [X(passo(i, 420), 1846 + 3 * i, -22, -.4 + .04 * i) for i in range(8)]; X(brilho_(), 1866, -11); X(tinido(1900, .5, 5), 1868, -13)
    X(pop(500, 1200), 1899, -15); X(norm(zunido(.35, 160, 240, 4)), 1922, -17); X(corta_(4), 1946, -12); X(brilho_(), 1949, -9); X(baque(.5, 50, 5), 1949, -8); X(tinido(1500, .5, 3), 1968, -13)
def musica(Mu):
    m = Mu(12, 0); tiptoe(m, 0, 32); m.mudo.append((36, 48)); hit(m, 48, 1); western(m, 56, 98, 1); tiptoe(m, 104, 150); hit(m, 154); tension(m, 160, 201, 1)
    bouncy(m, 206, 320); waltz(m, 326, 380); hit(m, 388, -2, False); waltz(m, 402, 441); bouncy(m, 446, 512); tiptoe(m, 520, 604); hit(m, 612, -2, False); tiptoe(m, 646, 664); hit(m, 669, 1); m.mudo.append((672, 684))
    western(m, 688, 730, 2); hit(m, 732, -2, False); bouncy(m, 738, 784); m.mudo.append((785, 790)); hit(m, 790); tension(m, 800, 858, 2); hit(m, 862, 1); tension(m, 870, 929, 2, 'A3 D#4 F#4'); tiptoe(m, 934, 997)
    western(m, 1002, 1126, 2); waltz(m, 1132, 1180); m.mudo.append((1182, 1193)); hit(m, 1193, 1); tiptoe(m, 1222, 1262); bouncy(m, 1268, 1322); m.mudo.append((1332, 1342)); hit(m, 1342); bouncy(m, 1348, 1362)
    organ(m, 1366, 1378); hit(m, 1381, 1); organ(m, 1396, 1430); hit(m, 1435, 1); tiptoe(m, 1456, 1484); hit(m, 1488, -2, False); western(m, 1492, 1518, 1); waltz(m, 1524, 1571); western(m, 1576, 1634, 2); hit(m, 1640, 1); m.mudo.append((1656, 1663))
    tension(m, 1668, 1708, 1); hit(m, 1713, 1); organ(m, 1722, 1770); waltz(m, 1776, 1830); tension(m, 1836, 1862, 1); hit(m, 1868, -2, False); tiptoe(m, 1897, 1942); hit(m, 1949, -2, False); bouncy(m, 1956, 1980); return m
