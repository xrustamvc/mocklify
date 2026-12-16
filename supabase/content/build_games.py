"""O'yinlar uchun savol banki: har daraja uchun so'zlar, gaplar va paraphrase savollari.
  python3 build_games.py > games_bank.json"""
import json
import build_daily as B
from games_paraphrase import PARA

def bank():
    out = {}
    for code, course in B.LEVELS:
        words, sents = [], []
        seen_w, seen_s = set(), set()
        for unit in course:
            for lesson in unit["lessons"]:
                for w in lesson["words"]:
                    if w[1].startswith("(") or w[0].lower() in seen_w: continue
                    seen_w.add(w[0].lower()); words.append({"en": w[0], "k": B.wk(w), "a": B.audio(w[0])})
                for s in lesson["sents"]:
                    t = B.tokens(s[0])
                    if s[0] in seen_s or not 3 <= len(t) <= 10: continue
                    seen_s.add(s[0]); sents.append({"en": s[0], "k": B.sk(s), "a": B.audio(s[0]), "w": t})
        para = [{"s": p[0], "o": [p[1], p[2], p[3]]} for p in PARA[code]]
        out[code] = {"words": words, "sents": sents, "para": para}
    return out

if __name__ == "__main__":
    print(json.dumps(bank(), ensure_ascii=False, separators=(",", ":")))
