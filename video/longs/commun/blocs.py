"""Group timed words into readable captions: python blocs.py PROJECT [NQ]"""
import json, sys, re
h = sys.argv[1]; W = [w for s in json.load(open(h + '/som/tempo.json'))['palavras'] for w in s]; out = []
SUB = [('vingt-cinq millions', '25 millions'), ('Vingt-cinq millions', '25 millions'), ('vingt-cinq mille', '25 000'), ('mille ans', '1 000 ans'), ('Cent millions', '100 millions'), ('cent millions', '100 millions'), ('Plus de cent', 'Plus de 100'), ('dix ans', '10 ans'), ('six millions', '6 millions'), ('Six virgule deux', '6,2'), ('cinquante centimes', '50 centimes'), ('cent mille', '100 000'), ('Deux cent cinquante', '250'), ('un million quatre cent mille', '1 400 000'), ('huit mille', '8 000'), ('plus de cent mille', 'plus de 100 000'), ('douze ans', '12 ans'), ('quatre-vingt-huit', '88'), ('Quatre-vingt-huit', '88'), ('neuf heures trente', '9 h 30'), ('Mille trois cents', '1 300'), ('trente secondes', '30 secondes'), ('Trente-sept', '37'), ('cent quinze', '115'), ('Deux mille', '2 000'), ('deux mille', '2 000'), ('six cent vingt mille', '620 000'), ('trente-cinq', '35'), ('quarante mille', '40 000'), ('quinze pour cent', '15 %'), ('mille huit cents', '1 800'), ('Six heures cinquante-neuf', '6 h 59'), ('Cinq cents', '5 cents'), ('quatre cent mille', '400 000'), ('quarante-six', '46'), ('soixante-six', '66'), ('cinquante-neuf', '59'), ('Six heures du matin', '6 h du matin'), ('Six heures trente', '6 h 30'), ('Six heures 59', '6 h 59'), ('Sept heures', '7 heures'), ('sept heures', '7 heures')]
J = []
for w, t in W:                                                              # glue lone punctuation
    if J and re.fullmatch(r'[?!:;.]+', w): J[-1][0] += '\u00a0' + w
    else: J.append([w, t])
txt = [w for w, _ in J]; i = 0
while i < len(J):                                                           # numbers as digits, kept on one line
    for a, b in SUB:
        n = len(a.split())
        if [x.strip('.,\u00a0!?:') for x in txt[i:i + n]] == a.split(): tail = re.search(r'[.,\u00a0!?:]*$', txt[i + n - 1])[0]; J[i][0] = b.replace(' ', '\u00a0') + tail; txt[i] = J[i][0]; del J[i + 1:i + n]; del txt[i + 1:i + n]
    i += 1
B = []
for w, t in J:
    if B and len(B[-1][1]) + 1 + len(w) <= 18 and not re.search(r'[.,!?:]$', B[-1][1]): B[-1][1] += ' ' + w
    elif B and re.search(r',$', B[-1][1]) and len(B[-1][1]) + 1 + len(w) <= 14 and t - B[-1][0] < .45: B[-1][1] += ' ' + w
    else: B.append([t, w])
B2 = []
for k, (t, s) in enumerate(B):                                              # no caption shorter than 7 frames when it fits
    e = B[k + 1][0] if k + 1 < len(B) else 1e9
    if B2 and (e - t) < .24 and len(B2[-1][1]) + 1 + len(s) <= 21 and not re.search(r'[.!?:]$', B2[-1][1]): B2[-1][1] += ' ' + s
    else: B2.append([t, s])
NQ = int(sys.argv[2]) if len(sys.argv) > 2 else int(B2[-1][0] * 30) + 45; q = [max(0, int(round(b[0] * 30)) - 1) for b in B2] + [NQ]
open(h + '/som/legendas.tsv', 'w').write('\n'.join(f'{q[k]}\t{q[k + 1]}\t{b[1]}' for k, b in enumerate(B2)) + '\n'); print(len(B2), 'captions; longest', max((len(b[1]), b[1]) for b in B2)); print(' | '.join(b[1] for b in B2))
