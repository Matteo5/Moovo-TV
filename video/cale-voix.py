"""Time every word of a French voice take (captions and mouth movement).

  <2-5d-skill python> cale-voix.py PROJECT PROJECT/voix.wav

Same as `short.py voice`, without the text hint given to the speech model: on some takes that
hint makes all the timings collapse. Regroup som/legendas.tsv by hand afterwards if needed.
"""
import os, sys
f = os.path.expanduser("~/.2-5d-skill/engine/motor/voz.py"); s = open(f, encoding="utf-8").read(); hint = ",initial_prompt=' '.join(L)[:600]"
if hint not in s: sys.exit("The engine changed: use `short.py voice` instead.")
sys.argv = ["voz.py"] + sys.argv[1:]; os.environ["VOICE_LANG"] = "fr"
exec(compile(s.replace(hint, ""), f, "exec"), {"__file__": f, "__name__": "__main__"})
