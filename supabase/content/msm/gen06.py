from gen import *
from gen04 import sg, I, ivs, solveset, rel

# ---------- 6.1 Modulli tenglamalar
def t61a(R):
    p, b2 = ri(R, -9, 9), ri(R, 1, 12)
    return mc(R, f"$|x {sg(-p)}| = {b2}$ tenglama ildizlari yig'indisini toping.", 2 * p, [p, 2 * b2, p + b2], f"$x = {p} \\pm {b2}$: ${p+b2}$ va ${p-b2}$; yig'indisi ${2*p}$.")
def t61b(R):
    p, q = ri(R, -9, 9), ri(R, -9, 9)
    if p == q or (p + q) % 2: return None
    return mc(R, f"$|x {sg(-p)}| = |x {sg(-q)}|$ tenglamani yeching.", sp.Rational(p + q, 2), [sp.Rational(p - q, 2), p, q], f"$x$ ${p}$ va ${q}$ dan teng uzoqlikda: $x = \\dfrac{{{p} + ({q})}}{{2}} = {(p+q)//2}$.")
def t61c(R):
    k = ri(R, 2, 5); m = ri(R, -9, 9); b2 = ri(R, 1, 12)
    r1, r2 = sp.Rational(b2 - m, k), sp.Rational(-b2 - m, k)
    v = max(r1, r2)
    return mc(R, f"$|{lx(k*x+m)}| = {b2}$ tenglamaning katta ildizini toping.", v, [min(r1, r2), -v, v + 1], f"${lx(k*x+m)} = \\pm {b2}$: $x = {lx(r1)}$ yoki $x = {lx(r2)}$.")
def t61d(R):
    p, b2 = ri(R, -9, 9), ri(R, 1, 9)
    return mc(R, f"$|x {sg(-p)}| + {b2} = 0$ tenglama nechta ildizga ega?", "ildizi yo'q", ["$1$ ta", "$2$ ta", "cheksiz ko'p"], f"$|x {sg(-p)}| = -{b2} < 0$ — modul manfiy bo'lmaydi.")
def t61e(R):
    c, d = ri(R, 2, 20), ri(R, 1, 20)
    sols = [r for r in sp.solve(x ** 2 - c - d, x) + sp.solve(x ** 2 - c + d, x) if r.is_real]
    n = len(set(sols))
    return mc(R, f"$|x^2 - {c}| = {d}$ tenglama nechta haqiqiy ildizga ega?", n, [n + 2 if n < 4 else 2, n - 2 if n > 1 else 3, 1 if n != 1 else 3], f"$x^2 = {c+d}$ yoki $x^2 = {c-d}$" + ("" if c - d >= 0 else f" (manfiy, ildiz yo'q)") + f": jami ${n}$ ta ildiz.")

# ---------- 6.2 Modulli tengsizliklar
def t62a(R):
    p, b2 = ri(R, -9, 9), ri(R, 1, 9)
    n = 2 * b2 - 1
    return mc(R, f"$|x {sg(-p)}| < {b2}$ tengsizlikning butun yechimlari nechta?", n, [2 * b2 + 1, 2 * b2, b2], f"${p-b2} < x < {p+b2}$: ${n}$ ta butun son.")
def t62b(R):
    p, b2 = ri(R, -9, 9), ri(R, 1, 9)
    S = sp.Union(sp.Interval(-sp.oo, p - b2), sp.Interval(p + b2, sp.oo))
    assert solveset(sp.Abs(x - p) >= b2) == S
    return mc(R, f"$|x {sg(-p)}| \\ge {b2}$ tengsizlikni yeching.", I(S), [I(sp.Interval(p - b2, p + b2)), I(sp.Union(sp.Interval.open(-sp.oo, p - b2), sp.Interval.open(p + b2, sp.oo))), I(sp.Union(sp.Interval(-sp.oo, -p - b2), sp.Interval(-p + b2, sp.oo))) if p else I(sp.Interval(b2, sp.oo))], f"$x {sg(-p)} \\le -{b2}$ yoki $x {sg(-p)} \\ge {b2}$.")
def t62c(R):
    k = ri(R, 2, 4); m = ri(R, -9, 9); b2 = ri(R, 2, 12)
    S = solveset(sp.Abs(k * x + m) <= b2)
    n = len([t for t in range(-40, 40) if abs(k * t + m) <= b2])
    return mc(R, f"$|{lx(k*x+m)}| \\le {b2}$ tengsizlikning butun yechimlari nechta?", n, [n + 1, n - 1 if n > 1 else n + 2, 2 * b2 + 1 if 2 * b2 + 1 != n else n + 3], f"$-{b2} \\le {lx(k*x+m)} \\le {b2}$, ya'ni ${ivs(S)}$: ${n}$ ta butun son.")
def t62d(R):
    p, b2 = ri(R, -6, 9), ri(R, 1, 6)
    v = p + b2 - 1
    return mc(R, f"$|x {sg(-p)}| < {b2}$ ning eng katta butun yechimini toping.", v, [p + b2, p - b2 + 1, b2 - 1 if b2 - 1 != v else v + 2], f"${p-b2} < x < {p+b2}$; eng kattasi ${v}$.")

