"""Milliy sertifikat · Matematika — "Mavzular" bo'limi kontentini tekshiradi va saytga JSON qilib yozadi.
Mavzular tartibi "Samarqand to'plam" kitobi mundarijasiga mos. Matnlar va misollar Mocklify uchun o'zimiz yozgan.

Har bir chNN.py faylida CH = {"n", "title", "groups": [(kod, nom) ...], "topics": [...]}.
Mavzu: {"code", "title", "group" (ixtiyoriy), "theory": [...], "examples": [...], "practice": [...]}
  theory bloklari: ("p", matn) | ("f", latex formula) | ("ul", [matnlar]) | ("rule", matn)
  example: (savol, [yechim qadamlari], javob)
  practice: (savol, [A, B, C, D], "B", yechim, tekshiruv)
     tekshiruv — Python ifodasi; True bo'lishi shart (to'g'ri javob kod bilan hisoblanadi).
Ishlatish: python3 build_msm.py
"""
import importlib, json, os, sys, glob, math, re, random
from fractions import Fraction as F
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "..", "..", "..", "apps", "web", "public", "msm")
L = "ABCD"
CODE = re.compile(r"^\d{1,2}(\.\d{1,2}){1,2}$")
ENV = {"F": F, "math": math, "sp": sp, "gcd": math.gcd, "lcm": math.lcm, "sqrt": math.sqrt, "isqrt": math.isqrt,
       "x": sp.Symbol("x"), "y": sp.Symbol("y"), "a": sp.Symbol("a"), "b": sp.Symbol("b"), "n": sp.Symbol("n"), "pi": math.pi,
       "isprime": sp.isprime, "Rational": sp.Rational, "simplify": sp.simplify, "expand": sp.expand, "factor": sp.factor,
       "solve": sp.solve, "S": sp.S, "nsqrt": sp.sqrt, "log": math.log, "sin": math.sin, "cos": math.cos, "tan": math.tan,
       "close": lambda u, v: abs(float(u) - float(v)) < 1e-9,
       "Interval": sp.Interval, "Union": sp.Union, "oo": sp.oo, "FiniteSet": sp.FiniteSet, "Abs": sp.Abs,
       "ineq": lambda e: sp.solve_univariate_inequality(e, sp.Symbol("x"), relational=False),
       "Eq": sp.Eq, "diff": sp.diff, "integrate": sp.integrate, "ssin": sp.sin, "scos": sp.cos, "sexp": sp.exp, "slog": sp.log, "spi": sp.pi, "nsolve_real": lambda e: sorted(r for r in sp.solve(e, sp.Symbol("x")) if r.is_real)}

def check_balanced(s, where):
    assert s.count("$") % 2 == 0, (where, "toq $ belgisi", s)
    assert not re.search(r"[\u0400-\u04FF]", s), (where, "kirill harfi aralashib qolgan", s)

index, total_items, problems = [], 0, 0
os.makedirs(OUT, exist_ok=True)
seen_codes = set()
TARGET = 20
GEN = {}
for gp in sorted(glob.glob(os.path.join(HERE, "gen[0-9][0-9].py"))):
    GEN.update(importlib.import_module(os.path.basename(gp)[:-3]).GEN)
generated = 0
for path in sorted(glob.glob(os.path.join(HERE, "ch[0-9][0-9].py"))):
    mod = importlib.import_module(os.path.basename(path)[:-3])
    ch = mod.CH
    out_topics, idx_topics = [], []
    groups = dict(ch.get("groups", []))
    for t in ch["topics"]:
        code = t["code"]; assert CODE.match(code), code
        assert code not in seen_codes, ("takror kod", code); seen_codes.add(code)
        assert code.split(".")[0] == str(ch["n"]), (code, "bob raqami mos emas")
        if t.get("group"): assert t["group"] in groups, (code, "guruh yo'q")
        theory = []
        for kind, val in t["theory"]:
            assert kind in ("p", "f", "ul", "rule"), (code, kind)
            for s in (val if kind == "ul" else [val]): check_balanced(s, code)
            theory.append({"k": kind, "v": val})
        examples = []
        for i, (q, steps, ans) in enumerate(t["examples"]):
            for s in [q, ans, *steps]: check_balanced(s, f"{code} misol {i+1}")
            assert steps and all(st.strip() for st in steps), (code, f"misol {i+1}: bo'sh yechim qadami")
            examples.append({"q": q, "steps": steps, "a": ans})
        practice = []
        for i, item in enumerate(t["practice"]):
            q, opts, letter, sol, chk = item
            where = f"{code} mashq {i+1}"
            assert len(opts) == 4 and len(set(opts)) == 4 and letter in L, (where, "variantlar")
            for s in [q, sol, *opts]: check_balanced(s, where)
            try: ok = eval(chk, dict(ENV))
            except Exception as e: raise AssertionError((where, "tekshiruv xatosi", chk, e))
            assert ok is True or ok == True, (where, "JAVOB TEKSHIRUVDAN O'TMADI", chk)
            practice.append({"q": q, "o": opts, "a": letter, "s": sol})
            problems += 1
        if code in GEN:
            from gen import many
            need = TARGET - len(practice)
            extra = many(random.Random("msm-" + code), need, GEN[code], avoid={p["q"] + "|" + "|".join(sorted(p["o"])) for p in practice})
            for i, (q, opts, letter, sol, _) in enumerate(extra):
                where = f"{code} qo'shimcha {i+1}"
                assert len(opts) == 4 and len(set(opts)) == 4 and letter in L, (where, "variantlar", opts)
                for s_ in [q, sol, *opts]: check_balanced(s_, where)
                practice.append({"q": q, "o": opts, "a": letter, "s": sol})
                generated += 1
        assert len(practice) >= 4, (code, "mashq kam")
        total_items += len(examples) + len(practice)
        out_topics.append({"code": code, "title": t["title"], "group": t.get("group"), "theory": theory, "examples": examples, "practice": practice})
        idx_topics.append({"code": code, "title": t["title"], "group": t.get("group"), "n": len(practice)})
    json.dump({"n": ch["n"], "title": ch["title"], "groups": groups, "topics": out_topics},
              open(os.path.join(OUT, f"{ch['n']:02d}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    index.append({"n": ch["n"], "title": ch["title"], "groups": groups, "topics": idx_topics})
    print(f"{ch['n']:2}-bob: {ch['title']} — {len(out_topics)} mavzu")

json.dump({"chapters": index}, open(os.path.join(OUT, "index.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(f"Jami: {sum(len(c['topics']) for c in index)} mavzu, {total_items} misol/mashq; {problems} ta qo'lda yozilgan mashq tekshirildi, {generated} ta mashq kod bilan hisoblab yasaldi")
short = [t["code"] for c in index for t in c["topics"] if t["n"] < TARGET]
print("20 tadan kam mashqli mavzular:", len(short), short[:6])
