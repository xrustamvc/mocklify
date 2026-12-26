"""CEFR Listening va Speaking audiolari (Kokoro-82M, ONNX).
python3 make_cefr_audio.py MODEL.onnx VOICES.bin OUT_DIR [listening|speaking] [n ...]"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from cefr_listening_v2 import LISTENING
from cefr_speaking import SPEAKING
import build_cefr

model, voices, out, what = sys.argv[1:5]
want = {int(a) for a in sys.argv[5:]}
k = Kokoro(model, voices)
SR = 24000
NUM = ["one", "two", "three", "four", "five", "six", "seven", "eight"]

def say(text, voice, speed=0.95):
    a, sr = k.create(text, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    return a
def sil(sec): return np.zeros(int(SR * sec), dtype=np.float32)
def chime():
    t = np.linspace(0, 0.35, int(SR * 0.35), False)
    return (0.18 * np.sin(2 * np.pi * 880 * t) * np.exp(-t * 9)).astype(np.float32)
def save(chunks, path):
    a = np.concatenate(chunks)
    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        sf.write(f.name, a, SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f.name, "-ac", "1", "-b:a", "48k", path], check=True)
    print(path, round(len(a) / SR, 1), "s", flush=True)

os.makedirs(out, exist_ok=True)
NAR = "bf_isabella"
if what == "listening":
    for n, t in enumerate(LISTENING, 1):
        if want and n not in want: continue
        twice = lambda a, gap=3: [a, sil(gap), say("Now listen again.", NAR), sil(1.5), a, sil(2)]
        # Part 1: har gap ikki marta
        c = [say("Part one. You will hear some sentences. You will hear each sentence twice. Choose the correct reply to each sentence.", NAR), sil(2)]
        for i, (s, _, _) in enumerate(t["p1"]):
            v = ["am_michael", "bf_emma", "bm_george", "af_heart"][i % 4]
            a = say(s, v)
            c += [say(f"Number {NUM[i]}.", NAR), sil(0.6), a, sil(1.5), a, sil(5)]
        save(c, f"{out}/v2-l{n}-p1.mp3")
        for part, key, look in ((2, "p2", 20), (4, "p4", 20), (6, "p6", 25)):
            p = t[key]
            c = [say(f"Part {['', '', 'two', '', 'four', '', 'six'][part]}. {p['context']} You now have some time to look at the questions.", NAR), sil(look)]
            c += twice(say(p["talk"], p["voice"]))
            save(c, f"{out}/v2-l{n}-p{part}.mp3")
        p = t["p3"]
        c = [say(f"Part three. {p['intro']} You now have some time to look at the options.", NAR), sil(20)]
        vs = ["bf_emma", "am_michael", "af_heart", "bm_lewis"]
        block = []
        for i, (s, _) in enumerate(p["speakers"]):
            block += [say(f"Speaker {NUM[i]}.", NAR), sil(0.6), say(s, vs[i]), sil(3)]
        c += block + [say("Now listen again.", NAR), sil(1.5)] + block
        save(c, f"{out}/v2-l{n}-p3.mp3")
        c = [say("Part five. You will hear three extracts. There are two questions for each extract.", NAR), sil(2)]
        for e in t["p5"]:
            c += [say(e["context"], NAR), sil(10)]
            block, prev = [], None
            for who, line in e["lines"]:
                block += [sil(0.35 if who == prev else 0.6), say(line, e["voices"][who])]; prev = who
            c += block + [sil(2), say("Now listen again.", NAR), sil(1.2)] + block + [sil(4)]
        save(c, f"{out}/v2-l{n}-p5.mp3")
else:
    EX = "bf_emma"
    if not want and not os.path.exists(f"{out}/s-intro.mp3"):
        save([say("Welcome to the speaking test. Please answer each question after the signal. Let's begin with part one.", EX)], f"{out}/s-intro.mp3")
    for n, t in enumerate(SPEAKING, 1):
        if want and n not in want: continue
        for key, text in build_cefr.speaking_keys(n, t):
            save([say(text, EX)], f"{out}/{key}.mp3")
