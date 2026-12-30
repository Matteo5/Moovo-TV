# Sound of the Louvre heist story.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite_som import *
PANCADAS = ((1, 5, .5), (41, 6, .6), (580, 6, .6), (646, 7, .7), (832, 6, .6), (1007, 5, .5), (1274, 5, .5), (1400, 8, .8), (1498, 4, .4), (1663, 5, .5), (1768, 4, .4), (1858, 5, .5))
CAM = -13
def efeitos(X):
    X.amb(norm(gente_(4.9, 24, 5)), 196, 337, -28); X.amb(norm(gente_(5.8, 24, 6)), 337, 515, -32); X.amb(norm(gente_(2.0, 24, 7)), 1731, 1799, -28); X.amb(norm(vento(1.4, 2)), 515, 556, -26); X.amb(norm(vento(4.0, 5)), 1051, 1176, -30)
    [X(tinido(1100 + 60 * i, .10, i), 2 * i, -20) for i in range(11)]; X(brilho_(), 22, -13); X(corta_(5), 41, -8); X(baque(.6, 48, 5), 41, -6); [X(madeira(1500, .03, i), 44 + 2 * i, -20) for i in range(8)]; X(pop(500, 1200), 57, -14); [X(passo(i, 230), 76 + 5 * i, -16, -.4 + .12 * i) for i in range(6)]; X(espanto(.5, 3), 88, -16, .3)
    X(baque(.5, 54, 4), 110, -8); X(pop(300, 1000), 157, -13); [X(madeira(900 + 70 * i, .05, i), 160 + 5 * i, -15) for i in range(6)]
    [X(tinido(420, 1.4, 7 + i), 197 + 16 * i, -13) for i in range(2)]; X(pop(500, 1200), 235, -14); [X(madeira(1300 if i % 2 else 1000, .05, i), 238 + 6 * i, -17) for i in range(5)]; X(pop(500, 1300), 284, -14); [X(tinido(2400, .06, i), 296 + 13 * i, -18, -.3) for i in range(3)]
    X(norm(zunido(.9, 140, 90)), 338, -14, -.4); X(baque(.4, 50, 4), 361, -9, -.4); X(pop(500, 1200), 357, -14); X(pop(500, 1200), 392, -14); X(norm(zunido(.9, 200, 520)), 395, -17); X(pop(300, 1000), 426, -14); X(pop(400, 1200), 456, -14); X(madeira(300, .12, 3), 458, -12); [X(passo(i, 210), 484 + 6 * i, -18, .3 - .1 * i) for i in range(5)]; X(pop(500, 1400), 486, -15)
    X(norm(zunido(1.3, 180, 420)), 517, -13); X(pop(500, 1200), 517, -16); [X(tinido(600, .08, i), 520 + 6 * i, -20) for i in range(6)]
    X(norm(zunido(.75, 1900, 2600, 3)), 558, -11); X(norm(zunido(.7, 900, 1100, 4)), 559, -14); X(corta_(4), 580, -9); [X(tinido(2300 + 230 * i, .25, i), 580 + 2 * i, -13, -.3 + .1 * i) for i in range(7)]; X(baque(.6, 50, 5), 580, -7)
    [X(passo(i, 200), 596 + 5 * i, -17) for i in range(5)]; X(brilho_(('E6', 'G6', 'B6')), 607, -13); X(espanto(.5, 2), 624, -17)
    [X(tinido(880 if i % 2 else 660, .32, 3), 646 + 9 * i, -12) for i in range(15)]; X(corta_(5), 646, -8); X(baque(.6, 48, 6), 646, -6); X(espanto(.6, 4), 648, -12); X(norm(zunido(1.25, 1700, 2500, 6)), 679, -13); X(norm(zunido(1.2, 800, 1000, 7)), 680, -16)
    [X(tinido(1300 + 110 * i, .20, i), 731 + 5 * i, -14, (-.3, .3)[i % 2]) for i in range(9)]; X(tinido(2600, .5, 2), 718, -14); X(brilho_(), 772, -13)
    [X(passo(i, 230), 790 + 4 * i, -14, -.5 + .1 * i) for i in range(11)]; X(assobio_cai(.5, 1100, 300), 817, -12); X(tinido(1500, .8, 4), 832, -8); X(tinido(1900, .6, 5), 837, -11); X(baque(.4, 58, 4), 832, -8); X(tinido(1700, .4, 6), 841, -14)
    X(brilho_(), 845, -12); [X(tinido(1200 + 50 * i, .08, i), 845 + 2 * i, -20) for i in range(10)]; X(espanto(.7, 3), 906, -12, -.2); X(pop(500, 1200), 898, -14)
    X(norm(zunido(.9, 220, 760, 2)), 931, -15, -.3); X(norm(zunido(.9, 700, 240, 3)), 957, -19, .4); X(boing(.3, 330, 6), 934, -20); [X(passo(i, 210), 988 + 4 * i, -14, -.5 + .1 * i) for i in range(5)]; X(baque(.5, 54, 5), 1007, -7); [X(madeira(1500 if i % 2 else 1100, .04, i), 1010 + 5 * i, -14) for i in range(7)]; X(boing(.6, 120, 7), 1033, -16)
    X(baque(.5, 44, 4), 1051, -9); X(pop(500, 1200), 1053, -15); X(pop(500, 1200), 1100, -14); [X(passo(i, 200), 1113 + 5 * i, -16, -.3 - .1 * i) for i in range(5)]; X(corta_(4), 1141, -14); X(baque(.7, 40, 6), 1144, -7); X(boing(.7, 140, 5), 1147, -17)
    X(baque(.4, 60, 3), 1177, -10); X(pop(500, 1200), 1196, -15); X(tinido(900, .3, 3), 1240, -14, -.3); X(pop(400, 1200), 1241, -14, -.3); X(norm(zunido(.6, 2600, 1400, 8)), 1262, -21, .3); X(corta_(4), 1274, -9, .3); X(baque(.5, 50, 5), 1274, -8)
    X(pop(300, 900), 1306, -15); [X(madeira(1100 + 60 * (i % 3), .05, i), 1352 + 8 * i, -11) for i in range(6)]; X(corta_(5), 1400, -7); X(baque(.8, 42, 6), 1400, -4); X(brilho_(), 1402, -11); X(espanto(.7, 4), 1403, -12)
    X(tinido(500, .5, 3), 1432, -11); X(baque(.4, 56, 4), 1432, -9); X(pop(400, 1200), 1458, -14); [X(tinido(1700, .06, i), 1460 + 6 * i, -13, .2) for i in range(4)]
    X(pop(500, 1200), 1485, -14); X(viva(1.1, 6, 12), 1498, -16); X(baque(.4, 58, 4), 1498, -9); [X(tinido(1900 + 80 * i, .16, i), 1507 + 3 * i, -16) for i in range(9)]; X(pop(500, 1200), 1502, -15); X(brilho_(), 1549, -14); [X(tinido(1900 + 80 * i, .16, i), 1562 + 3 * i, -16) for i in range(9)]; X(pop(500, 1400), 1579, -12); X(aplauso(1.2, 4, 40), 1584, -20)
    X(pop(300, 900), 1620, -15); X(corta_(4), 1663, -9); X(baque(.6, 46, 6), 1663, -6); X(tinido(280, .9, 5), 1663, -11); X(pop(400, 1200), 1645, -15)
    X(pop(500, 1200), 1678, -15); X(baque(.4, 52, 4), 1705, -9); X(boing(.6, 120, 7), 1706, -15); X(pop(500, 1200), 1739, -15); X(espanto(.8, 4, 20), 1768, -11); X(corta_(4), 1768, -11)
    X(pop(300, 1000), 1812, -14); [X(madeira(1000 + 60 * i, .05, i), 1838 + 3 * i, -15) for i in range(6)]; X(brilho_(('C6', 'E6', 'G6')), 1858, -12); X(baque(.5, 52, 5), 1858, -8); X(tinido(1500, .5, 3), 1874, -13)
