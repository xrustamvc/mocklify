"""IELTS mock audio: python3 make_audio.py N [N ...]
Listening: apps/web/public/audio/ielts-mock/{n}-{part}.mp3, Speaking: apps/web/public/audio/speaking-mock/{n}/{key}.mp3"""
import importlib, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from build_speaking import script

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../apps/web/public/audio")
k = Kokoro("/tmp/kok/model.onnx", "/tmp/kok/voices.bin")
SR = 24000
NARR = ["bm_george", "bf_emma", "am_michael", "af_heart"]
QRANGE = {1: "one to ten", 2: "eleven to twenty", 3: "twenty-one to thirty", 4: "thirty-one to forty"}

def say(text, voice):
    a, sr = k.create(text, voice=voice, speed=0.95, lang="en-gb" if voice.startswith("b") else "en-us")
    return a

def mp3(chunks, path):
    a = np.concatenate(chunks); a = a / max(1e-6, np.abs(a).max()) * 0.9
    with tempfile.NamedTemporaryFile(suffix=".wav") as w:
        sf.write(w.name, a, SR)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-ac", "1", "-b:a", "48k", path], check=True)

sil = lambda s: np.zeros(int(SR * s), np.float32)

for n in map(int, sys.argv[1:]):
    m = importlib.import_module(f"m{n:02d}").MOCK
    os.makedirs(f"{ROOT}/ielts-mock", exist_ok=True)
    for p in m["listening"]["parts"]:
        out = f"{ROOT}/ielts-mock/{n}-{p['part']}.mp3"
        if os.path.exists(out): continue
        used = set(p["voices"].values()); narr = next(v for v in NARR if v not in used)
        ch = [say(f"Part {p['part']}. {p['context']} First, you have some time to look at questions {QRANGE[p['part']]}.", narr), sil(4)]
        prev = None
        for who, line in p["lines"]:
            ch += [sil(.35 if who == prev else .6), say(line, p["voices"][who])]; prev = who
        ch += [sil(1.2), say(f"That is the end of part {p['part']}.", narr)]
        mp3(ch, out); print(n, "part", p["part"], flush=True)
    d = f"{ROOT}/speaking-mock/{n}"; os.makedirs(d, exist_ok=True)
    voice = ["bf_emma", "bm_george", "bf_isabella", "bm_lewis"][n % 4]
    for key, text in script(m["speaking"]).items():
        out = f"{d}/{key}.mp3"
        if os.path.exists(out): continue
        mp3([sil(.2), say(text, voice), sil(.3)], out)
    print(n, "speaking done", flush=True)
