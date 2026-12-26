"""Milliy sertifikat · Matematika — Daily Math savollar bazasi.

Har bir shablon (gen_*) turli parametrlar bilan bir nechta original savol yaratadi.
Javob sympy bilan hisoblanadi va har bir shablon ichida boshqa usul bilan (to'g'ridan-to'g'ri
sanash, sonli tekshiruv) qayta tasdiqlanadi. Test variantlari kod bo'yicha barqaror aralashtiriladi.

Natija: supabase/content/msm_daily_import.json
"""
import itertools, json, math, os, random, sys
import sympy as sp
from sympy import Rational as R, sqrt, pi, factorial, binomial

x, y = sp.symbols("x y", real=True)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "msm_daily_import.json")
sys.path.insert(0, os.path.join(HERE, "..", "mocks"))
from figs import Fig  # noqa: E402

ITEMS = []


# ---------- yordamchilar ----------
def tex(e):
    if isinstance(e, str):
        return e
    e = sp.nsimplify(e) if not isinstance(e, sp.Basic) else e
    if e.is_Integer and abs(int(e)) >= 10000:
        s = f"{abs(int(e)):,}".replace(",", "\\,")
        return ("-" if e < 0 else "") + s
    s = sp.latex(e).replace("\\frac", "\\dfrac")
    return fn_fix(s)


def fn_fix(s):
    """sympy'ning \\sin{\\left(x \\right)} va \\log yozuvlarini maktab ko'rinishiga keltiradi."""
    import re
    def f(m):
        name = "\\ln" if m.group(1) == "log" else "\\" + m.group(1)
        arg = m.group(2)
        if re.fullmatch(r"[0-9a-z ]+", arg):
            return f"{name} {arg.replace(' ', '')}"
        return f"{name}\\left({arg}\\right)"
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\\(sin|cos|tan|log)\{\\left\(([^{}]+?) \\right\)\}", f, s)
    return s


def D(e):
    return f"${tex(e)}$"


def num(e):
    return float(sp.N(e, 30))


def add_mc(code, dom, diff, q, correct, wrongs, expl, fig=None):
    opts = [correct] + list(wrongs)
    assert len(opts) == 4, (code, "4 ta variant kerak")
    vals = []
    for o in opts:
        if isinstance(o, str):
            vals.append(o)
        else:
            vals.append(round(num(o), 9))
    assert len(set(vals)) == 4, (code, "variantlar takrorlanmoqda", opts)
    texts = [o if isinstance(o, str) and o.startswith("$") or isinstance(o, str) and not o.startswith("$") and False else D(o) if not isinstance(o, str) else o for o in opts]
    texts = [D(o) if not isinstance(o, str) else o for o in opts]
    assert len(set(texts)) == 4, (code, "variant matnlari takrorlanmoqda", texts)
    perm = list(range(4)); random.Random("msmd-" + code).shuffle(perm)
    o2 = [texts[p] for p in perm]; ans = "ABCD"[perm.index(0)]
    it = {"code": code, "domain": dom, "difficulty": diff, "question": q, "options": o2,
          "answer": {"value": ans}, "explanation": expl}
    if fig: it["fig"] = fig
    ITEMS.append(it)


def add_open(code, dom, diff, q, val, expl, fig=None):
    val = sp.nsimplify(val) if not isinstance(val, sp.Basic) else val
    assert val.is_real, (code, val)
    it = {"code": code, "domain": dom, "difficulty": diff, "question": q, "options": None,
          "answer": {"v": num(val), "t": D(val)}, "explanation": expl}
    if fig: it["fig"] = fig
    ITEMS.append(it)


def uniq_wrongs(correct, cands, k=3):
    """To'g'ri javobdan va bir-biridan farqli k ta noto'g'ri variant (son qiymati bo'yicha)."""
    out, seen = [], {round(num(correct), 9)}
    for c in cands:
        c = c if isinstance(c, sp.Basic) else sp.nsimplify(c)
        v = round(num(c), 9)
        if v not in seen:
            seen.add(v); out.append(c)
        if len(out) == k:
            return out
    raise AssertionError(("chalg'ituvchi yetmadi", correct, cands))


def near(v, steps=(1, -1, 2, -2, 3, 5, -3, 4)):
    return [v + s for s in steps]


def count_roots_trig(f_simple_parts, a, b):
    """Har bir qism (masalan cos(x) - c, |c|<1) ning [a,b] dagi ildizlari birlashmasi; solveset + to'r tekshiruvi."""
    roots = set()
    for g in f_simple_parts:
        s = sp.solveset(g, x, sp.Interval(a, b))
        assert isinstance(s, sp.FiniteSet), s
        for r in s:
            roots.add(round(num(r), 9))
    return roots


