"""Mashqlar generatori uchun yordamchilar.
Har bir mavzuga qo'shimcha mashqlar shablonlardan tasodifiy (lekin kod bo'yicha qat'iy seed bilan) yasaladi.
To'g'ri javob har doim kod bilan hisoblanadi (sympy / Fraction), noto'g'ri variantlar — odatiy xatolardan.
"""
import math, random, re
from fractions import Fraction as F
import sympy as sp

x, y, a = sp.symbols("x y a")
L = "ABCD"


def tex(v):
    """Qiymatni $...$ ichidagi LaTeX ga aylantiradi. Satr bo'lsa o'zgartirmaydi."""
    if isinstance(v, str):
        return v if v.startswith("$") or not any(c in v for c in "\\^_{") else f"${v}$"
    if isinstance(v, F):
        v = sp.Rational(v.numerator, v.denominator)
    v = sp.nsimplify(v) if isinstance(v, float) else sp.sympify(v)
    s = sp.latex(v).replace("\\frac", "\\dfrac")
    s = re.sub(r"\\log\{\\left\((.*?)\\right\)\}", r"\\ln \1", s)
    return f"${s}$"


def dec(v, nd=None):
    """Kasrni o'nli ko'rinishda (vergul bilan) yozadi: 3.25 -> $3{,}25$."""
    v = F(v)
    if nd is None:
        nd = 0
        while (v * 10 ** nd).denominator != 1:
            nd += 1
            if nd > 8: raise ValueError("cheksiz o'nli kasr")
    s = f"{float(v):.{nd}f}"
    return "$" + s.replace(".", "{,}") + "$"


def mixed(v):
    """Aralash son ko'rinishi: 7/3 -> $2\\dfrac{1}{3}$."""
    v = F(v); sgn = "-" if v < 0 else ""; v = abs(v)
    w, r = divmod(v.numerator, v.denominator)
    if r == 0: return f"${sgn}{w}$"
    if w == 0: return f"${sgn}\\dfrac{{{r}}}{{{v.denominator}}}$"
    return f"${sgn}{w}\\dfrac{{{r}}}{{{v.denominator}}}$"


def near(v):
    """Raqamli javobga yaqin, ishonarli noto'g'ri qiymatlar."""
    try:
        v = sp.nsimplify(v)
    except Exception:
        return []
    if not v.is_rational:
        return [-v, 2 * v, v / 2, 3 * v, v / 3, 4 * v]
    out = [v + 1, v - 1, -v, v + 2, 2 * v, v - 2, v + 3, v * 3, v + 5, v - 5, v + 10, v - 10]
    return out


def mc(R, q, ans, wrong, sol, fmt=tex):
    """Bitta mashq: (savol, [A..D], harf, yechim, "True"). wrong — noto'g'ri qiymatlar (avval ishlatiladi)."""
    A = fmt(ans)
    ws = []
    nonneg = not isinstance(ans, str) and sp.sympify(ans).is_number and sp.sympify(ans) >= 0 and any(k in q for k in ("qoldiq", "raqam", "nechta", "necha", "soni", "yuz", "uzunlig", "masofa"))
    for w in list(wrong) + (near(ans) if not isinstance(ans, str) else []):
        if nonneg and not isinstance(w, str) and sp.sympify(w).is_number and sp.sympify(w) < 0:
            continue
        try:
            t = fmt(w)
        except Exception:
            continue
        if t != A and t not in ws:
            ws.append(t)
        if len(ws) == 3:
            break
    assert len(ws) == 3, ("variant yetmadi", q, A, ws)
    opts = [A] + ws
    R.shuffle(opts)
    return (q, opts, L[opts.index(A)], sol, "True")


def many(R, n, templates, avoid=()):
    """templates ro'yxatidan navbatma-navbat n ta takrorlanmas mashq yasaydi."""
    out, seen, tries = [], set(avoid), 0
    while len(out) < n:
        tries += 1
        assert tries < n * 60, ("shablonlar yetarli takrorlanmas savol bermadi", templates[0].__name__)
        it = templates[tries % len(templates)](R)
        if it is None:
            continue
        key = it[0] + "|" + "|".join(sorted(it[1]))
        if key in seen:
            continue
        seen.add(key)
        out.append(it)
    return out


def ri(R, lo, hi, no=()):
    while True:
        v = R.randint(lo, hi)
        if v not in no:
            return v


def poly(e):
    return sp.latex(sp.expand(e))


def lx(e):
    return sp.latex(e).replace("\\frac", "\\dfrac")
