"""Trim the silences of a voice take and speed it up a little.

  python serre-voix.py IN.wav OUT.wav [--speed 1.10] [--gap 0.30]

Needs numpy, soundfile and ffmpeg (all in the 2-5d-skill environment).
"""
import argparse, os, subprocess, tempfile
import numpy as np, soundfile as sf

p = argparse.ArgumentParser(); p.add_argument("src"); p.add_argument("dst")
p.add_argument("--speed", type=float, default=1.10); p.add_argument("--gap", type=float, default=.30)
a = p.parse_args()
x, r = sf.read(a.src); x = x if x.ndim == 1 else x[:, 0]; h = int(r * .01)
e = np.sqrt(np.convolve(x ** 2, np.ones(h * 2) / (h * 2), "same"))[::h]; on = e > .02 * np.abs(x).max()
runs, i = [], 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and on[j:j + 9].any(): j += 1
        if j - i > 4: runs.append((i, j))
        i = j
    else: i += 1
out = [np.zeros(int(.02 * r))]
for k, (s0, s1) in enumerate(runs):
    s = x[max(0, (s0 - 3) * h):(s1 + 5) * h].copy(); f = int(.008 * r)
    s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); out.append(s)
    g = (runs[k + 1][0] - s1) * .01 if k + 1 < len(runs) else 0
    out.append(np.zeros(int(max(0, min(g, a.gap) - .08) * .75 * r)))
t = tempfile.mktemp(suffix=".wav"); sf.write(t, np.concatenate(out), r)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", t, "-af", f"atempo={a.speed}", "-ar", "48000", a.dst], check=True); os.remove(t)
print(f"{len(x) / r:.2f} s -> {sf.info(a.dst).duration:.2f} s")
