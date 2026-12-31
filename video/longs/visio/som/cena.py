# Sound of the fake video call.
import os, sys; sys.path.insert(0, os.path.expanduser("~/shorts/longs/commun"))
from suite_som import *
PANCADAS = ((161, 8, .8), (398, 6, .6), (462, 6, .6), (538, 4, .4), (711, 9, .9), (731, 5, .5), (918, 7, .7), (1000, 6, .6), (1128, 6, .6), (1352, 5, .5), (1430, 5, .5), (1534, 5, .5), (1618, 6, .6), (1662, 7, .7), (1796, 5, .5))
CAM = -13
def efeitos(X):
    coins = lambda a, b, st, v=-19: [X(tinido(1500 + 170 * (i * 7 % 6), .12, i), a + st * i, v, (-.4, .3, 0, .4, -.2)[i % 5]) for i in range(int((b - a) / st))]
    ringt = lambda q, n=3: [X(tinido(880 if i % 2 else 1100, .16, 3), q + 5 * i, -16) for i in range(n)]
    X.amb(norm(gente_(1.3, 20, 5)), 216, 255, -31); X.amb(norm(vento(3.9, 2)), 1384, 1501, -31); X.amb(norm(vento(2.1, 3)), 1501, 1566, -27)
    ringt(0, 5); X(pop(500, 1300), 34, -12); [X(madeira(1100 + 90 * (i % 4), .05, i), 34 + 7 * i, -15) for i in range(10)]; X(brilho_(), 72, -12)
    X(boing(.5, 150, 4), 106, -14); X(pop(400, 1200), 118, -15); X(baque(.8, 42, 6), 161, -5); X(espanto(.7, 3), 162, -13); X(assobio_cai(1.0, 1200, 220), 172, -14); coins(160, 210, 4)
    X(norm(zunido(.8, 160, 600, 3)), 216, -19); X(pop(400, 1200), 227, -14); [X(madeira(1500 if i % 2 else 1250, .03, i), 257 + 3 * i, -18) for i in range(9)]; ringt(285, 2); X(pop(300, 900), 317, -14)
    [X(passo(i, 210), 351 + 6 * i, -18, -.4) for i in range(4)]; X(madeira(420, .12, 4), 398, -7); X(baque(.6, 48, 5), 398, -7); X(pop(500, 1300), 420, -12); X(pop(400, 1000), 424, -13)
    X(norm(zunido(.4, 1400, 400, 5)), 445, -15); X(corta_(4), 460, -9); X(baque(.5, 50, 5), 462, -8)
    [X(passo(i, 210), 484 + 6 * i, -18, -.4) for i in range(4)]; [ringt(494 + 18 * k, 3) for k in range(2)]; X(brilho_(), 533, -11); X(viva(.7, 4, 11), 540, -18); X(pop(500, 1300), 566, -12); X(pop(450, 1200), 572, -13)
    X(pop(400, 1100), 609, -13); X(pop(400, 1100), 616, -13); X(tinido(1300, .3, 3), 622, -12); X(tinido(1700, .3, 4), 641, -12); [X(norm(zunido(.18, 700 + 90 * i, 1200, i)), 677 + 2 * i, -19) for i in range(7)]; X(brilho_(('C6', 'E6', 'G6')), 680, -13)
    [X(madeira(1700, .03, i), 700 + 2 * i, -12) for i in range(5)]; X(baque(.9, 40, 6), 711, -3); X(espanto(.8, 5), 712, -11); X(norm(zunido(.8, 90, 140, 6)), 711, -13); X(boing(.6, 110, 7), 731, -13)
    X(norm(zunido(3.6, 120, 170, 4)), 746, -24); [X(tinido(900 + 60 * (i % 5), .07, i), 752 + 8 * i, -18) for i in range(13)]; X(pop(300, 900), 785, -14); X(pop(300, 900), 830, -14)
    [(X(corta_(4), 872 + 7 * i, -10), X(baque(.4, 56, 3), 872 + 7 * i, -10)) for i in range(3)]; X(brilho_(), 918, -8); X(baque(.6, 48, 5), 918, -8); X(viva(.8, 5, 12), 920, -17)
    [(X(tinido(900 + 60 * i, .10, i), a, -13), X(norm(zunido(.25, 500, 1200, i)), a, -20)) for i, a in enumerate([958, 978] + [int(996 + 4.6 * i) for i in range(13)])]; X(pop(300, 900), 1030, -14); X(boing(.5, 130, 5), 1052, -16)
    [X(madeira(1100 + 90 * (i % 4), .04, i), 1072 + 6 * i, -17) for i in range(8)]; X(pop(500, 1300), 1095, -12)
    coins(1120, 1180, 3, -17); X(baque(.8, 42, 6), 1128, -6); X(viva(.9, 5, 13), 1130, -16); [X(tinido(900 + 45 * i, .08, i), 1122 + 1.6 * i, -17) for i in range(14)]
    X(pop(300, 900), 1191, -15); [X(madeira(1500 if i % 2 else 1100, .04, i), 1200 + 4 * i, -14, (.25, -.25)[i % 2]) for i in range(5)]; X(boing(.7, 110, 6), 1218, -12); X(tinido(500, .8, 5), 1219, -14)
    ringt(1264, 5); X(espanto(.5, 3), 1309, -15); X(tinido(1300, .15, 3), 1334, -13); X(baque(.6, 48, 5), 1352, -7); X(espanto(.7, 4), 1363, -14)
    [X(passo(i, 220), 1387 + 6 * i, -19) for i in range(4)]; X(baque(.7, 44, 6), 1430, -7); X(brilho_(), 1431, -11); X(viva(.8, 5, 14), 1470, -18)
    X(madeira(240, .14, 5), 1503, -9); X(tinido(2200, .18, 6), 1520, -16); X(baque(.6, 46, 5), 1534, -8); X(boing(.7, 100, 7), 1540, -14)
    ringt(1568, 4); X(pop(400, 1200), 1582, -13); X(madeira(420, .12, 4), 1612, -8); X(baque(.6, 48, 5), 1618, -7); X(pop(500, 1300), 1636, -12)
    X(corta_(4), 1660, -8); X(baque(.8, 42, 6), 1662, -5); X(tinido(1300, .2, 3), 1684, -13); [X(tinido(1000 + 130 * (i % 4), .06, i), 1690 + 3 * i, -17) for i in range(8)]; X(brilho_(), 1709, -12)
    X(madeira(700, .06, 3), 1744, -12); X(madeira(700, .06, 4), 1750, -12); X(pop(500, 1300), 1773, -12); [(X(norm(zunido(.22, 90, 1500, i)), a, -9), X(corta_(4), a, -12)) for i, a in enumerate((1796, 1806, 1818))]; X(baque(.5, 50, 5), 1796, -9); X(norm(zunido(.8, 90, 130, 6)), 1819, -17)
