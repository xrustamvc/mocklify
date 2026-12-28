import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib import import_module
from collections import Counter
mocks = [import_module(f"b{i}").MOCK for i in range(1, 11)]
for m in mocks:
    c = Counter(m["key"][str(n)]["a"] for n in range(1, 33))
    print(m["number"], m["title"], dict(sorted(c.items())))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ms_bio_mocks.json")
json.dump(mocks, open(out, "w"), ensure_ascii=False)
print("ok", os.path.getsize(out))
