"""Milliy sertifikat · Ona tili va adabiyot mocklari uchun yordamchilar.
Rasmiy tuzilma: 1–32 bir javobli test (4 variant), 33–35 moslashtirish (4 band, 6 javob), 36–44 a/b ochiq javob, 45 esse.
Ballar: 10 ta × 1,1 + 25 ta × 1,7 + 9 ta × 2,5 + 24 (esse) = 100. Ochiq topshiriqlar 0,8 + 0,9 (40-topshiriq 1,2 + 1,3).
To'g'ri javob variantlar ro'yxatida birinchi yoziladi, builder ularni mock va raqamga qarab aralashtiradi."""
import random

P11 = {1, 3, 5, 7, 9, 13, 15, 18, 23, 28}
P25 = {12, 17, 22, 27, 32, 33, 34, 35}
L4, L6 = "ABCD", "ABCDEF"

def pts(n):
    return 1.1 if n in P11 else 2.5 if n in P25 else 1.7

def mc(q, opts, sol, ctx=None, p=None):
    assert len(opts) == 4 and len(set(opts)) == 4, (q, opts)
    return {"t": "mc", "q": q, "o": opts, "s": sol, "ctx": ctx, "p": p}

def match(q, items, right, extra, sol):
    """items: 4 band, right: har bandning to'g'ri javobi (4 ta), extra: 2 ta ortiqcha javob."""
    assert len(items) == 4 and len(right) == 4 and len(extra) == 2 and len(set(right + extra)) == 6, q
    return {"t": "match", "q": q, "items": items, "right": right, "extra": extra, "s": sol}

def op(q, pa, ka, pb, kb, ctx=None, p=None, acca=(), accb=(), sol=""):
    return {"t": "open", "q": q, "pa": pa, "ka": ka, "pb": pb, "kb": kb, "ctx": ctx, "p": p, "acca": list(acca), "accb": list(accb), "s": sol}

def essay(q):
    return {"t": "essay", "q": q}

def passage(kind, title, text, src=None):
    return {"kind": kind, "title": title, "text": text.strip(), "src": src}

def build(number, title, passages, items):
    assert len(items) == 45, (number, len(items))
    rnd = random.Random(f"mso-{number}")
    # to'g'ri javob harflari teng taqsimlanadi: 32 ta testda har harf 8 martadan
    target = list(range(4)) * 8; rnd.shuffle(target)
    qs, key, total = [], {}, 0.0
    for i, it in enumerate(items):
        n = i + 1; t = it["t"]
        want = "mc" if n <= 32 else "match" if n <= 35 else "open" if n <= 44 else "essay"
        assert t == want, (number, n, t, want)
        if 18 <= n <= 22: assert it.get("p") == "p1", (number, n)
        if 23 <= n <= 27: assert it.get("p") == "p2", (number, n)
        if 28 <= n <= 32: assert it.get("p") == "p3", (number, n)
        q = {"n": n, "t": t, "q": it["q"]}
        if it.get("ctx"): q["ctx"] = it["ctx"]
        if it.get("p"): q["p"] = it["p"]; assert it["p"] in passages, (number, n)
        if t == "mc":
            rest = [1, 2, 3]; rnd.shuffle(rest); rest.insert(target[n - 1], 0); order = rest
            q["o"] = [it["o"][j] for j in order]; q["pt"] = pts(n)
            key[str(n)] = {"t": "mc", "a": L4[order.index(0)], "pts": pts(n), "s": it["s"]}
            total += pts(n)
        elif t == "match":
            opts = it["right"] + it["extra"]; order = list(range(6)); rnd.shuffle(order)
            q["items"] = it["items"]; q["o"] = [opts[j] for j in order]; q["pt"] = pts(n)
            key[str(n)] = {"t": "match", "a": {str(k + 1): L6[order.index(k)] for k in range(4)}, "pts": pts(n), "s": it["s"]}
            total += pts(n)
        elif t == "open":
            pa, pb = (1.2, 1.3) if n == 40 else (0.8, 0.9)
            q["pa"], q["pb"], q["pts"] = it["pa"], it["pb"], [pa, pb]
            key[str(n)] = {"t": "open", "pa": pa, "pb": pb, "ka": it["ka"], "kb": it["kb"], "acca": it["acca"], "accb": it["accb"], "s": it["s"]}
            total += pa + pb
        else:
            key["45"] = {"t": "essay", "pts": 24}; total += 24
        qs.append(q)
    assert abs(total - 100) < 1e-6, (number, total)
    return {"number": number, "title": title, "minutes": 180, "passages": passages, "questions": qs, "key": key}