# ---------- 6.3 Sistema
def t63a(R):
    k, b2 = ri(R, 2, 9), ri(R, -8, 6)
    S = [t for t in range(-20, 20) if abs(t) < k and t > b2]
    if not S: return None
    return mc(R, f"$\\begin{{cases}} |x| < {k} \\\\ x > {b2} \\end{{cases}}$ sistemaning butun yechimlari nechta?", len(S), [len(S) + 1, 2 * k - 1 if 2 * k - 1 != len(S) else len(S) + 2, len(S) - 1 if len(S) > 1 else len(S) + 3], f"$-{k} < x < {k}$ va $x > {b2}$: ${len(S)}$ ta butun son.")
def t63b(R):
    p, b2, q, d = ri(R, -5, 5), ri(R, 1, 6), ri(R, -5, 5), ri(R, 1, 6)
    S = [t for t in range(-30, 30) if abs(t - p) <= b2 and abs(t - q) <= d]
    if not S: return None
    return mc(R, f"$|x {sg(-p)}| \\le {b2}$ va $|x {sg(-q)}| \\le {d}$ tengsizliklarni birga qanoatlantiradigan butun sonlar nechta?", len(S), [len(S) + 1, len(S) + 2, len(S) - 1 if len(S) > 1 else len(S) + 3], f"$[{p-b2}; {p+b2}]$ va $[{q-d}; {q+d}]$ kesishmasi $[{max(p-b2,q-d)}; {min(p+b2,q+d)}]$: ${len(S)}$ ta butun son.")
def t63c(R):
    k = ri(R, 2, 8)
    S = [t for t in range(-20, 20) if abs(t) <= k and t * t - t > 0]
    return mc(R, f"$|x| \\le {k}$ va $x^2 - x > 0$ ni birga qanoatlantiradigan butun sonlar nechta?", len(S), [len(S) + 2, 2 * k + 1, len(S) + 1], f"$x(x - 1) > 0$ da $x = 0$ va $x = 1$ chiqib ketadi: ${2*k+1} - 2 = {len(S)}$.")

# ---------- 7.1 Irratsional tenglamalar
def t71a(R):
    a_, b2 = ri(R, -9, 9), ri(R, 1, 9)
    v = b2 * b2 - a_
    return mc(R, f"$\\sqrt{{x {sg(a_)}}} = {b2}$ tenglamani yeching.", v, [b2 - a_, b2 * b2 + a_, v + 1], f"Kvadratga ko'taramiz: $x {sg(a_)} = {b2*b2}$, $x = {v}$.")
def t71b(R):
    r = ri(R, 2, 9); c = ri(R, 0, r - 1)
    # sqrt(p x + q) = x - c, ildiz r, begona ildiz s < c
    s = ri(R, -6, c - 1) if c > -5 else None
    if s is None or s == r: return None
    # (x-c)^2 = p x + q with roots r, s -> x^2 - (2c+p) x + c^2 - q = 0, r+s = 2c+p, rs = c^2 - q
    p = r + s - 2 * c; q = c * c - r * s
    if p == 0: return None
    return mc(R, f"$\\sqrt{{{lx(p*x+q)}}} = x {sg(-c)}$ tenglamani yeching.", r, [s, f"${s}$ va ${r}$" if s < r else f"${r}$ va ${s}$", r + 1], f"Kvadratga ko'tarsak ildizlar ${r}$ va ${s}$; lekin $x {sg(-c)} \\ge 0$ shart: $x = {s}$ begona. Javob: $x = {r}$.")
def t71c(R):
    p, q, r = ri(R, 2, 5), ri(R, -9, 9), ri(R, 1, 9)
    # sqrt(p x + q) = sqrt(x + t), ildiz r: p r + q = r + t, t = (p-1) r + q; ikkalasi >= 0
    t = (p - 1) * r + q
    if r + t < 0: return None
    return mc(R, f"$\\sqrt{{{lx(p*x+q)}}} = \\sqrt{{x {sg(t)}}}$ tenglamani yeching.", r, [-r, r + 1, sp.Rational(t + q, p - 1) if p > 1 and sp.Rational(t + q, p - 1) != r else r + 2], f"${lx(p*x+q)} = x {sg(t)}$, $x = {r}$; ildiz ostidagi ifoda ${p*r+q} \\ge 0$ — mos.")
def t71d(R):
    b2 = ri(R, 1, 9)
    return mc(R, f"$\\sqrt{{x - {ri(R,1,9)}}} = -{b2}$ tenglama nechta ildizga ega?", "ildizi yo'q", ["$1$ ta", "$2$ ta", "cheksiz ko'p"], "Arifmetik kvadrat ildiz manfiy bo'lmaydi.")

# ---------- 7.2 Irratsional tengsizliklar
def t72a(R):
    a_, b2 = ri(R, -6, 9), ri(R, 1, 5)
    n = b2 * b2
    return mc(R, f"$\\sqrt{{x {sg(-a_)}}} < {b2}$ tengsizlikning butun yechimlari nechta?", n, [n + 1, n - 1, b2], f"$0 \\le x {sg(-a_)} < {b2*b2}$: $x \\in [{a_}; {a_+n})$, ${n}$ ta butun son.")
