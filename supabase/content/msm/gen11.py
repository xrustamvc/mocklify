from gen import *
from gen04 import sg, I, ivs, solveset

PI = sp.pi
STD = [0, 30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330]
def rad(d): return sp.Rational(d, 180) * PI
def deg(d): return f"{d}^\\circ"
def lgt(b, v): return f"\\log_{{{b}}} {v}"

# ---------- 11.1 Ko'rsatkichli funksiya
def t111a(R):
    b2 = R.choice([2, 3, 4, 5]); n = ri(R, -3, 4)
    v = sp.Integer(b2) ** n
    return mc(R, f"$f(x) = {b2}^x$ bo'lsa, $f({n})$ ni toping.", v, [b2 * n, -v, sp.Integer(b2) ** (n + 1)], f"${b2}^{{{n}}} = {lx(v)}$.")
def t111b(R):
    b2 = R.choice([2, 3, sp.Rational(1, 2), sp.Rational(1, 3), 5, sp.Rational(2, 3)]); p, q = R.sample(range(-5, 6), 2)
    big = p if (b2 > 1) == (p > q) else q
    return mc(R, f"$\\left({lx(b2)}\\right)^{{{p}}}$ va $\\left({lx(b2)}\\right)^{{{q}}}$ sonlarini taqqoslang.", f"$\\left({lx(b2)}\\right)^{{{p}}} {'>' if big == p else '<'} \\left({lx(b2)}\\right)^{{{q}}}$", [f"$\\left({lx(b2)}\\right)^{{{p}}} {'<' if big == p else '>'} \\left({lx(b2)}\\right)^{{{q}}}$", f"$\\left({lx(b2)}\\right)^{{{p}}} = \\left({lx(b2)}\\right)^{{{q}}}$", "taqqoslab bo'lmaydi"], f"Asos ${lx(b2)}$ {'1 dan katta — funksiya o‘suvchi' if b2 > 1 else '1 dan kichik — funksiya kamayuvchi'}.".replace("‘", "'"))
def t111c(R):
    good = R.choice(["2^x", "3^x", "\\left(\\dfrac{3}{2}\\right)^x", "5^x", "\\left(\\dfrac{5}{4}\\right)^x"])
    bad = R.sample(["\\left(\\dfrac{1}{2}\\right)^x", "0{,}3^x", "\\left(\\dfrac{2}{3}\\right)^x", "\\left(\\dfrac{1}{5}\\right)^x", "0{,}9^x"], 3)
    return mc(R, "Quyidagi funksiyalardan qaysi biri o'suvchi?", f"$y = {good}$", [f"$y = {b}$" for b in bad], "Ko'rsatkichli funksiya asos $1$ dan katta bo'lganda o'suvchi.")
def t111d(R):
    b2 = R.choice([2, 3, 4]); k = ri(R, -6, 6, (0,))
    return mc(R, f"$y = {b2}^x {sg(k)}$ funksiyaning qiymatlar sohasini toping.", I(sp.Interval.open(k, sp.oo)), [I(sp.Interval(k, sp.oo)), I(sp.Interval.open(0, sp.oo)), I(sp.Interval.open(-sp.oo, k))], f"${b2}^x > 0$, demak $y > {k}$.")

# ---------- 11.2 Ko'rsatkichli tenglamalar
def t112a(R):
    b2 = R.choice([2, 3, 5]); r = ri(R, -4, 6); k = ri(R, 1, 3); m = ri(R, -4, 4)
    n = k * r + m
    if n < 0 or b2 ** n > 10 ** 6: return None
    return mc(R, f"${b2}^{{{lx(k*x+m)}}} = {b2**n}$ tenglamani yeching.", r, [sp.Rational(b2 ** n - m, k) if b2 ** n < 200 else r + 2, -r if r else 1, r + 1], f"${b2**n} = {b2}^{{{n}}}$: ${lx(k*x+m)} = {n}$, $x = {r}$.")
def t112b(R):
    r1, r2 = sorted(R.sample([0, 1, 2, 3, 4], 2)); b2 = R.choice([2, 3])
    s_, p_ = b2 ** r1 + b2 ** r2, b2 ** (r1 + r2)
    return mc(R, f"${b2*b2}^x - {s_} \\cdot {b2}^x + {p_} = 0$ tenglama ildizlari yig'indisini toping.", r1 + r2, [s_, p_, r1 + r2 + 1], f"$t = {b2}^x$: $t^2 - {s_}t + {p_} = 0$, $t = {b2**r1}$ yoki ${b2**r2}$; $x = {r1}$ yoki ${r2}$.")
def t112c(R):
    b2 = R.choice([2, 3]); n = ri(R, 0, 5)
    c = (b2 + 1) * b2 ** n
    return mc(R, f"${b2}^{{x+1}} + {b2}^x = {c}$ tenglamani yeching.", n, [n + 1, n - 1, sp.Rational(c, b2 + 1)], f"${b2}^x({b2} + 1) = {c}$, ${b2}^x = {b2**n}$, $x = {n}$.")
def t112d(R):
    b2 = R.choice([2, 3]); p, q = ri(R, 1, 4), ri(R, 1, 4); m = ri(R, -5, 5)
    # (b^2)^x = b^(px+m) -> 2x = px + m
    if p == 2: return None
    v = sp.Rational(m, 2 - p)
    return mc(R, f"${b2*b2}^x = {b2}^{{{lx(p*x+m)}}}$ tenglamani yeching.", v, [-v if v else 1, sp.Rational(m, 2 + p), v + 1], f"${b2*b2}^x = {b2}^{{2x}}$: $2x = {lx(p*x+m)}$, $x = {lx(v)}$.")

# ---------- 11.3 Ko'rsatkichli tengsizliklar
def t113a(R):
    b2 = R.choice([2, 3, 5]); k = ri(R, -3, 5); m = ri(R, -4, 4)
    return mc(R, f"${b2}^{{x {sg(m)}}} > {lx(sp.Integer(b2)**k)}$ tengsizlikni yeching.", f"$x > {k-m}$", [f"$x < {k-m}$", f"$x > {k+m}$" if m else f"$x > {k+1}$", f"$x \\ge {k-m}$"], f"Asos $>1$: $x {sg(m)} > {k}$, $x > {k-m}$.")
def t113b(R):
    q = R.choice([2, 3]); k = ri(R, 1, 5)
    return mc(R, f"$\\left(\\dfrac{{1}}{{{q}}}\\right)^x \\le \\dfrac{{1}}{{{q**k}}}$ tengsizlikni yeching.", f"$x \\ge {k}$", [f"$x \\le {k}$", f"$x \\ge -{k}$", f"$x > {k}$"], f"$\\left(\\dfrac{{1}}{{{q}}}\\right)^x \\le \\left(\\dfrac{{1}}{{{q}}}\\right)^{{{k}}}$; asos $<1$ — belgi o'zgaradi: $x \\ge {k}$.")
def t113c(R):
    b2 = R.choice([2, 3]); N = ri(R, 10, 600)
    S = [n for n in range(1, 40) if b2 ** n < N]
    return mc(R, f"${b2}^x < {N}$ tengsizlikning natural yechimlari nechta?", len(S), [len(S) + 1, len(S) - 1 if len(S) > 1 else len(S) + 2, len(S) + 2], f"${b2}^{{{len(S)}}} = {b2**len(S)} < {N} \\le {b2**(len(S)+1)}$: $x = 1, \\dots, {len(S)}$.")

# ---------- 12.1 Logarifm
def t121a(R):
    b2 = R.choice([2, 3, 5, 10]); n = ri(R, -3, 5)
    arg = sp.Integer(b2) ** n
    return mc(R, f"$\\log_{{{b2}}} {lx(arg)}$ ni hisoblang.", n, [-n if n else 1, sp.Integer(b2) * n if b2 * n != n else n + 2, n + 1], f"${b2}^{{{n}}} = {lx(arg)}$, demak natija ${n}$.")
def t121b(R):
    p = ri(R, -9, 9)
    return mc(R, f"$y = \\log_2(x {sg(-p)})$ funksiyaning aniqlanish sohasini toping.", I(sp.Interval.open(p, sp.oo)), [I(sp.Interval(p, sp.oo)), I(sp.Interval.open(-sp.oo, p)), I(sp.Interval.open(-p, sp.oo)) if p else I(sp.Interval.open(1, sp.oo))], f"Logarifm ostidagi ifoda musbat: $x {sg(-p)} > 0$.")
