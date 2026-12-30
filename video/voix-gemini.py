"""Voice a story with Gemini text to speech, one take for the whole script.

  python voix-gemini.py PROJECT [--voice Charon] [--model gemini-3.8-flash-tts]

Reads PROJECT/roteiro.tsv (last column = spoken text) and writes PROJECT/voix.wav.
Key: environment variable GEMINI_API_KEY. In a cloud session the network secret of the
environment (host generativelanguage.googleapis.com, header x-goog-api-key) replaces it.
"""
import argparse, base64, json, os, pathlib, sys, urllib.error, urllib.request, wave

STYLE = ("Lis ce texte en français, comme un conteur de vidéos courtes : rythme rapide, ton complice et un peu "
         "incrédule, une vraie surprise sur chaque chute. Prononce « un os » en faisant entendre le s.")

p = argparse.ArgumentParser()
p.add_argument("project"); p.add_argument("--voice", default="Charon"); p.add_argument("--model", default="gemini-3.8-flash-tts")
a = p.parse_args()
folder = pathlib.Path(a.project).expanduser()
lines = [l.split("\t")[-1].strip() for l in (folder / "roteiro.tsv").read_text(encoding="utf-8").splitlines() if l.strip()]
body = {"contents": [{"parts": [{"text": STYLE + "\n\n" + "\n".join(lines)}]}],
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
