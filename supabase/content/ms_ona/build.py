"""python3 build.py  →  ../ms_ona_mocks.json (import_mso_mock uchun) va tekshiruv."""
import json, importlib, collections
out = []
for i in range(1, 11):
    m = importlib.import_module(f"m{i:02d}").MOCK
    keys = collections.Counter(v["a"] for v in m["key"].values() if v["t"] == "mc")
    words = {k: len(p["text"].split()) for k, p in m["passages"].items()}
    print(m["number"], m["title"], "mc javoblar:", dict(sorted(keys.items())), "matn so'zlari:", words)
    out.append(m)
json.dump(out, open("../ms_ona_mocks.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("ok", len(out))
