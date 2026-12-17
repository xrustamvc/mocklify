from gen import *

def sg(n, first=False):
    """Hadni ishorasi bilan: 5 -> '+ 5', -5 -> '- 5'."""
    n = sp.sympify(n)
    if first: return lx(n)
    return f"- {lx(-n)}" if n < 0 else f"+ {lx(n)}"
def lin_s(k, b):  # kx + b
    k, b = sp.sympify(k), sp.sympify(b)
    return lx(k * x + b)
def rel(op, v): return f"$x {op} {lx(v)}$"
def ivs(S):
    """sympy to'plamini o'zbekcha oraliq yozuviga aylantiradi."""
    if isinstance(S, sp.Union): return " \\cup ".join(ivs(s) for s in S.args)
    if isinstance(S, sp.FiniteSet): return "\\{" + "; ".join(lx(e) for e in sorted(S)) + "\\}"
    if S == sp.S.Reals: return "(-\\infty; +\\infty)"
    if S is sp.S.EmptySet: return "\\varnothing"
    l = "(" if S.left_open or S.start == -sp.oo else "["; r = ")" if S.right_open or S.end == sp.oo else "]"
    st = "-\\infty" if S.start == -sp.oo else lx(S.start); en = "+\\infty" if S.end == sp.oo else lx(S.end)
    return f"{l}{st}; {en}{r}"
def I(S): return f"${ivs(S)}$"
def solveset(e): return sp.solve_univariate_inequality(e, x, relational=False)

# ---------- 4.1 Ayniyat va tenglama
def t41a(R):
    k = ri(R, 2, 9); m = ri(R, -9, 9, (0,))
    return mc(R, f"$a$ ning qaysi qiymatida $ax {sg(k*m)} = {k}(x {sg(m)})$ tenglik ayniyat bo'ladi?", k, [k * m, m, -k], f"$\\;{k}(x {sg(m)}) = {k}x {sg(k*m)}$; tenglik har qanday $x$ da bajarilishi uchun $a = {k}$.")
def t41b(R):
    k = ri(R, 2, 7); m, r = ri(R, -9, 9, (0,)), ri(R, -9, 9)
    if r == k * m or r == 0: return None
    return mc(R, f"${k}(x {sg(m)}) = {k}x {sg(r)}$ tenglama nechta ildizga ega?", "ildizi yo'q", ["$1$ ta", "$2$ ta", "cheksiz ko'p"], f"Qavsni ochsak ${k}x {sg(k*m)} = {k}x {sg(r)}$, ya'ni ${k*m} = {r}$ — noto'g'ri tenglik. Ildiz yo'q.")
def t41c(R):
    k = ri(R, 2, 7); m = ri(R, -9, 9, (0,))
    return mc(R, f"${k}(x {sg(m)}) - {k}x = {k*m}$ tenglama nechta ildizga ega?", "cheksiz ko'p", ["ildizi yo'q", "$1$ ta", "$2$ ta"], f"Soddalashtirsak ${k*m} = {k*m}$ — har qanday $x$ da to'g'ri. Ildizlar cheksiz ko'p (ayniyat).")
def t41d(R):
    r = ri(R, -9, 9); k = ri(R, 2, 6); m = ri(R, -9, 9)
    rhs = k * r + m
    return mc(R, f"$x = {r}$ soni qaysi tenglamaning ildizi?", f"${k}x {sg(m)} = {rhs}$", [f"${k}x {sg(m)} = {rhs+k}$", f"${k}x {sg(-m)} = {rhs}$" if m else f"${k}x = {rhs+1}$", f"${k}x {sg(m)} = {-rhs if rhs else 1}$", f"${k}x {sg(m)} = {rhs-k}$", f"${k}x {sg(m)} = {rhs+2*k}$"], f"$x = {r}$ ni qo'ysak: ${k} \\cdot ({r}) {sg(m)} = {rhs}$.")

# ---------- 4.2 Chiziqli tenglamalar
def t42a(R):
    r = ri(R, -9, 9); a1, c1 = ri(R, -7, 9, (0,)), ri(R, -7, 9, (0,))
    if a1 == c1: return None
    b1 = ri(R, -20, 20); d1 = a1 * r + b1 - c1 * r
    return mc(R, f"${lin_s(a1, b1)} = {lin_s(c1, d1)}$ tenglamani yeching.", r, [-r if r else 1, sp.Rational(d1 + b1, a1 - c1) if sp.Rational(d1 + b1, a1 - c1) != r else r + 1, r + 2], f"Noma'lumlarni bir tomonga yig'amiz: ${lx((a1-c1)*x)} = {d1-b1}$, $x = {r}$.")