def t121c(R):
    p, q = sorted(R.sample(range(-7, 8), 2))
    return mc(R, f"$y = \\lg\\big((x {sg(-p)})({q} - x)\\big)$ funksiyaning aniqlanish sohasini toping.", I(sp.Interval.open(p, q)), [I(sp.Interval(p, q)), I(sp.Union(sp.Interval.open(-sp.oo, p), sp.Interval.open(q, sp.oo))), I(sp.Interval.open(q, sp.oo))], f"$(x {sg(-p)})({q} - x) > 0$: $({p}; {q})$.")
def t121d(R):
    b1, b2 = R.choice([2, 3]), R.choice([5, 10, 4])
    n1, n2 = ri(R, 1, 5), ri(R, 1, 3)
    v = n1 + n2
    return mc(R, f"$\\log_{{{b1}}} {b1**n1} + \\log_{{{b2}}} {b2**n2}$ ni hisoblang.", v, [n1 * n2 if n1 * n2 != v else v + 2, v + 1, b1 ** n1 + b2 ** n2], f"${n1} + {n2} = {v}$.")

# ---------- 12.1.1 Shakl almashtirish
def t1211a(R):
    b2 = R.choice([2, 3, 6, 10]); n = ri(R, 2, 4)
    u = R.choice([d for d in sp.divisors(b2 ** n) if 1 < d < b2 ** n])
    return mc(R, f"$\\log_{{{b2}}} {u} + \\log_{{{b2}}} {b2**n//u}$ ni hisoblang.", n, [n + 1, sp.Rational(n, 2), b2 ** n], f"$\\log_{{{b2}}} ({u} \\cdot {b2**n//u}) = \\log_{{{b2}}} {b2**n} = {n}$.")
def t1211b(R):
    b2 = R.choice([2, 3, 5]); n = ri(R, 1, 4); k = ri(R, 2, 4)
    big = b2 ** (n + k)
    return mc(R, f"$\\log_{{{b2}}} {big} - \\log_{{{b2}}} {b2**k}$ ni hisoblang.", n, [n + k, sp.Rational(n + k, k), n + 1], f"$\\log_{{{b2}}} \\dfrac{{{big}}}{{{b2**k}}} = \\log_{{{b2}}} {b2**n} = {n}$.")
def t1211c(R):
    b2 = R.choice([2, 3, 5, 7]); c = ri(R, 2, 20)
    return mc(R, f"${b2}^{{\\log_{{{b2}}} {c}}}$ ni hisoblang.", c, [b2 * c, c * c, b2], f"Asosiy logarifmik ayniyat: $a^{{\\log_a b}} = b$.")
def t1211d(R):
    b2 = R.choice([2, 3]); p, q = ri(R, 2, 4), ri(R, 2, 4)
    v = sp.Rational(q, p)
    return mc(R, f"$\\log_{{{b2**p}}} {b2**q}$ ni hisoblang.", v, [sp.Rational(p, q) if p != q else v + 1, q, v + 1], f"$\\log_{{{b2}^{p}}} {b2}^{q} = \\dfrac{{{q}}}{{{p}}}$.")
def t1211e(R):
    a1, b1 = R.choice([(2, 3), (3, 5), (2, 7), (5, 2), (3, 4)])
    return mc(R, f"$\\log_{{{a1}}} {b1} \\cdot \\log_{{{b1}}} {a1}$ ni hisoblang.", 1, [0, a1 * b1, sp.Rational(a1, b1)], "$\\log_a b \\cdot \\log_b a = 1$.")

# ---------- 12.2 Logarifmik tenglamalar
def t122a(R):
    b2 = R.choice([2, 3, 5]); n = ri(R, 0, 4); p = ri(R, -9, 9)
    v = b2 ** n - p
    return mc(R, f"$\\log_{{{b2}}}(x {sg(p)}) = {n}$ tenglamani yeching.", v, [b2 * n - p, b2 ** n + p if p else v + 1, v + 1], f"$x {sg(p)} = {b2}^{{{n}}} = {b2**n}$, $x = {v}$.")
def t122b(R):
    r = ri(R, 2, 9); k = ri(R, 1, r - 1); b2 = R.choice([2, 3, 6, 10])
    prod = r * (r - k)
    if prod <= 0: return None
    import math as _m
    n = None
    for e in range(1, 8):
        if b2 ** e == prod: n = e
    if n is None: return None
    return mc(R, f"$\\log_{{{b2}}} x + \\log_{{{b2}}}(x - {k}) = {n}$ tenglamani yeching.", r, [f"${r}$ va ${k-r}$", k - r, r + 1], f"$x(x - {k}) = {prod}$: $x = {r}$ yoki $x = {k-r}$; aniqlanish sohasi $x > {k}$ — javob ${r}$.")
def t122c(R):
    p, q = ri(R, -6, 6), ri(R, 2, 5)
    r = ri(R, 1, 9)
    t = q * r + p - r
    if r + t <= 0 or q * r + p <= 0: return None
    return mc(R, f"$\\log_3({lx(q*x+p)}) = \\log_3(x {sg(t)})$ tenglamani yeching.", r, [-r, r + 1, sp.Rational(t + p, q - 1) if sp.Rational(t + p, q - 1) != r else r + 2], f"${lx(q*x+p)} = x {sg(t)}$, $x = {r}$; ikkala ifoda musbat — mos.")
def t122d(R):
    n = ri(R, 1, 4)
    return mc(R, f"$\\lg x = {n}$ tenglamani yeching.", 10 ** n, [10 * n, n, 10 ** (n + 1)], f"$x = 10^{{{n}}} = {10**n}$.")

# ---------- 12.3 Logarifmik tengsizliklar
def t123a(R):
    p, n = ri(R, -6, 6), ri(R, 1, 4)
    cnt = 2 ** n - 1
    return mc(R, f"$\\log_2(x {sg(-p)}) < {n}$ tengsizlikning butun yechimlari nechta?", cnt, [2 ** n, cnt - 1 if cnt > 1 else 3, 2 ** n + 1], f"$0 < x {sg(-p)} < {2**n}$: $({p}; {p+2**n})$, ${cnt}$ ta butun son.")
def t123b(R):
    n = ri(R, 1, 4)
    S = sp.Interval.open(0, 2 ** n)
    return mc(R, f"$\\log_{{\\frac{{1}}{{2}}}} x > -{n}$ tengsizlikni yeching.", I(S), [I(sp.Interval.open(2 ** n, sp.oo)), I(sp.Interval.open(-sp.oo, 2 ** n)), I(sp.Interval.open(0, sp.Rational(1, 2 ** n)))], f"Asos $<1$, belgi o'zgaradi: $x < 2^{{{n}}} = {2**n}$, va $x > 0$.")
def t123c(R):
    b2 = R.choice([3, 5]); n = ri(R, 1, 3); p = ri(R, -5, 5)
    v = b2 ** n - p
    return mc(R, f"$\\log_{{{b2}}}(x {sg(p)}) \\ge {n}$ tengsizlikning eng kichik butun yechimini toping.", v, [v + 1, b2 * n - p, -p + 1 if -p + 1 != v else v - 1], f"$x {sg(p)} \\ge {b2**n}$, $x \\ge {v}$.")

# ---------- 13.1 Burchak
def t131a(R):
    d = R.choice([15, 20, 36, 40, 45, 72, 80, 100, 108, 120, 135, 150, 210, 225, 240, 270, 300, 315, 330])
    v = rad(d)
    return mc(R, f"${deg(d)}$ necha radian?", v, [rad(180 - d) if d != 90 else rad(d) * 2, rad(d) * 2, rad(d) / 2], f"${d} \\cdot \\dfrac{{\\pi}}{{180}} = {lx(v)}$.")