def t72b(R):
    a_, b2 = ri(R, -6, 9), ri(R, 1, 5)
    v = b2 * b2 - a_
    return mc(R, f"$\\sqrt{{x {sg(a_)}}} \\ge {b2}$ tengsizlikning eng kichik butun yechimini toping.", v, [v + 1, b2 - a_ if b2 - a_ != v else v - 1, -a_ if -a_ != v else v + 2], f"$x {sg(a_)} \\ge {b2*b2}$, $x \\ge {v}$.")
def t72c(R):
    a_, b2 = ri(R, -6, 9), ri(R, 1, 4)
    S = sp.Interval(a_, a_ + b2 * b2)
    return mc(R, f"$\\sqrt{{x {sg(-a_)}}} \\le {b2}$ tengsizlikni yeching.", I(S), [I(sp.Interval(-sp.oo, a_ + b2 * b2)), I(sp.Interval(a_, a_ + b2)) if b2 > 1 else I(sp.Interval(a_ - 1, a_ + 1)), I(sp.Interval.Ropen(a_, a_ + b2 * b2)), I(sp.Interval(0, a_ + b2 * b2)) if a_ else I(sp.Interval(-1, b2 * b2))], f"Ildiz mavjud: $x \\ge {a_}$; kvadratga ko'tarib: $x \\le {a_+b2*b2}$.")

# ---------- 8.1 Arifmetik progressiya
def t81a(R):
    a1, d, n = ri(R, -10, 15), ri(R, -5, 7, (0,)), ri(R, 5, 30)
    v = a1 + (n - 1) * d
    return mc(R, f"Arifmetik progressiyada $a_1 = {a1}$, $d = {d}$. $a_{{{n}}}$ ni toping.", v, [a1 + n * d, v - a1 if v - a1 != v else v + 1, a1 * n + d], f"$a_n = a_1 + (n - 1)d = {a1} + {n-1} \\cdot ({d}) = {v}$.")
