"""Imtihonchining umumiy iboralari (har bir ovoz uchun): OUT/{voice}/{key}.mp3"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from build_speaking import VOICES

PHRASES = {
    "thanks": "Thank you.",
    "ok": "Okay.",
    "right": "Right. Thank you.",
    "why": "Why is that?",
    "more": "Can you tell me a little more about that?",
    "p2more": "Is there anything else you'd like to say about it?",
    "stop": "Thank you. I'm afraid I have to stop you there.",
    "hear": "Sorry, I can't hear you. Could you speak a little louder, please?",
}
model, voices, out = sys.argv[1:4]
k = Kokoro(model, voices)
for v in VOICES:
    d = os.path.join(out, v); os.makedirs(d, exist_ok=True)
    for key, text in PHRASES.items():
        a, sr = k.create(text, voice=v, speed=0.95, lang="en-gb")
        a = np.concatenate([np.zeros(int(sr * 0.15), np.float32), a, np.zeros(int(sr * 0.2), np.float32)])
        a = a / max(1e-6, np.abs(a).max()) * 0.9
        with tempfile.NamedTemporaryFile(suffix=".wav") as w:
            sf.write(w.name, a, sr)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-ac", "1", "-b:a", "48k", os.path.join(d, f"{key}.mp3")], check=True)
    print(v, "done", flush=True)
