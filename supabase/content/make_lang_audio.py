"""Til kurslari audiosi (Supertonic; xitoy tili — Piper zh_CN-huayan, /tmp/tts ga yuklangan): HF_HUB_DISABLE_XET=1 python3 make_lang_audio.py ru /tmp/texts_ru.json
Natija: apps/web/public/audio/<lang>/<kalit>.mp3"""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
import supertonic
lang, src = sys.argv[1], sys.argv[2]
voice = {"ru": "F1", "ko": "F2", "tr": "F2", "de": "M2", "fr": "F1", "es": "M1", "ar": "M1", "ja": "F1"}.get(lang, "F1")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"../../apps/web/public/audio/{lang}")
os.makedirs(out, exist_ok=True)
if lang == "zh":
    import wave
    from piper import PiperVoice
    pv = PiperVoice.load(os.environ.get("ZH_VOICE", "/tmp/tts/zh_CN-huayan-medium.onnx"))
    def synth(text):
        with tempfile.NamedTemporaryFile(suffix=".wav") as w:
            with wave.open(w.name, "wb") as ww: pv.synthesize_wav(text, ww)
            a, sr = sf.read(w.name, dtype="float32")
        return a, sr
else:
    t = supertonic.TTS(auto_download=True); st = t.get_voice_style(voice)
    def synth(text):
        wav, *rest = t.synthesize(text, voice_style=st, lang=lang)
        sr = 44100
        try: sr = int(t.sample_rate)
        except Exception: pass
        return np.asarray(wav, dtype=np.float32).reshape(-1), sr
items = json.load(open(src))
for i, (k, text) in enumerate(items.items()):
    p = os.path.join(out, f"{k}.mp3")
    if os.path.exists(p): continue
    a, sr = synth(text)
    a = np.asarray(a, dtype=np.float32).reshape(-1)
    a = np.concatenate([np.zeros(int(sr * .08), np.float32), a, np.zeros(int(sr * .15), np.float32)])
    a = a / max(1e-6, np.abs(a).max()) * 0.9
    with tempfile.NamedTemporaryFile(suffix=".wav") as w:
        sf.write(w.name, a, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-ac", "1", "-b:a", "48k", p], check=True)
    if i % 50 == 0: print(lang, i, flush=True)
print(lang, "done", flush=True)
