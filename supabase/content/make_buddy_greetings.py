"""Buddy salomlashish ovozlari: OUT/{key}.mp3"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
G = {
    "morning": "Good morning! What shall we practise today?",
    "afternoon": "Good afternoon! Ready for a bit of practice?",
    "evening": "Good evening! Let's do some practice before the day ends.",
    "back": "Welcome back! I've picked a few tests for you. Shall we start?",
    "streak": "Hello again! Your streak is still alive. Let's keep it going today.",
}
model, voices, out = sys.argv[1:4]
k = Kokoro(model, voices); os.makedirs(out, exist_ok=True)
for key, text in G.items():
    a, sr = k.create(text, voice="af_heart", speed=1.0, lang="en-us")
    a = np.concatenate([np.zeros(int(sr * .1), np.float32), a, np.zeros(int(sr * .2), np.float32)])
    a = a / max(1e-6, np.abs(a).max()) * 0.9
    with tempfile.NamedTemporaryFile(suffix=".wav") as w:
        sf.write(w.name, a, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-ac", "1", "-b:a", "48k", os.path.join(out, f"{key}.mp3")], check=True)
    print(key, flush=True)