def t131b(R):
    q = R.choice([sp.Rational(1, 6), sp.Rational(1, 4), sp.Rational(1, 3), sp.Rational(5, 6), sp.Rational(3, 4), sp.Rational(7, 6), sp.Rational(5, 4), sp.Rational(5, 3), sp.Rational(1, 5), sp.Rational(2, 5), sp.Rational(7, 4)])
    v = q * 180
    return mc(R, f"${lx(q*PI)}$ necha gradus?", v, [v * 2, 180 - v if 180 - v != v else v + 30, v + 30], f"${lx(q)} \\cdot 180^\\circ = {v}^\\circ$.", fmt=lambda t: f"${t}^\\circ$")
def t131c(R):
    Rr = ri(R, 2, 12); d = R.choice([30, 45, 60, 90, 120, 180, 270])
    v = Rr * rad(d)
    return mc(R, f"Radiusi ${Rr}$ bo'lgan aylanada ${deg(d)}$ li yoy uzunligini toping.", v, [v * 2, v / 2, Rr * rad(d) + PI], f"$l = R\\alpha = {Rr} \\cdot {lx(rad(d))} = {lx(v)}$.")

# ---------- 13.2 Trigonometrik funksiyalar
def t132a(R):
    a1, b1 = ri(R, 1, 4), ri(R, 1, 4)
    d1, d2 = R.choice([30, 45, 60, 90, 0]), R.choice([30, 45, 60, 0, 90])
    v = sp.nsimplify(a1 * sp.sin(rad(d1)) + b1 * sp.cos(rad(d2)))
    return mc(R, f"${a1 if a1 > 1 else ''}\\sin {deg(d1)} + {b1 if b1 > 1 else ''}\\cos {deg(d2)}$ ni hisoblang.", v, [sp.nsimplify(a1 * sp.cos(rad(d1)) + b1 * sp.sin(rad(d2))), v + 1, -v], f"Jadval qiymatlari bilan: ${lx(v)}$.")
def t132b(R):
    d = R.choice([x_ for x_ in range(10, 360, 10) if x_ % 90])
    f = R.choice(["sin", "cos", "tg"])
    val = {"sin": sp.sin, "cos": sp.cos, "tg": sp.tan}[f](rad(d))
    s = "musbat" if val > 0 else "manfiy"
    fn = "\\operatorname{tg}" if f == "tg" else f"\\{f}"
    return mc(R, f"${fn} {deg(d)}$ ning ishorasini aniqlang.", s, ["manfiy" if s == "musbat" else "musbat", "nol", "aniqlanmagan"], f"${d}^\\circ$ — {['I','II','III','IV'][d//90]} chorak; u yerda ${fn}$ {s}.")
def t132c(R):
    d = R.choice([30, 45, 60]); k = ri(R, 2, 4)
    v = sp.nsimplify(k * sp.tan(rad(d)) * sp.cot(rad(90 - d)))
    return mc(R, f"${k}\\operatorname{{tg}} {deg(d)} \\cdot \\operatorname{{ctg}} {deg(90-d)}$ ni hisoblang.", v, [k, v + 1, sp.nsimplify(k * sp.tan(rad(d)) ** 2) * 2 if sp.nsimplify(k * sp.tan(rad(d)) ** 2) * 2 != v else v * 2], f"$\\operatorname{{ctg}} {deg(90-d)} = \\operatorname{{tg}} {deg(d)}$: ${k}\\operatorname{{tg}}^2 {deg(d)} = {lx(v)}$.")

# ---------- 13.2.1 Asosiy ayniyatlar
TRI = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]
def t1321a(R):
    p, q, h = R.choice(TRI); qd = R.choice([1, 2, 3, 4])
    sgn_s = 1 if qd in (1, 2) else -1; sgn_c = 1 if qd in (1, 4) else -1
    s, c = sp.Rational(sgn_s * p, h), sp.Rational(sgn_c * q, h)
    return mc(R, f"$\\sin\\alpha = {lx(s)}$, $\\alpha$ — {['I','II','III','IV'][qd-1]} chorak. $\\cos\\alpha$ ni toping.", c, [-c, s, sp.Rational(p, q) * sgn_c], f"$\\cos^2\\alpha = 1 - {lx(s*s)} = {lx(c*c)}$; {['I','II','III','IV'][qd-1]} chorakda kosinus {'musbat' if sgn_c > 0 else 'manfiy'}: ${lx(c)}$.")
def t1321b(R):
    p, q, h = R.choice(TRI); qd = R.choice([1, 2, 3, 4])
    sgn_s = 1 if qd in (1, 2) else -1; sgn_c = 1 if qd in (1, 4) else -1
    c = sp.Rational(sgn_c * q, h); t = sp.Rational(sgn_s * p, sgn_c * q)
    return mc(R, f"$\\cos\\alpha = {lx(c)}$, $\\alpha$ — {['I','II','III','IV'][qd-1]} chorak. $\\operatorname{{tg}}\\alpha$ ni toping.", t, [-t, 1 / t, sp.Rational(sgn_s * p, h)], f"$\\sin\\alpha = {lx(sp.Rational(sgn_s*p, h))}$; $\\operatorname{{tg}}\\alpha = \\dfrac{{\\sin\\alpha}}{{\\cos\\alpha}} = {lx(t)}$.")
def t1321c(R):
    t = ri(R, -5, 5, (0, 1, -1)); p, q = ri(R, 1, 4), ri(R, -4, 4, (0,)); r, s = ri(R, 1, 4), ri(R, -4, 4, (0,))
    if r * t + s == 0: return None
    v = sp.Rational(p * t + q, r * t + s)
    def fx_(a1, b1): return lx(a1 * sp.Symbol("S") + b1 * sp.Symbol("C")).replace("S", "\\sin\\alpha").replace("C", "\\cos\\alpha")
    return mc(R, f"$\\operatorname{{tg}}\\alpha = {t}$ bo'lsa, $\\dfrac{{{fx_(p, q)}}}{{{fx_(r, s)}}}$ ni toping.", v, [1 / v if v else v + 1, -v if v else 1, sp.Rational(p + q, r + s) if r + s and sp.Rational(p + q, r + s) != v else v + 1], f"Surat va maxrajni $\\cos\\alpha$ ga bo'lamiz: $\\dfrac{{{p} \\cdot {t} {sg(q)}}}{{{r} \\cdot {t} {sg(s)}}} = {lx(v)}$.")

# ---------- 13.2.2 Xossalar
def t1322a(R):
    d = R.choice([30, 45, 60, 90, 0]); k = ri(R, 1, 4); f = R.choice(["sin", "cos"])
    v = sp.nsimplify({"sin": sp.sin, "cos": sp.cos}[f](rad(d)))
    return mc(R, f"$\\{f} {deg(360*k + d)}$ ni hisoblang.", v, [-v if v else 1, sp.nsimplify({"sin": sp.cos, "cos": sp.sin}[f](rad(d))), v + 1 if v != 1 else sp.Rational(1, 2)], f"${360*k+d}^\\circ - {k} \\cdot 360^\\circ = {d}^\\circ$; $\\{f} {deg(d)} = {lx(v)}$.")
def t1322b(R):
    k = ri(R, 2, 8); f = R.choice(["sin", "cos", "tg"])
    v = (2 * PI if f != "tg" else PI) / k
    fn = "\\operatorname{tg}" if f == "tg" else f"\\{f}"
    return mc(R, f"$y = {fn} {k}x$ funksiyaning eng kichik musbat davrini toping.", v, [PI / k if f != "tg" else 2 * PI / k, 2 * PI * k, v * 2 if f == "tg" else v / 2 * 3], f"Davr $\\dfrac{{{'2\\pi' if f != 'tg' else '\\pi'}}}{{{k}}} = {lx(v)}$.")
def t1322c(R):
    d = R.choice([30, 45, 60]); f = R.choice(["sin", "cos", "tg"])
    fun = {"sin": sp.sin, "cos": sp.cos, "tg": sp.tan}[f]
    v = sp.nsimplify(fun(-rad(d)))
    fn = "\\operatorname{tg}" if f == "tg" else f"\\{f}"
    return mc(R, f"${fn}({-d}^\\circ)$ ni hisoblang.", v, [-v, v + 1, sp.nsimplify({"sin": sp.cos, "cos": sp.sin, "tg": sp.cot}[f](rad(d)))], f"{'Kosinus juft' if f == 'cos' else 'Funksiya toq'}: ${lx(v)}$.")

