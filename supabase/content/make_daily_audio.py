"""Daily English audio: python3 make_daily_audio.py model.onnx voices.bin texts.json OUT"""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
model, voices, texts, out = sys.argv[1:5]
k = Kokoro(model, voices); os.makedirs(out, exist_ok=True)
items = json.load(open(texts))
for i, (key, text) in enumerate(items.items()):
    path = os.path.join(out, f"{key}.mp3")
    if os.path.exists(path): continue
    a, sr = k.create(text, voice="af_heart", speed=0.92, lang="en-us")
    a = np.concatenate([np.zeros(int(sr * .08), np.float32), a, np.zeros(int(sr * .15), np.float32)])
    a = a / max(1e-6, np.abs(a).max()) * 0.9
    with tempfile.NamedTemporaryFile(suffix=".wav") as w:
        sf.write(w.name, a, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-ac", "1", "-b:a", "48k", path], check=True)
    print(i, text, flush=True)
