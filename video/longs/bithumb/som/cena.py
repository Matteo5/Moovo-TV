# Sound of the 35 billion mistake.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite_som import *
PANCADAS = ((46, 8, .7), (225, 7, .7), (479, 4, .4), (712, 6, .6), (768, 8, .8), (840, 6, .5), (945, 6, .6), (1086, 5, .5), (1203, 5, .5), (1282, 5, .5), (1363, 5, .5), (1426, 7, .7), (1498, 6, .6), (1554, 6, .6), (1780, 7, .7), (1851, 4, .4))
CAM = -13
def efeitos(X):
    coins = lambda a, b, st, v=-19: [X(tinido(1500 + 170 * (i * 7 % 6), .12, i), a + st * i, v, (-.4, .3, 0, .4, -.2)[i % 5]) for i in range(int((b - a) / st))]
    X.amb(norm(gente_(2.6, 24, 5)), 242, 310, -30); X.amb(norm(vento(2.2, 2)), 242, 310, -30); X.amb(norm(gente_(2.1, 30, 6)), 310, 373, -28); X.amb(norm(gente_(4.0, 20, 7)), 373, 495, -31); X.amb(norm(gente_(2.1, 40, 8)), 1050, 1114, -30)
    X(pop(500, 1300), 2, -14); X(tinido(1200, .10, 2), 16, -15); [X(tinido(900 + 40 * i, .08, i), 46 + 2 * i, -18) for i in range(10)]; X(brilho_(), 46, -9); X(baque(.6, 50, 5), 46, -7); X(espanto(.7, 3), 50, -13, -.3); coins(56, 102, 5)
    [X(pop(400 + 45 * i, 1000 + 60 * i), 106 + 3.2 * i, -15, -.4 + .05 * i) for i in range(16)]; X(viva(1.0, 5, 10), 150, -19)
    X(baque(.4, 56, 3), 180, -11); X(pop(300, 900), 198, -14); X(madeira(320, .16, 3), 225, -6); X(baque(.6, 48, 6), 225, -5); X(boing(.6, 130, 5), 232, -15)
    X(brilho_(('C6', 'E6', 'G6')), 244, -14); X(pop(500, 1300), 270, -14); [X(passo(i, 210), 246 + 8 * i, -20, -.3 + .08 * i) for i in range(7)]
    [X(madeira(1500, .03, i), 311 + 1.6 * i + .035 * i * i, -15) for i in range(24)]; X(tinido(1700, .5, 4), 366, -10); X(pop(400, 1200), 340, -14); X(viva(.8, 4, 11), 352, -19)
    X(pop(500, 1300), 375, -14); X(tinido(1300, .2, 3), 387, -13); X(boing(.5, 150, 4), 423, -15); X(tinido(2200, .2, 6), 453, -14); X(corta_(4), 479, -8); X(boing(.4, 330, 6), 481, -16)
    X(pop(300, 900), 499, -15); [X(madeira(1100 + 70 * (i % 3), .05, i), 548 + 5 * i, -13) for i in range(5)]; X(tinido(1500, .25, 4), 570, -13)
    [X(madeira(1500 if i % 2 else 1050, .04, i), 600 + 14 * i, -13, (.25, -.25)[i % 2]) for i in range(7)]; X(norm(zunido(1.0, 160, 200, 3)), 668, -21)
    X(pop(300, 900), 697, -15); X(madeira(1600, .05, 4), 712, -7); X(baque(.6, 48, 5), 712, -7); X(brilho_(('E6', 'G6', 'B6')), 714, -14)
    X(madeira(320, .16, 3), 768, -5); X(baque(.8, 42, 6), 768, -4); X(norm(zunido(.7, 300, 1400, 5)), 769, -13); coins(770, 792, 2, -16)
    coins(794, 864, 4, -18); X(espanto(.6, 4), 796, -15); X(tinido(1700, .4, 3), 808, -13); X(brilho_(), 840, -10); X(baque(.5, 54, 5), 840, -8); X(viva(.8, 5, 12), 842, -17)
    coins(868, 990, 5, -20); [X(tinido(900 + 45 * i, .08, i), 878 + 2 * i, -17) for i in range(16)]; X(baque(.7, 44, 6), 910, -9); X(baque(.8, 40, 6), 945, -5); X(espanto(.8, 5), 947, -12); X(brilho_(), 948, -13)
    X(boing(.6, 140, 5), 994, -15); X(pop(300, 1100), 1025, -13); X(tinido(2200, .18, 6), 1030, -16); X(madeira(240, .14, 5), 1076, -9); X(baque(.4, 60, 4), 1086, -8); X(viva(1.0, 8, 14), 1086, -18)
    X(boing(.7, 130, 6), 1116, -15); [X(passo(i, 200), 1118 + 6 * i, -17, .4 - .05 * i) for i in range(4)]; coins(1172, 1184, 4, -15); X(baque(.6, 44, 5), 1203, -8); X(boing(.7, 100, 7), 1204, -14)
    [X(norm(zunido(.18, 700 + 90 * i, 1200, i)), 1230 + 2 * i, -19) for i in range(7)]; X(pop(300, 900), 1238, -15); [X(pop(1200 - 90 * i, 400), 1282 + i * 1.4, -14) for i in range(7)]; X(baque(.6, 46, 5), 1282, -8); X(boing(.7, 120, 6), 1290, -16)
    X(espanto(.5, 2), 1326, -17); X(pop(300, 900), 1320, -15); [X(madeira(1500 + 80 * i, .05, i), 1363 + 4 * i, -10) for i in range(5)]; X(tinido(1900, .5, 5), 1366, -11); X(tinido(2300, .5, 6), 1370, -13)
    [X(tinido(1000 + 20 * (i % 3), .06, i), 1396 + 5 * i, -20) for i in range(6)]; X(assobio_cai(1.0, 1200, 220), 1424, -10); X(baque(.8, 42, 6), 1440, -5); X(espanto(.8, 5), 1428, -12); X(corta_(4), 1436, -11); X(boing(.6, 120, 7), 1466, -17)
    [X(tinido(880 if i % 2 else 660, .32, 3), 1498 + 9 * i, -18) for i in range(6)]; X(baque(.6, 48, 5), 1498, -7); [X(passo(i, 230), 1498 + 4 * i, -20, (-.4 + .07 * i)) for i in range(12)]; [X(madeira(1500 if i % 2 else 1100, .04, i), 1528 + 5 * i, -14) for i in range(5)]; X(baque(.8, 40, 6), 1554, -5); X(madeira(500, .10, 4), 1554, -8); X(tinido(500, .8, 5), 1555, -13)
    coins(1577, 1600, 1.8, -17); X(brilho_(), 1588, -12); X(boing(.5, 140, 5), 1610, -14); X(pop(400, 1200), 1638, -14); X(tinido(1900, .4, 3), 1644, -13, .3); X(risada_(), 1662, -17, .3) if 'risada_' in globals() else None
    X(tinido(280, .9, 5), 1690, -13); [X(passo(i, 200), 1690 + 5 * i, -16, -.4) for i in range(3)]; X(espanto(.6, 3), 1718, -15, .3); X(baque(.5, 52, 5), 1716, -10); X(gente_(1.0, 20, 9), 1732, -24)
    [X(madeira(240, .20, 3 + i), 1780 + 5 * i, -5 - 2 * i) for i in range(2)]; X(baque(.6, 46, 6), 1780, -5); X(viva(.8, 5, 13), 1783, -16, -.3); coins(1800, 1818, 3, -15); X(boing(.6, 110, 7), 1801, -17, .3)
    X(tinido(1500, .3, 3), 1826, -13); X(tinido(1500, .3, 3), 1831, -13); X(brilho_(), 1851, -9); X(baque(.5, 52, 5), 1851, -9)
    X(norm(zunido(.8, 110, 90)), 1874, -20); [X(passo(i, 210), 1872 + 5 * i, -15, .3) for i in range(4)]; X(corta_(4), 1889, -11); X(baque(.5, 50, 5), 1897, -8); X(boing(.5, 130, 6), 1901, -15)
