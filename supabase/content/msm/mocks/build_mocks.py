"""Milliy sertifikat · Matematika mocklarini tekshirib, import JSON yasaydi.

Har bir mock (mockNN.py) da M = {"n", "title", "items": [...]} bor:
  {"t": "mc", "q", "o": [4 ta], "a": "A".."D", "s": yechim, "c": tekshiruv}
  {"t": "match", "stem", "o": [6 ta], "qs": [{"q", "a": "A".."F", "s", "c"} x3]}   -> 3 ta topshiriq
  {"t": "open", "q", "pa": (savol, javob_latex, qiymat), "pb": (...), "s", "c"}
"c" — mustaqil hisoblaydigan Python ifoda, aynan True chiqishi shart.
Tuzilma: 1–32 mc, 33–35 match, 36–45 open (jami 45).
"""
import glob, importlib, itertools, json, math, os, random, re, sys
from fractions import Fraction as F
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "..", "..", "msm_mocks_import.json")

x, y, z, t, a, b, k, n = sp.symbols("x y z t a b k n", real=True)
def close(u, v, eps=1e-9): return abs(complex(sp.N(u, 30)) - complex(sp.N(v, 30))) < eps * max(1, abs(complex(sp.N(v, 30))))
def isint(v): return close(v, round(float(sp.N(v))))
def roots_in(expr, lo, hi, var=None, steps=40000):
    """[lo; hi] dagi barcha haqiqiy ildizlar (sonli: ishora almashishi va |f| minimumlari, keyin aniqlashtirish)."""
    import mpmath
    var = var or x
    f = sp.lambdify(var, expr, "mpmath")
    df = sp.lambdify(var, sp.diff(expr, var), "mpmath")
    lo_, hi_ = float(sp.N(lo)), float(sp.N(hi))
    h = (hi_ - lo_) / steps
    xs = [lo_ + i * h for i in range(steps + 1)]
    def fv(u):
        try:
            v = f(u); return float(mpmath.re(v)) if abs(mpmath.im(v)) < 1e-12 else None
        except Exception:
            return None
    ys = [fv(u) for u in xs]
    cand = []
    for i in range(steps):
        y0, y1 = ys[i], ys[i + 1]
        if y0 is None or y1 is None: continue
        if abs(y0) < 1e-12: cand.append(xs[i])
        elif y0 * y1 < 0: cand.append((xs[i] + xs[i + 1]) / 2)
        if 0 < i and ys[i - 1] is not None and abs(y0) <= abs(ys[i - 1]) and abs(y0) <= abs(y1) and abs(y0) < 1e-3: cand.append(("t", xs[i]))
    if ys[-1] is not None and abs(ys[-1]) < 1e-12: cand.append(xs[-1])
    out = []
    for c in cand:
        try:
            if isinstance(c, tuple):
                r = float(mpmath.findroot(df, mpmath.mpf(c[1])))
            else:
                r = float(mpmath.findroot(f, mpmath.mpf(c)))
        except Exception:
            continue
        if lo_ - 1e-9 <= r <= hi_ + 1e-9 and fv(r) is not None and abs(fv(r)) < 1e-9 and all(abs(r - q) > 1e-7 for q in out):
            out.append(min(max(r, lo_), hi_))
    return sorted(out)
def ineq(e, var=None): return sp.solve_univariate_inequality(e, var or x, relational=False)
def ints_in(S, lo=-1000, hi=1000): return [i for i in range(lo, hi + 1) if S.contains(i) == True]

ENV = dict(sp=sp, F=F, math=math, it=itertools, x=x, y=y, z=z, t=t, a=a, b=b, k=k, n=n,
           sqrt=sp.sqrt, R=sp.Rational, pi=sp.pi, sin=sp.sin, cos=sp.cos, tan=sp.tan, cot=sp.cot,
           asin=sp.asin, acos=sp.acos, atan=sp.atan, log=sp.log, ln=sp.log, exp=sp.exp, E=sp.E,
           simplify=sp.simplify, expand=sp.expand, factor=sp.factor, solve=sp.solve, diff=sp.diff,
           integrate=sp.integrate, limit=sp.limit, oo=sp.oo, Abs=sp.Abs, nsimplify=sp.nsimplify,
           binomial=sp.binomial, factorial=sp.factorial, isprime=sp.isprime, divisors=sp.divisors,
           gcd=math.gcd, close=close, isint=isint, roots_in=roots_in, ineq=ineq, ints_in=ints_in,
           Interval=sp.Interval, Union=sp.Union, FiniteSet=sp.FiniteSet, N=sp.N, deg=sp.pi / 180,
           Point=sp.Point, Triangle=sp.Triangle, Polygon=sp.Polygon, Line=sp.Line, Circle=sp.Circle, Matrix=sp.Matrix)