# ---------- 13.2.3 Qo'shish va keltirish
def t1323a(R):
    d = R.choice([30, 45, 60]); base = R.choice([90, 180, 270, 360]); s = R.choice([1, -1])
    f = R.choice(["sin", "cos"])
    ang = base + s * d
    v = sp.nsimplify({"sin": sp.sin, "cos": sp.cos}[f](rad(ang)))
    return mc(R, f"$\\{f} {deg(ang)}$ ni keltirish formulasi yordamida hisoblang.", v, [-v, sp.nsimplify({"sin": sp.cos, "cos": sp.sin}[f](rad(d))) * (1 if v > 0 else -1) if sp.nsimplify({"sin": sp.cos, "cos": sp.sin}[f](rad(d))) * (1 if v > 0 else -1) != v else v + 1, v + 1], f"${ang}^\\circ = {base}^\\circ {'+' if s > 0 else '-'} {d}^\\circ$; natija ${lx(v)}$.")
def t1323b(R):
    A = R.choice([10, 20, 25, 35, 40, 50, 55, 70, 80]); tot = R.choice([30, 60, 90, 45, 120])
    B = tot - A
    if B <= 0: return None
    f = R.choice(["sin", "cos"])
    if f == "sin":
        q = f"\\sin {deg(A)}\\cos {deg(B)} + \\cos {deg(A)}\\sin {deg(B)}"; v = sp.nsimplify(sp.sin(rad(tot)))
        sol = f"$\\sin({A}^\\circ + {B}^\\circ) = \\sin {deg(tot)}$"
    else:
        q = f"\\cos {deg(A)}\\cos {deg(B)} - \\sin {deg(A)}\\sin {deg(B)}"; v = sp.nsimplify(sp.cos(rad(tot)))
        sol = f"$\\cos({A}^\\circ + {B}^\\circ) = \\cos {deg(tot)}$"
    return mc(R, f"${q}$ ni hisoblang.", v, [-v if v else 1, sp.nsimplify(sp.sin(rad(tot)) if f == "cos" else sp.cos(rad(tot))) if sp.nsimplify(sp.sin(rad(tot)) if f == "cos" else sp.cos(rad(tot))) != v else v + 1, v + 1], sol + f" $= {lx(v)}$.")
def t1323c(R):
    a1 = ri(R, 1, 4); f = R.choice([("\\sin(\\pi - \\alpha)", "\\sin\\alpha", 1), ("\\cos(\\pi + \\alpha)", "\\cos\\alpha", -1), ("\\sin(\\pi + \\alpha)", "\\sin\\alpha", -1), ("\\cos(2\\pi - \\alpha)", "\\cos\\alpha", 1)])
    k = a1
    ans = (1 + f[2] * k)
    return mc(R, f"${f[1]} {'+' if True else ''} {k if k > 1 else ''}{f[0]}$ ni soddalashtiring.", f"${lx(ans * sp.Symbol('Q')).replace('Q', f[1])}$" if ans else "$0$", ["$0$" if ans else f"$2{f[1]}$", f"${lx((1 - f[2] * k) * sp.Symbol('Q')).replace('Q', f[1])}$" if 1 - f[2] * k else f"$-{f[1]}$", f"${k+2}{f[1]}$", f"$-{k+1}{f[1]}$"], f"${f[0]} = {'-' if f[2] < 0 else ''}{f[1]}$.")

# ---------- 13.2.4 Ikkilangan burchak
def t1324a(R):
    p, q, h = R.choice(TRI)
    s, c = sp.Rational(p, h), sp.Rational(q, h)
    v = 2 * s * c
    return mc(R, f"$\\sin\\alpha = {lx(s)}$, $\\cos\\alpha = {lx(c)}$. $\\sin 2\\alpha$ ni toping.", v, [s * c, c * c - s * s, 2 * s], f"$2 \\cdot {lx(s)} \\cdot {lx(c)} = {lx(v)}$.")
def t1324b(R):
    p, q, h = R.choice(TRI); which = R.choice(["s", "c"])
    s = sp.Rational(p, h)
    v = 1 - 2 * s * s if which == "s" else 2 * s * s - 1
    return mc(R, f"${'\\sin' if which == 's' else '\\cos'}\\alpha = {lx(s)}$ bo'lsa, $\\cos 2\\alpha$ ni toping.", v, [-v, 2 * s, 1 - s * s], f"$\\cos 2\\alpha = {'1 - 2\\sin^2\\alpha' if which == 's' else '2\\cos^2\\alpha - 1'} = {lx(v)}$.")
def t1324c(R):
    d = R.choice([15, 22.5, 30, 45, 60, 75]); k = R.choice([1, 2, 4])
    dd = sp.nsimplify(d)
    v = sp.nsimplify(k * sp.sin(2 * rad(dd)) / 2 * 2 / 2) if False else sp.nsimplify(sp.Rational(k, 2) * sp.sin(2 * dd * PI / 180))
    ang = str(d).replace(".", "{,}")
    return mc(R, f"${k if k > 1 else ''}\\sin {ang}^\\circ \\cos {ang}^\\circ$ ni hisoblang.", v, [v * 2, v / 2, v + 1], f"$\\sin\\alpha\\cos\\alpha = \\dfrac{{1}}{{2}}\\sin 2\\alpha$: ${lx(v)}$.")
def t1324d(R):
    t = R.choice([2, 3, sp.Rational(1, 2), sp.Rational(1, 3), 4, sp.Rational(3, 4)])
    if t == 1: return None
    v = 2 * t / (1 - t * t)
    return mc(R, f"$\\operatorname{{tg}}\\alpha = {lx(t)}$ bo'lsa, $\\operatorname{{tg}} 2\\alpha$ ni toping.", v, [2 * t, -v, 2 * t / (1 + t * t)], f"$\\dfrac{{2 \\cdot {lx(t)}}}{{1 - {lx(t*t)}}} = {lx(v)}$.")

# ---------- 13.2.5 Yig'indi va ayirma
def t1325a(R):
    s_, d_ = R.choice([(90, 30), (60, 30), (90, 60), (120, 60), (60, 0), (90, 0), (180, 60)])
    A, B = (s_ + d_) // 2, (s_ - d_) // 2
    if A == B: return None
    f = R.choice(["ss", "cc"])
    if f == "ss":
        v = sp.nsimplify(2 * sp.sin(rad(sp.Rational(s_, 2))) * sp.cos(rad(sp.Rational(d_, 2)))); q = f"\\sin {deg(A)} + \\sin {deg(B)}"
        sol = f"$2\\sin {deg(sp.Rational(s_,2))} \\cos {deg(sp.Rational(d_,2))}$"
    else:
        v = sp.nsimplify(2 * sp.cos(rad(sp.Rational(s_, 2))) * sp.cos(rad(sp.Rational(d_, 2)))); q = f"\\cos {deg(A)} + \\cos {deg(B)}"
        sol = f"$2\\cos {deg(sp.Rational(s_,2))} \\cos {deg(sp.Rational(d_,2))}$"
    assert abs(float(v) - float((sp.sin(rad(A)) + sp.sin(rad(B))) if f == "ss" else (sp.cos(rad(A)) + sp.cos(rad(B))))) < 1e-9
    return mc(R, f"${q}$ ni hisoblang.", v, [-v if v else 1, v / 2, v + 1], sol + f" $= {lx(v)}$.")
def t1325b(R):
    A = R.choice([10, 20, 40, 50, 70, 80]); k = R.choice([1, 2])
    # sin(60+A) + sin(60-A) = 2 sin60 cos A = sqrt3 cos A ; cos(60 - A) + cos(60 + A) = cos A
    f = R.choice(["c", "s"])
    if f == "c":
        q = f"\\cos({60+A}^\\circ) + \\cos({60-A}^\\circ)" if A < 60 else f"\\cos {deg(60+A)} + \\cos {deg(A-60)}"
        ans = f"$\\cos {deg(A)}$"; wr = [f"$2\\cos {deg(A)}$", f"$\\sqrt{{3}}\\cos {deg(A)}$", f"$\\sin {deg(A)}$"]
        sol = f"$2\\cos 60^\\circ \\cos {deg(A)} = \\cos {deg(A)}$."
    else:
        if A >= 60: return None
        q = f"\\sin {deg(60+A)} + \\sin {deg(60-A)}"
        ans = f"$\\sqrt{{3}}\\cos {deg(A)}$"; wr = [f"$\\cos {deg(A)}$", f"$2\\sin {deg(A)}$", f"$\\sqrt{{3}}\\sin {deg(A)}$"]
        sol = f"$2\\sin 60^\\circ \\cos {deg(A)} = \\sqrt{{3}}\\cos {deg(A)}$."
    return mc(R, f"${q}$ ni soddalashtiring.", ans, wr, sol)