def musica(Mu):
    m = Mu(12, 0); tiptoe(m, 0, 42); m.mudo.append((42, 46)); hit(m, 46, 1); bouncy(m, 54, 178); tiptoe(m, 184, 218); m.mudo.append((220, 225)); hit(m, 225); tension(m, 230, 241, 1)
    western(m, 246, 308, 1); bouncy(m, 314, 371); waltz(m, 376, 476); hit(m, 479, -2, False); bouncy(m, 499, 589); tension(m, 596, 694, 2); m.mudo.append((704, 712)); hit(m, 712, 1); tension(m, 718, 745, 1); m.mudo.append((760, 768)); hit(m, 768, 1); western(m, 774, 838, 2); hit(m, 840, -2, False); western(m, 848, 990, 2)
    waltz(m, 996, 1048); bouncy(m, 1054, 1112); m.mudo.append((1112, 1116)); tiptoe(m, 1120, 1200); hit(m, 1203); tiptoe(m, 1230, 1280); hit(m, 1282); tiptoe(m, 1308, 1360); hit(m, 1363, -2, False); western(m, 1390, 1424, 2); hit(m, 1426); tension(m, 1444, 1494, 2, 'A3 D#4 F#4')
    western(m, 1500, 1552, 2); hit(m, 1554); waltz(m, 1579, 1606); tiptoe(m, 1614, 1686); organ(m, 1690, 1758); m.mudo.append((1774, 1780)); hit(m, 1780, 1); bouncy(m, 1786, 1822); waltz(m, 1828, 1849); hit(m, 1851, -2, False); bouncy(m, 1876, 1894); hit(m, 1897); return m
