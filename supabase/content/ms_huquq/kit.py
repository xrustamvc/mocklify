"""Milliy sertifikat · Huquqshunoslik mocklari (rasmiy spetsifikatsiya: 45 topshiriq, 90 daqiqa).
1–32 yopiq test (bir javobli), 33–35 vaziyatli yopiq topshiriq (huquqiy vaziyat tahlili), 36–45 ochiq topshiriq (qisqa javob).
Mazmun: davlat va huquq nazariyasi asoslari, konstitutsiyaviy huquq asoslari, huquq sohalari.
Rasmiy baholash Rash modeli bilan; mockda taxminiy xom ball: test 2 ball (35 × 2 = 70), ochiq band 1,5 + 1,5 (10 × 3 = 30). Jami 100."""
import random

L4 = "ABCD"

def mc(q, opts, sol=""):
    assert len(opts) == 4 and len(set(opts)) == 4, (q, opts)
    return {"t": "mc", "q": q, "o": opts, "s": sol}

def case(ctx, q, opts, sol=""):
    d = mc(q, opts, sol); d["ctx"] = ctx; d["case"] = True
    return d

def op(q, pa, ka, pb, kb, acca=(), accb=(), sol=""):
    return {"t": "open", "q": q, "pa": pa, "ka": ka, "pb": pb, "kb": kb, "acca": list(acca), "accb": list(accb), "s": sol}

def build(number, title, items):
    assert len(items) == 45, (number, len(items))
    rnd = random.Random(f"msh-{number}")
    target = list(range(4)) * 9; rnd.shuffle(target)
    qs, key, total = [], {}, 0.0
    for n, it in enumerate(items, 1):
        if n <= 35:
            assert it["t"] == "mc" and (n >= 33) == bool(it.get("case")), (number, n)
            rest = [1, 2, 3]; rnd.shuffle(rest); rest.insert(target[n - 1], 0)
            q = {"n": n, "t": "mc", "q": it["q"], "o": [it["o"][j] for j in rest], "pt": 2}
            if it.get("ctx"): q["ctx"] = it["ctx"]
            qs.append(q)
            key[str(n)] = {"t": "mc", "a": L4[rest.index(0)], "pts": 2, "s": it["s"]}; total += 2
        else:
            assert it["t"] == "open", (number, n)
            qs.append({"n": n, "t": "open", "q": it["q"], "pa": it["pa"], "pb": it["pb"], "pts": [1.5, 1.5]})
            key[str(n)] = {"t": "open", "pa": 1.5, "pb": 1.5, "ka": it["ka"], "kb": it["kb"], "acca": it["acca"], "accb": it["accb"], "s": it["s"]}
            total += 3
    assert abs(total - 100) < 1e-6
    return {"number": number, "subject": "huquq", "title": title, "minutes": 90, "max": 100, "passages": {}, "questions": qs, "key": key}