def t1325c(R):
    k = R.choice([2, 3, 4, 5]); m = R.choice([1, 2, 3])
    if k == m: return None
    q = f"\\dfrac{{\\sin {k+m}\\alpha + \\sin {abs(k-m) if k-m != 1 else ''}\\alpha}}{{\\cos {k+m}\\alpha + \\cos {abs(k-m) if k-m != 1 else ''}\\alpha}}".replace("\\sin 0\\alpha", "0")
    if k <= m: return None
    ans = f"$\\operatorname{{tg}} {k if k > 1 else ''}\\alpha$"
    return mc(R, f"${q}$ ni soddalashtiring.", ans, [f"$\\operatorname{{ctg}} {k}\\alpha$", f"$\\operatorname{{tg}} {m if m > 1 else ''}\\alpha$", f"$\\operatorname{{tg}} {k+m}\\alpha$"], f"$\\dfrac{{2\\sin {k}\\alpha \\cos {m if m > 1 else ''}\\alpha}}{{2\\cos {k}\\alpha \\cos {m if m > 1 else ''}\\alpha}} = \\operatorname{{tg}} {k}\\alpha$.")

# ---------- 13.2.6 Qiymatlar sohasi
def t1326a(R):
    a1, b1 = ri(R, -5, 5, (0,)), ri(R, -6, 6)
    f = R.choice(["sin", "cos"])
    lo, hi = b1 - abs(a1), b1 + abs(a1)
    return mc(R, f"$y = {lx(a1*sp.Symbol('F')+b1).replace('F', f'\\{f} x')}$ funksiyaning qiymatlar sohasini toping.", I(sp.Interval(lo, hi)), [I(sp.Interval(-abs(a1), abs(a1))), I(sp.Interval(b1 - 1, b1 + 1)), I(sp.Interval(lo - 1, hi + 1)), I(sp.Interval(-hi, -lo)) if lo != -hi else I(sp.Interval(lo, hi + 2)), I(sp.Interval(lo + 1, hi + 1))], f"$-1 \\le \\{f} x \\le 1$ dan: $[{lo}; {hi}]$.")
def t1326b(R):
    p, q, h = R.choice(TRI); k = ri(R, 1, 3)
    A, B = p * k, q * k
    mx = h * k
    w = R.choice(["katta", "kichik"])
    v = mx if w == "katta" else -mx
    return mc(R, f"$y = {A}\\sin x + {B}\\cos x$ funksiyaning eng {w} qiymatini toping.", v, [A + B if w == "katta" else -(A + B), -v, max(A, B) if w == "katta" else -max(A, B)], f"$\\pm\\sqrt{{{A}^2 + {B}^2}} = \\pm {mx}$.")
def t1326c(R):
    a1 = ri(R, 1, 5); b1 = ri(R, -4, 6)
    v = b1 - a1
    return mc(R, f"$y = {b1} - {a1}\\sin^2 x$ funksiyaning eng kichik qiymatini toping." if b1 else f"$y = -{a1}\\sin^2 x$ funksiyaning eng kichik qiymatini toping.", v, [b1 + a1, b1, b1 - 2 * a1], f"$\\sin^2 x = 1$ da: ${b1} - {a1} = {v}$.")

# ---------- 13.3 Teskari trig
INV = [("\\arcsin", sp.asin, [0, sp.Rational(1, 2), -sp.Rational(1, 2), sp.sqrt(2) / 2, -sp.sqrt(2) / 2, sp.sqrt(3) / 2, -sp.sqrt(3) / 2, 1, -1]),
       ("\\arccos", sp.acos, [0, sp.Rational(1, 2), -sp.Rational(1, 2), sp.sqrt(2) / 2, -sp.sqrt(2) / 2, sp.sqrt(3) / 2, -sp.sqrt(3) / 2, 1, -1]),
       ("\\operatorname{arctg}", sp.atan, [0, 1, -1, sp.sqrt(3), -sp.sqrt(3), sp.sqrt(3) / 3, -sp.sqrt(3) / 3])]
def t133a(R):
    name, f, vals = R.choice(INV); a_ = R.choice(vals)
    v = f(a_)
    return mc(R, f"${name}\\left({lx(a_)}\\right)$ ni hisoblang.", v, [-v if v else PI / 2, PI - v if PI - v != v else PI / 3, v + PI], f"Qiymat {'$[-\\frac{\\pi}{2}; \\frac{\\pi}{2}]$' if name != '\\arccos' else '$[0; \\pi]$'} oralig'ida olinadi: ${lx(v)}$.")
def t133b(R):
    p, q, h = R.choice(TRI)
    c = sp.Rational(q, h); s = sp.Rational(p, h)
    return mc(R, f"$\\sin\\left(\\arccos {lx(c)}\\right)$ ni hisoblang.", s, [-s, c, sp.Rational(p, q)], f"$\\arccos {lx(c)} \\in [0; \\pi]$, u yerda sinus musbat: $\\sqrt{{1 - {lx(c*c)}}} = {lx(s)}$.")
def t133c(R):
    a1 = R.choice([sp.Rational(1, 2), sp.sqrt(2) / 2, sp.sqrt(3) / 2, 0])
    return mc(R, f"$\\arcsin {lx(a1)} + \\arccos {lx(a1)}$ ni hisoblang.", PI / 2, [PI, 0, PI / 4], "Har doim $\\arcsin a + \\arccos a = \\dfrac{\\pi}{2}$.")

# ---------- 13.4 Tenglamalar
def count_roots(expr, lo, hi, step=2000):
    f = sp.lambdify(x, expr, "math")
    xs = [lo + (hi - lo) * i / step for i in range(step + 1)]
    sols = set()
    for r in sp.solveset(expr, x, sp.Interval.Ropen(lo, hi)):
        sols.add(round(float(r), 9))
    return len(sols)
def t134a(R):
    f = R.choice(["sin", "cos"]); c = R.choice([0, sp.Rational(1, 2), -sp.Rational(1, 2), sp.sqrt(2) / 2, -sp.sqrt(3) / 2, 1, -1, sp.sqrt(3) / 2]); k = R.choice([1, 2, 3])
    e = {"sin": sp.sin, "cos": sp.cos}[f](k * x) - c
    n = len(sp.solveset(e, x, sp.Interval.Ropen(0, 2 * PI)))
    return mc(R, f"$\\{f} {k if k > 1 else ''}x = {lx(c)}$ tenglamaning $[0; 2\\pi)$ dagi ildizlari nechta?", n, [n + 1, n * 2, n - 1 if n > 1 else n + 2], f"$[0; 2\\pi)$ da ${k if k > 1 else ''}x$ ${k}$ marta to'liq aylanadi; ildizlar soni ${n}$.")
def t134b(R):
    c = R.choice([0, 1, -1, sp.sqrt(3), -sp.sqrt(3), sp.sqrt(3) / 3])
    base = sp.atan(c)
    return mc(R, f"$\\operatorname{{tg}} x = {lx(c)}$ tenglamaning umumiy yechimi?", f"$x = {lx(base)} + \\pi n$" if base else "$x = \\pi n$", [f"$x = {lx(base)} + 2\\pi n$" if base else "$x = 2\\pi n$", f"$x = {lx(-base)} + \\pi n$" if base else "$x = \\dfrac{\\pi}{2} + \\pi n$", f"$x = \\pm {lx(base)} + 2\\pi n$" if base else "$x = \\dfrac{\\pi n}{2}$"], f"$x = \\operatorname{{arctg}}({lx(c)}) + \\pi n$.")
