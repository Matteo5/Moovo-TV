import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'commun'))
from moovo2d import *
from plano import *
import plano
cast('jour', ('#FF8AC8', '#FF3EA5', '#CC2480', '#8A1458'), '#C8642E', '#8A3E18')
cast('expert', ('#C9B0FF', '#9B6BFF', '#7648D8', '#4C2A98'), '#B8BCCC', '#8A8EA4', 'coco')
cast('prod', ('#8FE6FF', '#1EC8FF', '#129CD0', '#0C6A94'), '#2E2A40', '#1C1830')

def hair_back(c, s, q):
    b = cur([(-.50, -.30), (-.30, -.58), (.0, -.64), (.30, -.58), (.52, -.28), (.60, .20), (.62, .62), (.40, .74), (.0, .66), (-.40, .74), (-.62, .62), (-.60, .20)], True, .9); c.drawPath(b, S(.085)); c.drawPath(b, F('#C8642E'))
def hair_front(c, s, q):
    h = el(0, 0, .505, .505); c.save(); c.clipPath(h, doAntiAlias=True); b = cur([(-.60, .16), (-.44, -.02), (-.30, -.22), (.02, -.30), (.16, -.38), (.30, -.24), (.45, -.02), (.60, .16), (.60, -.7), (-.60, -.7)], True, .5); c.drawPath(b, S(.05)); c.drawPath(b, F('#C8642E')); [c.drawPath(cur(P), S(.022, '#8A3E18')) for P in ([(-.40, -.16), (-.22, -.36), (.04, -.42)], [(.36, -.18), (.28, -.32), (.16, -.42)])]; c.restore(); c.drawPath(h, S(.045))
def sweat(c, s, q, n=3):
    for i in range(n):
        t = ((q + i * 7) % 20) / 20.; sx = (-1, 1, -1)[i]; x, y = sx * (.50 + .16 * t), -.18 - .20 * math.sin(t * 3.1) + .28 * t; d = cur([(x, y - .09), (x + .045, y + .01), (x, y + .055), (x - .045, y + .01)], True); c.drawPath(d, S(.04, TR, 1 - t)); c.drawPath(d, F('#8DE4FF', 1 - t))
def headset(c, s, q): c.drawPath(el(-.50, .02, .09, .14), F('#1B2547')); c.drawPath(el(.50, .02, .09, .14), F('#1B2547')); c.drawArc(skia.Rect.MakeLTRB(-.52, -.56, .52, .5), 190, 160, False, S(.06, '#1B2547')); c.drawPath(cur([(-.50, .12), (-.36, .34), (-.16, .33)]), S(.035, '#1B2547')); c.drawPath(el(-.15, .33, .045, .035), F('#1B2547'))
def back_screen(Q, q, mode):
    """the big screen behind them: what the viewers at home believe"""
    def d(c):
        c.save(); c.clipPath(ret(-1.17, -.545, 1.17, .545)); c.drawPath(ret(-1.2, -.6, 1.2, .6), F('#1E50D8', 1, gl((-1, 0), (1, 0), ['#1E50D8', '#6A3AE0'], None)))
        for i in range(6): r = .2 + .3 * ((i + q * .02) % 6); c.drawPath(el(.62, 0, r, r), S(.03, '#8DB0FF', .30))
        word(c, 'NOTRE EXPERT' if mode == 0 else 'ET DONC ?', -.05 if mode else 0, -.18, .27, '#FFFFFF', 2.0); word(c, '?' if mode == 0 else 'EXPLIQUEZ-NOUS', 0, .20, .46 if mode == 0 else .22, '#FFD23F', 2.0); c.restore()
    parede(Q, q, (0, 2.22, 2.55), 1., d, (-1.25, 1.25, -.65, .65))
def onair(Q, q, q0):
    if q % 24 < 14 or q < q0 + 16:
        def d(c): c.drawPath(el(.0, 0, .10, .10), S(.03)); c.drawPath(el(.0, 0, .10, .10), F('#FFFFFF'))
        parede(Q, q, (-1.12, 2.10, 3.72), 1., d, (-.2, .2, -.2, .2))
