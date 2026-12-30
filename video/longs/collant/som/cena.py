# Sound of the full "stocking" story.
import os, sys; sys.path.insert(0, os.path.expanduser('~/shorts/longs/commun'))
from suite_som import *
PANCADAS = ((31, 4, .3), (332, 5, .5), (424, 4, .3), (502, 4, .4), (759, 6, .5), (878, 8, 1.0), (942, 7, .6), (1104, 6, .6), (1195, 7, .5), (1236, 5, .4), (1375, 4, .3), (1518, 5, .4))
CAM = -13
def efeitos(X):
    X.amb(norm(vento(2.2, 1)), 0, 66, -31); X.amb(norm(vento(3.7, 2)), 64, 175, -29); X.amb(norm(gente_(2.4, 24, 5)), 738, 811, -23); X.amb(norm(cigarra(6.2, 3)), 1252, 1438, -40); X.amb(norm(vento(6.2, 4)), 1252, 1438, -32)
    X(baque(.35, 70, 3), 31, -11); X(pop(500, 1200), 31, -15); X(pop(300, 700), 48, -17); X(baque(.5, 58, 4), 68, -8); X(madeira(240, .3, 4), 68, -11); [X(zunido(.35, 700, 1500), q, -23, .3 * (-1) ** i) for i, q in enumerate((84, 98, 112))]; X(pop(500, 1200), 118, -14); X(zunido(.6, 1200, 200), 150, -15)
    [X(passo(i, 200), 182 + 5 * i, -18, .4 - .1 * i) for i in range(5)]; X(madeira(180, .3, 2), 207, -12); X(tinido(2200, .5, 3), 219, -15); [X(pop(500 + 80 * i, 1200), q, -14, (-.2, .2)[i]) for i, q in enumerate((238, 254))]; [X(pop(300, 900 + 200 * i), q, -14) for i, q in enumerate((272, 284))]; X(brilho_(), 332, -11); X(baque(.4, 60, 8), 332, -9); X(aplauso(1.2, 3, 60), 340, -25)
    X(pop(300, 1100), 420, -13); X(brilho_(('E6', 'G6', 'B6')), 424, -14); X(fibra(.3, 4), 465, -12, .3); X(corta_(4), 471, -13, .3); X(zunido(.4, 400, 2200), 484, -15, .3); X(brilho_(), 502, -12, .2); X(pop(500, 1200), 543, -15)
    [X(corta_(3 + i), 582 + 5 * i, -15, .3) for i in range(3)]; X(fibra(.35, 5), 596, -12, -.3); X(corta_(8), 632, -8); X(baque(.4, 70, 2), 632, -9); [X(boing(.35, 200 + 30 * (i % 2), 9), 663 + 11 * i, -23, .3 * (-1) ** i) for i in range(6)]; X(pop(500, 1200), 660, -14)
    X(espanto(.8, 4, 30), 757, -11); X(baque(.6, 52, 6), 759, -7); [X(madeira(260 + 40 * (i % 3), .2, i), 742 + 7 * i, -14, .3 * (-1) ** i) for i in range(9)]; [X(passo(i, 200), 750 + 5 * i, -17, -.5 + .09 * i) for i in range(11)]; [X(zunido(.25, 600, 1500, i), 745 + 9 * i, -21) for i in range(7)]
    X(corta_(3), 814, -11); X(corta_(8), 831, -9); X(baque(.35, 90, 3), 840, -11); [X(boing(.35, 210, 9), 856 + 10 * i, -20) for i in range(2)]; X(assobio_cai(.5, 900, 300), 878, -13); X(baque(.4, 60, 7), 881, -11); X(boing(.6, 120, 7), 897, -18)
    X(corta_(3), 942, -6); X(baque(.7, 46, 5), 942, -5); X(viva(1.0, 3, 20), 944, -17); X(risada(.9, 3, 170), 946, -16, -.3); [X(pop(700, 1300), 946 + 5 * i, -17) for i in range(3)]
    X(pop(500, 1200), 973, -15); X(pop(300, 1000), 1014, -14); [X(madeira(280, .18, i), 1026 + 8 * i, -19) for i in range(5)]; X(risada(.8, 5, 260), 1044, -20, .3)
    X(corta_(5), 1104, -9); X(brilho_(), 1105, -10); X(viva(1.0, 6, 14), 1108, -20); X(tinido(2300, .6, 2), 1138, -14); [X(madeira(900 if i % 2 else 700, .08, i), 1172 + 6 * i, -18) for i in range(4)]; X(baque(.7, 46, 5), 1195, -5); X(corta_(3), 1195, -7); X(espanto(.8, 8), 1197, -14); X(baque(.5, 62, 7), 1237, -6); X(madeira(240, .3, 4), 1237, -9)
    X(pop(500, 1200), 1256, -15); X(pop(500, 1300), 1300, -15); X(brilho_(('C6', 'E6', 'A6')), 1341, -14); X(boing(.5, 180, 10), 1342, -17); X(viva(.8, 3, 10), 1376, -19); [X(tinido(1500, .12, 3), 1388 + 2 * i, -18, .2) for i in range(5)]; X(pop(300, 900), 1396, -13); X(boing(.4, 260, 11), 1401, -13, .3)
    [X(passo(i, 200), 1458 + 5 * i, -18, .3) for i in range(4)]; X(pop(500, 1200), 1458, -15); X(corta_(4), 1514, -9); X(baque(.5, 55, 4), 1518, -7); X(gemido(.5, 170, 1.3, 1, .7), 1547, -13)
def musica(Mu):
    m = Mu(12, 0); tiptoe(m, 0, 62); bouncy(m, 72, 148); m.mudo.append((149, 158)); tiptoe(m, 176, 236); bouncy(m, 240, 328, -1); hit(m, 332, -2, False); bouncy(m, 346, 394); tension(m, 398, 422); hit(m, 424, -4, False); tiptoe(m, 436, 500); hit(m, 502, -5, False); bouncy(m, 516, 572)
    bouncy(m, 576, 655); waltz(m, 660, 736); western(m, 740, 810, 1); western(m, 812, 876); m.mudo.append((877, 916)); tension(m, 919, 940, 1); m.mudo.append((938, 942)); hit(m, 942); waltz(m, 972, 1066); tiptoe(m, 1070, 1100); hit(m, 1104, -1, False); waltz(m, 1118, 1166); tension(m, 1169, 1194); m.mudo.append((1191, 1195)); hit(m, 1195); tiptoe(m, 1208, 1234); hit(m, 1237, -2, False)
    waltz(m, 1254, 1386); bouncy(m, 1388, 1436); tiptoe(m, 1440, 1514); hit(m, 1518, -3); tension(m, 1530, 1560, 2, 'A3 D#4 F#4 A4'); return m