def t134c(R):
    f = R.choice(["sin", "cos"]); c = R.choice([sp.Rational(1, 2), sp.sqrt(2) / 2, sp.sqrt(3) / 2, -sp.Rational(1, 2)])
    e = {"sin": sp.sin, "cos": sp.cos}[f](x) - c
    roots = sorted(sp.solveset(e, x, sp.Interval.Ropen(0, 2 * PI)), key=float)
    v = sp.nsimplify(sum(roots))
    return mc(R, f"$\\{f} x = {lx(c)}$ tenglamaning $[0; 2\\pi)$ dagi ildizlari yig'indisini toping.", v, [v / 2, v + PI, roots[0]], f"Ildizlar: ${'; '.join(lx(r) for r in roots)}$; yig'indisi ${lx(v)}$.")
def t134d(R):
    c = R.choice([2, 3, sp.Rational(3, 2), sp.Rational(5, 4), -2, sp.Rational(-4, 3)])
    f = R.choice(["sin", "cos"])
    return mc(R, f"$\\{f} x = {lx(c)}$ tenglama nechta ildizga ega?", "ildizi yo'q", ["$1$ ta", "$2$ ta", "cheksiz ko'p"], f"$|\\{f} x| \\le 1$, ${lx(c)}$ esa bu oraliqdan tashqarida.")

# ---------- 13.5 Tengsizliklar
def t135a(R):
    f = R.choice(["sin", "cos"]); c = R.choice([0, sp.Rational(1, 2), -sp.Rational(1, 2), sp.sqrt(2) / 2, sp.sqrt(3) / 2, -sp.sqrt(2) / 2]); op = R.choice([">", "<"])
    fun = {"sin": sp.sin, "cos": sp.cos}[f]
    S = solveset(fun(x) > c if op == ">" else fun(x) < c) if False else sp.solveset(fun(x) - c > 0 if op == ">" else fun(x) - c < 0, x, sp.Interval(0, 2 * PI))
    L_ = sp.nsimplify(S.measure)
    return mc(R, f"$\\{f} x {op} {lx(c)}$ tengsizlik yechimlarining $[0; 2\\pi]$ dagi umumiy uzunligini toping.", L_, [2 * PI - L_ if 2 * PI - L_ != L_ else PI / 2, L_ / 2, L_ + PI / 3], f"Yechim to'plami: ${ivs(S)}$; uzunligi ${lx(L_)}$.")
def t135b(R):
    c = R.choice([2, sp.Rational(3, 2), -2, sp.Rational(-5, 4)]); f = R.choice(["sin", "cos"]); op = R.choice(["<", ">"])
    allx = (op == "<" and c > 1) or (op == ">" and c < -1)
    return mc(R, f"$\\{f} x {op} {lx(c)}$ tengsizlikning yechimi?", "barcha haqiqiy sonlar" if allx else "yechim yo'q", ["yechim yo'q" if allx else "barcha haqiqiy sonlar", f"$x = \\dfrac{{\\pi}}{{2}} + 2\\pi n$", "$x \\in [0; \\pi]$"], f"$-1 \\le \\{f} x \\le 1$ har doim.")
def t135c(R):
    c = R.choice([1, -1, sp.sqrt(3), sp.sqrt(3) / 3, 0]); op = R.choice([">", "<"])
    b = sp.atan(c)
    S = sp.Interval.open(b, PI / 2) if op == ">" else sp.Interval.open(-PI / 2, b)
    return mc(R, f"$\\operatorname{{tg}} x {op} {lx(c)}$ ning $\\left(-\\dfrac{{\\pi}}{{2}}; \\dfrac{{\\pi}}{{2}}\\right)$ dagi yechimi?", I(S), [I(sp.Interval.open(-PI / 2, b) if op == ">" else sp.Interval.open(b, PI / 2)), I(sp.Interval.open(-b, PI / 2)) if b else I(sp.Interval.open(PI / 4, PI / 2)), I(sp.Interval.open(b, PI)) if op == ">" else I(sp.Interval.open(-PI, b))], f"Tangens o'suvchi, $\\operatorname{{tg}} {lx(b)} = {lx(c)}$.")

# ---------- 13.6 Aralash
def t136a(R):
    A = R.choice([10, 15, 20, 25, 35, 40, 50, 55, 70, 80]); f = R.choice(["s", "c"])
    if f == "s":
        q = f"\\sin^2 {deg(90+A)} + \\sin^2 {deg(A)}"
    else:
        q = f"\\cos^2 {deg(180-A)} + \\sin^2 {deg(180+A)}"
    return mc(R, f"${q}$ ni hisoblang.", 1, [0, 2, sp.Rational(1, 2)], "Keltirish formulalari bilan $\\cos^2 + \\sin^2$ ko'rinishiga keladi: $1$.")
def t136b(R):
    A = R.choice([10, 20, 25, 35, 40, 50, 65, 80]); k = ri(R, 1, 4)
    return mc(R, f"${k if k > 1 else ''}\\operatorname{{tg}} {deg(A)} \\cdot \\operatorname{{tg}} {deg(90-A)}$ ni hisoblang.", k, [0, k * k + 1, sp.Rational(k, 2) if k > 1 else 2], f"$\\operatorname{{tg}} {deg(90-A)} = \\operatorname{{ctg}} {deg(A)}$; ko'paytma ${k}$.")
def t136c(R):
    s = R.choice([sp.Rational(6, 5), sp.Rational(7, 5), sp.Rational(1, 2), sp.Rational(4, 3), sp.Rational(1, 3), sp.Rational(5, 4), sp.Rational(9, 8)])
    v = s * s - 1
    return mc(R, f"$\\sin x + \\cos x = {lx(s)}$ bo'lsa, $\\sin 2x$ ni toping.", v, [s * s, 1 - s * s, 2 * s], f"Kvadratga ko'taramiz: $1 + \\sin 2x = {lx(s*s)}$, $\\sin 2x = {lx(v)}$.")

# ---------- 14.1 Hosila
def rpoly(R, deg_=3):
    return sum(ri(R, -6, 6) * x ** k for k in range(deg_)) + ri(R, -3, 3, (0,)) * x ** deg_
def t141a(R):
    p = rpoly(R, ri(R, 2, 4)); x0 = ri(R, -3, 3)
    v = sp.diff(p, x).subs(x, x0)
    return mc(R, f"$f(x) = {lx(p)}$ bo'lsa, $f'({x0})$ ni toping.", v, [p.subs(x, x0) if p.subs(x, x0) != v else v + 3, -v if v else 2, v + 1], f"$f'(x) = {lx(sp.diff(p, x))}$; $f'({x0}) = {v}$.")
def t141b(R):
    p = rpoly(R, ri(R, 2, 4))
    d = sp.diff(p, x)
    return mc(R, f"$f(x) = {lx(p)}$ ning hosilasini toping.", d, [sp.diff(p, x) + p.subs(x, 0) if p.subs(x, 0) else d + 1, sp.expand(d * x), sp.expand(sp.diff(p, x, 2))], "Har bir hadni alohida differensiallaymiz: $" + lx(d) + "$.")
def t141c(R):
    k, n = ri(R, 1, 5), ri(R, 2, 4); x0 = ri(R, 1, 3)
    p = k * x ** n * (x + ri(R, -3, 3, (0,)))
    v = sp.diff(p, x).subs(x, x0)
    return mc(R, f"$f(x) = {lx(p)}$ bo'lsa, $f'({x0})$ ni toping.", v, [sp.diff(k * x ** n, x).subs(x, x0) * sp.diff(p / (k * x ** n), x).subs(x, x0), v + k, p.subs(x, x0)], f"$f'(x) = {lx(sp.expand(sp.diff(p, x)))}$; $f'({x0}) = {v}$.")
def t141d(R):
    k = ri(R, 2, 9); x0 = R.choice([1, 4, 9, 16])
    v = sp.diff(k * sp.sqrt(x), x).subs(x, x0)
    return mc(R, f"$f(x) = {k}\\sqrt{{x}}$ bo'lsa, $f'({x0})$ ni toping.", v, [k * sp.sqrt(x0), v * 2, v / 2], f"$f'(x) = \\dfrac{{{k}}}{{2\\sqrt{{x}}}}$; $f'({x0}) = {lx(v)}$.")

