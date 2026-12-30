# drysel.py OUT "PROJECT:q1,q2,..." ... : a few frames over an empty set, one sheet
import sys, os, subprocess, glob, cv2, numpy as np
o = sys.argv[1]; T = []; py = sys.executable; D = os.path.dirname(os.path.abspath(__file__)); L = []
for g in sys.argv[2:]:
    n, qs = g.split(':'); L.append((n, qs, subprocess.Popen([py, '-c', "import sys;sys.argv=['x',%r,'1',%r];s=open(%r).read().replace(\"'0-99999:' + st\",%r);exec(compile(s,'dry','exec'))" % (D + '/' + n, o + '/' + n, D + '/dry.py', "'%s'" % qs)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)))
for n, qs, p in L:
    r = p.communicate()[0].decode(); ' 0 erros' in r or print(r[-600:])
    for q in qs.split(','): f = glob.glob(f'{o}/{n}/*/q{int(q):04d}.jpg'); f and T.append(cv2.putText(cv2.imread(max(f, key=os.path.getmtime)), f'{n[:3]} {q}', (4, 282), 0, .5, (255,) * 3, 1))
c = 9; T += [np.zeros_like(T[0])] * (-len(T) % c); cv2.imwrite(o + '/sel.jpg', np.vstack([np.hstack(T[i:i + c]) for i in range(0, len(T), c)]))
