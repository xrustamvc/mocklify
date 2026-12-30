"""Milliy sertifikat · Fizika mocklari uchun yordamchilar (rasmiy test varianti tafsiloti bo'yicha).
1–10 mexanika, 11–15 molekulyar fizika va termodinamika, 16–25 elektr va magnetizm, 26–28 optika va nisbiylik,
29–31 kvant, atom va yadro fizikasi, 32 hayotiy-amaliy topshiriq (Y-1, 4 variant); 33–35 bo'limlararo moslashtirish (Y-2, umumiy 6 javob);
36–38 mexanika, 39–40 molekulyar fizika, 41–42 elektr, 43–44 optika, 45 kvant fizikasi (O, a/b).
150 daqiqa. Haqiqiy imtihon Rash modeli bilan baholanadi; bu yerda test 2 ball, ochiq band 1,5 ball, jami 100.
To'g'ri javob birinchi yoziladi; builder aralashtiradi. Hisoblarda g = 10 m/s²."""
import random

L4, L6 = "ABCD", "ABCDEF"
SECTIONS = [(1, 10, "mech"), (11, 15, "mol"), (16, 25, "el"), (26, 28, "opt"), (29, 31, "qua"), (32, 32, "life")]

def mc(q, opts, sol=""):
    assert len(opts) == 4 and len(set(opts)) == 4, (q, opts)
    return {"t": "mc", "q": q, "o": opts, "s": sol}

def grp(stem, opts, items):
    """33–35: umumiy 6 ta javob, uchta savol. items = [(savol, to'g'ri javob indeksi, izoh), ...]"""
    assert len(opts) == 6 and len(set(opts)) == 6 and len(items) == 3
    assert len({ci for _, ci, _ in items}) == 3
    return {"t": "grp", "stem": stem, "o": opts, "items": items}

def _acc(v, unit, extra=()):
    v = str(v)
    alts = {v, v.replace(",", "."), v.replace(".", ",")}
    out = set()
    for a in alts:
        out.add(a)
        if unit:
            out.add(f"{a} {unit}"); out.add(f"{a}{unit}")
    out.update(extra)
    return sorted(out)

def num(v, unit="", extra=()):
    """Son javob: (ko'rinadigan javob, qabul qilinadigan variantlar)."""
    v = str(v)
    return (f"{v} {unit}".strip(), _acc(v, unit, extra))

def op(q, pa, a, pb, b, sol=""):
    """a, b — num(...) yoki (matn, [variantlar])."""
    return {"t": "open", "q": q, "pa": pa, "pb": pb, "ka": a[0], "kb": b[0], "acca": list(a[1]), "accb": list(b[1]), "s": sol}

def build(number, title, items):
    rnd = random.Random(f"msf-{number}")
    target = list(range(4)) * 8; rnd.shuffle(target)
    qs, key, total, n = [], {}, 0.0, 0
    for it in items:
        if it["t"] == "grp":
            order = list(range(6)); rnd.shuffle(order)
            opts = [it["o"][j] for j in order]
            for q, ci, sol in it["items"]:
                n += 1; assert n in (33, 34, 35), (number, n)
                qs.append({"n": n, "t": "mc", "q": q, "ctx": it["stem"], "o": opts, "pt": 2})
                key[str(n)] = {"t": "mc", "a": L6[order.index(ci)], "pts": 2, "s": sol}; total += 2
            continue
        n += 1
        if it["t"] == "mc":
            assert n <= 32, (number, n)
            rest = [1, 2, 3]; rnd.shuffle(rest); rest.insert(target[n - 1], 0)
            qs.append({"n": n, "t": "mc", "q": it["q"], "o": [it["o"][j] for j in rest], "pt": 2})
            key[str(n)] = {"t": "mc", "a": L4[rest.index(0)], "pts": 2, "s": it["s"]}; total += 2
        else:
            assert 36 <= n <= 45, (number, n)
            qs.append({"n": n, "t": "open", "q": it["q"], "pa": it["pa"], "pb": it["pb"], "pts": [1.5, 1.5]})
            key[str(n)] = {"t": "open", "pa": 1.5, "pb": 1.5, "ka": it["ka"], "kb": it["kb"], "acca": it["acca"], "accb": it["accb"], "s": it["s"]}
            total += 3
    assert n == 45, (number, n)
    assert abs(total - 100) < 1e-6, (number, total)
    return {"number": number, "subject": "fizika", "title": title, "minutes": 150, "passages": {}, "questions": qs, "key": key}

SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")

def sci(m, e, unit=""):
    """m·10^e ko'rinishidagi javob (masalan sci('5', 14, 'Gs'))."""
    m = str(m); e = int(e)
    shown = f"{m}·10{str(e).translate(SUP)}"
    forms = set()
    for mm in {m, m.replace(",", "."), m.replace(".", ",")}:
        for f in (f"{mm}·10^{e}", f"{mm}*10^{e}", f"{mm}x10^{e}", f"{mm}×10^{e}", f"{mm}e{e}", f"{mm}·10{str(e).translate(SUP)}", f"{mm}*10{str(e).translate(SUP)}", f"{mm} 10^{e}"):
            forms.add(f)
            if unit: forms.add(f"{f} {unit}"); forms.add(f"{f}{unit}")
    return (f"{shown} {unit}".strip(), sorted(forms))