# ---------- 14.1.1 Murakkab
def t1411a(R):
    k, b1, n = ri(R, 2, 4), ri(R, -3, 3), ri(R, 2, 4); x0 = ri(R, -1, 1)
    p = (k * x + b1) ** n
    v = sp.diff(p, x).subs(x, x0)
    return mc(R, f"$f(x) = ({lx(k*x+b1)})^{n}$ bo'lsa, $f'({x0})$ ni toping.", v, [sp.Integer(n) * (k * x0 + b1) ** (n - 1), v * k, v + 1], f"$f'(x) = {n} \\cdot {k}({lx(k*x+b1)})^{{{n-1}}}$; $f'({x0}) = {v}$.")
def t1411b(R):
    k = ri(R, -4, 4, (0,)); x0 = 0; c = ri(R, 1, 4)
    v = c * k
    return mc(R, f"$f(x) = {c if c > 1 else ''}e^{{{lx(k*x)}}}$ bo'lsa, $f'(0)$ ni toping.", v, [c, k, sp.E * v], f"$f'(x) = {v}e^{{{lx(k*x)}}}$; $x = 0$ da ${v}$.")
def t1411c(R):
    k, b1 = ri(R, 1, 5), ri(R, 1, 6); x0 = ri(R, 0, 4)
    v = sp.Rational(k, k * x0 + b1)
    return mc(R, f"$f(x) = \\ln({lx(k*x+b1)})$ bo'lsa, $f'({x0})$ ni toping.", v, [sp.Rational(1, k * x0 + b1) if k > 1 else v + 1, sp.log(k * x0 + b1), k], f"$f'(x) = \\dfrac{{{k}}}{{{lx(k*x+b1)}}}$; $f'({x0}) = {lx(v)}$.")
def t1411d(R):
    k = ri(R, 2, 5); f = R.choice(["sin", "cos"])
    d = k * sp.cos(k * x) if f == "sin" else -k * sp.sin(k * x)
    return mc(R, f"$y = \\{f} {k}x$ ning hosilasini toping.", d, [-d, d / k, sp.cos(k * x) if f == "sin" else -sp.sin(k * x) * 1 + 0 if False else (sp.cos(k * x) if f == "sin" else -sp.sin(k * x))], f"Ichki funksiya hosilasi ${k}$ ga ko'paytiriladi: ${lx(d)}$.")

# ---------- 14.2 Tekshirish
def t142a(R):
    r1, r2 = sorted(R.sample(range(-4, 5), 2)); a1 = R.choice([1, 3])
    # f'(x) = 3a(x-r1)(x-r2)
    f = sp.integrate(3 * a1 * (x - r1) * (x - r2), x)
    if any(c.q != 1 for c in sp.Poly(f, x).coeffs()): return None
    return mc(R, f"$f(x) = {lx(f)}$ funksiyaning maksimum nuqtasini toping.", r1, [r2, -r1 if r1 else r2 + 1, sp.Rational(r1 + r2, 2) if sp.Rational(r1 + r2, 2) not in (r1, r2) else r1 - 1], f"$f'(x) = {lx(sp.factor(sp.diff(f, x)))}$; ${r1}$ da ishora $+ \\to -$: maksimum.")
def t142b(R):
    h = ri(R, -4, 4); a1 = ri(R, 1, 3); k = ri(R, -9, 9)
    f = sp.expand(a1 * (x - h) ** 2 + k)
    lo, hi = h - ri(R, 1, 3), h + ri(R, 1, 3)
    vals = {t: f.subs(x, t) for t in (lo, h, hi)}
    v = max(vals.values())
    return mc(R, f"$f(x) = {lx(f)}$ funksiyaning $[{lo}; {hi}]$ kesmadagi eng katta qiymatini toping.", v, [k, min(vals[lo], vals[hi]) if min(vals[lo], vals[hi]) != v else v + 1, v - 1], f"Kritik nuqta $x = {h}$; $f({lo}) = {vals[lo]}$, $f({h}) = {vals[h]}$, $f({hi}) = {vals[hi]}$; eng kattasi ${v}$.")
def t142c(R):
    h = ri(R, -6, 6); a1 = R.choice([1, -1]) * ri(R, 1, 3)
    f = sp.expand(a1 * (x - h) ** 2 + ri(R, -9, 9))
    dec_ = sp.Interval.open(-sp.oo, h) if a1 > 0 else sp.Interval.open(h, sp.oo)
    return mc(R, f"$f(x) = {lx(f)}$ funksiya qaysi oraliqda kamayadi?", I(dec_), [I(sp.Interval.open(h, sp.oo) if a1 > 0 else sp.Interval.open(-sp.oo, h)), I(sp.Interval.open(-sp.oo, -h)) if h else I(sp.Interval.open(-sp.oo, 1)), I(sp.Interval.open(-sp.oo, sp.oo))], f"$f'(x) = {lx(sp.diff(f, x))} < 0$: ${ivs(dec_)}$.")
def t142d(R):
    k = ri(R, 1, 6)
    f = x + sp.Integer(k * k) / x
    return mc(R, f"$f(x) = x + \\dfrac{{{k*k}}}{{x}}$ ($x > 0$) funksiyaning eng kichik qiymatini toping.", 2 * k, [k, k * k, 2 * k * k], f"$f'(x) = 1 - \\dfrac{{{k*k}}}{{x^2}} = 0$, $x = {k}$; $f({k}) = {2*k}$.")

# ---------- 14.3 Geometrik/mexanik ma'no
def t143a(R):
    p = rpoly(R, ri(R, 2, 3)); x0 = ri(R, -2, 3)
    k = sp.diff(p, x).subs(x, x0); y0 = p.subs(x, x0)
    t = sp.expand(y0 + k * (x - x0))
    return mc(R, f"$y = {lx(p)}$ grafigiga $x_0 = {x0}$ nuqtada o'tkazilgan urinma tenglamasini toping.", f"$y = {lx(t)}$", [f"$y = {lx(sp.expand(y0 + k * (x + x0)))}$" if x0 else f"$y = {lx(sp.expand(k * x - y0))}$", f"$y = {lx(sp.expand(k * x + y0 + 1))}$", f"$y = {lx(sp.expand(-k * x + y0 + k * x0))}$" if k else f"$y = {lx(t + 2)}$", f"$y = {lx(t - 3)}$", f"$y = {lx(sp.expand(t + x))}$"], f"$f({x0}) = {y0}$, $f'({x0}) = {k}$: $y = {y0} {sg(k)}(x {sg(-x0)})$.")
def t143b(R):
    s = rpoly(R, 3); t0 = ri(R, 1, 4)
    v = sp.diff(s, x).subs(x, t0)
    st = lx(s).replace("x", "t")
    return mc(R, f"Moddiy nuqta $s(t) = {st}$ qonun bo'yicha harakatlanadi. $t = {t0}$ dagi tezlikni toping.", v, [s.subs(x, t0), sp.diff(s, x, 2).subs(x, t0) if sp.diff(s, x, 2).subs(x, t0) != v else v + 2, v + 1], f"$v(t) = s'(t) = {lx(sp.diff(s, x)).replace('x', 't')}$; $v({t0}) = {v}$.")
def t143c(R):
    s = rpoly(R, 3); t0 = ri(R, 0, 4)
    v = sp.diff(s, x, 2).subs(x, t0)
    return mc(R, f"$s(t) = {lx(s).replace('x', 't')}$ bo'lsa, $t = {t0}$ dagi tezlanishni toping.", v, [sp.diff(s, x).subs(x, t0) if sp.diff(s, x).subs(x, t0) != v else v + 3, v * 2 if v else 1, v + 1], f"$a(t) = s''(t) = {lx(sp.diff(s, x, 2)).replace('x', 't')}$; $a({t0}) = {v}$.")
def t143d(R):
    a1, b1 = ri(R, 1, 3), ri(R, -6, 6); k = ri(R, -8, 8)
    # y = a x^2 + b x, urinma y = kx + c ga parallel: 2a x0 + b = k
    x0 = sp.Rational(k - b1, 2 * a1)
    return mc(R, f"$y = {lx(a1*x**2+b1*x)}$ grafigiga o'tkazilgan qaysi urinma $y = {lx(k*x+1)}$ to'g'ri chiziqqa parallel? Urinish nuqtasi abssissasini toping.", x0, [-x0 if x0 else 1, sp.Rational(k, 2 * a1) if sp.Rational(k, 2 * a1) != x0 else x0 + 1, k - b1], f"$y' = {lx(2*a1*x+b1)} = {k}$, $x_0 = {lx(x0)}$.")

