"""SAT Daily savollar bazasini tekshiradi va sat_daily_import.json ga yozadi.
Fayllar: daily_rw1.py .. daily_rw3.py, daily_math1.py .. daily_math3.py
Har faylda D (qiyinlik 1-3), ITEMS ro'yxati va ixtiyoriy TABLES {indeks: jadval}.
R&W: (domen, matn, savol, [A-D], to'g'ri harf, izoh)   — variantlar aralashtiriladi
Math: (domen, savol, variantlar yoki None, harf yoki qabul qilinadigan qiymatlar, izoh)
Ishlatish: python3 build_daily.py"""
import json, random, importlib, os, sys, re, hashlib, glob
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
L = "ABCD"
RW_DOMS = {"Craft and Structure", "Information and Ideas", "Standard English Conventions", "Expression of Ideas"}
MATH_DOMS = {"Algebra", "Advanced Math", "Problem-Solving and Data Analysis", "Geometry and Trigonometry"}
SPR = re.compile(r"-?(\d+(\.\d+)?|\.\d+)(/\d+)?")

out, seen_q, stats = [], set(), Counter()
for path in sorted(glob.glob(os.path.join(HERE, "daily_*.py"))):
    name = os.path.basename(path)[:-3]
    mod = importlib.import_module(name)
    sec = "rw" if name.startswith("daily_rw") else "math"
    assert mod.D in (1, 2, 3), name
    tables = getattr(mod, "TABLES", {})
    for i, t in enumerate(mod.ITEMS):
        key = f"{name}-{i}"
        if sec == "rw":
            d, passage, q, opts, a, e = t
            assert d in RW_DOMS, (key, d)
            assert len(opts) == 4 and len(set(opts)) == 4 and a in L, (key, "options")
            rnd = random.Random(hashlib.md5(key.encode()).hexdigest())
            order = list(range(4)); rnd.shuffle(order)
            opts2 = [opts[j] for j in order]; ans = {"value": L[order.index(L.index(a))]}
            tb = None
            if "[TABLE]" in passage:
                tb = tables.get(i); assert tb, (key, "no table")
                passage = passage.replace("\n[TABLE]", "").replace("[TABLE]", "")
            row = {"passage": passage, "question": q, "options": opts2, "tbl": tb}
            sig = passage + q
        else:
            d, q, opts, a, e = t
            assert d in MATH_DOMS, (key, d)
            if opts is None:
                assert isinstance(a, list) and a, key
                for v in a: assert SPR.fullmatch(v), (key, v)
                ans = {"accepted": a}
            else:
                assert len(opts) == 4 and len(set(opts)) == 4 and a in L, (key, "options")
                ans = {"value": a}
            row = {"passage": None, "question": q, "options": opts, "tbl": None}
            sig = q
        assert sig not in seen_q, (key, "duplicate question"); seen_q.add(sig)
        assert e and len(e) > 3, (key, "no explanation")
        out.append({"code": key, "section": sec, "domain": d, "difficulty": mod.D, "answer": ans, "explanation": e, **row})
        stats[(sec, mod.D)] += 1; stats[(sec, d)] += 1

json.dump(out, open(os.path.join(HERE, "..", "sat_daily_import.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "savol")
for k in sorted(stats, key=str): print(" ", k, stats[k])
letters = Counter(x["answer"].get("value") for x in out if "value" in x["answer"])
print("javob harflari:", dict(letters))
