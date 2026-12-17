"""SAT testlarini tekshiradi va sat_import.json ga yozadi.  python3 build_sat.py [n ...]"""
import json, random, importlib, os, sys, re, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
L = "ABCD"
def rw_item(t, key, i):
    d, passage, q, opts, a, e = t
    assert len(opts) == 4 and a in L, (key, i)
    assert len(set(opts)) == 4, (key, i, "dup options")
    rnd = random.Random(hashlib.md5(f"{key}{i}".encode()).hexdigest())
    order = list(range(4)); rnd.shuffle(order)
    new = [opts[j] for j in order]; ans = L[order.index(L.index(a))]
    content = {"kind": "mcq", "domain": d, "passage": passage, "question": q, "options": new}
    return {"type": "multiple_choice", "prompt": q, "content": content, "answer": {"value": ans}, "expl": e}
def math_item(t, key, i):
    d, q, opts, a, e = t
    if opts is None:
        assert isinstance(a, list) and a, (key, i)
        for v in a: assert re.fullmatch(r"-?(\d+(\.\d+)?|\.\d+)(/\d+)?", v), (key, i, v)
        return {"type": "numeric", "prompt": q, "content": {"kind": "spr", "domain": d, "question": q}, "answer": {"accepted": a}, "expl": e}
    assert len(opts) == 4 and a in L and len(set(opts)) == 4, (key, i)
    return {"type": "multiple_choice", "prompt": q, "content": {"kind": "mcq", "domain": d, "question": q, "options": opts}, "answer": {"value": a}, "expl": e}
def build(n):
    out = []
    try: rw = importlib.import_module(f"rw{n:02d}")
    except ModuleNotFoundError: rw = None
    try: mt = importlib.import_module(f"math{n:02d}")
    except ModuleNotFoundError: mt = None
    if rw:
        mods = []
        for sort, name in ((1, "M1"), (2, "M2E"), (3, "M2H")):
            items = getattr(rw, name); assert len(items) == 27, (n, name, len(items))
            built = []
            for i, t in enumerate(items):
                it = rw_item(t, f"rw{n}{name}", i)
                tb = rw.TABLES.get((name, i))
                if "[TABLE]" in t[1]:
                    assert tb, (n, name, i, "no table")
                    it["content"]["passage"] = t[1].replace("\n[TABLE]", "").replace("[TABLE]", "")
                    it["content"]["table"] = tb
                built.append(it)
            mods.append({"sort": sort, "title": "Module 1" if sort == 1 else "Module 2", "time": 32, "items": built})
        out.append({"section": "rw", "n": n, "title": f"Practice Test {n}", "duration": 64, "modules": mods})
    if mt:
        mods = []
        for sort, name in ((1, "M1"), (2, "M2E"), (3, "M2H")):
            items = getattr(mt, name); assert len(items) == 22, (n, name, len(items))
            mods.append({"sort": sort, "title": "Module 1" if sort == 1 else "Module 2", "time": 35,
                         "items": [math_item(t, f"m{n}{name}", i) for i, t in enumerate(items)]})
        out.append({"section": "math", "n": n, "title": f"Practice Test {n}", "duration": 70, "modules": mods})
    return out
if __name__ == "__main__":
    nums = [int(x) for x in sys.argv[1:]] or [int(f[2:4]) for f in sorted(os.listdir(HERE)) if re.fullmatch(r"rw\d\d\.py", f)]
    tests = [t for n in nums for t in build(n)]
    from collections import Counter
    c = Counter(it["answer"].get("value") for t in tests for m in t["modules"] for it in m["items"] if "value" in it["answer"])
    print(len(tests), "tests;", dict(c))
    json.dump(tests, open(os.path.join(HERE, "..", "sat_import.json"), "w"), ensure_ascii=False, separators=(",", ":"))
