"""IELTS Full Mock: python3 build.py json > ../ielts_mocks.json  (import_ielts_mock uchun massiv)
                  python3 build.py check            (savollar soni va javoblar matnda borligini tekshiradi)"""
import importlib, json, re, sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from kit import build

def mocks():
    out = []
    for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "m[0-9][0-9].py"))):
        out.append(importlib.import_module(os.path.basename(f)[:-3]).MOCK)
    return out

def check(m):
    b = build(m); warn = []
    script = {p["part"]: " ".join(t for _, t in p["lines"]).lower() for p in m["listening"]["parts"]}
    for it in b["listening"]["items"]:
        if it["type"] == "fill_blank":
            part = it["content"]["group"]["part"]
            if not any(re.sub(r"[^a-z0-9 ]", "", a.lower()) in re.sub(r"[^a-z0-9 ]", "", script[part]) for a in it["answer"]["accepted"]):
                warn.append(f"L{it['content']['number']} answer {it['answer']['accepted']} not in script")
    text = {i: " ".join(p["text"] for p in P["paragraphs"]).lower() for i, P in enumerate(b["reading"]["passages"])}
    for i, P in enumerate(b["reading"]["passages"]):
        for it in P["items"]:
            if it["type"] == "fill_blank" and not any(a.lower() in text[i] for a in it["answer"]["accepted"]):
                warn.append(f"R{it['content']['number']} answer {it['answer']['accepted']} not in passage")
    words = [len(" ".join(p["text"] for p in P["paragraphs"]).split()) for P in b["reading"]["passages"]]
    lw = [len(" ".join(t for _, t in p["lines"]).split()) for p in m["listening"]["parts"]]
    print(f"mock {m['n']}: reading words {words}, listening words {lw}", *warn, sep="\n  ")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "json":
        only = {int(x) for x in sys.argv[2:]}
        print(json.dumps([build(m) for m in mocks() if not only or m["n"] in only], ensure_ascii=False, separators=(",", ":")))
    else:
        for m in mocks(): check(m)
