# Milliy sertifikat · Matematika Full Mock'lari: mockNN.py fayllarini tekshiradi va
# supabase/content/msmock_import.json va msmock_import.sql ga yozadi (import_msm_mock(p) shu formatni oladi).
# Ishga tushirish: python3 -I supabase/content/msmock/build_msmock.py
import importlib.util, json, math, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PUB = ROOT / "apps/web/public/msmock"
OUT = HERE.parent / "msmock_import.json"
SQL = HERE.parent / "msmock_import.sql"
SAFE = {"sqrt": math.sqrt, "pi": math.pi, "ln": math.log, "log": math.log, "__builtins__": {}}

def load(p):
    spec = importlib.util.spec_from_file_location(p.stem, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def check_text(s, where):
    assert isinstance(s, str) and s.strip(), f"{where}: bo'sh matn"
    assert s.replace(r"\$", "").count("$") % 2 == 0, f"{where}: $ juft emas"
    assert not re.search(r"[\u0400-\u04FF]", s), f"{where}: kirill harfi"
    assert s.count("<b>") == s.count("</b>"), f"{where}: <b> yopilmagan"

def img(n, name, where):
    if not name: return None
    assert (PUB / str(n) / name).is_file(), f"{where}: rasm yo'q {name}"
    return f"/msmock/{n}/{name}"

def value(expr, where):
    assert re.fullmatch(r"[0-9a-z+\-*/(). ]+", expr), f"{where}: ifoda {expr}"
    v = float(eval(expr, SAFE, {}))
    assert math.isfinite(v), where
    return v

def build(m):
    meta = m.META; n = meta["n"]; items = []; q = 0
    for i, (text, opts, ans, pic) in enumerate(m.CLOSED, 1):
        q += 1; w = f"mock{n} #{q}"; check_text(text, w)
        assert len(opts) == 4 and ans in "ABCD" and len(ans) == 1, w
        for o in opts: check_text(o, w)
        items.append({"type": "multiple_choice", "prompt": text, "points": 1,
                      "content": {"kind": "mcq", "n": q, "question": text, "options": opts, "image": img(n, pic, w)},
                      "answer": {"value": ans}})
    mt = m.MATCH; check_text(mt["stem"], f"mock{n} match")
    assert len(mt["options"]) == 6
    for o in mt["options"]: check_text(o, f"mock{n} match")
    for text, ans in mt["items"]:
        q += 1; w = f"mock{n} #{q}"; check_text(text, w); assert ans in "ABCDEF" and len(ans) == 1, w
        items.append({"type": "matching", "prompt": text, "points": 1,
                      "content": {"kind": "match", "n": q, "stem": mt["stem"], "question": text, "options": mt["options"]},
                      "answer": {"value": ans}})
    for text, parts, answers, pic in m.OPEN:
        q += 1; w = f"mock{n} #{q}"; check_text(text, w)
        assert len(parts) == 2 and len(answers) == 2, w
        for p in parts: check_text(p, w)
        items.append({"type": "numeric", "prompt": text, "points": 2,
                      "content": {"kind": "open", "n": q, "question": text, "parts": parts, "image": img(n, pic, w)},
                      "answer": {"parts": [{"v": value(e, w), "tex": t} for e, t in answers]}})
    assert q == 45, f"mock{n}: {q} ta savol (45 kerak)"
    return {"n": n, "title": meta["title"], "duration": meta["duration"], "source": meta["source"], "date": meta["date"], "items": items}

def main():
    mocks = [build(load(p)) for p in sorted(HERE.glob("mock[0-9]*.py"), key=lambda p: int(re.sub(r"\D", "", p.stem)))]
    OUT.write_text(json.dumps(mocks, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    SQL.write_text("-- build_msmock.py yozgan. 20261217000600_msmath_mock.sql migratsiyasidan keyin ishga tushiriladi.\n"
                   + "".join("select public.import_msm_mock($j$" + json.dumps(m, ensure_ascii=False) + "$j$::jsonb);\n" for m in mocks), encoding="utf-8")
    for x in mocks:
        print(f"mock {x['n']}: {len(x['items'])} savol, max ball {sum(i['points'] for i in x['items'])}")
    print("->", OUT.relative_to(ROOT), "va", SQL.relative_to(ROOT))

if __name__ == "__main__":
    sys.exit(main())
