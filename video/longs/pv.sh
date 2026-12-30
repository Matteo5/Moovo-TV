#!/bin/bash
# pv.sh PROJECT "A:1 B:2" "C:3" ... : stills in parallel, one temp copy per group, joined in work/pv.jpg
S="$HOME/.2-5d-skill/venv/bin/python $HOME/.claude/skills/2-5d-skill/scripts/short.py"; W=${PV_DIR:-/tmp/pv}; mkdir -p $W; n=$1; shift; i=0; L=(); rm -f $W/pv.jpg
for g in "$@"; do d=$W/pv$i/$n; rm -rf $d; mkdir -p $d/som; cp ~/shorts/longs/$n/*.py $d/; cp ~/shorts/longs/$n/som/*.{tsv,json} $d/som/; (timeout 105 $S proof $d $g > $d/log 2>&1 || true) & L+=($d); i=$((i+1)); done; wait 2>/dev/null
I=(); for d in "${L[@]}"; do [ -f $d/prova.jpg ] && I+=($d/prova.jpg) || { echo "FAIL $d"; tail -5 $d/log | cut -c1-900; }; done
$HOME/.2-5d-skill/venv/bin/python - $W/pv.jpg "${I[@]}" <<'P'
import sys, cv2, numpy as np
A = [cv2.imread(f) for f in sys.argv[2:]]; F = [a[y:y+640, x:x+360] for a in A for y in range(0, a.shape[0], 640) for x in range(0, a.shape[1], 360)]; F = [f for f in F if f.mean() > 1]
n = min(5, len(F)); F += [np.zeros_like(F[0])] * (-len(F) % n); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(F[i:i+n]) for i in range(0, len(F), n)])); print(len(F), 'stills')
P
