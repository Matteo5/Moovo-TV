# Moovo TV look test: music and effects made in code. Each effect lands on the frame of its action.
from sons import *
PANCADAS = ((98, 4, .4),)           # (frame, dB the music ducks, seconds)
CAM = -12

def efeitos(X):                     # X(sound, frame, dB, pan -1..1)
    X.amb(norm(vento(5.0, 1)), 0, 149, -29)
    X(pop(500, 1300), 22, -15, .2)
    X(estalo(300, 1000), 90, -14, -.3); X(estalo(300, 1000), 95, -12, -.3)
    X(baque(.4, 60, 1), 98, -11)

def musica(Mu):
    m = Mu(15, 4)                   # 15 quadros por batida = 120 BPM
    t = m.toca
    for i in range(10):             # baixo no tempo, acorde no contratempo
        c = ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'][(i // 4) % 4]
        t('baixo', baixo, i, c.split()[0], .6, .9, g=-12); m.ac('dedo', pizz, i + .5, c.split()[1:], .3, .8, g=-16, pan=.2)
        t('perc', bumbo, i, None, None, .8 if i % 2 == 0 else .5, g=-15)
    m.mel('sopro', assobio, 0, 'G4:.5! G4:.25 G4:.25 C5:1! E5:.5 C5:.5 G5:1! F5:.5 D5:.5', oit=1, g=-19, pan=.15, rev=-10)
    return m
