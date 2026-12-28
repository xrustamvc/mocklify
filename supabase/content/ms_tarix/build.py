import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from importlib import import_module
mocks = [import_module(f"t{i}").MOCK for i in range(1, 11)]
from collections import Counter
for m in mocks:
    c = Counter(m["key"][str(n)]["a"] for n in range(1, 33))
    print(m["number"], m["title"], dict(sorted(c.items())), round(sum(v["pts"] if v["t"]=="mc" else v["pa"]+v["pb"] for v in m["key"].values()),2))
out = os.path.join(os.path.dirname(__file__), "..", "ms_tarix_mocks.json")
json.dump(mocks, open(out, "w"), ensure_ascii=False)
print("ok", os.path.getsize(out))