def desk_front(Q, q): pass
@uma
def _live():
    h = Ator2('moovo', [(0, (.68, .55))], {0: dict(E=(-.44, .62), D=(.44, .62), cab=0, r=0), 6: dict(cab=-5), LIVE: dict(E=(-.34, -.16), D=(.34, -.16), pula=.12, ag=0, ramp=2), 26: dict(pula=0, E=(-.40, .55), D=(.40, .55)), 40: dict(cab=7, r=-14), 58: dict(r=14, cab=-7), 74: dict(r=-14, cab=6), 88: dict(r=0)}, [(0, 'neutro'), (5, 'confuso'), (LIVE, 'susto'), (40, 'medo'), (58, 'susto')], 0, 96, U=.70, sombra=.4, sem=3, frente=lambda c, s, q: sweat(c, s, q) if q > 22 else None, olhar=[(0, (.5, -3, 1.6)), (40, (-.7, .5, 1.6)), (58, (.5, -3, 1.6))])
    j = Ator2('jour', [(0, (-.72, .55))], {0: dict(E=(-.44, .62), D=(.44, .62), r=0), 24: dict(D=(.72, .05), cab=5, r=10), 44: dict(D=(.52, .50), cab=-4), 58: dict(D=(.72, .10), cab=5)}, [(0, 'sorri'), (22, 'feliz')], 0, 96, U=.68, sombra=.4, sem=6, tras=hair_back, frente=hair_front, fala=(20, 90))
    return [j, h]
def A(Q, q):
    back_screen(Q, q, 0); onair(Q, q, 0); pinta(Q, q, _live()); 
    star(Q, q, (.68, .3, 1.7), LIVE, 420); shake_lines(Q, q, (.68, .2, 1.75), LIVE, 14, .55, 1.0, '#FFF6D0'); titulo(Q, q, LIVE, 48, 'EN DIRECT !', P=(.05, .4, 2.98), t=160, cor='#FF5A4A')
    tag(Q, q, PAS, 92, 'PAS LE BON !', (.68, .4, 2.28), -300, -260, 116)
@uma
def _panel():
    h = Ator2('moovo', [(216, (.68, .55))], {216: dict(E=(-.40, .55), D=(.40, .55), r=-20), 238: dict(cab=6), IMPRO: dict(E=(-.72, -.30), D=(.72, -.30), r=0, pula=.08, ramp=3), 264: dict(pula=0, E=(-.55, .15), D=(.70, -.45)), 274: dict(E=(-.72, -.40), D=(.50, .15), cab=-7), 284: dict(E=(-.50, .10), D=(.70, -.42), cab=7), 294: dict(E=(-.66, -.30), D=(.66, -.30), cab=0)}, [(216, 'medo'), (240, 'duvida'), (IMPRO, 'esperto'), (264, 'orgulho'), (282, 'feliz')], 216, 304, U=.70, sombra=.4, sem=3, fala=(IMPRO, 296), frente=lambda c, s, q: sweat(c, s, q, 3 if q < IMPRO else 1), olhar=[(216, (-.7, .5, 1.6)), (IMPRO, (.5, -3, 1.6))])
    j = Ator2('jour', [(216, (-.72, .55))], {216: dict(E=(-.44, .62), D=(.60, .10), r=22), 226: dict(D=(.86, -.10), cab=5), 240: dict(D=(.80, .02), cab=-4), IMPRO + 6: dict(D=(.12, .02), E=(-.40, .55), cab=8, r=22)}, [(216, 'fala'), (IMPRO + 4, 'uau')], 216, 304, U=.68, sombra=.4, sem=6, tras=hair_back, frente=hair_front, fala=(216, 250), olhar=[(216, (.7, .5, 1.6))])
    return [j, h]
