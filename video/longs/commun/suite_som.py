# Shared score blocks for the long stories. 12 frames a beat = 150 BPM.
from sons import *
LINE = 'A2 E3 G#2 E3 G2 E3 F#2 D#3'.split(); HARM = ('C4 E4', 'B3 E4', 'A#3 E4', 'A3 D#4')
def tiptoe(m, q0, q1, g=0):
    b = m.b(q0); n = int((q1 - q0) / 12)
    for i in range(n): m.toca('sopro', fagote, b + i, LINE[i % 8], .45, .9, g=-11 + g, pan=-.15); m.ac('dedo', pizz, b + i + .5, HARM[(i // 2) % 4], .3, .8, g=-13 + g, pan=.2)
def western(m, q0, q1, g=0):
    b = m.b(q0); n = int((q1 - q0) / 6); S_ = ('A3', 'E4', 'A4', 'E4', 'G4', 'E4', 'A4', 'E4', 'F3', 'C4', 'F4', 'C4', 'G3', 'D4', 'G4', 'D4')
    for i in range(n): m.toca('dedo', banjo, b + i * .5, S_[i % 16], .4, .9, g=-12 + g, pan=.15)
    for i in range(n // 2): m.toca('baixo', baixo, b + i, ('A2', 'E2', 'A2', 'E2', 'F2', 'C3', 'G2', 'D3')[i % 8], .5, .9, g=-13 + g)
def waltz(m, q0, q1, g=0, mel=True):
    b = m.b(q0); n = int((q1 - q0) / 28.8); C = (('C3', 'E4 G4'), ('G2', 'F4 B4'), ('C3', 'E4 G4'), ('A2', 'C4 E4'))
    for i in range(n): r_, c = C[i % 4]; m.toca('baixo', baixo, b + i * 2.4, r_, .6, 1., g=-11 + g); [m.ac('dedo', pizz, b + i * 2.4 + k, c, .3, .8, g=-13 + g, pan=.2) for k in (.8, 1.6)]
    if mel and n >= 3: m.mel('sopro', assobio, b, 'G4:.8 E4:.8 G4:.8 B4:.8 G4:.8 F4:.8 E4:.8 G4:.8 C5:1.6', oit=1, g=-18 + g, rev=-8, pan=.15)
def bouncy(m, q0, q1, g=0):
    b = m.b(q0); n = int((q1 - q0) / 12); C = (('C3', 'E4 G4'), ('G2', 'E4 G4'), ('F2', 'F4 A4'), ('G2', 'D4 G4'))
    for i in range(n): r_, c = C[(i // 2) % 4]; m.toca('baixo', baixo, b + i, r_, .45, 1., g=-12 + g); m.ac('dedo', pizz, b + i + .5, c, .3, .8, g=-13 + g, pan=.2); i % 2 == 0 and m.toca('dedo', celesta, b + i + .25, c.split()[1], .4, .7, g=-19 + g, pan=-.2)
def organ(m, q0, q1, g=0):
    b = m.b(q0); n = int((q1 - q0) / 24)
    for i in range(n): m.ac('cordas', arco, b + i * 2, ('A3 C4 E4', 'G3 B3 E4', 'F3 A3 D4', 'E3 G#3 D4')[i % 4], 1.9, .8, g=-15 + g, at=.10, so=.10, corte=2600); m.toca('sopro', fagote, b + i * 2, ('A2', 'G2', 'F2', 'E2')[i % 4], 1.4, .8, g=-13 + g)
def tension(m, q0, q1, g=0, notes='E4 A#4'): m.ac('cordas', arco, m.b(q0), notes, (q1 - q0) / 12., .8, g=-15 + g, trem=12, at=.5, so=.03, corte=3400)
def hit(m, q, g=0, low=True): m.ac('sopro', metal_, m.b(q), 'E2 B2 F3 A#3 E4' if low else 'C3 G3 C4 E4 G4', 1.2, 1.2, g=-9 + g, rev=-8); m.toca('perc', timpano, m.b(q), 'E2' if low else 'C2', 1.4, 1.2, g=-6 + g)
def end(m, q): m.ac('sopro', metal_, m.b(q), 'A2 D#3 F#3 C4', 1.0, 1., g=-11, rev=-8)
