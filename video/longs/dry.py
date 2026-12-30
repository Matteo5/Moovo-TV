# dry.py PROJECT [STEP] : runs the 2D scene of every frame over an empty set, to catch crashes before a long render.
import sys, os, runpy, numpy as np, cv2
M = os.path.expanduser('~/.2-5d-skill/engine/motor'); prj, st = os.path.abspath(sys.argv[1]), (sys.argv[2] if len(sys.argv) > 2 else '1'); out = sys.argv[3]
cv2.setNumThreads(1); A = np.full((288, 162, 3), 110, np.uint8); Z = np.full((288, 162), int(65535 * .45), np.uint16); real = cv2.imread
cv2.imread = lambda f, *a: Z if '/z' in f else A if '/q' in f else real(f, *a)
sys.argv = ['compoe.py', prj, 'todos', '0-99999:' + st, '.15', out + '/x', out, '1']; sys.path.insert(0, M); runpy.run_path(M + '/compoe.py', run_name='__main__')
