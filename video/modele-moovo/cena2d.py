# Moovo TV look test: the recurring hero in yellow, a colour no set uses.
from ajuda import *
from ator25 import Ator2 as Ator
import elenco, plano, bonecos
from bonecos import EL, D, simples

EL['moovo'] = D(EL['pal'], cab='#5A3A2A', cab2='#3A2418', chapeu='bone',
                roupa=lambda *a: simples(*a, cor=('#FFEFA0', '#FFD23F', '#F0B424', '#B07A10'), botoes='#F3F5FF'))

bonecos.HAT['bone'] = lambda c, p: bonecos.bone(c, p, ('#1C2D5E', '#F3F5FF', '#111F4A'))

@uma
def _A():
    return Ator('moovo', [(0, (.58, .30))],
                {0: dict(E=(-.42, .9), D=(.42, .9), r=-28), 22: dict(E=(-.62, -.30), D=(.60, -.10), inc=3, r=-34), 52: dict(E=(-.78, .10), D=(.44, .45), r=-20, inc=-3)},
                [(0, 'neutro'), (20, 'uau'), (52, 'feliz')], 0, 80, U=.70, sombra=.6, sem=3, olhar=[(0, (-.8, .4, 1.1))])

def A(Q, q): pinta(Q, q, [_A()])

@uma
def _B():
    return Ator('moovo', [(71, (.58, .30))],
                {71: dict(E=(-.42, .7), D=(.42, .7), r=-20), 98: dict(E=(-.66, -.62), D=(.66, -.62), ag=.10, r=-8, ramp=4)},
                [(71, 'duvida'), (98, 'grita')], 71, 149, U=.70, sombra=.6, sem=3, olhar=[(71, (-.8, .4, 1.1)), (100, None)])

def B(Q, q):
    pinta(Q, q, [_B()]); exclama(Q, q, (.58, .30, 2.42), 98)
