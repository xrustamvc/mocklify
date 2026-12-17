from gen import *

b_ = sp.Symbol("b")

def R_(v): return sp.Rational(v)

# ---------- 2.1 Daraja
def t21a(R):
    a_ = R.choice([2, 3, 5]); m, n, k = ri(R, 3, 9), ri(R, 2, 7), ri(R, 2, 8)
    if m + n - k < 0 or m + n - k > 12: return None
    v = a_ ** (m + n - k)
    return mc(R, f"$\\dfrac{{{a_}^{{{m}}} \\cdot {a_}^{{{n}}}}}{{{a_}^{{{k}}}}}$ ni hisoblang.", v, [a_ ** (m * n - k) if m * n - k < 15 else v * a_, v * a_, v // a_ if v > 1 else v + 2],
              f"Ko'rsatkichlar: ${m} + {n} - {k} = {m+n-k}$; ${a_}^{{{m+n-k}}} = {v}$.")
def t21b(R):
    a_ = R.choice([2, 3]); m, n = ri(R, 2, 4), ri(R, 2, 3)
    p = a_ ** m
    v = p ** n // a_ ** (m * n - 2) if m * n > 2 else 0
    return mc(R, f"$\\dfrac{{({p})^{{{n}}}}}{{{a_}^{{{m*n-2}}}}}$ ni hisoblang.", sp.Integer(a_) ** 2, [a_ ** 3, a_, a_ ** 4],
              f"$({p})^{{{n}}} = ({a_}^{{{m}}})^{{{n}}} = {a_}^{{{m*n}}}$; ${a_}^{{{m*n}}} : {a_}^{{{m*n-2}}} = {a_}^2 = {a_*a_}$.")
def t21c(R):
    a_, b2 = ri(R, 2, 6), ri(R, 2, 6); n = ri(R, 2, 4)
    if a_ == b2: return None
    v = (a_ * b2) ** n
    return mc(R, f"${a_}^{{{n}}} \\cdot {b2}^{{{n}}}$ ni hisoblang.", v, [(a_ + b2) ** n, a_ * b2 * n, (a_ * b2) ** (n + 1)],
              f"Bir xil ko'rsatkich: $({a_} \\cdot {b2})^{{{n}}} = {a_*b2}^{{{n}}} = {v}$.")
def t21d(R):
    a_ = R.choice([2, 3, 5, 10]); n = ri(R, 1, 3)
    v = sp.Rational(1, a_ ** n)
    return mc(R, f"${a_}^{{-{n}}}$ ni hisoblang.", v, [-(a_ ** n), -v, sp.Integer(a_) ** n],
              f"$a^{{-n}} = \\dfrac{{1}}{{a^n}}$: $\\dfrac{{1}}{{{a_**n}}}$.")

# ---------- 2.2 Birhad
def mono(R):
    c = ri(R, -6, 6, (0, 1, -1)); p, q = ri(R, 1, 5), ri(R, 0, 4)
    return c * a ** p * b_ ** q
def t22a(R):
    u, v_ = mono(R), mono(R)
    v = u * v_
    return mc(R, f"$({lx(u)}) \\cdot ({lx(v_)})$ birhadlar ko'paytmasini toping.", v, [-v, sp.Poly(v, a, b_).LC() * a ** (sp.degree(u, a) * sp.degree(v_, a)) * b_ ** sp.degree(v, b_), v * a],
              "Koeffitsiyentlar ko'paytiriladi, bir xil asosli darajalar ko'rsatkichlari qo'shiladi: $" + lx(v) + "$.")
def t22b(R):
    u = mono(R); n = ri(R, 2, 3)
    v = sp.expand(u ** n)
    c = sp.Poly(u, a, b_).LC()
    return mc(R, f"$({lx(u)})^{n}$ ni soddalashtiring.", v, [sp.expand(c * n * (u / c) ** n), -v if n % 2 == 0 else c ** n * (u / c) ** (n + 1), sp.expand(c ** n * (u / c) ** n * a)],
              f"Har bir ko'paytuvchi ${n}$-darajaga ko'tariladi: $" + lx(v) + "$.")
def t22c(R):
    c = ri(R, -6, 6, (0,)); p = ri(R, 1, 4); q = ri(R, 1, 4)
    u = c * a ** p * b_ ** q
    v = c + 0
    return mc(R, f"$\\;{lx(u)}$ birhadning koeffitsiyenti va darajasini toping.", f"koeffitsiyent ${c}$, darajasi ${p+q}$",
              [f"koeffitsiyent ${c}$, darajasi ${p*q}$", f"koeffitsiyent ${-c}$, darajasi ${p+q}$", f"koeffitsiyent ${c}$, darajasi ${p+q+1}$", f"koeffitsiyent ${c}$, darajasi ${p+q-1}$"],
              f"Koeffitsiyent — son ko'paytuvchi (${c}$); daraja — ko'rsatkichlar yig'indisi: ${p} + {q} = {p+q}$.")
def t22d(R):
    c1, c2 = ri(R, 2, 9), ri(R, 2, 9); p = ri(R, 2, 4)
    u = c1 * c2 * a ** (p + 2) * b_ ** 3; d = c1 * a ** 2 * b_
    v = sp.simplify(u / d)
    return mc(R, f"$\\dfrac{{{lx(u)}}}{{{lx(d)}}}$ ni soddalashtiring.", v, [c2 * a ** (p + 2) * b_ ** 2, c2 * a ** p * b_ ** 3, c1 * c2 * a ** p * b_ ** 2],
              "Koeffitsiyentlar bo'linadi, ko'rsatkichlar ayiriladi: $" + lx(v) + "$.")

# ---------- 2.3 Ko'phad
def lin(R): return ri(R, -5, 5, (0,)) * x + ri(R, -9, 9, (0,))
def t23a(R):
    p, q = lin(R), lin(R)
    v = sp.expand(p * q)
    return mc(R, f"$({lx(p)})({lx(q)})$ ko'paytmani standart ko'rinishga keltiring.", v, [sp.expand(p * q) + 2 * x, sp.expand(p * q - 2 * sp.Poly(p * q, x).coeffs()[1] * x) if len(sp.Poly(p * q, x).coeffs()) > 2 else v + x, sp.Poly(p, x).LC() * sp.Poly(q, x).LC() * x ** 2 + p.subs(x, 0) * q.subs(x, 0)],
              "Har bir hadni har biriga ko'paytirib, o'xshash hadlarni ixchamlaymiz: $" + lx(v) + "$.")
def t23b(R):
    p = sum(ri(R, -6, 6) * x ** k for k in range(3)) + x ** 3 * ri(R, -3, 3, (0,)); x0 = ri(R, -3, 3)
    v = p.subs(x, x0)
    return mc(R, f"$P(x) = {lx(p)}$ bo'lsa, $P({x0})$ ni toping.", v, [p.subs(x, -x0) if p.subs(x, -x0) != v else v + 3, v + 2, v - 4],
              f"$x = {x0}$ ni qo'yamiz: $P({x0}) = {v}$.")
def t23c(R):
    p = sum(ri(R, -6, 6) * x ** k for k in range(4)) + x ** 4 * ri(R, -3, 3, (0,))
    v = p.subs(x, 1)
    return mc(R, f"$P(x) = {lx(p)}$ ko'phad koeffitsiyentlari yig'indisini toping.", v, [p.subs(x, 0), p.subs(x, -1) if p.subs(x, -1) != v else v + 1, v + 2],
              f"Koeffitsiyentlar yig'indisi $P(1)$ ga teng: ${v}$.")
def t23d(R):
    p = sp.expand((x - ri(R, -4, 4)) * (x ** 2 + ri(R, -5, 5) * x + ri(R, -6, 6))); c = ri(R, -4, 4, (0,))
    v = p.subs(x, c)
    return mc(R, f"${lx(p)}$ ko'phadni $(x {'-' if c > 0 else '+'} {abs(c)})$ ga bo'lgandagi qoldiqni toping.", v, [p.subs(x, -c) if p.subs(x, -c) != v else v + 1, v + 1, -v if v else 5],
              f"Bezu teoremasi: qoldiq $P({c}) = {v}$.")

# ---------- 2.4 Qisqa ko'paytirish
def t24a(R):
    k = ri(R, 1, 9); m = ri(R, 1, 5); s = R.choice([1, -1])
    e = (m * x + s * k) ** 2
    v = sp.expand(e)
    return mc(R, f"$({lx(m*x + s*k)})^2$ ni ko'phad ko'rinishida yozing.", v, [m * m * x ** 2 + k * k, sp.expand(e) - s * 2 * m * k * x + s * m * k * x, m * m * x ** 2 - s * 2 * m * k * x + k * k],
              "$(a \\pm b)^2 = a^2 \\pm 2ab + b^2$: $" + lx(v) + "$.")
def t24b(R):
    n = ri(R, 21, 99); k = ri(R, 1, 4)
    v = (n - k) * (n + k)
    return mc(R, f"${n-k} \\cdot {n+k}$ ni qisqa ko'paytirish formulasi yordamida hisoblang.", v, [n * n + k * k, n * n - 2 * k, v + 10],
              f"$({n} - {k})({n} + {k}) = {n}^2 - {k}^2 = {n*n} - {k*k} = {v}$.")
def t24c(R):
    s_, p_ = ri(R, 2, 12), ri(R, -10, 20, (0,))
    v = s_ * s_ - 2 * p_
    return mc(R, f"$a + b = {s_}$, $ab = {p_}$ bo'lsa, $a^2 + b^2$ ni toping.", v, [s_ * s_ + 2 * p_, s_ * s_ - p_, s_ * s_],
              f"$a^2 + b^2 = (a + b)^2 - 2ab = {s_*s_} - ({2*p_}) = {v}$.")
def t24d(R):
    s_, p_ = ri(R, 2, 8), ri(R, -6, 10, (0,))
    v = s_ ** 3 - 3 * p_ * s_
    return mc(R, f"$a + b = {s_}$, $ab = {p_}$ bo'lsa, $a^3 + b^3$ ni toping.", v, [s_ ** 3 - p_ * s_, s_ ** 3 + 3 * p_ * s_, s_ ** 3],
              f"$a^3 + b^3 = (a + b)^3 - 3ab(a + b) = {s_**3} - ({3*p_*s_}) = {v}$.")
def t24e(R):
    m = ri(R, 1, 4); k = ri(R, 1, 5)
    v = sp.expand((m * x - k) * (m * x + k))
    return mc(R, f"$({lx(m*x-k)})({lx(m*x+k)})$ ni soddalashtiring.", v, [m * m * x ** 2 + k * k, sp.expand((m * x - k) ** 2), m * x ** 2 - k * k if m > 1 else x ** 2 - 2 * k],
              "$(a - b)(a + b) = a^2 - b^2$: $" + lx(v) + "$.")

# ---------- 2.5 Ko'paytuvchilarga ajratish
def fx(e): return lx(sp.factor(e))
def t25a(R):
    r1, r2 = ri(R, -9, 9, (0,)), ri(R, -9, 9, (0,))
    if r1 == r2 or r1 == -r2: return None
    e = sp.expand((x - r1) * (x - r2))
    return mc(R, f"${lx(e)}$ ni ko'paytuvchilarga ajrating.", f"${fx(e)}$", [f"${fx((x + r1) * (x + r2))}$", f"${fx((x - r1) * (x + r2))}$", f"${fx((x + r1) * (x - r2))}$"],
              f"Yig'indisi ${r1+r2}$, ko'paytmasi ${r1*r2}$ bo'lgan sonlar: ${r1}$ va ${r2}$. Demak ${fx(e)}$.")
def t25b(R):
    k = ri(R, 2, 9); m = ri(R, 1, 4)
    e = m * m * x ** 2 - k * k
    return mc(R, f"${lx(e)}$ ni ko'paytuvchilarga ajrating.", f"$({lx(m*x-k)})({lx(m*x+k)})$", [f"$({lx(m*x-k)})^2$", f"$({lx(m*x+k)})^2$", f"$({lx(m*x-k*k)})({lx(m*x+k*k)})$" if k > 1 else f"$({lx(m*x)})({lx(m*x-1)})$"],
              f"Kvadratlar ayirmasi: $({m if m>1 else ''}x)^2 - {k}^2$.")
def t25c(R):
    c = ri(R, 2, 7); p = ri(R, 2, 4)
    e = sp.expand(c * x ** p * (x + ri(R, 1, 6)))
    return mc(R, f"${lx(e)}$ ni ko'paytuvchilarga ajrating.", f"${fx(e)}$", [f"${lx(c*x)}({lx(sp.expand(e/(c*x)))})$" if p > 1 else f"${lx(c)}({lx(sp.expand(e/c))})$", f"${lx(x**p)}({lx(sp.expand(e/x**p))})$", f"${lx(c*x**p)}({lx(sp.expand(e/(c*x**p))+1)})$"],
              f"Umumiy ko'paytuvchi ${lx(c*x**p)}$ qavsdan chiqariladi: ${fx(e)}$.")
def t25d(R):
    u, v_ = ri(R, 2, 9), ri(R, 11, 40)
    if u == v_: return None
    v = (v_ - u) * (v_ + u)
    return mc(R, f"$\\dfrac{{{v_}^2 - {u}^2}}{{{v_ + u}}}$ ni hisoblang.", v_ - u, [v_ + u, v_ - u + 1, (v_ - u) * 2],
              f"$\\dfrac{{({v_} - {u})({v_} + {u})}}{{{v_+u}}} = {v_-u}$.")

# ---------- 2.6 Algebraik kasrlar
def t26a(R):
    r = ri(R, -6, 6, (0,)); s = ri(R, -6, 6, (0,))
    if r == s: return None
    num = sp.expand((x - r) * (x - s)); den = sp.expand(x - r)
    return mc(R, f"$\\dfrac{{{lx(num)}}}{{{lx(den)}}}$ kasrni qisqartiring.", x - s, [x + s, x - r, x + r] if r != -s else [x + s, x - r, x - 2 * s],
              f"Surat: $(x {'-' if r>0 else '+'} {abs(r)})(x {'-' if s>0 else '+'} {abs(s)})$; umumiy ko'paytuvchini qisqartiramiz.")
def t26b(R):
    k = ri(R, 1, 6)
    num = x ** 2 - k * k; den = x ** 2 + 2 * k * x + k * k
    v = sp.cancel(num / den)
    return mc(R, f"$\\dfrac{{{lx(num)}}}{{{lx(den)}}}$ kasrni qisqartiring.", v, [sp.cancel((x + k) / (x - k)), -1, sp.Integer(1)],
              f"$\\dfrac{{(x - {k})(x + {k})}}{{(x + {k})^2}} = " + lx(v) + "$.")
def t26c(R):
    p, q = ri(R, 1, 5), ri(R, 1, 5)
    if p == q: return None
    v = sp.together(sp.Integer(1) / (x - p) - sp.Integer(1) / (x - q))
    v = sp.factor(v)
    return mc(R, f"$\\dfrac{{1}}{{x - {p}}} - \\dfrac{{1}}{{x - {q}}}$ ni soddalashtiring.", v, [-v, sp.factor(sp.Integer(1) / ((x - p) * (x - q))), sp.Integer(0)],
              "Umumiy maxraj $(x - " + str(p) + ")(x - " + str(q) + ")$: $" + lx(v) + "$.")
def t26d(R):
    k = ri(R, 1, 7); x0 = ri(R, -5, 9, (k, -k))
    e = (x ** 2 - k * k) / (x - k)
    v = x0 + k
    return mc(R, f"$\\dfrac{{x^2 - {k*k}}}{{x - {k}}}$ ifodaning $x = {x0}$ dagi qiymatini toping.", v, [x0 - k, v + 1, (x0 * x0 - k * k)],
              f"Qisqartirsak $x + {k}$; $x = {x0}$ da ${v}$.")

# ---------- 2.7 Ratsional ifodalar
def t27a(R):
    k = ri(R, 1, 6)
    e = (x ** 2 - k * k) / x * (x / (x - k))
    v = sp.simplify(e)
    return mc(R, f"$\\dfrac{{x^2 - {k*k}}}{{x}} \\cdot \\dfrac{{x}}{{x - {k}}}$ ni soddalashtiring.", v, [x - k, sp.Integer(1), x ** 2 - k * k], f"$\\dfrac{{(x - {k})(x + {k})}}{{x}} \\cdot \\dfrac{{x}}{{x - {k}}} = x + {k}$.")
def t27b(R):
    k = ri(R, 2, 6); m = ri(R, 2, 5)
    v = sp.Rational(m, k) * x
    return mc(R, f"$\\dfrac{{{m}x^2}}{{{k}}} : x$ ni soddalashtiring.", v, [sp.Rational(m, k) * x ** 3, sp.Rational(k, m) * x, sp.Rational(m, k)], f"$\\dfrac{{{m}x^2}}{{{k}}} \\cdot \\dfrac{{1}}{{x}} = " + lx(v) + "$.")
def t27c(R):
    p = ri(R, 1, 5)
    e = sp.Integer(1) + sp.Integer(p) / x
    v = sp.together(e)
    return mc(R, f"$1 + \\dfrac{{{p}}}{{x}}$ ni bitta kasr ko'rinishida yozing.", v, [sp.Integer(1 + p) / x, (x + 1) / (x + p) , sp.together(1 - sp.Integer(p) / x)], f"$\\dfrac{{x}}{{x}} + \\dfrac{{{p}}}{{x}} = \\dfrac{{x + {p}}}{{x}}$.")
def t27d(R):
    k = ri(R, 2, 7); x0 = ri(R, 1, 9, (k,))
    v = sp.Rational(1, x0 - k) + sp.Rational(1, x0 + k)
    return mc(R, f"$\\dfrac{{1}}{{x - {k}}} + \\dfrac{{1}}{{x + {k}}}$ ifodaning $x = {x0}$ dagi qiymatini toping.", v, [sp.Rational(2, x0), sp.Rational(1, x0 - k) - sp.Rational(1, x0 + k), v + 1],
              f"$\\dfrac{{2x}}{{x^2 - {k*k}}}$; $x = {x0}$ da " + tex(v) + ".")

# ---------- 2.8 Aralash
def t28a(R):
    k = ri(R, 2, 9); n = ri(R, 2, 3)
    v = (k * k) ** n // (k ** (2 * n - 1))
    return mc(R, f"$\\dfrac{{{k*k}^{{{n}}}}}{{{k}^{{{2*n-1}}}}}$ ni hisoblang.", k, [k * k, 1, k ** n], f"${k*k}^{{{n}}} = {k}^{{{2*n}}}$; ${k}^{{{2*n}-{2*n-1}}} = {k}$.")
def t28b(R):
    s_, d_ = ri(R, 3, 15), ri(R, 1, 9)
    v = s_ * d_
    return mc(R, f"$a + b = {s_}$, $a - b = {d_}$ bo'lsa, $a^2 - b^2$ ni toping.", v, [s_ * s_ - d_ * d_, s_ + d_, s_ * s_ + d_ * d_], f"$a^2 - b^2 = (a + b)(a - b) = {s_} \\cdot {d_} = {v}$.")
def t28c(R):
    r = ri(R, 1, 6); x0 = ri(R, 7, 20)
    v = (x0 - r) ** 2
    return mc(R, f"$x = {x0}$ da $x^2 - {2*r}x + {r*r}$ ning qiymatini toping.", v, [x0 * x0 - r * r, (x0 + r) ** 2, v + 2 * r], f"$x^2 - {2*r}x + {r*r} = (x - {r})^2 = {x0-r}^2 = {v}$.")
def t28d(R):
    k = ri(R, 2, 5)
    v = sp.Integer(2) * k
    return mc(R, f"$(x + {k})^2 - (x - {k})^2$ ni soddalashtiring.", 4 * k * x, [2 * k * x, sp.Integer(0), 4 * k * x + 2 * k * k], f"Kvadratlar ayirmasi: $(2x)(2 \\cdot {k}) = {4*k}x$.")

# ---------- 3.1.1 Kvadrat ildiz hisoblash
def t311a(R):
    a_, b2 = ri(R, 2, 15), ri(R, 2, 15)
    v = a_ * b2
    return mc(R, f"$\\sqrt{{{a_*a_}}} \\cdot \\sqrt{{{b2*b2}}}$ ni hisoblang.", v, [a_ + b2, v * 2, a_ * a_ + b2], f"${a_} \\cdot {b2} = {v}$.")
def t311b(R):
    p, q = ri(R, 2, 20), ri(R, 2, 9)
    v = p
    return mc(R, f"$\\sqrt{{{p*q}}} \\cdot \\sqrt{{{p*p}}} : \\sqrt{{{p*q}}}$ ni hisoblang.", p, [p * p, q, p * q], f"$\\sqrt{{{p*q}}}$ lar qisqaradi, $\\sqrt{{{p*p}}} = {p}$.")
def t311c(R):
    a_, b2 = ri(R, 2, 9), ri(R, 2, 9)
    v = sp.sqrt(a_ * a_ * b2 * b2 + 0)
    m = R.choice([2, 3, 5, 6, 7])
    e = sp.sqrt(m * a_ * a_) * sp.sqrt(m * b2 * b2)
    return mc(R, f"$\\sqrt{{{m*a_*a_}}} \\cdot \\sqrt{{{m*b2*b2}}}$ ni hisoblang.", e, [a_ * b2, e * m, e + m], f"$\\sqrt{{{m*a_*a_} \\cdot {m*b2*b2}}} = {m} \\cdot {a_} \\cdot {b2} = {e}$.")
def t311d(R):
    p, q = R.choice([(9, 16), (36, 64), (25, 144), (16, 9), (64, 225), (81, 144)]) if R.random() < .5 else (ri(R, 2, 12) ** 2, ri(R, 2, 12) ** 2)
    v = sp.sqrt(p) + sp.sqrt(q)
    return mc(R, f"$\\sqrt{{{p}}} + \\sqrt{{{q}}}$ ni hisoblang.", v, [sp.sqrt(p + q), v + 1, sp.sqrt(p * q)], f"$\\sqrt{{{p}}} = {sp.sqrt(p)}$, $\\sqrt{{{q}}} = {sp.sqrt(q)}$; yig'indi ${v}$.")

# ---------- 3.1.2 Soddalashtirish
def t312a(R):
    m = R.choice([2, 3, 5, 6, 7]); p, q = ri(R, 2, 6), ri(R, 1, 5)
    v = sp.sqrt(p * p * m) + sp.sqrt(q * q * m)
    return mc(R, f"$\\sqrt{{{p*p*m}}} + \\sqrt{{{q*q*m}}}$ ni soddalashtiring.", v, [sp.sqrt(p * p * m + q * q * m), (p * q) * sp.sqrt(m), abs(p - q) * sp.sqrt(m)], f"${p}\\sqrt{{{m}}} + {q}\\sqrt{{{m}}} = " + lx(v) + "$.")
def t312b(R):
    p, q = ri(R, 2, 9), ri(R, 1, 8)
    if sp.sqrt(q).is_rational: return None
    v = sp.Integer(p) / sp.sqrt(q)
    return mc(R, f"$\\dfrac{{{p}}}{{\\sqrt{{{q}}}}}$ kasrning maxrajini irratsionallikdan qutqaring.", sp.radsimp(v), [sp.Integer(p) * sp.sqrt(q), sp.Rational(p, q), sp.sqrt(q) / p], f"Surat va maxrajni $\\sqrt{{{q}}}$ ga ko'paytiramiz: $" + lx(sp.radsimp(v)) + "$.")
def t312c(R):
    p, q = ri(R, 2, 9), ri(R, 2, 9)
    if p == q or sp.sqrt(p).is_rational or sp.sqrt(q).is_rational: return None
    v = sp.radsimp(sp.Integer(1) / (sp.sqrt(p) - sp.sqrt(q)))
    return mc(R, f"$\\dfrac{{1}}{{\\sqrt{{{p}}} - \\sqrt{{{q}}}}}$ ni soddalashtiring.", v, [sp.radsimp(sp.Integer(1) / (sp.sqrt(p) + sp.sqrt(q))), sp.sqrt(p) + sp.sqrt(q), sp.sqrt(p) - sp.sqrt(q)],
              f"Qo'shmasiga ko'paytiramiz: $\\dfrac{{\\sqrt{{{p}}} + \\sqrt{{{q}}}}}{{{p} - {q}}}$.")
def t312d(R):
    k = ri(R, 2, 6); m = R.choice([2, 3, 5])
    if k * k == m: return None
    v = sp.expand((k - sp.sqrt(m)) * (k + sp.sqrt(m)))
    return mc(R, f"$\\sqrt{{(\\,{k} - \\sqrt{{{m}}}\\,)^2}} + \\sqrt{{{m}}}$ ni soddalashtiring.", sp.Integer(k), [k - 2 * sp.sqrt(m), sp.sqrt(m) - k + sp.sqrt(m), sp.Integer(k) + 2 * sp.sqrt(m)],
              f"${k} > \\sqrt{{{m}}}$, shuning uchun $\\sqrt{{({k} - \\sqrt{{{m}}})^2}} = {k} - \\sqrt{{{m}}}$; qo'shsak ${k}$.")

# ---------- 3.2.1 n-darajali ildiz
def t321a(R):
    n = R.choice([3, 4, 5]); b2 = ri(R, 2, 5 if n == 3 else 3)
    v = b2
    return mc(R, f"$\\sqrt[{n}]{{{b2**n}}}$ ni hisoblang.", v, [b2 ** (n - 1), b2 * n, b2 + 1], f"${b2}^{n} = {b2**n}$.")
def t321b(R):
    n = 3; b2 = ri(R, 2, 6)
    v = -b2
    return mc(R, f"$\\sqrt[3]{{-{b2**3}}}$ ni hisoblang.", v, [b2, -(b2 ** 2), sp.Rational(-b2, 3)], f"$(-{b2})^3 = -{b2**3}$, shuning uchun natija ${v}$.")
def t321c(R):
    b2 = R.choice([4, 8, 9, 16, 27, 25, 32, 64, 81]); fr_ = R.choice([sp.Rational(1, 2), sp.Rational(3, 2), sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(1, 4), sp.Rational(3, 4)])
    v = sp.Integer(b2) ** fr_
    if not v.is_integer: return None
    return mc(R, f"${b2}^{{{lx(fr_)}}}$ ni hisoblang.", v, [sp.Integer(b2) * fr_ if (b2 * fr_).is_integer else v + 2, v * 2, v + 1], f"$a^{{m/n}} = \\sqrt[n]{{a^m}}$: natija ${v}$.")
def t321d(R):
    p, q = ri(R, 2, 5), ri(R, 2, 5)
    v = p * q
    return mc(R, f"$\\sqrt[3]{{{p**3}}} \\cdot \\sqrt[3]{{{q**3}}}$ ni hisoblang.", v, [p + q, v * v, (p * q) ** 3], f"${p} \\cdot {q} = {v}$.")

# ---------- 3.3 O'rta qiymatlar
def t33a(R):
    k = ri(R, 3, 6); xs = [ri(R, 1, 30) for _ in range(k)]
    v = sp.Rational(sum(xs), k)
    return mc(R, f"${', '.join(map(str, xs))}$ sonlarining o'rta arifmetigini toping.", v, [sp.Rational(sum(xs), k - 1), sp.Integer(sum(xs)), v + 1], f"$\\dfrac{{{sum(xs)}}}{{{k}}} = {lx(v)}$.")
def t33b(R):
    p, q = R.choice([(2, 8), (4, 9), (3, 12), (1, 16), (4, 25), (2, 18), (9, 16), (5, 20), (3, 27), (8, 18)])
    v = sp.sqrt(p * q)
    return mc(R, f"${p}$ va ${q}$ sonlarining o'rta geometrigini toping.", v, [sp.Rational(p + q, 2), v + 1, sp.Integer(p * q)], f"$\\sqrt{{{p} \\cdot {q}}} = \\sqrt{{{p*q}}} = {v}$.")
def t33c(R):
    k = ri(R, 3, 5); m = ri(R, 5, 20); new = ri(R, 1, 40)
    v = sp.Rational(k * m + new, k + 1)
    return mc(R, f"${k}$ ta sonning o'rta arifmetigi ${m}$ ga teng. Ularga ${new}$ soni qo'shilsa, yangi o'rta arifmetik nechaga teng bo'ladi?", v, [sp.Rational(m + new, 2), sp.Rational(k * m + new, k), v + 1], f"Yig'indi ${k*m} + {new} = {k*m+new}$, sonlar ${k+1}$ ta: ${lx(v)}$.")
def t33d(R):
    a_ = ri(R, 2, 20); d = ri(R, 1, 6); b2 = a_ + 2 * d
    v = a_ + d
    return mc(R, f"$x$ soni ${a_}$ va ${b2}$ ning o'rta arifmetigi. $x$ ni toping.", v, [a_ * b2, sp.sqrt(a_ * b2), b2 - a_] if not sp.sqrt(a_ * b2).is_rational else [a_ * b2, v + 1, b2 - a_], f"$\\dfrac{{{a_} + {b2}}}{{2}} = {v}$.")

GEN = {
 "2.1": [t21a, t21b, t21c, t21d], "2.2": [t22a, t22b, t22c, t22d], "2.3": [t23a, t23b, t23c, t23d], "2.4": [t24a, t24b, t24c, t24d, t24e],
 "2.5": [t25a, t25b, t25c, t25d], "2.6": [t26a, t26b, t26c, t26d], "2.7": [t27a, t27b, t27c, t27d], "2.8": [t28a, t28b, t28c, t28d],
 "3.1.1": [t311a, t311b, t311c, t311d], "3.1.2": [t312a, t312b, t312c, t312d], "3.2.1": [t321a, t321b, t321c, t321d], "3.3": [t33a, t33b, t33c, t33d],
}