def t42b(R):
    p, q = ri(R, 2, 6), ri(R, 2, 6)
    if p == q: return None
    r = p * q * ri(R, -3, 3, (0,)); s = sp.Rational(r, p) + sp.Rational(r, q)
    return mc(R, f"$\\dfrac{{x}}{{{p}}} + \\dfrac{{x}}{{{q}}} = {lx(s)}$ tenglamani yeching.", r, [r * 2, -r, sp.Rational(r, 2)], f"Ikkala tomonni ${p*q}$ ga ko'paytiramiz: ${q+p}x = {s*p*q}$, $x = {r}$.")
def t42c(R):
    r = ri(R, -6, 9); k = ri(R, 2, 5); m = ri(R, 1, 6); n = ri(R, 2, 5)
    rhs = k * (r - m) + n * r
    return mc(R, f"${k}(x - {m}) + {n}x = {rhs}$ tenglamani yeching.", r, [r + 1, sp.Rational(rhs + m, k + n), r - 2] if sp.Rational(rhs + m, k + n) != r else [r + 1, r - 1, r + 3], f"${k+n}x - {k*m} = {rhs}$, ${k+n}x = {rhs+k*m}$, $x = {r}$.")
def t42d(R):
    a_, b2 = ri(R, 2, 9), ri(R, -20, 20)
    r = sp.Rational(-b2, a_)
    if r.q == 1: return None
    return mc(R, f"${lin_s(a_, b2)} = 0$ tenglamani yeching.", r, [-r, sp.Rational(a_, -b2) if b2 else r + 1, sp.Rational(b2, a_) - 1], f"$x = -\\dfrac{{{b2}}}{{{a_}}} = {lx(r)}$.")

# ---------- 4.2.1 Proporsiya
def t421a(R):
    p, q = ri(R, 2, 9), ri(R, 2, 9); r = ri(R, -8, 12, (0,))
    k = sp.Rational(r + p, q)
    a1, a2 = ri(R, 2, 7), 0
    # (x + p) / a1 = (x - ?) ... sodda: (x + p)/q = c
    c = k
    if c.q != 1: return None
    return mc(R, f"$\\dfrac{{x {sg(p)}}}{{{q}}} = {c}$ tenglamani yeching.", r, [c * q + p, c - p, r + q], f"$x {sg(p)} = {c*q}$, $x = {r}$.")
def t421b(R):
    a_, b2 = ri(R, 2, 9), ri(R, 2, 9); r = ri(R, -8, 12)
    if a_ == b2: return None
    m = ri(R, 1, 7)
    # (x + m)/a = (x + n)/b ->  b(x+m) = a(x+n) -> n = (b(r+m) - a r)/a
    n = sp.Rational(b2 * (r + m) - a_ * r, a_)
    if n.q != 1 or n == 0: return None
    return mc(R, f"$\\dfrac{{x {sg(m)}}}{{{a_}}} = \\dfrac{{x {sg(n)}}}{{{b2}}}$ proporsiyadan $x$ ni toping.", r, [-r if r else 2, r + 1, r - 2], f"Chetki hadlar ko'paytmasi o'rta hadlar ko'paytmasiga teng: ${b2}(x {sg(m)}) = {a_}(x {sg(n)})$, $x = {r}$.")
