"""Listening skriptlaridan MP3 yaratadi (Kokoro-82M, ONNX).
python3 make_audio.py MODEL.onnx VOICES.bin OUT_DIR [n ...]
Har bir qism: diktor kirish so'zi -> pauza -> dialog/nutq. Natija: OUT_DIR/{n}-{part}.mp3"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from build_listening import TESTS

model, voices, out = sys.argv[1:4]
want = {int(a) for a in sys.argv[4:]}
k = Kokoro(model, voices)
SR = 24000
NARRATORS = ["bm_george", "bf_emma", "am_michael", "af_heart"]

def say(text, voice):
    lang = "en-gb" if voice.startswith("b") else "en-us"
    a, sr = k.create(text, voice=voice, speed=0.95, lang=lang)
    assert sr == SR
    return a

def silence(sec):
    return np.zeros(int(SR * sec), dtype=np.float32)

os.makedirs(out, exist_ok=True)
for t in TESTS:
    if want and t["n"] not in want:
        continue
    for part, key in ((1, "p1"), (2, "p2")):
        p = t[key]
        used = set(p["voices"].values())
        narrator = next(v for v in NARRATORS if v not in used)
        chunks = [say(f"Part {part}. {p['context']} First, you have some time to look at the questions.", narrator), silence(3.0)]
        prev = None
        for who, line in p["lines"]:
            chunks.append(silence(0.35 if who == prev else 0.6))
            chunks.append(say(line, p["voices"][who]))
            prev = who
        chunks.append(silence(1.5))
        chunks.append(say(f"That is the end of Part {part}.", narrator))
        audio = np.concatenate(chunks)
        audio = audio / max(1e-6, np.abs(audio).max()) * 0.9
        with tempfile.NamedTemporaryFile(suffix=".wav") as w:
            sf.write(w.name, audio, SR)
            dst = os.path.join(out, f"{t['n']}-{part}.mp3")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-ac", "1", "-b:a", "64k", dst], check=True)
        print(f"{dst} {len(audio) / SR:.0f}s", flush=True)
