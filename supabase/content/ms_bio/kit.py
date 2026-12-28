"""Milliy sertifikat · Biologiya mocklari (2025-yildan yangi format): 43 topshiriq, 180 daqiqa.
1-qism (100 daqiqa): 1–32 bir javobli test, 33–35 moslashtirish (mantiqiy fikrlash), 36–40 qisqa ochiq javob.
2-qism (80 daqiqa): 41–43 yozma ish — 41: 30 ball, 42: 35 ball, 43: 10 ball (jami 75).
Rasmiy test qismi Rash modeli bilan baholanadi; mockda u 75 ballik xom ball bilan taxminiy baholanadi:
1–32 × 1.5 = 48, 33–35 × 3 = 9, 36–40 × (1.8 + 1.8) = 18. Jami 150, daraja: p75 = jami / 2."""
import random

L4, L6 = "ABCD", "ABCDEF"

def mc(q, opts, sol=""):
    assert len(opts) == 4 and len(set(opts)) == 4, (q, opts)
    return {"t": "mc", "q": q, "o": opts, "s": sol}

def match(q, items, right, extra, sol=""):
    assert len(items) == 4 and len(right) == 4 and len(extra) == 2 and len(set(right + extra)) == 6, q
    return {"t": "match", "q": q, "items": items, "right": right, "extra": extra, "s": sol}

def op(q, pa, ka, pb, kb, acca=(), accb=(), sol=""):
    return {"t": "open", "q": q, "pa": pa, "ka": ka, "pb": pb, "kb": kb, "acca": list(acca), "accb": list(accb), "s": sol}

def task(q, parts, sol=""):
    """parts: [(savol, ball, namuna yechim)]"""
    return {"t": "task", "q": q, "parts": parts, "s": sol}

TASK_PTS = {41: 30, 42: 35, 43: 10}

def build(number, title, items):
    assert len(items) == 43, (number, len(items))
    rnd = random.Random(f"msb-{number}")
    target = list(range(4)) * 8; rnd.shuffle(target)
    qs, key, total = [], {}, 0.0
    for n, it in enumerate(items, 1):
        t = it["t"]
        want = "mc" if n <= 32 else "match" if n <= 35 else "open" if n <= 40 else "task"
        assert t == want, (number, n, t, want)
        if t == "mc":
            rest = [1, 2, 3]; rnd.shuffle(rest); rest.insert(target[n - 1], 0)
            qs.append({"n": n, "t": "mc", "q": it["q"], "o": [it["o"][j] for j in rest], "pt": 1.5})
            key[str(n)] = {"t": "mc", "a": L4[rest.index(0)], "pts": 1.5, "s": it["s"]}; total += 1.5
        elif t == "match":
            opts = it["right"] + it["extra"]; order = list(range(6)); rnd.shuffle(order)
            qs.append({"n": n, "t": "match", "q": it["q"], "items": it["items"], "o": [opts[j] for j in order], "pt": 3})
            key[str(n)] = {"t": "match", "a": {str(k + 1): L6[order.index(k)] for k in range(4)}, "pts": 3, "s": it["s"]}; total += 3
        elif t == "open":
            qs.append({"n": n, "t": "open", "q": it["q"], "pa": it["pa"], "pb": it["pb"], "pts": [1.8, 1.8]})
            key[str(n)] = {"t": "open", "pa": 1.8, "pb": 1.8, "ka": it["ka"], "kb": it["kb"], "acca": it["acca"], "accb": it["accb"], "s": it["s"]}
            total += 3.6
        else:
            parts = it["parts"]; s = sum(p[1] for p in parts)
            assert s == TASK_PTS[n], (number, n, s)
            qs.append({"n": n, "t": "task", "q": it["q"], "parts": [{"q": p[0], "pts": p[1]} for p in parts]})
            key[str(n)] = {"t": "task", "parts": [{"pts": p[1], "k": p[2]} for p in parts], "s": it["s"]}
            total += s
    assert abs(total - 150) < 1e-6, (number, total)
    return {"number": number, "subject": "bio", "title": title, "minutes": 180, "max": 150, "passages": {}, "questions": qs, "key": key}