def t81b(R):
    a1, d, n = ri(R, -10, 15), ri(R, -4, 6, (0,)), ri(R, 5, 20)
    v = n * (2 * a1 + (n - 1) * d) // 2
    return mc(R, f"Arifmetik progressiyada $a_1 = {a1}$, $d = {d}$. Dastlabki ${n}$ ta had yig'indisini toping.", v, [n * (a1 + (n - 1) * d), v + a1, (n - 1) * (2 * a1 + (n - 2) * d) // 2], f"$S_n = \\dfrac{{2a_1 + (n - 1)d}}{{2}} \\cdot n = \\dfrac{{{2*a1+(n-1)*d}}}{{2}} \\cdot {n} = {v}$.")
def t81c(R):
    d = ri(R, -5, 7, (0,)); k, m = sorted(R.sample(range(2, 20), 2)); ak = ri(R, -20, 30)
    am = ak + (m - k) * d
    return mc(R, f"Arifmetik progressiyada $a_{{{k}}} = {ak}$, $a_{{{m}}} = {am}$. Ayirmani toping.", d, [sp.Rational(am - ak, m - k + 1), -d, am - ak], f"$d = \\dfrac{{a_{{{m}}} - a_{{{k}}}}}{{{m} - {k}}} = \\dfrac{{{am-ak}}}{{{m-k}}} = {d}$.")
def t81d(R):
    a1, d = ri(R, -10, 10), ri(R, -6, 6, (0,)); k = ri(R, 3, 12)
    s_ = (a1 + (k - 2) * d) + (a1 + k * d)
    v = a1 + (k - 1) * d
    return mc(R, f"Arifmetik progressiyada $a_{{{k-1}}} + a_{{{k+1}}} = {s_}$. $a_{{{k}}}$ ni toping.", v, [s_, 2 * s_, v + d], f"$a_{{{k}}} = \\dfrac{{a_{{{k-1}}} + a_{{{k+1}}}}}{{2}} = {v}$.")

# ---------- 8.2 Geometrik progressiya
def t82a(R):
    b1, q, n = ri(R, -5, 6, (0,)), R.choice([-3, -2, 2, 3]), ri(R, 3, 7)
    v = b1 * q ** (n - 1)
    return mc(R, f"Geometrik progressiyada $b_1 = {b1}$, $q = {q}$. $b_{{{n}}}$ ni toping.", v, [b1 * q ** n, -v, b1 + (n - 1) * q], f"$b_n = b_1 q^{{n-1}} = {b1} \\cdot ({q})^{{{n-1}}} = {v}$.")
def t82b(R):
    b1, q, n = ri(R, 1, 5), R.choice([2, 3]), ri(R, 3, 7)
    v = b1 * (q ** n - 1) // (q - 1)
    return mc(R, f"Geometrik progressiyada $b_1 = {b1}$, $q = {q}$. Dastlabki ${n}$ ta had yig'indisini toping.", v, [b1 * q ** (n - 1), b1 * (q ** (n + 1) - 1) // (q - 1), v - b1], f"$S_n = \\dfrac{{b_1(q^n - 1)}}{{q - 1}} = \\dfrac{{{b1}({q**n} - 1)}}{{{q-1}}} = {v}$.")
def t82c(R):
    b1, q = ri(R, 1, 6), R.choice([2, 3, -2, -3, 4, -4])
    k = R.choice([1, 3]) if abs(q) < 4 else 1
    bk = b1 * q ** k
    return mc(R, f"Geometrik progressiyada $b_1 = {b1}$, $b_{{{k+1}}} = {bk}$. Maxrajni ($q$ ni) toping.", q, [-q, q * q, sp.Rational(bk, b1) - 1 if k > 1 else bk - b1],
              (f"$q = \\dfrac{{b_2}}{{b_1}} = \\dfrac{{{bk}}}{{{b1}}} = {q}$." if k == 1 else f"$q^{{{k}}} = \\dfrac{{{bk}}}{{{b1}}} = {q**k}$, $q = {q}$."))
def t82d(R):
    b1 = ri(R, 1, 12); q = R.choice([sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(2, 3), sp.Rational(1, 4)])
    v = b1 / (1 - q)
    return mc(R, f"Cheksiz kamayuvchi geometrik progressiyada $b_1 = {b1}$, $q = {lx(q)}$. Yig'indini toping.", v, [b1 / (1 + q), b1 * q, v + 1], f"$S = \\dfrac{{b_1}}{{1 - q}} = \\dfrac{{{b1}}}{{{lx(1-q)}}} = {lx(v)}$.")

# ---------- 9.1 Sonlarga oid
def t91a(R):
    xs, ys = ri(R, 10, 90), ri(R, 5, 60)
    if xs == ys: return None
    s_, d_ = xs + ys, abs(xs - ys)
    return mc(R, f"Ikki sonning yig'indisi ${s_}$, ayirmasi ${d_}$. Kattasini toping.", max(xs, ys), [min(xs, ys), s_ - d_, sp.Rational(s_, 2)], f"Katta son $\\dfrac{{{s_} + {d_}}}{{2}} = {max(xs,ys)}$.")
def t91b(R):
    m = ri(R, -20, 50); k = R.choice([3, 5])
    s_ = k * m
    return mc(R, f"${k}$ ta ketma-ket butun sonning yig'indisi ${s_}$. Ularning eng kattasini toping.", m + k // 2, [m, m - k // 2, m + k], f"O'rtadagi son $\\dfrac{{{s_}}}{{{k}}} = {m}$; eng kattasi ${m + k//2}$.")
def t91c(R):
    k = ri(R, 2, 7); v = ri(R, 3, 30)
    return mc(R, f"Bir son ikkinchisidan ${k}$ marta katta, ularning yig'indisi ${v*(k+1)}$. Kichik sonni toping.", v, [v * k, v + k, v * (k + 1) // k if v * (k + 1) % k == 0 and v * (k + 1) // k != v else v + 1], f"$x + {k}x = {v*(k+1)}$, $x = {v}$.")
def t91d(R):
    t, u = ri(R, 1, 8), ri(R, 1, 9)
    if t == u: return None
    n = 10 * t + u; m = 10 * u + t
    return mc(R, f"Ikki xonali sonning raqamlari yig'indisi ${t+u}$. Raqamlari o'rni almashtirilsa son ${abs(m-n)}$ ga {'ortadi' if m > n else 'kamayadi'}. Sonni toping.", n, [m, n + 9 if n + 9 < 100 else n - 18, 10 * t + (u + 1) % 10], f"$\\overline{{ab}} - \\overline{{ba}} = 9(a - b)$: $a - b = {t-u}$, $a + b = {t+u}$; son ${n}$.")

# ---------- 9.2 Foiz
def t92a(R):
    p, q = R.choice([10, 20, 25, 30, 40, 50]), R.choice([10, 20, 25, 30, 40, 50])
    c = 100 * ri(R, 2, 20)
    v = F(c) * (100 + p) / 100 * (100 - q) / 100
    return mc(R, f"Narxi ${c}$ so'm bo'lgan mahsulot narxi ${p}\\%$ oshirildi, keyin ${q}\\%$ kamaytirildi. Oxirgi narx?", v, [F(c * (100 + p - q), 100), c, v + 10], f"${c} \\cdot {dec(F(100+p,100))[1:-1]} \\cdot {dec(F(100-q,100))[1:-1]} = {tex(v)[1:-1]}$ so'm.")
def t92b(R):
    old = 10 * ri(R, 5, 50); p = R.choice([5, 10, 15, 20, 25, 40, 50, 60, 75])
    new = F(old * (100 + p), 100)
    if new.denominator != 1: return None
    return mc(R, f"Narx ${old}$ dan ${new}$ gacha oshdi. Necha foizga oshgan?", p, [F(100 * (new - old), new), p + 5, 100 + p], f"$\\dfrac{{{new} - {old}}}{{{old}}} \\cdot 100\\% = {p}\\%$.", fmt=lambda v: f"${tex(v)[1:-1]}\\%$")
def t92c(R):
    m1, p1, m2, p2 = ri(R, 1, 6) * 100, R.choice([10, 20, 30, 40]), ri(R, 1, 6) * 100, R.choice([5, 15, 25, 50])
    v = F(m1 * p1 + m2 * p2, m1 + m2)
    return mc(R, f"${p1}\\%$ li ${m1}$ g eritma bilan ${p2}\\%$ li ${m2}$ g eritma aralashtirildi. Hosil bo'lgan eritma necha foizli?", v, [F(p1 + p2, 2), p1 + p2, v + 5], f"Modda: ${m1*p1//100} + {m2*p2//100}$ g; $\\dfrac{{{(m1*p1+m2*p2)//100}}}{{{m1+m2}}} \\cdot 100\\% = {tex(v)[1:-1]}\\%$.", fmt=lambda v: f"${tex(v)[1:-1]}\\%$")
def t92d(R):
    p = R.choice([10, 20, 25, 40, 50]); part = ri(R, 2, 30) * p
    v = part * 100 // p
    return mc(R, f"Sonning ${p}\\%$ i ${part}$ ga teng. Sonni toping.", v, [part * p // 100 if part * p % 100 == 0 else part + p, part + p, v // 2], f"$\\dfrac{{{part}}}{{{p}}} \\cdot 100 = {v}$.")

# ---------- 9.3 Harakat
def t93a(R):
    v1, v2, t = ri(R, 30, 90), ri(R, 30, 90), ri(R, 2, 6)
    s = (v1 + v2) * t
    return mc(R, f"Oralig'i ${s}$ km bo'lgan ikki shahardan bir vaqtda ${v1}$ km/soat va ${v2}$ km/soat tezlikda ikki mashina bir-biriga qarab yo'lga chiqdi. Necha soatdan keyin uchrashadi?", t, [sp.Rational(s, abs(v1 - v2)) if v1 != v2 else t + 2, t + 1, sp.Rational(s, v1)], f"Yaqinlashish tezligi ${v1+v2}$ km/soat: $\\dfrac{{{s}}}{{{v1+v2}}} = {t}$ soat.")
def t93b(R):
    v, c = ri(R, 12, 30), ri(R, 1, 5); t = ri(R, 2, 6)
    s = (v + c) * t
    return mc(R, f"Qayiqning turg'un suvdagi tezligi ${v}$ km/soat, oqim tezligi ${c}$ km/soat. Qayiq oqim bo'yicha ${s}$ km ni necha soatda o'tadi?", t, [sp.Rational(s, v - c), sp.Rational(s, v), t + 1], f"Oqim bo'yicha tezlik ${v} + {c} = {v+c}$; $\\dfrac{{{s}}}{{{v+c}}} = {t}$ soat.")
def t93c(R):
    v1, d = ri(R, 40, 70), ri(R, 5, 20); t0 = ri(R, 1, 3)
    v2 = v1 + d
    tt = sp.Rational(v1 * t0, d)
    return mc(R, f"Birinchi mashina ${v1}$ km/soat tezlikda yo'lga chiqdi. ${t0}$ soatdan keyin xuddi shu joydan ${v2}$ km/soat tezlikda ikkinchisi chiqdi. Ikkinchisi birinchisini necha soatda quvib yetadi?", tt, [sp.Rational(v2 * t0, d), tt + t0, sp.Rational(v1 * t0, v2)], f"Boshlang'ich masofa ${v1*t0}$ km, yaqinlashish tezligi ${d}$: $\\dfrac{{{v1*t0}}}{{{d}}} = {lx(tt)}$ soat.")
def t93d(R):
    s, t1, t2 = 60 * ri(R, 1, 5), ri(R, 2, 5), ri(R, 2, 5)
    if t1 == t2: return None
    v = sp.Rational(2 * s, t1 + t2)
    return mc(R, f"Mashina ${s}$ km ni ${t1}$ soatda borib, ${t2}$ soatda qaytdi. O'rtacha tezligini toping (km/soat).", v, [(sp.Rational(s, t1) + sp.Rational(s, t2)) / 2, sp.Rational(s, t1 + t2), v + 5], f"Butun yo'l ${2*s}$ km, vaqt ${t1+t2}$ soat: ${lx(v)}$ km/soat.")

# ---------- 9.4 Ish
def t94a(R):
    a_, b2 = R.choice([(2, 3), (3, 6), (4, 12), (6, 12), (10, 15), (12, 24), (6, 3), (5, 20), (4, 6), (9, 18), (8, 24), (12, 6)])
    v = sp.Rational(a_ * b2, a_ + b2)
    return mc(R, f"Bir ishchi ishni ${a_}$ soatda, ikkinchisi ${b2}$ soatda bajaradi. Birga necha soatda bajarishadi?", v, [sp.Rational(a_ + b2, 2), a_ + b2, abs(a_ - b2) if a_ != b2 else v + 1], f"Birgalikdagi unumdorlik $\\dfrac{{1}}{{{a_}}} + \\dfrac{{1}}{{{b2}}} = {lx(1/v)}$ (ish/soat); vaqt $1 : {lx(1/v)} = {lx(v)}$ soat.")
def t94b(R):
    a_, b2 = R.choice([(3, 6), (4, 12), (6, 12), (2, 6), (5, 20), (4, 6), (10, 15), (6, 9)])
    v = sp.Rational(a_ * b2, b2 - a_)
    return mc(R, f"Birinchi quvur hovuzni ${a_}$ soatda to'ldiradi, ikkinchisi ${b2}$ soatda bo'shatadi. Ikkalasi birga ochilsa, hovuz necha soatda to'ladi?", v, [sp.Rational(a_ * b2, a_ + b2), b2 - a_, v + 1], f"Har soatda $\\dfrac{{1}}{{{a_}}} - \\dfrac{{1}}{{{b2}}} = {lx(1/v)}$ qism to'ladi; vaqt ${lx(v)}$ soat.")
def t94c(R):
    a_, t = R.choice([(6, 2), (12, 3), (10, 4), (8, 2), (9, 3), (15, 5), (20, 4)])
    # birinchisi a soatda; t soat birga ishlab tugatishdi -> ikkinchisi b: t(1/a + 1/b) = 1
    b2 = sp.Rational(1, sp.Rational(1, t) - sp.Rational(1, a_))
    return mc(R, f"Ikki ishchi birga ishni ${t}$ soatda bajaradi. Birinchisi yolg'iz ${a_}$ soatda bajaradi. Ikkinchisi yolg'iz necha soatda bajaradi?", b2, [a_ - t, a_ + t, b2 + 1], f"Ikkinchisining unumdorligi $\\dfrac{{1}}{{{t}}} - \\dfrac{{1}}{{{a_}}} = {lx(1/b2)}$; vaqti ${lx(b2)}$ soat.")

# ---------- 10.1 Koordinatalar
TR = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25)]
def t101a(R):
    dx, dy, d = R.choice(TR)
    x1, y1 = ri(R, -9, 9), ri(R, -9, 9)
    x2, y2 = x1 + R.choice([-1, 1]) * dx, y1 + R.choice([-1, 1]) * dy
    return mc(R, f"$A({x1}; {y1})$ va $B({x2}; {y2})$ nuqtalar orasidagi masofani toping.", d, [dx + dy, d * d, d + 1], f"$\\sqrt{{{dx}^2 + {dy}^2}} = {d}$.")
def t101b(R):
    x1, y1, x2, y2 = [ri(R, -9, 9) for _ in range(4)]
    mx_, my_ = sp.Rational(x1 + x2, 2), sp.Rational(y1 + y2, 2)
    return mc(R, f"$A({x1}; {y1})$ va $B({x2}; {y2})$ kesma o'rtasining koordinatalarini toping.", f"$({lx(mx_)}; {lx(my_)})$", [f"$({lx(my_)}; {lx(mx_)})$" if mx_ != my_ else f"$({lx(mx_+1)}; {lx(my_)})$", f"$({x2-x1}; {y2-y1})$", f"$({lx(sp.Rational(x2-x1,2))}; {lx(sp.Rational(y2-y1,2))})$", f"$({lx(mx_)}; {lx(-my_)})$" if my_ else f"$({lx(mx_)}; 1)$"], "O'rta nuqta: koordinatalarning o'rta arifmetigi.")
def t101c(R):
    x1, y1 = ri(R, -9, 9, (0,)), ri(R, -9, 9, (0,))
    k = R.choice(["Ox", "Oy", "O"])
    v = {"Ox": (x1, -y1), "Oy": (-x1, y1), "O": (-x1, -y1)}[k]
    others = [(x1, -y1), (-x1, y1), (-x1, -y1), (y1, x1), (y1 + 1, x1), (x1 + 1, y1 - 1)]
    return mc(R, f"$A({x1}; {y1})$ nuqtaga {'$Ox$ o‘qiga' if k=='Ox' else ('$Oy$ o‘qiga' if k=='Oy' else 'koordinata boshiga')} nisbatan simmetrik nuqtani toping.".replace("‘", "'"), f"$({v[0]}; {v[1]})$", [f"$({o[0]}; {o[1]})$" for o in others if o != v], {"Ox": "$Ox$ ga nisbatan $y$ ishorasi o'zgaradi.", "Oy": "$Oy$ ga nisbatan $x$ ishorasi o'zgaradi.", "O": "Koordinata boshiga nisbatan ikkala ishora o'zgaradi."}[k])
def t101d(R):
    k = ri(R, 2, 9); xs, ys = R.choice([(1, 1), (-1, 1), (1, -1), (-1, -1)])
    q = {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}[(xs, ys)]
    a1, b1 = xs * ri(R, 1, 9), ys * ri(R, 1, 9)
    return mc(R, f"$M({a1}; {b1})$ nuqta qaysi chorakda joylashgan?", f"{q} chorak", [f"{c} chorak" for c in ("I", "II", "III", "IV") if c != q], "Ishoralarga qarab: I $(+; +)$, II $(-; +)$, III $(-; -)$, IV $(+; -)$.")

# ---------- 10.2 Chiziqli funksiya
def t102a(R):
    x1, x2 = sorted(R.sample(range(-6, 7), 2)); k = ri(R, -4, 5, (0,)); b2 = ri(R, -9, 9)
    y1, y2 = k * x1 + b2, k * x2 + b2
    return mc(R, f"$A({x1}; {y1})$ va $B({x2}; {y2})$ nuqtalardan o'tuvchi to'g'ri chiziqning burchak koeffitsiyentini toping.", k, [-k, sp.Rational(x2 - x1, y2 - y1), k + 1], f"$k = \\dfrac{{{y2} - ({y1})}}{{{x2} - ({x1})}} = {k}$.")
def t102b(R):
    k, b2 = ri(R, -5, 5, (0,)), ri(R, -12, 12, (0,))
    v = sp.Rational(-b2, k)
    return mc(R, f"$y = {lx(k*x+b2)}$ funksiya grafigi $Ox$ o'qini qaysi nuqtada kesadi (abssissasini toping)?", v, [-v, b2, sp.Rational(b2, k) if sp.Rational(b2, k) != v else v + 1], f"$y = 0$: ${lx(k*x+b2)} = 0$, $x = {lx(v)}$.")
def t102c(R):
    k, b2 = ri(R, -5, 5, (0,)), ri(R, -9, 9); x0, y0 = ri(R, -5, 5), ri(R, -9, 9)
    nb = y0 - k * x0
    return mc(R, f"$y = {lx(k*x+b2)}$ ga parallel va $M({x0}; {y0})$ nuqtadan o'tuvchi to'g'ri chiziq tenglamasi?", f"$y = {lx(k*x+nb)}$", [f"$y = {lx(-k*x+nb)}$", f"$y = {lx(k*x+b2)}$" if b2 != nb else f"$y = {lx(k*x+nb+1)}$", f"$y = {lx(k*x+y0)}$" if y0 != nb else f"$y = {lx(k*x-nb+1)}$", f"$y = {lx(k*x+nb+2)}$"], f"Parallel — bir xil $k = {k}$; $b = {y0} - ({k}) \\cdot ({x0}) = {nb}$.")
def t102d(R):
    k, b2 = ri(R, -5, 5, (0,)), ri(R, -9, 9); x0 = ri(R, -6, 6)
    v = k * x0 + b2
    return mc(R, f"$f(x) = {lx(k*x+b2)}$ bo'lsa, $f({x0})$ ni toping.", v, [-v if v else 1, k * x0 - b2 if k * x0 - b2 != v else v + 2, v + k], f"$f({x0}) = {k} \\cdot ({x0}) {sg(b2)} = {v}$.")

# ---------- 10.3 Kvadratik funksiya
def t103a(R):
    a_, h, k = ri(R, -3, 3, (0,)), ri(R, -6, 6), ri(R, -9, 9)
    e = sp.expand(a_ * (x - h) ** 2 + k)
    return mc(R, f"$y = {lx(e)}$ parabola uchining koordinatalarini toping.", f"$({h}; {k})$", [f"$({-h}; {k})$" if h else f"$({h+1}; {k})$", f"$({h}; {-k})$" if k else f"$({h}; {k+1})$", f"$({k}; {h})$" if h != k else f"$({h+2}; {k})$", f"$({-h}; {-k})$" if h or k else f"$(1; 1)$"], f"$x_0 = -\\dfrac{{b}}{{2a}} = {h}$, $y_0 = y({h}) = {k}$.")
def t103b(R):
    a_, h, k = ri(R, 1, 3), ri(R, -6, 6), ri(R, -9, 9)
    e = sp.expand(a_ * (x - h) ** 2 + k)
    return mc(R, f"$y = {lx(e)}$ funksiyaning eng kichik qiymatini toping.", k, [h, -k if k else 1, e.subs(x, 0) if e.subs(x, 0) != k else k + 1], f"Uchi $x_0 = {h}$ da: $y_{{min}} = {k}$.")
def t103c(R):
    r1, r2 = ri(R, -8, 8), ri(R, -8, 8); a_ = ri(R, -2, 2, (0,))
    if r1 == r2: return None
    e = sp.expand(a_ * (x - r1) * (x - r2))
    return mc(R, f"$y = {lx(e)}$ parabola $Ox$ o'qini qaysi nuqtalarda kesadi?", f"$x = {min(r1,r2)}$ va $x = {max(r1,r2)}$", [f"$x = {-max(r1,r2)}$ va $x = {-min(r1,r2)}$", f"$x = {min(r1,r2)-1}$ va $x = {max(r1,r2)+1}$", f"$x = {r1*r2}$ va $x = {r1+r2}$" if {r1 * r2, r1 + r2} != {r1, r2} else f"$x = 0$ va $x = {r1+r2+1}$", f"$x = {min(r1,r2)}$ va $x = {max(r1,r2)+2}$", f"$x = {min(r1,r2)-2}$ va $x = {max(r1,r2)}$"], f"$y = 0$: ${lx(sp.factor(e))} = 0$.")
def t103d(R):
    a_, b2, c = ri(R, -3, 3, (0,)), ri(R, -8, 8), ri(R, -9, 9)
    e = a_ * x ** 2 + b2 * x + c
    return mc(R, f"$y = {lx(e)}$ parabola $Oy$ o'qini qaysi nuqtada kesadi?", f"$(0; {c})$", [f"$({c}; 0)$" if c else "$(1; 0)$", f"$(0; {a_})$" if a_ != c else f"$(0; {c+1})$", f"$(0; {b2})$" if b2 not in (c, a_) else f"$(0; {-c-2})$", f"$(0; {c+3})$", f"$(0; {c-3})$"], f"$x = 0$ da $y = {c}$.")

# ---------- 10.4 Teskari funksiya
def t104a(R):
    k, b2 = ri(R, -5, 5, (0, 1, -1)), ri(R, -9, 9, (0,))
    inv = (x - b2) / k
    return mc(R, f"$y = {lx(k*x+b2)}$ funksiyaga teskari funksiyani toping.", f"$y = {lx(sp.together(inv))}$", [f"$y = {lx(sp.together((x + b2) / k))}$", f"$y = {lx(k*x-b2)}$", f"$y = {lx(sp.together(x/k - b2))}$"], f"$x$ ni $y$ orqali ifodalab, $x$ va $y$ ni almashtiramiz: $y = \\dfrac{{x {sg(-b2)}}}{{{k}}}$.")
def t104b(R):
    k, b2 = ri(R, -5, 5, (0, 1)), ri(R, -9, 9); x0 = ri(R, -6, 6)
    c = k * x0 + b2
    return mc(R, f"$f(x) = {lx(k*x+b2)}$ bo'lsa, $f^{{-1}}({c})$ ni toping.", x0, [k * c + b2, -x0 if x0 else 1, x0 + 1], f"$f(x) = {c}$ tenglamani yechamiz: $x = {x0}$.")
def t104c(R):
    a_ = ri(R, 2, 12)
    return mc(R, f"$y = \\dfrac{{{a_}}}{{x}}$ funksiyaga teskari funksiyani toping.", f"$y = \\dfrac{{{a_}}}{{x}}$", [f"$y = \\dfrac{{x}}{{{a_}}}$", f"$y = {a_}x$", f"$y = -\\dfrac{{{a_}}}{{x}}$"], f"$x = \\dfrac{{{a_}}}{{y}}$ — funksiya o'z-o'ziga teskari.")

# ---------- 10.5 Aralash
def t105a(R):
    k1, b1, k2, b2 = ri(R, -4, 4, (0,)), ri(R, -6, 6), ri(R, -4, 4, (0,)), ri(R, -6, 6)
    x0 = ri(R, -4, 4)
    v = k1 * (k2 * x0 + b2) + b1
    return mc(R, f"$f(x) = {lx(k1*x+b1)}$, $g(x) = {lx(k2*x+b2)}$ bo'lsa, $f(g({x0}))$ ni toping.", v, [k2 * (k1 * x0 + b1) + b2 if k2 * (k1 * x0 + b1) + b2 != v else v + 1, (k1 * x0 + b1) * (k2 * x0 + b2) if (k1 * x0 + b1) * (k2 * x0 + b2) != v else v - 2, v + k1], f"$g({x0}) = {k2*x0+b2}$; $f({k2*x0+b2}) = {v}$.")
def t105b(R):
    k1, b1, k2 = ri(R, -4, 4, (0,)), ri(R, -9, 9), ri(R, -4, 4, (0,))
    if k1 == k2: return None
    x0 = ri(R, -5, 5); y0 = k1 * x0 + b1; b2 = y0 - k2 * x0
    return mc(R, f"$y = {lx(k1*x+b1)}$ va $y = {lx(k2*x+b2)}$ to'g'ri chiziqlar kesishish nuqtasining abssissasini toping.", x0, [y0 if y0 != x0 else x0 + 1, -x0 if x0 else 2, x0 + 2], f"${lx(k1*x+b1)} = {lx(k2*x+b2)}$, $x = {x0}$.")
def t105c(R):
    p, q = sorted(R.sample(range(-8, 9), 2))
    S = sp.Interval(p, q)
    return mc(R, f"$y = \\sqrt{{(x {sg(-p)})({q} - x)}}$ funksiyaning aniqlanish sohasini toping.", I(S), [I(sp.Interval.open(p, q)), I(sp.Union(sp.Interval(-sp.oo, p), sp.Interval(q, sp.oo))), I(sp.Interval(-q, -p)) if p != -q else I(sp.Interval(p, sp.oo)), I(sp.Interval(-sp.oo, q))], f"$(x {sg(-p)})({q} - x) \\ge 0$: $x \\in [{p}; {q}]$.")
def t105d(R):
    a_, h, k = ri(R, 1, 3), ri(R, -5, 5), ri(R, -9, 9)
    e = sp.expand(a_ * (x - h) ** 2 + k)
    return mc(R, f"$y = {lx(e)}$ funksiyaning qiymatlar sohasini toping.", I(sp.Interval(k, sp.oo)), [I(sp.Interval(-sp.oo, k)), I(sp.Interval(h, sp.oo)) if h != k else I(sp.Interval(k + 1, sp.oo)), I(sp.Interval.open(k, sp.oo))], f"Parabola tarmoqlari yuqoriga, uchi $({h}; {k})$: $[{k}; +\\infty)$.")

GEN = {
 "6.1": [t61a, t61b, t61c, t61d, t61e], "6.2": [t62a, t62b, t62c, t62d], "6.3": [t63a, t63b, t63c],
 "7.1": [t71a, t71b, t71c, t71d], "7.2": [t72a, t72b, t72c],
 "8.1": [t81a, t81b, t81c, t81d], "8.2": [t82a, t82b, t82c, t82d],
 "9.1": [t91a, t91b, t91c, t91d], "9.2": [t92a, t92b, t92c, t92d], "9.3": [t93a, t93b, t93c, t93d], "9.4": [t94a, t94b, t94c],
 "10.1": [t101a, t101b, t101c, t101d], "10.2": [t102a, t102b, t102c, t102d], "10.3": [t103a, t103b, t103c, t103d],
 "10.4": [t104a, t104b, t104c], "10.5": [t105a, t105b, t105c, t105d],
}