def bubble(Q, q, q0, q1):
    """he explains things nobody understands"""
    if not q0 <= q < q1: return
    p = proj(q, (.70, .4, 2.42))[0]; k = salta(q - q0, 1., .3, .5); x, y = 560., float(p[1]) - 190
    def d(c):
        c.save(); c.translate(x, y); c.scale(k, k); b = ret(-400, -130, 400, 110, 60); t = pol([(20, 96), (150, 96), (float(p[0]) - x, 190)]); [(c.drawPath(z, S(20))) for z in (t, b)]; [c.drawPath(z, F('#FFFFFF')) for z in (t, b)]
        i = int((q - q0) // 12) % 3; m = ('BLA BLA BLA', 'L’AVENIR !', 'INTERNET !')[i]; letra(c, m, 0, -8, 104, ('#9B6BFF', '#FF3EA5', '#FF8A1F')[i], TR, .10); c.restore()
    Q.pinta(d)
def G(Q, q):
    back_screen(Q, q, 1); onair(Q, q, 0); pinta(Q, q, _panel()); bubble(Q, q, IMPRO + 4, 300)
    if 232 <= q < IMPRO: exclama(Q, q, (.72, .4, 2.55), 233, '#FFFFFF', '?', 1.1, 24)

# ---- the waiting room
def cv(c, s, q):
    e, d = np.array(s.J['E'], float), np.array(s.J['D'], float); m = (e + d) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .04); c.rotate(-4); b = ret(-.25, -.34, .25, .32, .02); c.drawPath(b, S(.055)); c.drawPath(b, F('#FFFFFF')); word(c, 'CV', 0, -.17, .24, '#1B2547'); [c.drawLine(-.17, y, .17 - .08 * (i == 2), y, S(.026, '#8A94B8')) for i, y in enumerate((.03, .11, .19))]; c.restore(); hand(c, e); hand(c, d)
def badge(c, s, q): b = ret(-.36, .74, .36, .98, .03); c.drawPath(b, S(.045)); c.drawPath(b, F('#FFFFFF')); word(c, 'EXPERT', 0, .86, .165, '#E0202C', .62)
@uma
def _wait():
    h = Ator2('moovo', [(80, (.95, .60)), (189, (.95, .60))], {80: dict(E=(-.22, .52), D=(.22, .52), r=-6), 100: dict(cab=6), 114: dict(cab=-6), 128: dict(cab=5), 146: dict(cab=0, r=-24)}, [(80, 'sorri'), (106, 'feliz'), (130, 'calmo'), (160, 'confuso')], 80, 189, U=.66, sombra=.6, sem=3, frente=cv)
    e = Ator2('expert', [(80, (-.35, .70))], {80: dict(E=(-.44, .92), D=(.44, .92), r=10), EXPERT: dict(D=(.50, .30), E=(-.50, .30), cab=5), 172: dict(E=(-.44, .85), D=(.62, -.45), cab=-5), 182: dict(cab=5)}, [(80, 'cansado'), (EXPERT - 4, 'orgulho')], 80, 189, U=.66, sombra=.6, sem=5, frente=badge)
    p = Ator2('prod', [(80, (-2.7, .55)), (138, (-2.7, .55)), (160, (-1.38, .30))], {80: dict(r=70), 162: dict(r=24, D=(.70, -.10), E=(-.44, .8)), 176: dict(D=(.72, -.30), cab=6)}, [(80, 'foco'), (164, 'grita')], 80, 189, U=.64, sombra=.6, sem=7, frente=headset)
    return [e, h, p]
def B(Q, q):
    pinta(Q, q, _wait()); tag(Q, q, 100, 138, 'JUSTE UN CV', (.95, .5, 2.05), -170, -230, 104, '#1E8CFF'); tag(Q, q, EXPERT + 12, 189, 'LE VRAI EXPERT', (-.35, .6, 2.12), 170, -240, 96, '#9B6BFF')
@uma
def _grab():
    h = Ator2('moovo', [(189, (.45, .30)), (232, (-.95, .20))], {189: dict(wE=1, D=(.66, -.40), r=-40, inc=-14), 200: dict(inc=-18, cab=8), 214: dict(inc=-12, cab=-6)}, [(189, 'grita'), (212, 'susto')], 189, 232, U=.68, sombra=.6, sem=3, liE=lambda q: (.45 - 1.4 * (q - 189) / 43. - .52, .10, 1.32))
    p = Ator2('prod', [(189, (-.60, .15)), (232, (-2.0, .05))], {189: dict(wD=1, E=(-.62, -.40), r=-62, inc=-10)}, [(189, 'ordem'), (206, 'feliz')], 189, 232, U=.66, sombra=.6, sem=7, frente=headset, liD=lambda q: (.45 - 1.4 * (q - 189) / 43. - .56, .06, 1.34))
    e = Ator2('expert', [(189, (.62, 1.0)), (232, (.72, .95))], {189: dict(E=(-.60, -.50), D=(.60, -.50), pula=.14, r=-10), 200: dict(pula=0), 208: dict(D=(.40, -.70), E=(-.50, .5), cab=-6), 220: dict(D=(.70, -.55), cab=7)}, [(189, 'grita'), (212, 'furia')], 189, 232, U=.68, sombra=.6, sem=5, frente=badge)
    c = [(e), p, h]; return c