CYR = re.compile("[\u0400-\u04FF]")
def chk_text(s, where):
    assert isinstance(s, str) and s.strip(), (where, "bo'sh matn")
    assert s.count("$") % 2 == 0, (where, "$ juft emas", s)
    assert not CYR.search(s), (where, "kirill harfi", s)

def ev(expr, where):
    try:
        r = eval(expr, dict(ENV))
    except Exception as e:
        raise AssertionError((where, "tekshiruv xato berdi", expr, repr(e)))
    assert r is True or r == sp.true, (where, "tekshiruv True emas", expr, r)

def build(M):
    n = M["n"]; items = M["items"]
    kinds = [i["t"] for i in items]
    exp_kinds = ["mc"] * 32 + ["match"] + ["open"] * 10
    assert kinds == exp_kinds, (n, "tuzilma noto'g'ri", kinds.count("mc"), kinds.count("match"), kinds.count("open"))
    qs, key, num = [], {}, 0
    seen = set()
    for it in items:
        if it["t"] == "mc":
            num += 1; w = f"mock{n} #{num}"
            o = it["o"]; assert len(o) == 4 and len(set(o)) == 4, (w, "variantlar", o)
            assert it["a"] in "ABCD", w
            for s in [it["q"], it["s"], *o]: chk_text(s, w)
            assert it["q"] not in seen, (w, "takror savol"); seen.add(it["q"])
            ev(it["c"], w)
            # Javob harfi oldindan bilinmasligi uchun variantlar barqaror (seed'li) aralashtiriladi
            perm = list(range(4)); random.Random(f"msm-{n}-{num}").shuffle(perm)
            o = [it["o"][p] for p in perm]; ans = "ABCD"[perm.index("ABCD".index(it["a"]))]
            qs.append({"n": num, "t": "mc", "q": it["q"], "o": o, **({"fig": it["fig"]} if it.get("fig") else {})})
            key[str(num)] = {"a": ans, "s": it["s"]}
        elif it["t"] == "match":
            o = it["o"]; assert len(o) == 6 and len(set(o)) == 6, (n, "match variantlar")
            chk_text(it["stem"], f"mock{n} match")
            mperm = list(range(6)); random.Random(f"msm-{n}-match").shuffle(mperm)
            o = [it["o"][p] for p in mperm]
            remap = lambda L: "ABCDEF"[mperm.index("ABCDEF".index(L))]
            for sq in it["qs"]:
                num += 1; w = f"mock{n} #{num}"
                assert sq["a"] in "ABCDEF", w
                for s in [sq["q"], sq["s"]]: chk_text(s, w)
                ev(sq["c"], w)
                qs.append({"n": num, "t": "match", "stem": it["stem"], "q": sq["q"], "o": o, **({"fig": it["fig"]} if it.get("fig") else {})})
                key[str(num)] = {"a": remap(sq["a"]), "s": sq["s"]}
            assert len({sq["a"] for sq in it["qs"]}) == 3, (n, "match javoblari takrorlanmasin")
        else:
            num += 1; w = f"mock{n} #{num}"
            chk_text(it["q"], w); chk_text(it["s"], w)
            parts = {}
            for p in ("pa", "pb"):
                pq, pt, pv = it[p]
                chk_text(pq, w); chk_text(pt, w)
                v = sp.N(eval(pv, dict(ENV)), 30)
                assert v.is_real, (w, p, "qiymat haqiqiy emas")
                parts[p] = {"t": pt, "v": float(v)}
            ev(it["c"], w)
            qs.append({"n": num, "t": "open", "q": it["q"], "pa": it["pa"][0], "pb": it["pb"][0], **({"fig": it["fig"]} if it.get("fig") else {})})
            key[str(num)] = {"pa": parts["pa"], "pb": parts["pb"], "s": it["s"]}
    assert num == 45
    for q in qs:
        if "fig" in q: assert q["fig"].startswith("<svg") and "<script" not in q["fig"] and len(q["fig"]) < 60000, (n, q["n"], "chizma")
    return {"number": n, "title": M["title"], "minutes": 150, "questions": qs, "key": key, "active": M.get("active", True), "sort": M.get("sort")}

def main():
    out = []
    for p in sorted(glob.glob(os.path.join(HERE, "mock[0-9][0-9].py"))):
        mod = importlib.import_module(os.path.basename(p)[:-3])
        out.append(build(mod.M)); print(f"mock {mod.M['n']}: 45 topshiriq tekshirildi")
    json.dump(out, open(OUT, "w"), ensure_ascii=False)
    print(f"Jami {len(out)} mock -> {os.path.relpath(OUT)}")

if __name__ == "__main__":
    main()