def musica(Mu):
    m = Mu(12, 0); tiptoe(m, 0, 96); m.mudo.append((97, 103)); tiptoe(m, 106, 154); m.mudo.append((155, 161)); hit(m, 161, 1); tension(m, 168, 210, 1)
    waltz(m, 218, 252); tiptoe(m, 260, 344); tension(m, 350, 392, 1); hit(m, 398); tension(m, 408, 440, 1, 'A3 D#4 F#4'); western(m, 446, 476, 1); bouncy(m, 484, 604); waltz(m, 610, 690); m.mudo.append((697, 711)); hit(m, 711, 2); tension(m, 720, 742, 2)
    tension(m, 748, 856, 1, 'A3 D#4 F#4'); tiptoe(m, 862, 908); m.mudo.append((910, 917)); hit(m, 918, -2, False); western(m, 940, 1064, 2); tiptoe(m, 1072, 1116); hit(m, 1128); bouncy(m, 1134, 1186); waltz(m, 1192, 1216); organ(m, 1220, 1258)
    tension(m, 1264, 1324, 1); hit(m, 1352); tiptoe(m, 1358, 1380); waltz(m, 1386, 1424); hit(m, 1430, -2, False); bouncy(m, 1436, 1496); organ(m, 1504, 1562); tiptoe(m, 1568, 1610); hit(m, 1618); tension(m, 1624, 1650, 2); hit(m, 1662); western(m, 1668, 1725, 2); tiptoe(m, 1732, 1790); hit(m, 1796); tension(m, 1802, 1845, 2); return m
