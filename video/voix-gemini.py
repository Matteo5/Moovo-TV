"""Voice a story with Gemini text to speech, one take for the whole script.

  python voix-gemini.py PROJECT [--voice Puck] [--model gemini-3.8-flash-tts]

Reads PROJECT/voix.txt if present, else PROJECT/roteiro.tsv (last column), and writes PROJECT/voix.wav.
Direct the voice with short tags inside the text: [excited, fast], [whispering], [serious].
Longer written directions are read aloud by this model, so keep them out.
The free tier allows few takes a day (error 429 when used up).
Key: environment variable GEMINI_API_KEY. In a cloud session the network secret of the
environment (host generativelanguage.googleapis.com, header x-goog-api-key) replaces it.
"""
import argparse, base64, json, os, pathlib, sys, urllib.error, urllib.request, wave

p = argparse.ArgumentParser()
p.add_argument("project"); p.add_argument("--voice", default="Puck"); p.add_argument("--model", default="gemini-3.8-flash-tts")
a = p.parse_args()
folder = pathlib.Path(a.project).expanduser()
txt = folder / "voix.txt"
lines = txt.read_text(encoding="utf-8").splitlines() if txt.exists() else [l.split("\t")[-1].strip() for l in (folder / "roteiro.tsv").read_text(encoding="utf-8").splitlines() if l.strip()]
body = {"contents": [{"parts": [{"text": "\n".join(lines)}]}],
        "generationConfig": {"responseModalities": ["AUDIO"],
                             "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": a.voice}}}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{a.model}:generateContent",
                             data=json.dumps(body).encode(), method="POST",
                             headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "none")})
try:
    reply = json.load(urllib.request.urlopen(req, timeout=120))
except urllib.error.HTTPError as e:
    sys.exit(f"Gemini refused the request ({e.code}): {e.read().decode(errors='replace')[:400]}")
part = next((x["inlineData"] for x in reply["candidates"][0]["content"]["parts"] if "inlineData" in x), None)
if not part: sys.exit("Gemini answered without audio.")
mime = part.get("mimeType", ""); audio = base64.b64decode(part["data"]); out = folder / "voix.wav"
if audio[:4] == b"RIFF": out.write_bytes(audio)
else:                                       # raw 16-bit PCM, rate given in the MIME type
    rate = int(mime.split("rate=")[1].split(";")[0]) if "rate=" in mime else 24000
    with wave.open(str(out), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(audio)
print("written:", out)