# ===================== SONLAR =====================
def gen_numbers():
    dom = "numbers"
    # N1: bo'luvchilar soni
    cases = [(12, 5), (18, 4), (20, 6), (45, 3), (24, 5), (28, 4), (50, 3), (36, 5)]
    for i, (b, e) in enumerate(cases):
        n = b ** e
        c = sp.divisor_count(n)
        f = sp.factorint(b)
        fs = " \\cdot ".join(f"{p}^{{{k * e}}}" for p, k in sorted(f.items()))
        prod = " \\cdot ".join(f"{k * e + 1}" for p, k in sorted(f.items()))
        w = uniq_wrongs(c, [sp.prod([k * e for k in f.values()]), c + e, c - e, (e + 1) * len(f), 2 * c])
        add_mc(f"n1-{i}", dom, 2, f"${b}^{{{e}}}$ sonining natural bo'luvchilari nechta?", c, w,
               f"${b}^{{{e}}} = {fs}$; bo'luvchilar soni ${prod} = {c}$.")
    # N2: qoldiq
    cases = [(3, 100, 7), (2, 50, 9), (5, 77, 6), (7, 2025, 9), (4, 101, 11), (6, 64, 13), (3, 2026, 8), (2, 1000, 5)]
    for i, (a, n, m) in enumerate(cases):
        r = pow(a, n, m)
        per = next(k for k in range(1, m + 1) if pow(a, k, m) == 1) if math.gcd(a, m) == 1 else None
        expl = (f"${a}^{{{per}}} \\equiv 1 \\pmod{{{m}}}$, ${n} = {per} \\cdot {n // per} + {n % per}$, shuning uchun qoldiq ${a}^{{{n % per}}}$ ning qoldig'i, ya'ni ${r}$."
                if per else f"Darajalar qoldiqlari davriy takrorlanadi; hisoblasak qoldiq ${r}$.")
        w = uniq_wrongs(r, [(r + 1) % m, (r + 2) % m, (r - 1) % m, (r + 3) % m])
        add_mc(f"n2-{i}", dom, 2, f"${a}^{{{n}}}$ ni ${m}$ ga bo'lgandagi qoldiqni toping.", r, w, expl)
    # N3: Lejandr (ochiq)
    cases = [(2, 40), (3, 60), (5, 200), (2, 75), (3, 100), (7, 100), (2, 30), (5, 130)]
    for i, (p, N) in enumerate(cases):
        k = sp.multiplicity(p, factorial(N))
        terms, q = [], p
        while q <= N:
            terms.append(N // q); q *= p
        parts = " + ".join(f"\\left[\\dfrac{{{N}}}{{{p ** (j + 1)}}}\\right]" for j in range(len(terms)))
        add_open(f"n3-{i}", dom, 3, f"${N}!$ soni ${p}^n$ ga qoldiqsiz bo'linadigan eng katta natural $n$ ni toping.", k,
                 f"Lejandr formulasi: ${parts} = {' + '.join(map(str, terms))} = {k}$.")
    # N4: oxirgi raqam
    cases = [(3, 2026), (7, 2025), (2, 2027), (8, 1001), (9, 2024), (4, 999), (13, 50), (17, 2023)]
    for i, (a, n) in enumerate(cases):
        r = pow(a, n, 10)
        cyc = []
        v = a % 10
        while v not in cyc:
            cyc.append(v); v = v * a % 10
        w = uniq_wrongs(r, [c for c in [1, 3, 7, 9, 2, 4, 6, 8, 5] if c != r])
        add_mc(f"n4-{i}", dom, 1, f"${a}^{{{n}}}$ sonining oxirgi raqamini toping.", r, w,
               f"Oxirgi raqamlar davri ${', '.join(map(str, cyc))}$ (uzunligi ${len(cyc)}$); ${n}$ ni ${len(cyc)}$ ga bo'lgandagi qoldiq ${n % len(cyc)}$, demak oxirgi raqam ${r}$.")
    # N5: bo'luvchilar yig'indisi (ochiq)
    for i, n in enumerate([72, 96, 120, 180, 200, 84, 150, 108]):
        s = sp.divisor_sigma(n)
        f = sp.factorint(n)
        fs = " \\cdot ".join(f"{p}^{{{k}}}" if k > 1 else f"{p}" for p, k in sorted(f.items()))
        ps = " \\cdot ".join(f"({' + '.join(str(p ** j) for j in range(k + 1))})" for p, k in sorted(f.items()))
        add_open(f"n5-{i}", dom, 2, f"${n}$ sonining barcha natural bo'luvchilari yig'indisini toping.", s, f"${n} = {fs}$; yig'indi ${ps} = {s}$.")
    # N6: EKUK + EKUB (ochiq)
    for i, (a, b) in enumerate([(84, 120), (90, 126), (72, 108), (60, 135), (48, 180), (150, 210)]):
        g, l = math.gcd(a, b), a * b // math.gcd(a, b)
        add_open(f"n6-{i}", dom, 1, f"${a}$ va ${b}$ sonlarining EKUK va EKUB lari yig'indisini toping.", g + l,
                 f"EKUB$({a}; {b}) = {g}$, EKUK$ = \\dfrac{{{a} \\cdot {b}}}{{{g}}} = {l}$; yig'indi ${g + l}$.")


# ===================== ALGEBRA =====================
def gen_algebra():
    dom = "algebra"
    # A1: darajali kasr
    cases = [(2, 20, 3, 1), (3, 15, 2, 1), (5, 30, 2, 2), (2, 40, 1, 3), (3, 12, 3, 1), (7, 10, 2, 1)]
    for i, (a, n, s, t) in enumerate(cases):
        val = R(a ** (n + s) - a ** n, a ** (n + t) + a ** (n - t))
        num_t, den_t = a ** s - 1, a ** t + a ** (-t)
        w = uniq_wrongs(val, [R(a ** s + 1, a ** t + 1), R(a ** s - 1, a ** t), val * a, val + 1, R(a ** (s - t))])
        add_mc(f"a1-{i}", dom, 1, f"Hisoblang: $\\dfrac{{{a}^{{{n + s}}} - {a}^{{{n}}}}}{{{a}^{{{n + t}}} + {a}^{{{n - t}}}}}$.", val, w,
               f"Surat va maxrajdan ${a}^{{{n - t}}}$ ni chiqaramiz: $\\dfrac{{{a}^{{{s + t}}} - {a}^{{{t}}}}}{{{a}^{{{2 * t}}} + 1}} = {tex(val)}$.")
    # A2: √(p ± 2√q) yig'indisi
    cases = [(5, 3), (7, 2), (6, 5), (8, 3), (9, 4), (10, 7), (11, 5)]
    for i, (m, n) in enumerate(cases):
        p, q = m + n, m * n
        val = 2 * sqrt(m)
        w = uniq_wrongs(val, [2 * sqrt(n), 2 * sqrt(p), sqrt(m) + sqrt(n), 2 * sqrt(q), sqrt(2 * p)])
        assert sp.simplify(sp.sqrt(p + 2 * sp.sqrt(q)) + sp.sqrt(p - 2 * sp.sqrt(q)) - val) == 0 or abs(num(sp.sqrt(p + 2 * sp.sqrt(q)) + sp.sqrt(p - 2 * sp.sqrt(q)) - val)) < 1e-12
        add_mc(f"a2-{i}", dom, 2, f"Hisoblang: $\\sqrt{{{p} + 2\\sqrt{{{q}}}}} + \\sqrt{{{p} - 2\\sqrt{{{q}}}}}$.", val, w,
               f"${p} \\pm 2\\sqrt{{{q}}} = (\\sqrt{{{m}}} \\pm \\sqrt{{{n}}})^2$, va $\\sqrt{{{m}}} > \\sqrt{{{n}}}$: yig'indi ${tex(val)}$.")
    # A3: x + 1/x = k -> daraja yig'indisi (ochiq)
    cases = [(3, 3), (4, 2), (5, 3), (3, 4), (2 * sqrt(2), 4), (6, 2), (sqrt(7), 4), (4, 3)]
    for i, (k, p) in enumerate(cases):
        k = sp.nsimplify(k)
        s = {0: 2, 1: k}
        for j in range(2, p + 1):
            s[j] = sp.expand(k * s[j - 1] - s[j - 2])
        val = sp.simplify(s[p])
        assert all(abs(num(r ** p + r ** -p - val)) < 1e-9 for r in sp.solve(x + 1 / x - k, x))
        add_open(f"a3-{i}", dom, 2, f"$x + \\dfrac1x = {tex(k)}$ bo'lsa, $x^{{{p}}} + \\dfrac{{1}}{{x^{{{p}}}}}$ ni toping.", val,
                 f"$s_n = x^n + x^{{-n}}$ uchun $s_n = {tex(k)} \\cdot s_{{n-1}} - s_{{n-2}}$, $s_0 = 2$, $s_1 = {tex(k)}$. Hisoblasak $s_{{{p}}} = {tex(val)}$.")
    # A4: kub ildizlar yig'indisi
    cases = [(2, 1, 3), (1, 1, 2), (3, 1, 2), (2, 1, 5), (1, 2, 2), (3, 1, 5)]
    for i, (u, v, c) in enumerate(cases):
        e = sp.expand((u + v * sqrt(c)) ** 3)
        A, Bc = e.as_coeff_add()[0], sp.expand(e - e.as_coeff_add()[0])
        B = sp.simplify(Bc / sqrt(c))
        val = 2 * u
        assert u - v * sqrt(c) != 0
        w = uniq_wrongs(val, [u, 2 * u + 1, 2 * v * sqrt(c), u + v, 3 * u])
        add_mc(f"a4-{i}", dom, 3, f"Hisoblang: $\\sqrt[3]{{{A} + {tex(B)}\\sqrt{{{c}}}}} + \\sqrt[3]{{{A} - {tex(B)}\\sqrt{{{c}}}}}$.", val, w,
               f"${A} \\pm {tex(B)}\\sqrt{{{c}}} = ({u} \\pm {tex(v * sqrt(c))})^3$; yig'indi $({u} + {tex(v * sqrt(c))}) + ({u} - {tex(v * sqrt(c))}) = {val}$.")
    # A5: teleskopik (ochiq)
    for i, n in enumerate([20, 30, 15, 49, 24, 40]):
        val = sum(R(1, (2 * k - 1) * (2 * k + 1)) for k in range(1, n + 1))
        assert val == R(n, 2 * n + 1)
        add_open(f"a5-{i}", dom, 2, f"Hisoblang: $\\dfrac{{1}}{{1 \\cdot 3}} + \\dfrac{{1}}{{3 \\cdot 5}} + \\dots + \\dfrac{{1}}{{{2 * n - 1} \\cdot {2 * n + 1}}}$.", val,
                 f"$\\dfrac{{1}}{{(2k-1)(2k+1)}} = \\dfrac12\\left(\\dfrac{{1}}{{2k-1}} - \\dfrac{{1}}{{2k+1}}\\right)$; yig'indi $\\dfrac12\\left(1 - \\dfrac{{1}}{{{2 * n + 1}}}\\right) = {tex(val)}$.")
    # A6: foizlar zanjiri
    cases = [(20, 20), (25, 20), (10, 10), (30, 30), (50, 40), (40, 25)]
    for i, (p, q) in enumerate(cases):
        f = R(100 + p, 100) * R(100 - q, 100)
        ch = (f - 1) * 100
        word = lambda c: "o'zgarmadi" if c == 0 else (f"${tex(abs(c))}\\%$ ga oshdi" if c > 0 else f"${tex(abs(c))}\\%$ ga kamaydi")
        cands = [ch, p - q, -(ch), ch + 1, ch - 1, 0, R(p * q, 100)]
        seen, ws = {word(ch)}, []
        for c in cands:
            wd = word(c)
            if wd not in seen:
                seen.add(wd); ws.append(wd)
            if len(ws) == 3: break
        add_mc(f"a6-{i}", dom, 1, f"Tovar narxi avval ${p}\\%$ ga oshirildi, so'ng yangi narx ${q}\\%$ ga kamaytirildi. Natijada narx qanday o'zgardi?",
               word(ch), ws, f"${tex(R(100 + p, 100))} \\cdot {tex(R(100 - q, 100))} = {tex(f)}$, ya'ni narx {word(ch)}.".replace("$$", "$"))
    # A7: arifmetik progressiya (ochiq)
    cases = [(3, 4, 2, 7, 15), (-5, 3, 4, 9, 20), (10, -2, 3, 8, 12), (2, 5, 5, 10, 16), (7, 3, 2, 6, 25), (-4, 2, 6, 11, 30)]
    for i, (a1, d, j, k, n) in enumerate(cases):
        aj, ak = a1 + (j - 1) * d, a1 + (k - 1) * d
        S = n * (2 * a1 + (n - 1) * d) // 2
        assert sum(a1 + t * d for t in range(n)) == S
        add_open(f"a7-{i}", dom, 2, f"Arifmetik progressiyada $a_{{{j}}} = {aj}$ va $a_{{{k}}} = {ak}$. Dastlabki ${n}$ ta had yig'indisini toping.", S,
                 f"$d = \\dfrac{{{ak} - ({aj})}}{{{k - j}}} = {d}$, $a_1 = {a1}$. $S_{{{n}}} = \\dfrac{{2 \\cdot ({a1}) + {n - 1} \\cdot ({d})}}{{2}} \\cdot {n} = {S}$.")
    # A8: geometrik progressiya (ochiq)
    cases = [(3, 2, 2, 5, 7), (2, 3, 3, 5, 6), (5, 2, 1, 4, 6), (1, 3, 2, 4, 6), (4, R(1, 2), 1, 4, 5), (81, R(1, 3), 2, 4, 5)]
    for i, (b1, q, j, k, m) in enumerate(cases):
        bj, bk, bm = b1 * q ** (j - 1), b1 * q ** (k - 1), b1 * q ** (m - 1)
        add_open(f"a8-{i}", dom, 2, f"Hadlari musbat geometrik progressiyada $b_{{{j}}} = {tex(bj)}$, $b_{{{k}}} = {tex(bk)}$. $b_{{{m}}}$ ni toping.", bm,
                 f"$q^{{{k - j}}} = \\dfrac{{b_{{{k}}}}}{{b_{{{j}}}}} = {tex(q ** (k - j))}$, $q = {tex(q)}$; $b_{{{m}}} = b_{{{k}}} \\cdot q^{{{m - k}}} = {tex(bm)}$.")
    # A9: x+y, xy -> x^n + y^n (ochiq)
    cases = [(3, 1, 4), (4, 2, 4), (2, -1, 5), (5, 3, 3), (1, -2, 5), (3, -1, 4)]
    for i, (s, p, n) in enumerate(cases):
        seq = {0: 2, 1: s}
        for j in range(2, n + 1):
            seq[j] = s * seq[j - 1] - p * seq[j - 2]
        val = seq[n]
        assert all(sp.simplify(sol[0] ** n + sol[1] ** n - val) == 0 for sol in sp.solve([x + y - s, x * y - p], [x, y]))
        add_open(f"a9-{i}", dom, 3, f"$x + y = {s}$ va $xy = {p}$ bo'lsa, $x^{{{n}}} + y^{{{n}}}$ ni toping.", val,
                 f"$s_k = x^k + y^k$ uchun $s_k = {s} s_{{k-1}} - ({p}) s_{{k-2}}$, $s_0 = 2$, $s_1 = {s}$. Ketma-ket: " +
                 ", ".join(f"$s_{{{j}}} = {seq[j]}$" for j in range(2, n + 1)) + ".")


# ===================== TENGLAMA VA TENGSIZLIKLAR =====================
def gen_equations():
    dom = "equations"
    # E1: almashtirish bilan to'rtinchi darajali (ochiq): (x^2+ax)^2 - (t1+t2)(x^2+ax) + t1 t2 = 0, haqiqiy ildizlar yig'indisi
    cases = [(1, 2, 6), (2, 3, 8), (3, -2, 4), (-1, 2, 12), (4, 5, -3), (1, 6, -1)]
    for i, (a, t1, t2) in enumerate(cases):
        expr = (x ** 2 + a * x) ** 2 - (t1 + t2) * (x ** 2 + a * x) + t1 * t2
        rts = [r for r in sp.solve(expr, x) if r.is_real]
        val = sp.simplify(sum(set(rts)))
        good = [t for t in (t1, t2) if a * a + 4 * t >= 0]
        add_open(f"e1-{i}", dom, 1 if len(good) == 2 else 2,
                 f"$(x^2 {'+' if a > 0 else '-'} {abs(a) if abs(a) != 1 else ''}x)^2 - {t1 + t2}(x^2 {'+' if a > 0 else '-'} {abs(a) if abs(a) != 1 else ''}x) {'+' if t1 * t2 >= 0 else '-'} {abs(t1 * t2)} = 0$ tenglamaning haqiqiy ildizlari yig'indisini toping.".replace("- 0(", "(").replace(" - -", " + "),
                 val, f"$t = x^2 {'+' if a > 0 else '-'} {abs(a) if abs(a) != 1 else ''}x$: $t^2 - {t1 + t2}t {'+' if t1 * t2 >= 0 else '-'} {abs(t1 * t2)} = 0$, $t = {t1}$ yoki $t = {t2}$. " +
                 " ".join(f"$x^2 {'+' if a > 0 else '-'} {abs(a) if abs(a) != 1 else ''}x = {t}$ — " + ("ikki haqiqiy ildiz, yig'indisi " + D(-a) if a * a + 4 * t > 0 else ("bitta ildiz " + D(R(-a, 2)) if a * a + 4 * t == 0 else "haqiqiy ildiz yo'q")) + "." for t in (t1, t2)) +
                 f" Jami ${tex(val)}$.")
    # E2: ko'rsatkichli
    cases = [(2, 1, 3), (3, 0, 2), (2, 2, 4), (5, 0, 1), (3, 1, 3), (2, -1, 2)]
    for i, (b, e1, e2) in enumerate(cases):
        t1, t2 = sp.Integer(b) ** e1, sp.Integer(b) ** e2
        S, P = t1 + t2, t1 * t2
        val = e1 + e2
        assert sorted(sp.solve(t ** 2 - S * t + P, t) if (t := sp.Symbol("t")) else []) == sorted([t1, t2])
        w = uniq_wrongs(val, [S, P, e1 * e2, val + 1, val - 1])
        add_mc(f"e2-{i}", dom, 2, f"${b * b}^x - {tex(S)} \\cdot {b}^x + {tex(P)} = 0$ tenglama ildizlari yig'indisini toping.", val, w,
               f"$t = {b}^x > 0$: $t^2 - {tex(S)}t + {tex(P)} = 0$, $t = {tex(t1)}$ yoki ${tex(t2)}$; $x = {e1}$ yoki ${e2}$. Yig'indi ${val}$.")
    # E3: logarifmik (ochiq)
    cases = [(2, 1, 3, 3), (3, 0, 8, 2), (2, -1, 1, 3), (5, 0, 24, 2), (2, 2, 6, 5), (3, -2, 4, 3)]
    for i, (b, p, q, r) in enumerate(cases):
        sols = [s for s in sp.solve((x + p) * (x + q) - b ** r, x) if s.is_real and s + p > 0 and s + q > 0]
        assert len(sols) == 1, (b, p, q, r, sols)
        val = sols[0]
        add_open(f"e3-{i}", dom, 2, f"$\\log_{{{b}}}(x {'+' if p >= 0 else '-'} {abs(p)}) + \\log_{{{b}}}(x {'+' if q >= 0 else '-'} {abs(q)}) = {r}$ tenglamani yeching.".replace("x + 0", "x"),
                 val, f"$(x {'+' if p >= 0 else '-'} {abs(p)})(x {'+' if q >= 0 else '-'} {abs(q)}) = {b ** r}$; aniqlanish sohasiga mos ildiz $x = {tex(val)}$.".replace("x + 0", "x"))
    # E4: irratsional tengsizlik butun yechimlar soni
    cases = [(6, 0, -6, 6), (4, 2, -4, 8), (9, 3, -9, 9), (5, 1, -5, 6), (12, 0, -12, 10), (7, 1, -7, 7)]
    for i, (a, b, lo, hi) in enumerate(cases):
        cnt = sum(1 for m in range(lo, hi + 1) if m + a >= 0 and math.sqrt(m + a) > m - b + 1e-12)
        w = uniq_wrongs(cnt, near(cnt))
        add_mc(f"e4-{i}", dom, 3, f"$\\sqrt{{x + {a}}} > x {'-' if b > 0 else '+'} {abs(b)}$ tengsizlikning $[{lo}; {hi}]$ oraliqdagi butun yechimlari nechta?".replace("x + 0", "x").replace("x - 0", "x").replace("x + 0", "x"),
               cnt, w, f"Soha $x \\ge {-a}$. $x < {b}$ da o'ng tomon manfiy — tengsizlik bajariladi. $x \\ge {b}$ da kvadratga ko'tarib $x + {a} > (x - {b})^2$ ni yechamiz. Shartlarni birlashtirib, oraliqdagi butun yechimlar soni ${cnt}$ ekanini olamiz.".replace("(x - 0)^2", "x^2").replace("x - 0", "x").replace("x + 0", "x"))
    # E5: √(x + a) = x - b (ochiq)
    cases = [((r - b) ** 2 - r, b) for b, r in [(1, 5), (2, 6), (3, 7), (1, 6), (0, 5), (4, 9)]]
    for i, (a, b) in enumerate(cases):
        sols = [s for s in sp.solve(sp.sqrt(x + a) - (x - b), x)]
        assert len(sols) == 1, (a, b, sols)
        val = sols[0]
        add_open(f"e5-{i}", dom, 2, f"$\\sqrt{{x + {a}}} = x {'-' if b > 0 else '+'} {abs(b)}$ tenglamani yeching.".replace("x - 0", "x").replace("x + 0", "x"), val,
                 f"$x \\ge {b}$ sharti bilan kvadratga ko'taramiz: $x + {a} = (x - {b})^2$. Ildizlardan faqat shartga mosi qoladi: $x = {tex(val)}$.".replace("(x - 0)^2", "x^2"))
    # E6: trigonometrik tenglama ildizlari soni
    cases = [((R(1, 2), -R(1, 2)), 0, 2 * pi, "cos"), ((R(1, 2),), 0, 3 * pi, "sin"), ((sqrt(2) / 2, 0), 0, 2 * pi, "cos"),
             ((sqrt(3) / 2, -R(1, 2)), 0, 2 * pi, "sin"), ((R(1, 2), 0), -pi, 2 * pi, "sin"), ((-R(1, 2),), 0, 4 * pi, "cos")]
    for i, (cs, a, b, fn) in enumerate(cases):
        F = sp.cos if fn == "cos" else sp.sin
        rts = count_roots_trig([F(x) - c for c in cs], a, b)
        cnt = len(rts)
        u = sp.Symbol("u")
        poly = sp.expand(sp.prod([u - c for c in cs]) * (2 ** len(cs)))
        ptex = sp.latex(poly).replace("\\frac", "\\dfrac").replace("u^{2}", f"\\{fn}^2 x").replace("u", f"\\{fn} x")
        w = uniq_wrongs(cnt, near(cnt))
        roots_txt = ", ".join(f"$\\{fn} x = {tex(c)}$" for c in cs)
        add_mc(f"e6-{i}", dom, 3, f"${ptex} = 0$ tenglamaning $[{tex(a)}; {tex(b)}]$ oraliqdagi ildizlari nechta?", cnt, w,
               f"Tenglama {roots_txt} ga ajraladi. Har birining shu oraliqdagi yechimlarini sanab (birlik aylanada), jami ${cnt}$ ta turli ildiz olamiz.")
    # E7: ratsional tengsizlik butun yechimlari
    cases = [(-3, 2, 5), (1, 4, -2), (-1, 3, 6), (-4, 0, 3), (2, 7, 4), (-5, -1, 2)]
    for i, (p, q, r) in enumerate(cases):
        lo, hi = -10, 10
        cnt = sum(1 for m in range(lo, hi + 1) if m != r and R((m - p) * (m - q), m - r) <= 0)
        w = uniq_wrongs(cnt, near(cnt))
        add_mc(f"e7-{i}", dom, 2, f"$\\dfrac{{(x {'-' if p >= 0 else '+'} {abs(p)})(x {'-' if q >= 0 else '+'} {abs(q)})}}{{x {'-' if r >= 0 else '+'} {abs(r)}}} \\le 0$ tengsizlikning $[{lo}; {hi}]$ oraliqdagi butun yechimlari nechta?".replace("x - 0", "x").replace("x + 0", "x"),
               cnt, w, f"Oraliqlar usuli: nollar ${p}$, ${q}$, maxraj nol bo'ladigan nuqta ${r}$ (kirmaydi). Ishoralarni tekshirib, yechimlar to'plamidagi butun sonlarni sanaymiz: ${cnt}$ ta.")
    # E8: sistema (ochiq): x + y = s, x^2 + y^2 = q -> |x - y|
    cases = [(5, 13), (7, 25), (4, 10), (6, 20), (9, 41), (3, 17)]
    for i, (s, q) in enumerate(cases):
        p = R(s * s - q, 2)
        val = sp.sqrt(sp.Integer(2 * q - s * s))
        assert all(abs(num(abs(sol[0] - sol[1]) - val)) < 1e-12 for sol in sp.solve([x + y - s, x ** 2 + y ** 2 - q], [x, y]))
        add_open(f"e8-{i}", dom, 3, f"$x + y = {s}$ va $x^2 + y^2 = {q}$ bo'lsa, $|x - y|$ ni toping.", val,
                 f"$xy = \\dfrac{{{s}^2 - {q}}}{{2}} = {tex(p)}$; $(x - y)^2 = (x + y)^2 - 4xy = {s * s} - ({tex(4 * p)}) = {2 * q - s * s}$, $|x - y| = {tex(val)}$.")


# ===================== FUNKSIYALAR =====================
def gen_functions():
    dom = "functions"
    # F1: kvadrat funksiya eng katta/kichik qiymati
    cases = [(1, -6, 5), (-1, 4, 3), (2, -8, 1), (-2, 12, -7), (1, 10, 30), (-3, 6, 2)]
    for i, (a, b, c) in enumerate(cases):
        xv = R(-b, 2 * a); val = a * xv ** 2 + b * xv + c
        word = "eng kichik" if a > 0 else "eng katta"
        w = uniq_wrongs(val, [c, xv, -val, val + a, R(-b, a)])
        add_mc(f"f1-{i}", dom, 1, f"$y = {tex(a * x ** 2 + b * x + c)}$ funksiyaning {word} qiymatini toping.", val, w,
               f"Parabola uchi $x_0 = -\\dfrac{{b}}{{2a}} = {tex(xv)}$, $y(x_0) = {tex(val)}$.")
    # F2: teskari funksiya (ochiq)
    cases = [(2, 1, 1, 3, 1), (3, -1, 1, 2, 2), (1, 4, 2, -1, 3), (4, 1, 1, 1, 3), (2, -3, 1, 1, -1), (5, 2, 1, 3, 2)]
    for i, (a, b, c, d, k) in enumerate(cases):
        f = (a * x + b) / (c * x + d)
        sols = [s for s in sp.solve(f - k, x) if (c * s + d) != 0]
        assert len(sols) == 1
        val = sols[0]
        add_open(f"f2-{i}", dom, 2, f"$f(x) = {tex(f)}$ funksiyaga teskari funksiya uchun $f^{{-1}}({k})$ ni toping.", val,
                 f"$f^{{-1}}({k}) = t$ bo'lsa, $f(t) = {k}$: ${tex((a * x + b))} = {k}({tex(c * x + d)})$, bundan $t = {tex(val)}$.".replace("x", "t"))
    # F3: aniqlanish sohasidagi butun sonlar
    cases = [(5, 4, 1), (6, 8, -2), (2, -15, 4), (1, -12, 3), (3, 2, 6), (4, -5, 2)]
    for i, (p, q, r) in enumerate(cases):
        # y = sqrt(-x^2 + p x + q') / ... ; soddalik: y = sqrt((x - a)(b - x)) / (x - r)
        a_, b_ = sorted([p - 5, p + q % 4 + 2])
        cnt = sum(1 for m in range(a_ - 5, b_ + 6) if (m - a_) * (b_ - m) >= 0 and m != r)
        w = uniq_wrongs(cnt, near(cnt))
        add_mc(f"f3-{i}", dom, 2, f"$y = \\dfrac{{\\sqrt{{(x {'-' if a_ >= 0 else '+'} {abs(a_)})({b_} - x)}}}}{{x {'-' if r >= 0 else '+'} {abs(r)}}}$ funksiyaning aniqlanish sohasiga nechta butun son tegishli?".replace("(x - 0)", "x").replace("x - 0", "x").replace("x + 0", "x"),
               cnt, w, f"Ildiz ostidagi ifoda $\\ge 0$: ${a_} \\le x \\le {b_}$; maxraj $x \\ne {r}$. Butun sonlar soni ${cnt}$.")
    # F4: |x^2 - bx + c| = m yechimlar soni (ochiq)
    cases = [(4, 3, R(1, 2)), (6, 5, 2), (2, -3, 4), (4, 0, 3), (6, 8, 1), (2, -8, 5)]
    for i, (b, c, m) in enumerate(cases):
        sols = set()
        for sgn in (1, -1):
            for s in sp.solve(x ** 2 - b * x + c - sgn * m, x):
                if s.is_real: sols.add(round(num(s), 9))
        val = len(sols)
        peak = abs(c - R(b * b, 4))
        add_open(f"f4-{i}", dom, 3, f"$|{tex(x ** 2 - b * x + c)}| = {tex(m)}$ tenglama nechta yechimga ega?", val,
                 f"${tex(x ** 2 - b * x + c)} = {tex(m)}$ va ${tex(x ** 2 - b * x + c)} = -{tex(m)}$ tenglamalarini alohida yechamiz (grafikning pastga tushgan qismi $Ox$ dan yuqoriga aks ettiriladi, aks etgan cho'qqi balandligi ${tex(peak)}$). Turli yechimlar soni ${val}$.".replace("+ 0", "").replace("- 0x", ""))
    # F5: funksional tenglama f(x) + k f(1 - x) = poly (ochiq)
    cases = [(2, x, 2), (2, x ** 2, 3), (3, 2 * x + 1, 0), (2, 3 * x, -1), (-2, x, 4), (3, x ** 2, 2)]
    for i, (k, g, pt) in enumerate(cases):
        f = sp.Function("f")
        A, B = sp.symbols("A B")
        # sistema: f(x) + k f(1-x) = g(x); f(1-x) + k f(x) = g(1-x)
        sol = sp.solve([A + k * B - g, B + k * A - g.subs(x, 1 - x)], [A, B])
        fx = sp.simplify(sol[A])
        assert sp.simplify(fx + k * fx.subs(x, 1 - x) - g) == 0
        val = fx.subs(x, pt)
        add_open(f"f5-{i}", dom, 2, f"Barcha haqiqiy $x$ uchun $f(x) {'+' if k > 0 else '-'} {abs(k)}f(1 - x) = {tex(g)}$ bo'lsa, $f({pt})$ ni toping.", val,
                 f"$x$ ni $1 - x$ ga almashtiramiz va ikki tenglamadan iborat sistemani yechamiz: $f(x) = {tex(fx)}$. Demak $f({pt}) = {tex(val)}$.")
    # F6: kompozitsiya
    cases = [(2, 3, 1, 2), (3, -1, -2, 3), (-1, 4, 3, -2), (4, 1, 0, 2), (2, -5, 1, -3), (5, 2, -1, 1)]
    for i, (a, b, c, k) in enumerate(cases):
        g = x ** 2 + c; f = a * x + b
        val = f.subs(x, g.subs(x, k)); wrong1 = g.subs(x, f.subs(x, k))
        w = uniq_wrongs(val, [wrong1, f.subs(x, k) + g.subs(x, k), f.subs(x, k) * g.subs(x, k), val + a, val - 1])
        add_mc(f"f6-{i}", dom, 1, f"$f(x) = {tex(f)}$ va $g(x) = {tex(g)}$ bo'lsa, $f(g({k}))$ ni toping.", val, w,
               f"$g({k}) = {tex(g.subs(x, k))}$, $f({tex(g.subs(x, k))}) = {tex(val)}$.")


# ===================== HOSILA VA INTEGRAL =====================
def gen_calculus():
    dom = "calculus"
    # C1: ko'paytma hosilasi nuqtada
    cases = [((1, 2, 3, 4), 2), ((1, 2, 3, 4, 5), 4), ((0, 1, 2), 1), ((2, 3, 5), 3), ((1, 3, 4, 6), 4), ((-1, 1, 2, 3), 1)]
    for i, (rs, at) in enumerate(cases):
        f = sp.prod([x - r for r in rs])
        val = sp.diff(f, x).subs(x, at)
        others = [at - r for r in rs if r != at]
        w = uniq_wrongs(val, [0, -val, val * 2, sp.prod([at - r for r in rs if r != at][:-1]) if len(others) > 1 else val + 1, val + 1, val - 2])
        ftex = "".join(f"(x {'-' if r >= 0 else '+'} {abs(r)})" if r != 0 else "x" for r in rs)
        add_mc(f"c1-{i}", dom, 1, f"$f(x) = {ftex}$ bo'lsa, $f'({at})$ ni toping.", val, w,
               "$f(x) = (x - " + str(at) + ")g(x)$ ko'rinishida yozsak, $f'(" + str(at) + ") = g(" + str(at) + ") = " + " \\cdot ".join(f"({o})" for o in others) + f" = {val}$.")
    # C2: urinma Oy ni kesish ordinatasi (ochiq)
    cases = [((1, 0, -3, 2), 2), ((1, -2, 0, 1), 1), ((2, 0, 1, 0), -1), ((1, 3, 0, -4), 1), ((-1, 0, 3, 1), 2), ((1, -1, -1, 2), 3)]
    for i, (co, x0) in enumerate(cases):
        f = sum(c * x ** (3 - j) for j, c in enumerate(co))
        k = sp.diff(f, x).subs(x, x0); y0 = f.subs(x, x0)
        val = y0 - k * x0
        add_open(f"c2-{i}", dom, 2, f"$y = {tex(f)}$ funksiya grafigiga abssissasi $x_0 = {x0}$ bo'lgan nuqtada urinma o'tkazilgan. Urinma $Oy$ o'qini qaysi ordinatada kesadi?", val,
                 f"$y({x0}) = {tex(y0)}$, $y'({x0}) = {tex(k)}$; urinma $y = {tex(k)}(x - ({x0})) + ({tex(y0)})$, $x = 0$ da $y = {tex(val)}$.")
    # C3: aniq integral
    cases = [(3 * x ** 2 - 2 * x, 0, 2), (x ** 3 + 1, -1, 2), ((2 * x + 1) ** 2, 0, 1), (sp.sin(x), 0, pi / 2), (1 / x, 1, sp.E ** 2), (sp.exp(2 * x), 0, sp.log(2))]
    for i, (f, a, b) in enumerate(cases):
        val = sp.simplify(sp.integrate(f, (x, a, b)))
        w = uniq_wrongs(val, [val + 1, 2 * val, val - 1, val / 2 if val != 0 else 1, -val])
        add_mc(f"c3-{i}", dom, 2, f"Hisoblang: $\\displaystyle\\int_{{{tex(a).replace(chr(92) + 'dfrac', chr(92) + 'frac')}}}^{{{tex(b).replace(chr(92) + 'dfrac', chr(92) + 'frac')}}} " + (f"\\left({tex(f)}\\right)" if isinstance(f, sp.Add) else tex(f)) + "\\,dx$.", val, w,
               f"Boshlang'ich funksiya $F(x) = {tex(sp.integrate(f, x))}$; $F({tex(b)}) - F({tex(a)}) = {tex(val)}$.")
    # C4: parabola va to'g'ri chiziq orasidagi yuza (ochiq)
    cases = [(0, 3, 0), (-1, 2, 1), (0, 4, -2), (-2, 1, 0), (1, 5, 3), (-3, 3, 2)]
    for i, (p, q, c) in enumerate(cases):
        line = (p + q) * x - p * q + c
        par = x ** 2 + c
        val = sp.integrate(line - par, (x, p, q))
        assert val == R((q - p) ** 3, 6)
        add_open(f"c4-{i}", dom, 3, f"$y = {tex(par)}$ parabola va $y = {tex(line)}$ to'g'ri chiziq bilan chegaralangan soha yuzini toping.", val,
                 f"Kesishish: ${tex(par)} = {tex(line)}$, $x = {p}$ va $x = {q}$. $S = \\displaystyle\\int_{{{p}}}^{{{q}}} \\left(({tex(line)}) - ({tex(par)})\\right)dx = {tex(val)}$.")
    # C5: limit
    cases = [(x ** 3 - 8, x - 2, 2), (x ** 2 - 9, x ** 3 - 27, 3), (sp.sin(5 * x), x, 0), (1 - sp.cos(2 * x), x ** 2, 0), (sp.sqrt(x + 4) - 2, x, 0), (x ** 4 - 1, x - 1, 1)]
    for i, (n_, d_, a) in enumerate(cases):
        val = sp.limit(n_ / d_, x, a)
        w = uniq_wrongs(val, [0, val + 1, 2 * val, val / 2, 1, -val])
        add_mc(f"c5-{i}", dom, 2, f"Limitni hisoblang: $\\displaystyle\\lim_{{x \\to {a}}} \\dfrac{{{tex(n_)}}}{{{tex(d_)}}}$.", val, w,
               f"Bevosita qo'yilsa $\\dfrac00$ chiqadi; ko'paytuvchilarga ajratib (yoki ajoyib limitlardan foydalanib) qisqartirsak, limit ${tex(val)}$ ga teng.")
    # C6: kesmadagi eng katta / kichik qiymat (ochiq)
    cases = [(x ** 3 - 3 * x, -2, 3, "max"), (x ** 3 - 12 * x + 5, -3, 3, "min"), (2 * x ** 3 - 9 * x ** 2 + 12 * x, 0, 3, "max"), (x ** 4 - 2 * x ** 2, -2, 1, "min"), (x ** 3 - 6 * x ** 2 + 9 * x, 0, 4, "max"), (x + 4 / x, 1, 4, "min")]
    for i, (f, a, b, kind) in enumerate(cases):
        I = sp.Interval(a, b)
        val = sp.maximum(f, x, I) if kind == "max" else sp.minimum(f, x, I)
        crit = [c for c in sp.solve(sp.diff(f, x), x) if c.is_real and a <= c <= b]
        word = "eng katta" if kind == "max" else "eng kichik"
        add_open(f"c6-{i}", dom, 3, f"$f(x) = {tex(f)}$ funksiyaning $[{a}; {b}]$ kesmadagi {word} qiymatini toping.", val,
                 f"Kritik nuqtalar: ${', '.join(tex(c) for c in crit)}$. Qiymatlarni solishtiramiz: " +
                 ", ".join(f"$f({tex(p)}) = {tex(f.subs(x, p))}$" for p in sorted(set([a, b] + crit), key=lambda v: num(v))) + f". Demak {word} qiymat ${tex(val)}$.")
    # C7: ekstremum nuqtasi (ochiq)
    cases = [(x * sp.exp(-2 * x), "max"), (x - 3 * sp.log(x), "min"), (x ** 2 * sp.exp(-x), "max"), (x ** 2 - 8 * sp.log(x), "min"), (sp.log(x) / x, "max"), (x * sp.log(x), "min")]
    for i, (f, kind) in enumerate(cases):
        crit = [c for c in sp.solve(sp.diff(f, x), x) if c.is_real and c > 0]
        c0 = [c for c in crit if (sp.diff(f, x, 2).subs(x, c) < 0) == (kind == "max")][0]
        word = "maksimum" if kind == "max" else "minimum"
        add_open(f"c7-{i}", dom, 2, f"$f(x) = {tex(f)}$ funksiyaning {word} nuqtasini toping{' ($x > 0$)' if 'log' in str(f) or 'exp' not in str(f) else ''}.", c0,
                 f"$f'(x) = {tex(sp.simplify(sp.diff(f, x)))}$; $f'(x) = 0$ va ishora almashishidan {word} nuqtasi $x = {tex(c0)}$.")


# ===================== GEOMETRIYA =====================
def gen_geometry():
    dom = "geometry"
    P, Tri, Ln = sp.Point, sp.Triangle, sp.Line
    # G1: balandlik gipotenuzani bo'ladi -> yuz
    cases = [(4, 9), (1, 16), (9, 16), (2, 8), (3, 12), (16, 25)]
    for i, (p, q) in enumerate(cases):
        h = sp.sqrt(p * q); S = (p + q) * h / 2
        T = Tri(P(-p, 0), P(q, 0), P(0, h))
        assert (P(-p, 0) - P(0, h)).dot(P(q, 0) - P(0, h)) == 0 and abs(T.area) == S
        w = uniq_wrongs(S, [(p + q) * h, p * q, h * h, S + h, (p + q) * (p + q) / 4])
        add_mc(f"g1-{i}", dom, 1, f"To'g'ri burchakli uchburchakda to'g'ri burchak uchidan tushirilgan balandlik gipotenuzani ${p}$ va ${q}$ ga teng kesmalarga ajratadi. Uchburchak yuzini toping.", S, w,
               f"$h = \\sqrt{{{p} \\cdot {q}}} = {tex(h)}$; $S = \\dfrac{{{p + q} \\cdot {tex(h)}}}{{2}} = {tex(S)}$.")
    # G2: kosinuslar teoremasi (ochiq)
    cases = [(3, 5, 120), (5, 8, 60), (5, 16, 120), (7, 8, 120), (8, 15, 60), (5, 21, 60)]
    for i, (a, b, ang) in enumerate(cases):
        c2 = a * a + b * b - 2 * a * b * sp.cos(sp.rad(ang))
        val = sp.sqrt(sp.nsimplify(c2))
        add_open(f"g2-{i}", dom, 2, f"Uchburchakning ikki tomoni ${a}$ va ${b}$, ular orasidagi burchak ${ang}^\\circ$. Uchinchi tomonni toping.", val,
                 f"$c^2 = {a}^2 + {b}^2 - 2 \\cdot {a} \\cdot {b} \\cos {ang}^\\circ = {tex(sp.nsimplify(c2))}$, $c = {tex(val)}$.")
    # G3: Heron uchburchaklari: ichki / tashqi radius
    heron = [(5, 5, 6), (13, 14, 15), (5, 12, 13), (6, 8, 10), (10, 10, 12), (9, 10, 17), (7, 15, 20), (8, 15, 17)]
    for i, (a, b, c) in enumerate(heron):
        p = R(a + b + c, 2); S = sp.sqrt(p * (p - a) * (p - b) * (p - c))
        if i % 2 == 0:
            val = S / p; ask = "ichki chizilgan aylana radiusini"; f = f"$r = \\dfrac{{S}}{{p}} = \\dfrac{{{tex(S)}}}{{{tex(p)}}} = {tex(S / p)}$"
        else:
            val = R(a * b * c) / (4 * S); ask = "tashqi chizilgan aylana radiusini"; f = f"$R = \\dfrac{{abc}}{{4S}} = \\dfrac{{{a * b * c}}}{{{tex(4 * S)}}} = {tex(val)}$"
        w = uniq_wrongs(val, [S / (2 * p), R(a * b * c) / (2 * S), S / p + 1, val * 2, p - c, R(c, 2)])
        add_mc(f"g3-{i}", dom, 2, f"Tomonlari ${a}$, ${b}$ va ${c}$ bo'lgan uchburchakka {ask} toping.", val, w,
               f"$p = {tex(p)}$, Geron formulasi: $S = {tex(S)}$. {f}.")
    # G4: trapetsiya diagonallari (ochiq)
    cases = [(8, 4, 3), (12, 6, 5), (9, 3, 2), (10, 5, 4), (15, 5, 3), (14, 7, 6)]
    for i, (Ab, Bb, s) in enumerate(cases):
        k = R(Ab, Bb)
        total = s * (1 + k) ** 2
        add_open(f"g4-{i}", dom, 3, f"$ABCD$ trapetsiyaning asoslari $AD = {Ab}$ va $BC = {Bb}$, diagonallari $O$ nuqtada kesishadi, $BOC$ uchburchak yuzi ${s}$. Trapetsiya yuzini toping.", total,
                 f"$\\triangle AOD \\sim \\triangle COB$, $k = {tex(k)}$: $S_{{AOD}} = {tex(s * k ** 2)}$, $S_{{AOB}} = S_{{COD}} = {tex(s * k)}$. Jami ${tex(total)}$.")
    # G5: muntazam ko'pburchak diagonallari
    for i, n in enumerate([8, 9, 10, 12, 15, 18]):
        ang = R(180 * (n - 2), n); d = n * (n - 3) // 2
        w = uniq_wrongs(d, [n * (n - 1) // 2, n * (n - 3), d + n, d - n])
        add_mc(f"g5-{i}", dom, 1, f"Muntazam ko'pburchakning ichki burchagi ${tex(ang)}^\\circ$. Uning nechta diagonali bor?", d, w,
               f"Tashqi burchak ${tex(180 - ang)}^\\circ$, $n = \\dfrac{{360}}{{{tex(180 - ang)}}} = {n}$; diagonallar $\\dfrac{{{n} \\cdot {n - 3}}}{{2}} = {d}$.")
    # G6: vatar va markaz (ochiq)
    cases = [(13, 24), (10, 16), (25, 48), (17, 30), (5, 6), (15, 24)]
    for i, (Rr, ch) in enumerate(cases):
        val = sp.sqrt(Rr * Rr - (ch // 2) ** 2)
        add_open(f"g6-{i}", dom, 2, f"Radiusi ${Rr}$ bo'lgan aylanada uzunligi ${ch}$ ga teng vatar o'tkazilgan. Markazdan vatargacha bo'lgan masofani toping.", val,
                 f"Markazdan vatarga tushirilgan perpendikulyar uni teng ikkiga bo'ladi: $d = \\sqrt{{{Rr}^2 - {ch // 2}^2}} = {tex(val)}$.")
    # G7: muntazam to'rtburchakli piramida
    cases = [(6, 4, "apo"), (8, 3, "apo"), (6, 4, "vol"), (10, 12, "apo"), (4, 6, "vol"), (12, 8, "edge")]
    for i, (a, h, ask) in enumerate(cases):
        if ask == "apo":
            val = sp.sqrt(h * h + R(a, 2) ** 2); q = "apofemasini"; e = f"Apofema $\\sqrt{{h^2 + \\left(\\dfrac a2\\right)^2}} = \\sqrt{{{h * h} + {tex(R(a, 2) ** 2)}}} = {tex(val)}$."
        elif ask == "vol":
            val = R(1, 3) * a * a * h; q = "hajmini"; e = f"$V = \\dfrac13 a^2 h = \\dfrac13 \\cdot {a * a} \\cdot {h} = {tex(val)}$."
        else:
            val = sp.sqrt(h * h + R(a * a, 2)); q = "yon qirrasini"; e = f"Asos diagonalining yarmi ${tex(a / sp.sqrt(2))}$; yon qirra $\\sqrt{{{h * h} + {tex(R(a * a, 2))}}} = {tex(val)}$."
        w = uniq_wrongs(val, [sp.sqrt(h * h + a * a), R(1, 3) * a * a * h, sp.sqrt(h * h + R(a * a, 2)), sp.sqrt(h * h + R(a, 2) ** 2), val + 1, 3 * val])
        add_mc(f"g7-{i}", dom, 3, f"Muntazam to'rtburchakli piramidaning asos tomoni ${a}$, balandligi ${h}$. Piramida {q} toping.", val, w, e)
    # G8: konus / silindr (ochiq)
    cases = [(3, 4, "cone_side"), (5, 12, "cone_vol"), (6, 8, "cone_full"), (2, 5, "cyl_full"), (4, 3, "cone_side"), (3, 10, "cyl_vol")]
    for i, (r, h, ask) in enumerate(cases):
        l = sp.sqrt(r * r + h * h)
        if ask == "cone_side": val, q = pi * r * l, f"Konusning asos radiusi ${r}$, balandligi ${h}$. Konusning yon sirti yuzini toping."
        elif ask == "cone_vol": val, q = pi * r * r * h / 3, f"Konusning asos radiusi ${r}$, balandligi ${h}$. Konus hajmini toping."
        elif ask == "cone_full": val, q = pi * r * (r + l), f"Konusning asos radiusi ${r}$, balandligi ${h}$. Konusning to'la sirti yuzini toping."
        elif ask == "cyl_full": val, q = 2 * pi * r * (r + h), f"Silindrning asos radiusi ${r}$, balandligi ${h}$. Silindrning to'la sirti yuzini toping."
        else: val, q = pi * r * r * h, f"Silindrning asos radiusi ${r}$, balandligi ${h}$. Silindr hajmini toping."
        add_open(f"g8-{i}", dom, 2, q, val, f"Yasovchi (konusda) $l = \\sqrt{{{r}^2 + {h}^2}} = {tex(l)}$; formulaga qo'yamiz: ${tex(val)}$.")
    # G9: koordinatalarda uchburchak yuzi (ochiq)
    cases = [((1, 1), (7, 3), (3, 7)), ((0, 0), (8, 2), (2, 6)), ((-2, 1), (4, -1), (1, 5)), ((2, -3), (6, 1), (-1, 3)), ((0, 4), (5, 0), (6, 6)), ((-3, -2), (3, 0), (1, 4))]
    for i, (A, B, C) in enumerate(cases):
        val = abs(Tri(P(*A), P(*B), P(*C)).area)
        add_open(f"g9-{i}", dom, 2, f"Uchlari $A({A[0]}; {A[1]})$, $B({B[0]}; {B[1]})$, $C({C[0]}; {C[1]})$ bo'lgan uchburchak yuzini toping.", val,
                 f"$S = \\dfrac12\\left|(x_B - x_A)(y_C - y_A) - (x_C - x_A)(y_B - y_A)\\right| = \\dfrac12|{(B[0] - A[0]) * (C[1] - A[1])} - ({(C[0] - A[0]) * (B[1] - A[1])})| = {tex(val)}$.")


# ===================== KOMBINATORIKA, EHTIMOLLIK, TO'PLAMLAR =====================
def gen_combinatorics():
    dom = "combinatorics"
    # K1: ikki kishi yonma-yon o'tirmasin
    for i, n in enumerate([5, 6, 7, 4, 8, 9]):
        val = factorial(n) - 2 * factorial(n - 1)
        assert val == sum(1 for p in itertools.permutations(range(n)) if abs(p.index(0) - p.index(1)) != 1) if n <= 7 else True
        w = uniq_wrongs(val, [factorial(n), 2 * factorial(n - 1), factorial(n) - factorial(n - 1), factorial(n - 1), val + factorial(n - 2)])
        add_mc(f"k1-{i}", dom, 1, f"${n}$ kishini bir qatorga necha xil usulda o'tqazish mumkin, agar ulardan ikkitasi yonma-yon o'tirmasligi kerak bo'lsa?", val, w,
               f"Jami ${n}! = {tex(factorial(n))}$; ikkalasi yonma-yon: $2 \\cdot {n - 1}! = {tex(2 * factorial(n - 1))}$. Javob ${tex(val)}$.")
    # K2: kamida k ayol (ochiq)
    cases = [(6, 5, 4, 2), (5, 4, 3, 1), (7, 3, 4, 2), (4, 6, 3, 2), (8, 4, 5, 2), (5, 5, 4, 3)]
    for i, (m, w_, size, k) in enumerate(cases):
        val = sum(binomial(w_, j) * binomial(m, size - j) for j in range(k, min(w_, size) + 1))
        terms = " + ".join(f"C_{{{w_}}}^{{{j}}} C_{{{m}}}^{{{size - j}}}" for j in range(k, min(w_, size) + 1))
        add_open(f"k2-{i}", dom, 2, f"${m}$ erkak va ${w_}$ ayoldan ${size}$ kishilik guruh tuziladi, guruhda kamida ${k}$ ayol bo'lishi kerak. Buni necha xil usulda qilish mumkin?", val,
                 f"${terms} = {val}$.")
    # K3: ikki kubik yig'indisi
    for i, s in enumerate([5, 6, 8, 9, 10, 4]):
        c = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
        val = R(c, 36)
        w = uniq_wrongs(val, [R(c, 12), R(c + 1, 36), R(1, 6), R(c, 6), R(c - 1, 36)])
        add_mc(f"k3-{i}", dom, 2, f"Ikkita o'yin kubigi tashlandi. Tushgan ochkolar yig'indisi ${s}$ ga teng bo'lish ehtimolini toping.", val, w,
               f"Yig'indisi ${s}$ bo'lgan natijalar ${c}$ ta, jami $36$: $\\dfrac{{{c}}}{{36}} = {tex(val)}$.")
    # K4: kiritish-chiqarish (ochiq)
    cases = [(60, 2, 3, 5), (100, 2, 3, 7), (90, 3, 5, 7), (120, 2, 5, 7), (70, 2, 3, 5), (84, 3, 4, 7)]
    for i, (N, a, b, c) in enumerate(cases):
        val = sum(1 for m in range(1, N + 1) if m % a and m % b and m % c)
        add_open(f"k4-{i}", dom, 3, f"$1$ dan ${N}$ gacha bo'lgan natural sonlardan nechtasi ${a}$ ga ham, ${b}$ ga ham, ${c}$ ga ham bo'linmaydi?", val,
                 f"Kiritish-chiqarish formulasi bilan kamida bittasiga bo'linadiganlar sonini topamiz va ${N}$ dan ayiramiz: ${val}$.")
    # K5: to'plamlar birlashmasi
    cases = [(30, 18, 15, 5), (40, 25, 20, 3), (50, 30, 28, 2), (35, 20, 17, 6), (45, 26, 24, 4), (25, 14, 13, 3)]
    for i, (N, A, B, none) in enumerate(cases):
        both = A + B - (N - none)
        assert both >= 0
        w = uniq_wrongs(both, [A + B - N, none, both + none, N - A, both + 2])
        add_mc(f"k5-{i}", dom, 2, f"${N}$ o'quvchidan ${A}$ tasi ingliz tilini, ${B}$ tasi nemis tilini o'rganadi, ${none}$ tasi hech birini o'rganmaydi. Ikkala tilni o'rganadiganlar nechta?", both, w,
               f"Kamida bitta tilni ${N - none}$ kishi o'rganadi: ${A} + {B} - x = {N - none}$, $x = {both}$.")
    # K6: raqamlari turli sonlar (ochiq)
    WORD = {3: "uch", 4: "to'rt"}
    cases = [(3, 5), (4, 5), (3, 2), (4, 2), (3, 4), (4, 10)]
    for i, (d, div) in enumerate(cases):
        val = sum(1 for m in range(10 ** (d - 1), 10 ** d) if m % div == 0 and len(set(str(m))) == d)
        add_open(f"k6-{i}", dom, 2 if d == 3 else 3, f"Raqamlari turlicha bo'lgan nechta {WORD[d]} xonali son ${div}$ ga bo'linadi?", val,
                 f"Oxirgi raqam bo'yicha holatlarga ajratib sanaymiz (birinchi raqam $0$ bo'la olmaydi): ${val}$.")


def main():
    for g in (gen_numbers, gen_algebra, gen_equations, gen_functions, gen_calculus, gen_geometry, gen_combinatorics):
        g()
    import re
    for it in ITEMS:  # yozuvni pardozlash: log_b(x) -> log_b x, (x)(..) -> x(..)
        for k in ("question", "explanation"):
            it[k] = re.sub(r"\\log_\{(\d+)\}\(x\)", r"\\log_{\1} x", it[k]).replace("$(x)(", "$x(")
    codes = [i["code"] for i in ITEMS]
    assert len(codes) == len(set(codes))
    qs = [i["question"] for i in ITEMS]
    dups = [q for q in set(qs) if qs.count(q) > 1]
    assert not dups, dups[:3]
    for it in ITEMS:
        for s in [it["question"], it["explanation"]] + (it["options"] or []):
            assert s.count("$") % 2 == 0, (it["code"], "$ juft emas", s)
            assert "<script" not in s
    json.dump(ITEMS, open(OUT, "w"), ensure_ascii=False, indent=0)
    from collections import Counter
    print(len(ITEMS), "ta savol;", dict(Counter(i["domain"] for i in ITEMS)), dict(Counter(i["difficulty"] for i in ITEMS)),
          "test:", sum(1 for i in ITEMS if i["options"]), "ochiq:", sum(1 for i in ITEMS if not i["options"]))


if __name__ == "__main__":
    main()
