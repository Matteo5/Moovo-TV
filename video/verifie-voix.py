"""Transcribe voice takes to catch a tone tag read aloud ("Excited!", "Fast"...).

  <2-5d-skill python> verifie-voix.py VOICE.wav [VOICE2.wav ...]
"""
import subprocess, sys
import faster_whisper as fw, numpy as np

model = fw.WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
def samples(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)
for path in sys.argv[1:]:
    print("==", path)
    for s in model.transcribe(samples(path), language="fr", condition_on_previous_text=False, beam_size=2)[0]: print("%.1f %s" % (s.start, s.text))