def t421c(R):
    a_, b2 = ri(R, 2, 9), ri(R, 2, 9); tot = (a_ + b2) * ri(R, 3, 15)
    v = tot // (a_ + b2) * a_
    return mc(R, f"${tot}$ sonini ${a_} : {b2}$ nisbatda ikki qismga bo'ling. Kichik qism nechaga teng?" if a_ < b2 else f"${tot}$ sonini ${a_} : {b2}$ nisbatda bo'ling. Birinchi qismni toping.", v, [tot // (a_ + b2) * b2, tot // (a_ + b2), tot - v + 1], f"Bir ulush $\\dfrac{{{tot}}}{{{a_+b2}}} = {tot//(a_+b2)}$; birinchi qism ${a_} \\cdot {tot//(a_+b2)} = {v}$.")
def t421d(R):
    n1, t1 = ri(R, 2, 9), ri(R, 4, 20); n2 = ri(R, 2, 12, (n1,))
    v = sp.Rational(n1 * t1, n2)
    if v.q != 1: return None
    return mc(R, f"${n1}$ ta ishchi ishni ${t1}$ kunda bajaradi. Shu ishni ${n2}$ ta ishchi necha kunda bajaradi?", v, [sp.Rational(t1 * n2, n1), v + 1, t1], f"Teskari proporsionallik: $\\dfrac{{{n1} \\cdot {t1}}}{{{n2}}} = {v}$ kun.")

# ---------- 4.3 Kvadrat tenglamalar
def quad(R):
    r1, r2 = ri(R, -9, 9), ri(R, -9, 9)
    return r1, r2, sp.expand((x - r1) * (x - r2))
def t43a(R):
    r1, r2, e = quad(R)
    if r1 == r2: return None
    return mc(R, f"${lx(e)} = 0$ tenglamaning ildizlari yig'indisini toping.", r1 + r2, [-(r1 + r2), r1 * r2, r1 + r2 + 1], f"Viyet: $x_1 + x_2 = -b = {r1+r2}$ (ildizlar ${min(r1,r2)}$ va ${max(r1,r2)}$).")
def t43b(R):
    r1, r2, e = quad(R)
    if r1 == r2 or r1 * r2 == 0: return None
    return mc(R, f"${lx(e)} = 0$ tenglama ildizlari ko'paytmasini toping.", r1 * r2, [-(r1 * r2), r1 + r2, r1 * r2 + 1], f"Viyet: $x_1 x_2 = c = {r1*r2}$.")
def t43c(R):
    r1, r2, e = quad(R)
    if r1 == r2: return None
    k = ri(R, 2, 3)
    e2 = sp.expand(k * e)
    return mc(R, f"${lx(e2)} = 0$ tenglamaning katta ildizini toping.", max(r1, r2), [min(r1, r2), -max(r1, r2), max(r1, r2) + 1], f"${k}$ ga bo'lamiz: ${lx(e)} = 0$; ildizlar ${min(r1,r2)}$ va ${max(r1,r2)}$.")
def t43d(R):
    a_, b2, c = ri(R, 1, 4), ri(R, -9, 9), ri(R, -9, 9)
    D = b2 * b2 - 4 * a_ * c
    v = 2 if D > 0 else (1 if D == 0 else 0)
    return mc(R, f"${lx(a_*x**2 + b2*x + c)} = 0$ tenglama nechta haqiqiy ildizga ega?", f"${v}$ ta" if v else "ildizi yo'q", ["$2$ ta", "$1$ ta", "ildizi yo'q", "cheksiz ko'p"], f"$D = {b2}^2 - 4 \\cdot {a_} \\cdot ({c}) = {D}$ " + ("$> 0$: ikkita ildiz." if D > 0 else ("$= 0$: bitta ildiz." if D == 0 else "$< 0$: haqiqiy ildiz yo'q.")))
def t43e(R):
    r1, r2, e = quad(R)
    if r1 == r2: return None
    v = r1 * r1 + r2 * r2
    return mc(R, f"$x_1, x_2$ — ${lx(e)} = 0$ ning ildizlari. $x_1^2 + x_2^2$ ni toping.", v, [(r1 + r2) ** 2, v + 2 * r1 * r2 if r1 * r2 else v + 1, (r1 + r2) ** 2 + r1 * r2], f"$(x_1 + x_2)^2 - 2x_1x_2 = {(r1+r2)**2} - ({2*r1*r2}) = {v}$.")

# ---------- 4.3.1 Parametrli kvadrat
def t431a(R):
    k = ri(R, 1, 9)
    return mc(R, f"$a > 0$ ning qaysi qiymatida $x^2 - ax + {k*k} = 0$ tenglama bitta ildizga ega?", 2 * k, [k, k * k, 4 * k], f"$D = a^2 - {4*k*k} = 0$, $a = {2*k}$.")
def t431b(R):
    b2 = 2 * ri(R, 1, 7)
    v = (b2 // 2) ** 2 + 1
    return mc(R, f"$x^2 - {b2}x + a = 0$ tenglama haqiqiy ildizga ega bo'lmaydigan eng kichik butun $a$ ni toping.", v, [v - 1, b2, v + 1], f"$D = {b2*b2} - 4a < 0$, $a > {b2*b2//4}$; eng kichik butun ${v}$.")
def t431c(R):
    r = ri(R, -6, 6, (0,)); c = ri(R, -12, 12, (0,))
    # x = r ildiz: r^2 + a r + c = 0 -> a = -(r^2 + c)/r
    av = sp.Rational(-(r * r + c), r)
    if av.q != 1: return None
    other = sp.Rational(c, r)
    return mc(R, f"$x^2 + ax {sg(c)} = 0$ tenglamaning bir ildizi ${r}$ ga teng. Ikkinchi ildizini toping.", other, [-other, -r, other + 1], f"Viyet: $x_1 x_2 = {c}$, demak $x_2 = \\dfrac{{{c}}}{{{r}}} = {lx(other)}$.")
def t431d(R):
    s_ = ri(R, -8, 8, (0,)); p_ = ri(R, -8, 8, (0,))
    return mc(R, f"Ildizlari yig'indisi ${s_}$ ga, ko'paytmasi ${p_}$ ga teng bo'lgan keltirilgan kvadrat tenglama qaysi?", f"$x^2 {sg(-s_)}x {sg(p_)} = 0$", [f"$x^2 {sg(s_)}x {sg(p_)} = 0$", f"$x^2 {sg(-s_)}x {sg(-p_)} = 0$", f"$x^2 {sg(p_)}x {sg(-s_)} = 0$" if p_ != -s_ else f"$x^2 {sg(s_)}x {sg(-p_)} = 0$"], f"Viyet: $x^2 - (x_1 + x_2)x + x_1x_2 = 0$.")

# ---------- 4.4 Ratsional tenglamalar
def t44a(R):
    q, r = ri(R, -6, 6), ri(R, -6, 9)
    if r == q: return None
    k = ri(R, 2, 5); p = r - k * (r - q)
    return mc(R, f"$\\dfrac{{x {sg(-p)}}}{{x {sg(-q)}}} = {k}$ tenglamani yeching.", r, [q, -r if r else 1, r + 1], f"$x {sg(-p)} = {k}(x {sg(-q)})$, $x = {r}$; $x \\ne {q}$ — mos.")
def t44b(R):
    k = ri(R, 1, 8)
    return mc(R, f"$\\dfrac{{x^2 - {k*k}}}{{x - {k}}} = 0$ tenglamani yeching.", -k, [k, f"${k}$ va ${-k}$", 0], f"Surat nol: $x = \\pm {k}$, lekin $x \\ne {k}$ (maxraj nol bo'ladi). Javob: $x = {-k}$.")
def t44c(R):
    r1, r2 = ri(R, 1, 6), ri(R, 1, 6)
    if r1 == r2: return None
    s_, p_ = r1 + r2, r1 * r2
    return mc(R, f"$x + \\dfrac{{{p_}}}{{x}} = {s_}$ tenglama ildizlari yig'indisini toping.", s_, [p_, -s_, s_ + 1], f"$x^2 - {s_}x + {p_} = 0$; ildizlar ${r1}$ va ${r2}$, yig'indisi ${s_}$.")
def t44d(R):
    a_, b2 = ri(R, 1, 9), ri(R, 1, 9)
    if a_ == b2: return None
    # a/(x) = b/(x - 1) -> a(x-1) = b x -> x = a/(a-b)
    v = sp.Rational(a_, a_ - b2)
    if v in (0, 1): return None
    return mc(R, f"$\\dfrac{{{a_}}}{{x}} = \\dfrac{{{b2}}}{{x - 1}}$ tenglamani yeching.", v, [-v, sp.Rational(b2, b2 - a_) if sp.Rational(b2, b2 - a_) != v else v + 1, v + 2], f"${a_}(x - 1) = {b2}x$, $({a_-b2})x = {a_}$, $x = {lx(v)}$.")

# ---------- 4.5.1 Chiziqli sistema
def sysgen(R):
    xs, ys = ri(R, -6, 8), ri(R, -6, 8)
    while True:
        a1, b1, a2, b2 = [ri(R, -5, 6, (0,)) for _ in range(4)]
        if a1 * b2 - a2 * b1: break
    return xs, ys, (a1, b1, a1 * xs + b1 * ys), (a2, b2, a2 * xs + b2 * ys)
def eqtex(c): return f"{lx(c[0]*x + c[1]*y)} = {c[2]}"
def t451a(R):
    xs, ys, e1, e2 = sysgen(R)
    return mc(R, f"$\\begin{{cases}} {eqtex(e1)} \\\\ {eqtex(e2)} \\end{{cases}}$ sistemadan $x + y$ ni toping.", xs + ys, [xs - ys if xs - ys != xs + ys else xs + ys + 2, xs * ys if xs * ys != xs + ys else xs + ys + 3, xs + ys + 1], f"Yechim: $x = {xs}$, $y = {ys}$; $x + y = {xs+ys}$.")
def t451b(R):
    xs, ys, e1, e2 = sysgen(R)
    return mc(R, f"$\\begin{{cases}} {eqtex(e1)} \\\\ {eqtex(e2)} \\end{{cases}}$ sistemani yeching.", f"$({xs}; {ys})$", [f"$({ys}; {xs})$" if xs != ys else f"$({xs+1}; {ys})$", f"$({-xs}; {ys})$" if xs else f"$({xs}; {ys+1})$", f"$({xs}; {-ys})$" if ys else f"$({xs+2}; {ys})$", f"$({xs+1}; {ys-1})$", f"$({xs-1}; {ys+1})$"], f"Qo'shish yoki o'rniga qo'yish usuli: $x = {xs}$, $y = {ys}$.")
def t451c(R):
    s_, d_ = ri(R, -10, 14), ri(R, -10, 10)
    if (s_ + d_) % 2: return None
    xs, ys = (s_ + d_) // 2, (s_ - d_) // 2
    return mc(R, f"$x + y = {s_}$ va $x - y = {d_}$ bo'lsa, $xy$ ni toping.", xs * ys, [s_ * d_, xs + ys if xs + ys != xs * ys else xs * ys + 1, -(xs * ys) if xs * ys else 3], f"Qo'shsak $2x = {s_+d_}$, $x = {xs}$; $y = {ys}$; $xy = {xs*ys}$.")

# ---------- 4.5.2 Parametrli sistema
def t452a(R):
    p, q, k = ri(R, 1, 6), ri(R, 1, 6), ri(R, 2, 4)
    c1 = ri(R, 1, 9); c2 = k * c1 + ri(R, 1, 5)
    return mc(R, f"$a$ ning qaysi qiymatida $\\begin{{cases}} {lx(p*x+q*y)} = {c1} \\\\ {k*p}x + ay = {c2} \\end{{cases}}$ sistema yechimga ega emas?", k * q, [q, k * p, k * q + 1], f"Koeffitsiyentlar proporsional, ozod hadlar esa yo'q: $\\dfrac{{{p}}}{{{k*p}}} = \\dfrac{{{q}}}{{a}} \\ne \\dfrac{{{c1}}}{{{c2}}}$, $a = {k*q}$.")
def t452b(R):
    p, q, k = ri(R, 1, 6), ri(R, 1, 6), ri(R, 2, 4); c1 = ri(R, 1, 9)
    return mc(R, f"$a$ ning qaysi qiymatida $\\begin{{cases}} {lx(p*x+q*y)} = {c1} \\\\ {lx(k*p*x+k*q*y)} = a \\end{{cases}}$ sistema cheksiz ko'p yechimga ega?", k * c1, [c1, k * c1 + k, k * q], f"Ikkinchi tenglama birinchisining ${k}$ barobari bo'lishi kerak: $a = {k*c1}$.")
def t452c(R):
    p, q, k = ri(R, 1, 6), ri(R, 1, 6), ri(R, 2, 4)
    return mc(R, f"$a$ ning qaysi qiymatida $\\begin{{cases}} {lx(p*x+q*y)} = 1 \\\\ ax + {k*q}y = 2 \\end{{cases}}$ sistema yagona yechimga ega emas?", k * p, [p, k * q, k * p + 1], f"Determinant nol: ${p} \\cdot {k*q} - {q}a = 0$, $a = {k*p}$.")

# ---------- 4.5.3 Ikkinchi darajali sistema
def t453a(R):
    xs, ys = ri(R, -6, 8), ri(R, -6, 8)
    s_, p_ = xs + ys, xs * ys
    return mc(R, f"$x + y = {s_}$, $xy = {p_}$ bo'lsa, $x^2 + y^2$ ni toping.", s_ * s_ - 2 * p_, [s_ * s_ + 2 * p_, s_ * s_ - p_, s_ * s_], f"$(x + y)^2 - 2xy = {s_*s_} - ({2*p_}) = {s_*s_-2*p_}$.")
def t453b(R):
    xs, ys = ri(R, 1, 9), ri(R, 1, 9)
    if xs == ys: return None
    return mc(R, f"$\\begin{{cases}} x + y = {xs+ys} \\\\ xy = {xs*ys} \\end{{cases}}$ sistemaning yechimlari nechta?", "$2$ ta", ["$1$ ta", "$4$ ta", "yechimi yo'q"], f"$t^2 - {xs+ys}t + {xs*ys} = 0$: $t = {xs}$ yoki ${ys}$; yechimlar $({xs}; {ys})$ va $({ys}; {xs})$.")
def t453c(R):
    xs, ys = ri(R, -7, 7, (0,)), ri(R, -7, 7, (0,))
    d_ = xs - ys
    if d_ == 0: return None
    A = xs * xs - ys * ys
    return mc(R, f"$x^2 - y^2 = {A}$ va $x - y = {d_}$ bo'lsa, $x + y$ ni toping.", xs + ys, [A - d_, -(xs + ys) if xs + ys else 1, A + d_], f"$x^2 - y^2 = (x - y)(x + y)$: $x + y = \\dfrac{{{A}}}{{{d_}}} = {xs+ys}$.")

# ---------- 4.5.4 Yuqori darajali sistema
def t454a(R):
    xs, ys = ri(R, 1, 6), ri(R, 1, 6)
    s_, p_ = xs + ys, xs * ys
    return mc(R, f"$xy = {p_}$ va $x^2y + xy^2 = {p_*s_}$ bo'lsa, $x + y$ ni toping.", s_, [p_ * s_ - p_, p_, s_ + 1], f"$x^2y + xy^2 = xy(x + y)$: $x + y = \\dfrac{{{p_*s_}}}{{{p_}}} = {s_}$.")
def t454b(R):
    xs, ys = ri(R, -4, 5), ri(R, -4, 5)
    s_, p_ = xs + ys, xs * ys
    v = s_ ** 3 - 3 * p_ * s_
    return mc(R, f"$x + y = {s_}$ va $xy = {p_}$ bo'lsa, $x^3 + y^3$ ni toping.", v, [s_ ** 3 - p_ * s_, s_ ** 3 + 3 * p_ * s_, s_ ** 3], f"$x^3 + y^3 = (x + y)^3 - 3xy(x + y) = {s_**3} - ({3*p_*s_}) = {v}$.")
def t454c(R):
    k = ri(R, 2, 4); xs = ri(R, 1, 4)
    ys = xs * k
    return mc(R, f"$y = {k}x$ va $x^2 + y^2 = {xs*xs+ys*ys}$ sistemaning musbat yechimida $x$ ni toping.", xs, [ys, xs + 1, xs * xs], f"$x^2 + {k*k}x^2 = {xs*xs+ys*ys}$, $x^2 = {xs*xs}$, $x = {xs}$ (musbat).")

# ---------- 5.1 Chiziqli tengsizliklar
def t51a(R):
    a1, c1 = ri(R, -6, 8, (0,)), ri(R, -6, 8, (0,))
    if a1 == c1: return None
    b1, d1 = ri(R, -15, 15), ri(R, -15, 15)
    op = R.choice(["<", ">", "\\le", "\\ge"])
    pyop = {"<": "<", ">": ">", "\\le": "<=", "\\ge": ">="}[op]
    e = eval(f"(a1*x + b1) {pyop} (c1*x + d1)")
    S = solveset(e)
    bnd = sp.Rational(d1 - b1, a1 - c1)
    flip = {"<": ">", ">": "<", "\\le": "\\ge", "\\ge": "\\le"}
    rop = op if a1 - c1 > 0 else flip[op]
    exp = {"<": sp.Interval.open(-sp.oo, bnd), ">": sp.Interval.open(bnd, sp.oo), "\\le": sp.Interval(-sp.oo, bnd), "\\ge": sp.Interval(bnd, sp.oo)}[rop]
    assert S == exp, (S, exp)
    return mc(R, f"${lin_s(a1, b1)} {op} {lin_s(c1, d1)}$ tengsizlikni yeching.", rel(rop, bnd), [rel(flip[rop], bnd), rel(rop, -bnd) if bnd else rel(rop, 1), rel(rop, sp.Rational(d1 + b1, a1 - c1)) if sp.Rational(d1 + b1, a1 - c1) != bnd else rel(flip[rop], bnd + 1), rel(rop, bnd + 1), rel(flip[rop], -bnd - 1)],
              f"$({a1-c1})x {op} {d1-b1}$" + (f"; manfiy songa bo'lganda belgi o'zgaradi" if a1 - c1 < 0 else "") + f": $x {rop} {lx(bnd)}$.")
def t51b(R):
    a1 = ri(R, 2, 7); b1 = ri(R, -20, 20); c = ri(R, -20, 20)
    bnd = sp.Rational(c - b1, a1)
    v = sp.floor(bnd) + 1
    return mc(R, f"${lin_s(a1, b1)} > {c}$ tengsizlikning eng kichik butun yechimini toping.", v, [v - 1, v + 1, -v if v else 2], f"$x > {lx(bnd)}$; eng kichik butun ${v}$.")
def t51c(R):
    a1 = ri(R, 2, 6); b1 = ri(R, 1, 15); c = ri(R, 20, 60)
    S = [k for k in range(1, 200) if a1 * k + b1 <= c]
    return mc(R, f"${lin_s(a1, b1)} \\le {c}$ tengsizlikni qanoatlantiradigan natural sonlar nechta?", len(S), [len(S) + 1, len(S) - 1, len(S) + 2], f"$x \\le {lx(sp.Rational(c-b1, a1))}$; natural yechimlar $1, \\dots, {len(S)}$.")

# ---------- 5.2 Sistema
def t52a(R):
    lo, hi = ri(R, -8, 4), 0
    hi = lo + ri(R, 2, 9)
    k1, k2 = ri(R, 2, 4), ri(R, 2, 4)
    n = len([k for k in range(lo + 1, hi)])
    return mc(R, f"$\\begin{{cases}} {k1}x > {k1*lo} \\\\ {k2}x < {k2*hi} \\end{{cases}}$ sistemaning butun yechimlari nechta?", n, [n + 1, n + 2, n - 1 if n > 1 else n + 3], f"$x > {lo}$ va $x < {hi}$: $({lo}; {hi})$ oraliqda ${n}$ ta butun son.")
def t52b(R):
    lo, hi = ri(R, -6, 3), 0
    hi = lo + ri(R, 1, 8)
    v = sum(range(lo, hi + 1))
    return mc(R, f"$\\begin{{cases}} x + {abs(lo)+3} \\ge {lo + abs(lo)+3} \\\\ 2x \\le {2*hi} \\end{{cases}}$ sistemaning butun yechimlari yig'indisini toping.", v, [v + hi, v - lo if lo else v + 1, v + 1], f"$x \\ge {lo}$ va $x \\le {hi}$: ${lo}$ dan ${hi}$ gacha butun sonlar yig'indisi ${v}$.")
def t52c(R):
    lo = ri(R, -6, 4); hi = lo + ri(R, 1, 7)
    S = sp.Interval(lo, hi, True, False)
    return mc(R, f"$\\begin{{cases}} x > {lo} \\\\ x \\le {hi} \\end{{cases}}$ sistemaning yechimi qaysi?", I(S), [I(sp.Interval(lo, hi, False, True)), I(sp.Interval(lo, hi)), I(sp.Union(sp.Interval(-sp.oo, lo), sp.Interval(hi, sp.oo, True)))], f"Ikkala shart birga: ${ivs(S)}$.")

# ---------- 5.3 Oraliqlar usuli
def t53a(R):
    p, q = sorted(R.sample(range(-8, 10), 2))
    S = [k for k in range(p + 1, q)]
    return mc(R, f"$(x {sg(-p)})(x {sg(-q)}) < 0$ tengsizlikning butun yechimlari nechta?", len(S), [len(S) + 2, len(S) + 1, q - p + 1 if q - p + 1 != len(S) else len(S) + 3], f"Yechim $({p}; {q})$; butun sonlar ${len(S)}$ ta.")
def t53b(R):
    p, q = sorted(R.sample(range(-8, 10), 2))
    S = sp.Union(sp.Interval(-sp.oo, p), sp.Interval(q, sp.oo, True, True))
    assert solveset((x - p) / (x - q) >= 0) == S
    return mc(R, f"$\\dfrac{{x {sg(-p)}}}{{x {sg(-q)}}} \\ge 0$ tengsizlikni yeching.", I(S), [I(sp.Union(sp.Interval(-sp.oo, p), sp.Interval(q, sp.oo))), I(sp.Interval(p, q, False, True)), I(sp.Union(sp.Interval(-sp.oo, p, True, True), sp.Interval(q, sp.oo, True, True)))], f"Nollar: ${p}$ (kiradi), ${q}$ (maxraj nol — kirmaydi). Ishoralar: $+, -, +$.")
def t53c(R):
    p, q, r = sorted(R.sample(range(-6, 8), 3))
    S = [k for k in range(-20, 20) if (k - p) * (k - q) * (k - r) < 0 and k > p - 6]
    neg = sp.Union(sp.Interval.open(-sp.oo, p), sp.Interval.open(q, r))
    assert solveset((x - p) * (x - q) * (x - r) < 0) == neg
    return mc(R, f"$(x {sg(-p)})(x {sg(-q)})(x {sg(-r)}) < 0$ tengsizlikni yeching.", I(neg), [I(sp.Union(sp.Interval.open(p, q), sp.Interval.open(r, sp.oo))), I(sp.Interval.open(p, r)), I(sp.Union(sp.Interval(-sp.oo, p), sp.Interval(q, r)))], f"Nollar ${p}, {q}, {r}$; o'ngdan ishoralar $+, -, +, -$.")
def t53d(R):
    k = ri(R, 1, 8)
    S = [m for m in range(-20, 20) if m * m < k * k]
    return mc(R, f"$x^2 < {k*k}$ tengsizlikning butun yechimlari nechta?", len(S), [len(S) + 2, k, 2 * k + 1 if 2 * k + 1 != len(S) else len(S) + 1], f"$-{k} < x < {k}$: ${len(S)}$ ta butun son.")

# ---------- 5.3.1 Parametrli
def t531a(R):
    k = ri(R, 1, 8)
    return mc(R, f"$a$ ning qanday qiymatlarida $x^2 - 2ax + {k*k} > 0$ tengsizlik barcha $x$ da bajariladi?", I(sp.Interval.open(-k, k)), [I(sp.Interval(-k, k)), I(sp.Interval.open(0, k)), I(sp.Union(sp.Interval.open(-sp.oo, -k), sp.Interval.open(k, sp.oo)))], f"$D < 0$: $4a^2 - {4*k*k} < 0$, $|a| < {k}$.")
def t531b(R):
    b2 = 2 * ri(R, 1, 6)
    v = (b2 // 2) ** 2
    return mc(R, f"$a$ ning qanday qiymatlarida $x^2 + {b2}x + a > 0$ tengsizlik barcha $x$ da bajariladi?", f"$a > {v}$", [f"$a \\ge {v}$", f"$a < {v}$", f"$a > {b2}$", f"$a > {2*b2}$"], f"$D = {b2*b2} - 4a < 0$, $a > {v}$.")
def t531c(R):
    k = ri(R, 2, 9)
    return mc(R, f"$a$ ning qanday qiymatlarida $(a - {k})x > a - {k}$ tengsizlikning yechimi $x < 1$ bo'ladi?", f"$a < {k}$", [f"$a > {k}$", f"$a = {k}$", f"$a \\le {k}$"], f"Manfiy koeffitsiyentga bo'lganda belgi o'zgaradi: $a - {k} < 0$.")

# ---------- 5.3.2 Shartli
def t532a(R):
    k = ri(R, 5, 60)
    if sp.sqrt(k).is_rational: return None
    S = [m for m in range(-20, 20) if m * m <= k]
    return mc(R, f"$x^2 \\le {k}$ ning butun yechimlari nechta?", len(S), [len(S) - 1, len(S) + 1, len(S) + 2], f"$|x| \\le \\sqrt{{{k}}} \\approx {math.sqrt(k):.2f}$".replace(".", "{,}") + f": ${len(S)}$ ta butun son.")
def t532b(R):
    p, q = sorted(R.sample(range(-6, 10), 2))
    if q - p < 2: return None
    v = q - 1
    return mc(R, f"$(x {sg(-p)})(x {sg(-q)}) < 0$ ning eng katta butun yechimini toping.", v, [q, v - 1, p + 1 if p + 1 != v else q + 1], f"$({p}; {q})$; eng katta butun ${v}$.")
def t532c(R):
    q = ri(R, 2, 9)
    v = sum(range(1, q + 1))
    return mc(R, f"$\\dfrac{{x - {q}}}{{x}} \\le 0$ ning natural yechimlari yig'indisini toping.", v, [v - q, v + q + 1, sum(range(0, q))], f"Yechim $(0; {q}]$: $1 + \\dots + {q} = {v}$.")
def t532d(R):
    p, q = sorted(R.sample(range(1, 10), 2))
    S = [k for k in range(1, 30) if k * k - (p + q) * k + p * q <= 0]
    v = math.prod(S)
    return mc(R, f"${lx(sp.expand((x-p)*(x-q)))} \\le 0$ ning natural yechimlari ko'paytmasini toping.", v, [sum(S), v * (q + 1), v // q if v // q != v else v + 1], f"$[{p}; {q}]$: ${' \\cdot '.join(map(str, S))} = {v}$.")

GEN = {
 "4.1": [t41a, t41b, t41c, t41d], "4.2": [t42a, t42b, t42c, t42d], "4.2.1": [t421a, t421b, t421c, t421d], "4.3": [t43a, t43b, t43c, t43d, t43e],
 "4.3.1": [t431a, t431b, t431c, t431d], "4.4": [t44a, t44b, t44c, t44d], "4.5.1": [t451a, t451b, t451c], "4.5.2": [t452a, t452b, t452c],
 "4.5.3": [t453a, t453b, t453c], "4.5.4": [t454a, t454b, t454c],
 "5.1": [t51a, t51b, t51c], "5.2": [t52a, t52b, t52c], "5.3": [t53a, t53b, t53c, t53d], "5.3.1": [t531a, t531b, t531c], "5.3.2": [t532a, t532b, t532c, t532d],
}
