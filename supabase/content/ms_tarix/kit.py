"""Milliy sertifikat · Tarix mocklari uchun yordamchilar (rasmiy spetsifikatsiya bo'yicha).
1–20 siyosiy tarix, 21–26 ijtimoiy-iqtisodiy, 27–32 madaniy tarix (Y-1, 4 variant); 33–35 umumiy A–F ro'yxat (Y-2);
36–44 siyosiy tarix, 45 ijtimoiy-iqtisodiy tarix (O, a/b). 90 daqiqa, 100 ball.
To'g'ri javob birinchi yoziladi; builder aralashtiradi."""
import random

PTS = {1: 1.3, 2: 2.2, 3: 1.3, 4: 2.2, 5: 3.2, 6: 3.2, 7: 2.2, 8: 2.2, 9: 2.2, 10: 2.2, 11: 3.2, 12: 1.3, 13: 3.2, 14: 1.3, 15: 2.2,
       16: 3.2, 17: 2.2, 18: 2.2, 19: 3.2, 20: 3.2, 21: 1.3, 22: 2.2, 23: 2.2, 24: 1.3, 25: 1.3, 26: 2.2, 27: 2.2, 28: 1.3, 29: 1.3,
       30: 2.2, 31: 2.2, 32: 1.3, 33: 2.2, 34: 2.2, 35: 2.2, 36: 2.2, 37: 3.2, 38: 3.2, 39: 3.2, 40: 2.2, 41: 2.2, 42: 2.2, 43: 2.2,
       44: 2.2, 45: 2.2}
L4, L6 = "ABCD", "ABCDEF"

def mc(q, opts, sol=""):
    assert len(opts) == 4 and len(set(opts)) == 4, (q, opts)
    return {"t": "mc", "q": q, "o": opts, "s": sol}

def grp(stem, opts, items):
    """33–35: umumiy 6 ta javob, uchta savol. items = [(savol, to'g'ri javob indeksi, izoh), ...]"""
    assert len(opts) == 6 and len(items) == 3
    return {"t": "grp", "stem": stem, "o": opts, "items": items}

def op(q, pa, ka, pb, kb, acca=(), accb=(), sol=""):
    return {"t": "open", "q": q, "pa": pa, "ka": ka, "pb": pb, "kb": kb, "acca": list(acca), "accb": list(accb), "s": sol}

def build(number, title, items):
    flat = []
    for it in items:
        if it["t"] == "grp": flat.append(it)
        else: flat.append(it)
    rnd = random.Random(f"mst-{number}")
    target = list(range(4)) * 8; rnd.shuffle(target)
    qs, key, total, n = [], {}, 0.0, 0
    for it in items:
        if it["t"] == "grp":
            order = list(range(6)); rnd.shuffle(order)
            opts = [it["o"][j] for j in order]
            for q, ci, sol in it["items"]:
                n += 1; assert n in (33, 34, 35), (number, n)
                qs.append({"n": n, "t": "mc", "q": q, "ctx": it["stem"], "o": opts, "pt": PTS[n]})
                key[str(n)] = {"t": "mc", "a": L6[order.index(ci)], "pts": PTS[n], "s": sol}; total += PTS[n]
            continue
        n += 1
        if it["t"] == "mc":
            assert n <= 32, (number, n)
            rest = [1, 2, 3]; rnd.shuffle(rest); rest.insert(target[n - 1], 0)
            qs.append({"n": n, "t": "mc", "q": it["q"], "o": [it["o"][j] for j in rest], "pt": PTS[n]})
            key[str(n)] = {"t": "mc", "a": L4[rest.index(0)], "pts": PTS[n], "s": it["s"]}; total += PTS[n]
        else:
            assert 36 <= n <= 45, (number, n)
            pa, pb = (1.5, 1.7) if PTS[n] == 3.2 else (1.1, 1.1)
            qs.append({"n": n, "t": "open", "q": it["q"], "pa": it["pa"], "pb": it["pb"], "pts": [pa, pb]})
            key[str(n)] = {"t": "open", "pa": pa, "pb": pb, "ka": it["ka"], "kb": it["kb"], "acca": it["acca"], "accb": it["accb"], "s": it["s"]}
            total += pa + pb
    assert n == 45, (number, n)
    assert abs(total - 100) < 1e-6, (number, total)
    return {"number": number, "subject": "tarix", "title": title, "minutes": 90, "passages": {}, "questions": qs, "key": key}