def paper(c, t):
    a = t * 17; c.save(); c.rotate(a); c.scale(1, .5 + .5 * abs(math.cos(t * .22))); b = ret(-.17, -.23, .17, .23, .02); c.drawPath(b, S(.04)); c.drawPath(b, F('#FFFFFF')); word(c, 'CV', 0, -.08, .17, '#1B2547'); c.restore()
def C(Q, q):
    pinta(Q, q, _grab()); t = q - WRONG
    for i in range(3): parede(Q, q, (1.0 + .28 * i + .02 * t * (i - .6), .1, 1.5 + .055 * t - .0022 * t * t + .1 * i), 1., lambda c, i=i: paper(c, t + i * 9), (-.4, .4, -.4, .4))
    shake_lines(Q, q, (.1, .1, 1.5), WRONG, 14, .7, 1.4, '#FFF6D0'); titulo(Q, q, WRONG + 2, 224, 'PAS LUI !!', P=(.05, .4, 2.66), t=170, cor='#FFD23F')

# ---- the job
def letter(c, q):
    c.drawPath(ret(-.80, -1.05, .84, 1.12), SOMB(.5, .05)); z = pol(torto([(-.80, -1.08), (.80, -1.08), (.80, 1.08), (-.80, 1.08)], .010, .06)); c.drawPath(z, F('#FFFFFF')); c.drawPath(z, S(.026)); word(c, 'CANDIDATURE', 0, -.88, .22, '#1B2547', 1.36); c.drawLine(-.70, -.72, .70, -.72, S(.014, '#1B2547'))
    c.save(); c.translate(0, -.16); c.scale(.52, .52); b = cur([(-.62, .98), (-.50, .62), (0, .48), (.50, .62), (.62, .98)]); c.drawPath(b, F('#FFD23F')); c.drawPath(b, S(.05)); h = el(0, 0, .5, .5); c.drawPath(h, F('#FFFFFF')); c.drawPath(h, S(.05)); s = q >= NON
    for sx in (-1, 1): c.drawPath(el(sx * .17, 0, .05, .07), F(TR))
    c.drawPath(cur([(-.16, .24), (0, .16 if s else .32), (.16, .24)]), S(.045)); c.translate(0, -.24); c.scale(.98, .98); k = pol([(-.52, .02), (-.46, -.22), (0, -.36), (.46, -.22), (.52, .02)]); c.drawPath(k, F('#1C2D5E')); c.drawPath(k, S(.05)); c.restore()
    [c.drawLine(-.60, y, .60 - .25 * (i == 2), y, S(.034, '#B8C0D8')) for i, y in enumerate((.52, .64, .76))]; [c.drawPath(el(x, y, .028, .028), F('#FF3EA5')) for x in (-.72, .72) for y in (-1.0, 1.0)]; stamp(c, 0, .62, 'REFUSÉ', q, NON, .68, .24, .34, -10, paper='#FFFFFF')
def box(c, s, q):
    if q < NON + 6: return
@uma
def _end():
    return [Ator2('moovo', [(288, (.98, .10))], {288: dict(E=(-.44, .85), D=(.44, .85), r=-24), POSTE: dict(E=(-.36, -.10), D=(.36, -.10), cab=6), 330: dict(E=(-.40, -.45), D=(.40, -.45), cab=-4), NON + 1: dict(E=(-.44, .92), D=(.44, .92), inc=6, cab=12, ag=.10, ramp=3), 358: dict(cab=16)}, [(288, 'sorri'), (POSTE, 'feliz'), (NON + 1, 'susto'), (354, 'triste')], 288, 367, U=.62, sombra=.6, sem=3, olhar=[(288, (0, .9, 1.8)), (354, (.6, -3, 1.2))])]
def I(Q, q):
    parede(Q, q, (-.26, .90, 1.95), 1.04, lambda c: letter(c, q), (-1.0, 1.0, -1.3, 1.3)); pinta(Q, q, _end()); shake_lines(Q, q, (-.26, .8, 1.35), NON, 14, .7, 1.3, '#FFFFFF')
