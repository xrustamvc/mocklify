"""Til kurslari audiosi (Supertonic): HF_HUB_DISABLE_XET=1 python3 make_lang_audio.py ru /tmp/texts_ru.json
Natija: apps/web/public/audio/<lang>/<kalit>.mp3"""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
import supertonic
lang, src = sys.argv[1], sys.argv[2]
voice = {"ru": "F1", "ko": "F2"}.get(lang, "F1")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"../../apps/web/public/audio/{lang}")
os.makedirs(out, exist_ok=True)
t = supertonic.TTS(auto_download=True); st = t.get_voice_style(voice)
items = json.load(open(src))
for i, (k, text) in enumerate(items.items()):
    p = os.path.join(out, f"{k}.mp3")
    if os.path.exists(p): continue
    wav, *rest = t.synthesize(text, voice_style=st, lang=lang)
    a = np.asarray(wav, dtype=np.float32).reshape(-1)
    sr = 44100
    try: sr = int(t.sample_rate)
    except Exception: pass
    a = np.concatenate([np.zeros(int(sr * .08), np.float32), a, np.zeros(int(sr * .15), np.float32)])
    a = a / max(1e-6, np.abs(a).max()) * 0.9
    with tempfile.NamedTemporaryFile(suffix=".wav") as w:
        sf.write(w.name, a, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-ac", "1", "-b:a", "48k", p], check=True)
    if i % 50 == 0: print(lang, i, flush=True)
print(lang, "done", flush=True)