def musica(Mu):
    m = Mu(12, 0); tension(m, 0, 40, 2); hit(m, 41); western(m, 48, 106, 1); tiptoe(m, 110, 194); waltz(m, 198, 334); bouncy(m, 338, 422); tiptoe(m, 426, 513); tension(m, 517, 556, 1); hit(m, 580, -2, False); waltz(m, 596, 644)
    m.mudo.append((643, 646)); hit(m, 646); western(m, 654, 788, 2); western(m, 790, 816, 1); m.mudo.append((817, 832)); hit(m, 832, -2, False); waltz(m, 845, 929); western(m, 932, 1004, 2); hit(m, 1007); tension(m, 1012, 1049, 1)
    tiptoe(m, 1054, 1138); m.mudo.append((1139, 1144)); hit(m, 1144); tension(m, 1150, 1175, 1, 'A3 D#4 F#4'); tiptoe(m, 1180, 1270); hit(m, 1274); tiptoe(m, 1306, 1350); tension(m, 1352, 1396, 2); m.mudo.append((1396, 1400)); hit(m, 1400, 1)
    organ(m, 1420, 1482); bouncy(m, 1498, 1616); organ(m, 1621, 1660); hit(m, 1663); tiptoe(m, 1678, 1703); hit(m, 1705, -2); bouncy(m, 1733, 1766); hit(m, 1768, -2, False); tiptoe(m, 1801, 1855); hit(m, 1858, -2, False); tension(m, 1868, 1893, 1); return m
