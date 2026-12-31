# Sound of the six million banana.
import os, sys; sys.path.insert(0, os.path.expanduser("~/shorts/longs/commun"))
from suite_som import *
PANCADAS = ((6, 6, .6), (40, 7, .7), (98, 7, .7), (203, 5, .5), (420, 5, .5), (500, 7, .7), (706, 5, .5), (738, 5, .5), (764, 6, .6), (790, 8, .7), (850, 6, .6), (910, 8, .8), (958, 9, .9), (1059, 4, .4), (1084, 4, .4), (1114, 6, .6), (1258, 5, .5), (1424, 8, .8), (1530, 7, .7), (1608, 5, .5), (1662, 8, .8), (1784, 8, .8), (1922, 4, .4), (1946, 4, .4), (1970, 4, .4))
CAM = -13
def efeitos(X):
    coins = lambda a, b, st, v=-19: [X(tinido(1500 + 170 * (i * 7 % 6), .12, i), a + st * i, v, (-.4, .3, 0, .4, -.2)[i % 5]) for i in range(int((b - a) / st))]
    croc = lambda q, v=-8: [X(madeira(420 + 200 * (i % 3), .05, i), q + 1.4 * i, v - i) for i in range(4)]
    clic = lambda q: (X(madeira(1900, .03, 3), q, -10), X(norm(zunido(.12, 2400, 1200, 4)), q + 1, -17))
    mart_ = lambda q, v=-6: (X(madeira(300, .16, 3), q, v), X(baque(.5, 50, 5), q, v - 1))
    X.amb(norm(gente_(1.7, 24, 5)), 247, 297, -28); X.amb(norm(gente_(3.2, 24, 6)), 297, 394, -29); X.amb(norm(gente_(4.1, 30, 7)), 690, 815, -26); X.amb(norm(gente_(2.0, 34, 8)), 870, 929, -26); X.amb(norm(gente_(2.9, 24, 9)), 1293, 1380, -28); X.amb(norm(vento(2.8, 3)), 1563, 1648, -29)
    X(boing(.5, 170, 4), 1, -11); X(pop(500, 1300), 1, -11); X(baque(.6, 48, 5), 40, -6); [X(tinido(900 + 45 * i, .08, i), 34 + 1.5 * i, -16) for i in range(13)]; X(brilho_(), 54, -10); X(espanto(.6, 3), 56, -15)
    croc(98, -6); X(baque(.6, 46, 6), 98, -7); X(espanto(.7, 4), 104, -13); X(pop(400, 1200), 129, -13); X(boing(.5, 150, 5), 164, -14); X(pop(550, 1400), 204, -11); X(brilho_(('C6', 'E6', 'G6')), 205, -14)
    X(tinido(500, .3, 3), 252, -14); X(tinido(520, .3, 4), 259, -14); X(pop(400, 1200), 268, -14); X(pop(300, 900), 300, -14); X(viva(.7, 4, 11), 318, -19); X(madeira(420, .1, 4), 348, -10)
    X(pop(400, 1100), 396, -14); [X(tinido(1700 + 200 * i, .25, i), 414 + 6 * i, -12) for i in range(3)]; X(boing(.5, 130, 5), 422, -14)
    X(pop(500, 1300), 459, -12); X(norm(zunido(.35, 1500, 500, 5)), 490, -11); X(baque(.6, 48, 5), 498, -6); X(madeira(700, .06, 4), 498, -9)
    X(brilho_(('E6', 'G6', 'B6')), 519, -13); X(boing(.6, 140, 6), 553, -13); [X(pop(500 + 90 * i, 1100), 572 + 4 * i, -14) for i in range(3)]; X(viva(.6, 4, 12), 574, -19)
    X(madeira(900, .06, 3), 604, -13); [X(tinido(900 + 40 * i, .08, i), 634 + 2 * i, -17) for i in range(9)]; X(baque(.4, 56, 4), 637, -10)
    mart_(706); mart_(738, -9); X(tinido(1200, .2, 3), 738, -11); mart_(762, -8); X(tinido(1500, .2, 4), 762, -10); mart_(788, -5); X(tinido(1900, .3, 5), 788, -9); X(espanto(.6, 5), 790, -13); X(viva(.7, 6, 13), 792, -17)
    X(pop(400, 1200), 816, -13); X(boing(.5, 160, 4), 836, -14); X(baque(.6, 46, 5), 849, -7); X(viva(.6, 6, 14), 850, -15)
    [X(madeira(1500 if i % 2 else 1100, .04, i), 872 + 4 * i, -13, (.25, -.25)[i % 2]) for i in range(9)]; mart_(910, -3); X(viva(1.0, 8, 15), 912, -13)
    [X(tinido(900 + 45 * i, .08, i), 931 + 2 * i, -16) for i in range(14)]; X(baque(.9, 40, 6), 958, -3); X(brilho_(), 959, -8); coins(962, 1010, 3, -17); X(viva(.9, 6, 16), 962, -16); X(boing(.4, 200, 5), 984, -15)
    X(pop(300, 900), 1023, -14); [(X(pop(500 + 70 * i, 1300), a, -10), X(tinido(1100 + 200 * i, .25, i), a, -13)) for i, a in enumerate((1059, 1084, 1114))]; X(baque(.6, 48, 5), 1114, -8)
    X(assobio_cai(.9, 900, 200), 1142, -13); [X(norm(zunido(.4, 210, 230, i)), 1158 + 9 * i, -20) for i in range(3)]; X(pop(500, 1300), 1181, -12); X(brilho_(('C6', 'E6', 'G6')), 1184, -13)
    X(brilho_(), 1230, -10); X(tinido(1700, .4, 4), 1231, -13); X(madeira(500, .10, 4), 1258, -8); X(pop(300, 900), 1258, -13); X(boing(.6, 130, 6), 1264, -15)
    [clic(q) for q in (1312, 1338, 1361, 1425, 1440, 1455)]; X(pop(300, 900), 1296, -14); X(tinido(780, .6, 4), 1341, -14)
    X(norm(zunido(.35, 600, 1700, 5)), 1390, -11); croc(1424, -5); X(baque(.7, 44, 6), 1424, -6); X(espanto(.9, 5), 1428, -11); croc(1451, -6); X(viva(.8, 6, 17), 1456, -16)
    X(boing(.5, 150, 5), 1478, -13); X(brilho_(('E6', 'G6', 'B6')), 1503, -13); X(pop(500, 1300), 1530, -10); X(baque(.7, 44, 6), 1530, -6); X(brilho_(), 1531, -9)
    X(pop(300, 900), 1565, -14); [X(tinido(1500 - 150 * i, .2, i), 1608 + 4 * i, -12) for i in range(3)]; X(boing(.7, 100, 7), 1622, -13)
    X(baque(.9, 40, 6), 1662, -3); [X(pop(300 + 40 * i, 900), 1653 + 2 * i, -15, -.4 + .06 * i) for i in range(13)]; X(viva(.9, 6, 18), 1668, -16); coins(1710, 1740, 4, -15); X(boing(.5, 150, 5), 1736, -15)
    X(pop(300, 900), 1764, -14); X(baque(.8, 42, 6), 1784, -4); X(madeira(240, .2, 5), 1784, -8); X(assobio_cai(.8, 1100, 240), 1787, -13)
    X(pop(400, 1200), 1838, -11); X(boing(.5, 170, 4), 1862, -14); X(pop(300, 900), 1880, -14); [(X(pop(500 + 70 * i, 1300), a, -10), X(tinido(1100 + 200 * i, .25, i), a, -12), X(baque(.4, 54, 4), a, -11)) for i, a in enumerate((1922, 1946, 1970))]; [X(madeira(1100 + 90 * (i % 3), .04, i), 1992 + 9 * i, -14) for i in range(5)]; X(brilho_(), 1994, -12)