# ---------- 14.4 Boshlang'ich
def t144a(R):
    p = rpoly(R, ri(R, 1, 3))
    F_ = sp.integrate(p, x)
    if any(c.q != 1 for c in sp.Poly(F_, x).coeffs()): return None
    return mc(R, f"$f(x) = {lx(p)}$ ning boshlang'ich funksiyalaridan birini toping.", F_, [sp.diff(p, x), sp.expand(p * x), F_ + x ** 2], f"Har bir hadni integrallaymiz: $" + lx(F_) + "$ (tekshirish: hosilasi $f(x)$).")
def t144b(R):
    a1, b1 = ri(R, 1, 4) * 2, ri(R, -6, 6); x0, y0 = ri(R, -2, 3), ri(R, -9, 9)
    Fp = sp.integrate(a1 * x + b1, x)
    C = y0 - Fp.subs(x, x0)
    return mc(R, f"$f(x) = {lx(a1*x+b1)}$ ning $M({x0}; {y0})$ nuqtadan o'tuvchi boshlang'ich funksiyasi uchun $C$ ni toping.", C, [y0, -C if C else 2, C + 1], f"$F(x) = {lx(Fp)} + C$; $F({x0}) = {Fp.subs(x, x0)} + C = {y0}$, $C = {C}$.")
def t144c(R):
    k = ri(R, 2, 5); f = R.choice(["sin", "cos", "exp"])
    if f == "sin": g, F_, W = sp.sin(k * x), -sp.cos(k * x) / k, [sp.cos(k * x) / k, -k * sp.cos(k * x), -sp.cos(k * x)]
    elif f == "cos": g, F_, W = sp.cos(k * x), sp.sin(k * x) / k, [-sp.sin(k * x) / k, k * sp.sin(k * x), sp.sin(k * x)]
    else: g, F_, W = sp.exp(k * x), sp.exp(k * x) / k, [k * sp.exp(k * x), sp.exp(k * x), sp.exp(k * x) / (k + 1)]
    assert sp.simplify(sp.diff(F_, x) - g) == 0
    return mc(R, f"$\\int {lx(g)}\\,dx$ ni toping (o'zgarmas $C$ yozilmagan).", F_, W, f"Hosilasi bilan tekshiramiz: $\\left({lx(F_)}\\right)' = {lx(g)}$.")

# ---------- 14.4.1 Aniq integral
def t1441a(R):
    p = rpoly(R, ri(R, 1, 3)); a1, b1 = sorted(R.sample(range(-2, 4), 2))
    v = sp.integrate(p, (x, a1, b1))
    return mc(R, f"$\\int_{{{a1}}}^{{{b1}}} ({lx(p)})\\,dx$ ni hisoblang.", v, [-v if v else 1, sp.integrate(p, (x, 0, b1)) if a1 and sp.integrate(p, (x, 0, b1)) != v else v + 2, v + 1], f"Nyuton–Leybnits: $F({b1}) - F({a1}) = {lx(v)}$.")
def t1441b(R):
    k = ri(R, 1, 4)
    v = sp.integrate(k * k - x ** 2, (x, -k, k))
    return mc(R, f"$y = x^2$ va $y = {k*k}$ chiziqlar bilan chegaralangan figura yuzini toping.", v, [v / 2, sp.Integer(2 * k * k * k), v * 2], f"$\\int_{{-{k}}}^{{{k}}} ({k*k} - x^2)\\,dx = {lx(v)}$.")
def t1441c(R):
    n = ri(R, 1, 3); b1 = R.choice([1, 2, 3])
    v = sp.integrate(x ** n, (x, 0, b1))
    return mc(R, f"$y = x^{{{n}}}$, $x = {b1}$ va $Ox$ o'qi bilan chegaralangan figura yuzini toping." if n > 1 else f"$y = x$, $x = {b1}$ va $Ox$ o'qi bilan chegaralangan figura yuzini toping.", v, [sp.Integer(b1) ** n, v * 2, sp.Integer(b1) ** (n + 1)], f"$\\int_0^{{{b1}}} x^{{{n}}}\\,dx = \\dfrac{{{b1}^{{{n+1}}}}}{{{n+1}}} = {lx(v)}$.")
def t1441d(R):
    m = ri(R, 1, 3); f = R.choice(["sin", "cos"])
    up = m * PI if f == "sin" else PI / 2
    g = sp.sin(x) if f == "sin" else sp.cos(x)
    v = sp.integrate(g, (x, 0, up))
    return mc(R, f"$\\int_0^{{{lx(up)}}} \\{f} x\\,dx$ ni hisoblang.", v, [v + 1, -v if v else 1, up], f"$\\left[{lx(sp.integrate(g, x))}\\right]_0^{{{lx(up)}}} = {lx(v)}$.")

# ---------- 14.5 Maxsus usullar
def t145a(R):
    b2 = R.choice([2, 3, 5]); r = ri(R, 0, 3)
    c = b2 ** r + r
    return mc(R, f"${b2}^x + x = {c}$ tenglamani yeching.", r, [r + 1, c, r - 1 if r else 2], f"Chap tomon o'suvchi — ildiz yagona; $x = {r}$: ${b2**r} + {r} = {c}$.")
def t145b(R):
    n = R.choice([1, 3, 5, 7]); k = ri(R, 1, 5)
    return mc(R, f"$\\int_{{-{k}}}^{{{k}}} x^{{{n}}}\\,dx$ ni hisoblang.", 0, [sp.integrate(x ** n, (x, 0, k)) * 2, sp.Integer(k) ** (n + 1), sp.Integer(2 * k)], f"$x^{{{n}}}$ toq funksiya, oraliq simmetrik — integral $0$.")
def t145c(R):
    p, q = ri(R, -9, 9), ri(R, -9, 9)
    return mc(R, f"$|x {sg(-p)}| + (y {sg(-q)})^2 = 0$ bo'lsa, $x + y$ ni toping.", p + q, [p - q if p - q != p + q else p + q + 1, -(p + q) if p + q else 2, p * q if p * q != p + q else p + q + 3], f"Ikkala qo'shiluvchi manfiy emas, yig'indi $0$: $x = {p}$, $y = {q}$.")
def t145d(R):
    n = R.choice([3, 5, 7]); r = ri(R, -2, 3)
    c = r ** n + r
    return mc(R, f"$x^{{{n}}} + x = {c}$ tenglamaning haqiqiy ildizini toping.", r, [r + 1, -r if r else 1, c], f"$x^{{{n}}} + x$ o'suvchi — ildiz yagona; $x = {r}$ mos keladi.")

GEN = {
 "11.1": [t111a, t111b, t111c, t111d], "11.2": [t112a, t112b, t112c, t112d], "11.3": [t113a, t113b, t113c],
 "12.1": [t121a, t121b, t121c, t121d], "12.1.1": [t1211a, t1211b, t1211c, t1211d, t1211e], "12.2": [t122a, t122b, t122c, t122d], "12.3": [t123a, t123b, t123c],
 "13.1": [t131a, t131b, t131c], "13.2": [t132a, t132b, t132c], "13.2.1": [t1321a, t1321b, t1321c], "13.2.2": [t1322a, t1322b, t1322c],
 "13.2.3": [t1323a, t1323b, t1323c], "13.2.4": [t1324a, t1324b, t1324c, t1324d], "13.2.5": [t1325a, t1325b, t1325c], "13.2.6": [t1326a, t1326b, t1326c],
 "13.3": [t133a, t133b, t133c], "13.4": [t134a, t134b, t134c, t134d], "13.5": [t135a, t135b, t135c], "13.6": [t136a, t136b, t136c],
 "14.1": [t141a, t141b, t141c, t141d], "14.1.1": [t1411a, t1411b, t1411c, t1411d], "14.2": [t142a, t142b, t142c, t142d],
 "14.3": [t143a, t143b, t143c, t143d], "14.4": [t144a, t144b, t144c], "14.4.1": [t1441a, t1441b, t1441c, t1441d], "14.5": [t145a, t145b, t145c, t145d],
}
