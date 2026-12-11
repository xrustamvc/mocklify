"""Speaking imtihonchi ovozlari: python3 make_speaking_audio.py MODEL VOICES OUT_DIR [n ...]
Natija: OUT_DIR/{n}/{p1-1,...,p2-intro,p2-start,p3-1,...,end}.mp3"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from build_speaking import TESTS, VOICES, script

model, voices, out = sys.argv[1:4]
want = {int(a) for a in sys.argv[4:]}
k = Kokoro(model, voices)

for idx, t in enumerate(TESTS):
    if want and t["n"] not in want:
        continue
    voice = VOICES[idx % len(VOICES)]
    d = os.path.join(out, str(t["n"]))
    os.makedirs(d, exist_ok=True)
    for key, text in script(t).items():
        a, sr = k.create(text, voice=voice, speed=0.95, lang="en-gb")
        a = np.concatenate([np.zeros(int(sr * 0.2), np.float32), a, np.zeros(int(sr * 0.3), np.float32)])
        a = a / max(1e-6, np.abs(a).max()) * 0.9
        with tempfile.NamedTemporaryFile(suffix=".wav") as w:
            sf.write(w.name, a, sr)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-ac", "1", "-b:a", "48k",
                            os.path.join(d, f"{key}.mp3")], check=True)
    print(f"{t['n']} done", flush=True)
