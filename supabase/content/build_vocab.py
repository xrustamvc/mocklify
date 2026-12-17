"""Vocabulary bankini tekshiradi va vocab_import.sql ga yozadi.  python3 build_vocab.py"""
import re, json
from vocab_a import A1, A2
from vocab_b import B1, B2
from vocab_c import C1, C2
IRR = {"overcome": "overcame", "deny": "denied"}
def find_form(w, ex):
    toks = re.findall(r"[A-Za-z'-]+", ex)
    for t in toks:
        if t.lower() == w.lower(): return t
    if w in IRR and IRR[w] in ex: return IRR[w]
    stem = w.lower()
    for cut in (stem, stem[:-1] if stem[-1] in "eyt" else stem):
        for t in toks:
            if t.lower().startswith(cut) and len(t) - len(w) <= 4: return t
    return None
rows, seen, bad = [], set(), []
for lvl, txt in [("A1", A1), ("A2", A2), ("B1", B1), ("B2", B2), ("C1", C1), ("C2", C2)]:
    n = 0
    for line in txt.strip().splitlines():
        w, pos, d, ex = [x.strip() for x in line.split("|")]
        if (w, pos) in seen: bad.append(f"dup {lvl} {w} {pos}"); continue
        seen.add((w, pos))
        form = find_form(w, ex)
        if not form: bad.append(f"noform {lvl} {w}: {ex}"); continue
        n += 1; rows.append((lvl, n, w, pos, d, ex, form))
    print(lvl, n)
print("\n".join(bad))
q = lambda s: "'" + s.replace("'", "''") + "'"
with open("vocab_import.sql", "w") as f:
    f.write("insert into public.vocab_words (level, sort, word, pos, def, example, form) values\n")
    f.write(",\n".join(f"({q(l)},{n},{q(w)},{q(p)},{q(d)},{q(e)},{q(fm)})" for l, n, w, p, d, e, fm in rows))
    f.write("\non conflict (word, pos) do update set level = excluded.level, sort = excluded.sort, def = excluded.def, example = excluded.example, form = excluded.form;\n")