def musica(Mu):
    m = Mu(12, 0); tiptoe(m, 0, 35); hit(m, 40, 1); tension(m, 46, 72, 1); tiptoe(m, 77, 92); m.mudo.append((93, 98)); hit(m, 98, 1); bouncy(m, 104, 124); tiptoe(m, 130, 198); waltz(m, 204, 244)
    waltz(m, 249, 294); bouncy(m, 300, 390); tiptoe(m, 396, 414); hit(m, 420, -2, False); tiptoe(m, 426, 452); organ(m, 459, 492); hit(m, 498, 1); waltz(m, 519, 596); tiptoe(m, 604, 632); tension(m, 638, 686, 1); hit(m, 706); western(m, 712, 812, 2); tiptoe(m, 817, 846); hit(m, 849); western(m, 872, 902, 2); m.mudo.append((904, 910)); hit(m, 910, 1)
    tension(m, 930, 953, 1); hit(m, 958, 1); bouncy(m, 964, 1018); tiptoe(m, 1024, 1110); hit(m, 1114, -2, False); organ(m, 1142, 1176); bouncy(m, 1182, 1212); waltz(m, 1218, 1254); tiptoe(m, 1260, 1290); western(m, 1296, 1376, 1); tension(m, 1384, 1416, 2); m.mudo.append((1418, 1424)); hit(m, 1424, 2); bouncy(m, 1432, 1472)
    tiptoe(m, 1478, 1524); hit(m, 1530, -2, False); waltz(m, 1536, 1558); organ(m, 1566, 1604); tiptoe(m, 1610, 1644); hit(m, 1662, 1); bouncy(m, 1668, 1756); m.mudo.append((1776, 1784)); hit(m, 1784, 1); tiptoe(m, 1792, 1824); tiptoe(m, 1838, 1874); waltz(m, 1880, 1918); hit(m, 1922, -2, False); tiptoe(m, 1928, 1988); hit(m, 1993, -2, False); bouncy(m, 1998, 2030); return m
