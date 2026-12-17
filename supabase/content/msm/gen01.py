from gen import *

# ---------- 1.1.1 Hisoblash
def t111a(R):
    a, b, c, d = ri(R, 12, 49), ri(R, 11, 29), ri(R, 12, 49), ri(R, 11, 29)
    v = a * b - c * d
    return mc(R, f"${a} \\cdot {b} - {c} \\cdot {d}$ ni hisoblang.", v, [a * b + c * d, v + 10, v - 10],
              f"${a} \\cdot {b} = {a*b}$, ${c} \\cdot {d} = {c*d}$; ${a*b} - {c*d} = {v}$.")
def t111b(R):
    m = ri(R, 40, 99); k = ri(R, 2, 9)
    v = (m + k) * (m - k)
    return mc(R, f"${m+k}^2 - {m-k}^2$ ni hisoblang.", (m + k) ** 2 - (m - k) ** 2, [2 * k * m // 2, 4 * k * m + k * k, (2 * k) ** 2],
              f"Kvadratlar ayirmasi: $({m+k} - {m-k})({m+k} + {m-k}) = {2*k} \\cdot {2*m} = {4*k*m}$.")
def t111c(R):
    a, b, c, d = ri(R, 100, 900), ri(R, 2, 9), ri(R, 50, 400), ri(R, 2, 9)
    v = a * b - c * d + d
    return mc(R, f"${a} \\cdot {b} - {c} \\cdot {d} + {d}$ ni hisoblang.", v, [v - 2 * d, a * b - c * (d + d), v + d],
              f"Avval ko'paytirish: ${a*b} - {c*d} + {d} = {v}$.")
def t111d(R):
    k = ri(R, 11, 99); a, b = ri(R, 12, 88), 0
    b = 100 - a
    return mc(R, f"${k} \\cdot {a} + {k} \\cdot {b}$ ni hisoblang.", k * 100, [k * 10, k * 100 + k, k * 1000],
              f"Umumiy ko'paytuvchini chiqaramiz: ${k}({a} + {b}) = {k} \\cdot 100 = {k*100}$.")

# ---------- 1.1.2 Tub va murakkab
def comp_near(R, p):
    out = []
    for d in range(1, 40):
        for c in (p + d, p - d):
            if c > 3 and not sp.isprime(c) and c % 2 == 1 and c % 5: out.append(c)
    return out
def t112a(R):
    p = sp.randprime(30, 200)
    ws = comp_near(R, p)
    return mc(R, "Quyidagilardan qaysi biri tub son?", p, ws[:3], f"${p}$ faqat $1$ ga va o'ziga bo'linadi; qolganlari murakkab: masalan ${ws[0]} = {' \\cdot '.join(str(f) for f in sp.factorint(ws[0]) for _ in range(sp.factorint(ws[0])[f]))}$.")
def t112b(R):
    n = R.choice([2, 3, 5, 7]) ** ri(R, 1, 3) * R.choice([3, 5, 7, 11, 13]) ** ri(R, 1, 2) * R.choice([1, 2, 4])
    f = sp.factorint(n)
    v = sp.divisor_count(n)
    return mc(R, f"${n}$ sonining natural bo'luvchilari nechta?", v, [len(f), v - 2, v + 2],
              f"${n} = " + " \\cdot ".join(f"{p}^{{{e}}}" if e > 1 else str(p) for p, e in f.items()) + "$; bo'luvchilar soni " + " \\cdot ".join(f"({e}+1)" for e in f.values()).join(["$", f" = {v}$."]))
def t112c(R):
    n = R.choice([6, 10, 14, 15, 21, 22, 30, 42, 66, 70, 105]) * R.choice([2, 3, 4, 9, 5])
    f = sp.factorint(n); v = sum(f)
    return mc(R, f"${n}$ sonining turli tub bo'luvchilari yig'indisini toping.", v, [sum(p * e for p, e in f.items()), len(f), v + 2],
              f"${n} = " + " \\cdot ".join(f"{p}^{{{e}}}" if e > 1 else str(p) for p, e in f.items()) + f"$; tub bo'luvchilar: {', '.join(map(str, f))}; yig'indisi ${v}$.")
def t112d(R):
    lo = ri(R, 20, 80); hi = lo + ri(R, 12, 25)
    v = len(list(sp.primerange(lo, hi + 1)))
    return mc(R, f"${lo}$ dan ${hi}$ gacha (ikkalasi ham kiradi) nechta tub son bor?", v, [v + 1, v - 1, v + 2] if v > 1 else [v + 1, v + 2, v + 3],
              f"Tub sonlar: {', '.join(map(str, sp.primerange(lo, hi + 1)))}. Jami ${v}$ ta.")

# ---------- 1.1.3 EKUB va EKUK
def t113a(R):
    g = ri(R, 4, 18); a_, b_ = R.sample([2, 3, 5, 7, 11], 2)
    A, B = g * a_ * ri(R, 1, 2) , g * b_
    v = math.gcd(A, B)
    return mc(R, f"EKUB$({A}; {B})$ ni toping.", v, [math.lcm(A, B), v * 2, v // 2 if v % 2 == 0 else v + 1],
              f"$\\text{{EKUB}}({A}; {B}) = {v}$: ${A} = {v} \\cdot {A//v}$, ${B} = {v} \\cdot {B//v}$, ${A//v}$ va ${B//v}$ o'zaro tub.")
def t113b(R):
    A, B = ri(R, 6, 40), ri(R, 6, 40, )
    if math.gcd(A, B) == 1 or A == B: return None
    v = math.lcm(A, B)
    return mc(R, f"EKUK$({A}; {B})$ ni toping.", v, [A * B, math.gcd(A, B), v * 2],
              f"$\\text{{EKUK}} = \\dfrac{{{A} \\cdot {B}}}{{\\text{{EKUB}}}} = \\dfrac{{{A*B}}}{{{math.gcd(A,B)}}} = {v}$.")
def t113c(R):
    A, B = ri(R, 12, 60), ri(R, 12, 60)
    if A == B: return None
    v = A * B
    return mc(R, f"EKUB$({A}; {B}) \\cdot$ EKUK$({A}; {B})$ ni toping.", v, [math.lcm(A, B), v + math.gcd(A, B), A + B],
              f"Har doim $\\text{{EKUB}}(a;b) \\cdot \\text{{EKUK}}(a;b) = ab = {A} \\cdot {B} = {v}$.")
def t113d(R):
    a_, b_ = ri(R, 4, 15), ri(R, 4, 15)
    if a_ == b_: return None
    v = math.lcm(a_, b_)
    return mc(R, f"Bir avtobus har ${a_}$ daqiqada, ikkinchisi har ${b_}$ daqiqada bekatdan jo'naydi. Hozir birga jo'nashdi. Eng kamida necha daqiqadan keyin yana birga jo'naydi?", v, [a_ * b_ if a_ * b_ != v else v + a_, math.gcd(a_, b_), a_ + b_],
              f"Kerakli vaqt — EKUK$({a_}; {b_}) = {v}$ daqiqa.")

# ---------- 1.1.4 Bo'linish belgilari
def t114a(R):
    d = R.choice([3, 4, 6, 9, 11, 12, 15])
    good = d * ri(R, 1000 // d + 3, 9999 // d)
    bad = []
    while len(bad) < 3:
        c = good + ri(R, -40, 40)
        if c % d and c not in bad and c > 999: bad.append(c)
    return mc(R, f"Quyidagi sonlardan qaysi biri ${d}$ ga qoldiqsiz bo'linadi?", good, bad,
              f"${good} = {d} \\cdot {good//d}$; qolganlarida qoldiq chiqadi.")
def t114b(R):
    d = R.choice([3, 9])
    p, q = ri(R, 1, 9), ri(R, 0, 9)
    sols = [k for k in range(10) if (p + k + q) % d == 0]
    if d == 9 and len(sols) != 1: return None
    v = len(sols) if d == 3 else sols[0]
    if d == 3:
        return mc(R, f"$\\overline{{{p}a{q}}}$ uch xonali son ${d}$ ga bo'linadi. $a$ raqam nechta qiymat qabul qiladi?", v, [v + 1, v - 1, 10 - v],
                  f"Raqamlar yig'indisi ${p} + a + {q}$ ${d}$ ga bo'linishi kerak: $a \\in \\{{{', '.join(map(str, sols))}\\}}$, jami ${v}$ ta.")
    return mc(R, f"$\\overline{{{p}a{q}}}$ son $9$ ga bo'linadi. $a$ ni toping.", v, [(v + 3) % 10, (v + 1) % 10, (v + 6) % 10],
              f"${p} + a + {q}$ yig'indi $9$ ga bo'linishi kerak: $a = {v}$.")
def t114c(R):
    p, q, r = ri(R, 1, 9), ri(R, 0, 9), ri(R, 0, 9)
    sols = [k for k in range(10) if (p * 1000 + q * 100 + r * 10 + k) % 4 == 0 and (p + q + r + k) % 3 == 0]
    if not sols: return None
    v = len(sols)
    return mc(R, f"$\\overline{{{p}{q}{r}b}}$ son $12$ ga bo'linadi. $b$ raqam nechta qiymat qabul qiladi?", v, [v + 1, v + 2, 0] if v else [1, 2, 3],
              f"$12$ ga bo'linish uchun son $3$ ga ham, $4$ ga ham bo'linishi kerak. Mos raqamlar: {', '.join(map(str, sols))}.")
def t114d(R):
    n = ri(R, 10000, 99999)
    r = n % 9
    return mc(R, f"${n}$ ni $9$ ga bo'lganda qoldiq nechaga teng?", r, [(r + 1) % 9, (r + 3) % 9, n % 10 % 9 if n % 10 % 9 != r else (r + 5) % 9],
              f"Raqamlar yig'indisi ${sum(map(int, str(n)))}$; uni $9$ ga bo'lgandagi qoldiq ${r}$.")

# ---------- 1.1.5 Qoldiqli bo'lish
def t115a(R):
    d = ri(R, 6, 19); n = ri(R, 200, 2000)
    q, r = divmod(n, d)
    return mc(R, f"${n}$ ni ${d}$ ga bo'lganda qoldiq nechaga teng?", r, [(r + 1) % d, (r + 2) % d, d - r if d - r != r else (r + 3) % d],
              f"${n} = {d} \\cdot {q} + {r}$.")
def t115b(R):
    d = ri(R, 5, 13); r = ri(R, 1, d - 1); k = ri(R, 2, 5)
    v = k * r % d
    return mc(R, f"$n$ sonini ${d}$ ga bo'lganda qoldiq ${r}$. ${k}n$ ni ${d}$ ga bo'lganda qoldiq nechaga teng?", v, [k * r if k * r != v else (v + 1) % d, (v + 1) % d, (v + 2) % d],
              f"${k}n$ ning qoldig'i ${k} \\cdot {r} = {k*r}$ ning qoldig'iga teng: ${v}$.")
def t115c(R):
    d = ri(R, 5, 12); r1, r2 = ri(R, 1, d - 1), ri(R, 1, d - 1)
    v = (r1 + r2) % d
    return mc(R, f"$m$ ni ${d}$ ga bo'lganda qoldiq ${r1}$, $n$ ni ${d}$ ga bo'lganda qoldiq ${r2}$. $m + n$ ni ${d}$ ga bo'lganda qoldiq?", v, [r1 + r2 if r1 + r2 != v else (v + 1) % d, (v + 1) % d, (v + d - 1) % d],
              f"Qoldiqlar qo'shiladi: ${r1} + {r2} = {r1+r2}$, uning ${d}$ ga qoldig'i ${v}$.")
def t115d(R):
    d = ri(R, 5, 13); q = ri(R, 7, 40); r = ri(R, 1, d - 1)
    v = d * q + r
    return mc(R, f"Bo'linuvchini toping: bo'luvchi ${d}$, bo'linma ${q}$, qoldiq ${r}$.", v, [d * q - r, d * (q + r), d * q],
              f"$a = {d} \\cdot {q} + {r} = {v}$.")

# ---------- 1.1.6 Oxirgi raqam
def t116a(R):
    b = R.choice([2, 3, 7, 8, 12, 13, 17, 23, 27, 33, 37]); n = ri(R, 20, 300)
    v = pow(b, n, 10)
    cyc = []; t = b % 10
    while t not in cyc: cyc.append(t); t = t * (b % 10) % 10
    return mc(R, f"${b}^{{{n}}}$ sonining oxirgi raqamini toping.", v, [c for c in [1, 3, 7, 9, 2, 4, 6, 8] if c != v],
              f"Oxirgi raqamlar ${', '.join(map(str, cyc))}$ tarzida ${len(cyc)}$ davr bilan takrorlanadi; ${n}$ ni ${len(cyc)}$ ga bo'lgandagi qoldiq bo'yicha ${v}$.")
def t116b(R):
    b1, b2 = R.choice([2, 3, 7, 8]), R.choice([4, 9, 3, 7]); n1, n2 = ri(R, 10, 99), ri(R, 10, 99)
    v = (pow(b1, n1, 10) + pow(b2, n2, 10)) % 10
    return mc(R, f"${b1}^{{{n1}}} + {b2}^{{{n2}}}$ yig'indining oxirgi raqamini toping.", v, [(v + 2) % 10, (v + 4) % 10, (v + 5) % 10],
              f"${b1}^{{{n1}}}$ ning oxirgi raqami ${pow(b1, n1, 10)}$, ${b2}^{{{n2}}}$ niki ${pow(b2, n2, 10)}$; yig'indisi ${v}$ bilan tugaydi.")
def t116c(R):
    k = ri(R, 2, 4); s = [ri(R, 11, 99) for _ in range(k)]
    v = math.prod(s) % 10
    return mc(R, f"${' \\cdot '.join(map(str, s))}$ ko'paytmaning oxirgi raqamini toping.", v, [(v + 1) % 10, (v + 3) % 10, sum(x % 10 for x in s) % 10 if sum(x % 10 for x in s) % 10 != v else (v + 7) % 10],
              f"Faqat oxirgi raqamlarni ko'paytirish yetadi: ${' \\cdot '.join(str(x % 10) for x in s)} = {math.prod(x % 10 for x in s)}$, oxirgi raqam ${v}$.")

# ---------- 1.1.7 Butun sonlar
def t117a(R):
    a_, b_, c_ = ri(R, -40, 40, (0,)), ri(R, -40, 40, (0,)), ri(R, -40, 40, (0,))
    v = a_ - b_ - (-c_)
    return mc(R, f"${a_} - ({b_}) - ({-c_})$ ni hisoblang.", v, [a_ - b_ - c_, a_ + b_ + c_, -v],
              f"$({b_})$ ayirilsa ${-b_:+d}$, $({-c_})$ ayirilsa ${c_:+d}$: natija ${v}$.")
def t117b(R):
    a_, b_, c_ = ri(R, -12, -2), ri(R, -9, 9, (0,)), ri(R, -9, 9, (0,))
    v = a_ * (b_ - c_)
    return mc(R, f"${a_} \\cdot ({b_} - ({c_}))$ ni hisoblang.", v, [-v, a_ * (b_ + c_), a_ * b_ - c_],
              f"Qavs ichi: ${b_} - ({c_}) = {b_-c_}$; ${a_} \\cdot {b_-c_} = {v}$.")
def t117c(R):
    n = ri(R, 4, 30)
    v = -n if True else 0
    return mc(R, f"$1 - 2 + 3 - 4 + \\dots + {2*n-1} - {2*n}$ yig'indini hisoblang.", -n, [n, -2 * n, 0],
              f"Har bir juftlik $(2k - 1) - 2k = -1$, juftliklar soni ${n}$: natija ${-n}$.")
def t117d(R):
    a_ = ri(R, -9, -2); n = ri(R, 2, 5)
    v = a_ ** n
    return mc(R, f"$({a_})^{n}$ ni hisoblang.", v, [-v, -(abs(a_) ** n) if v > 0 else abs(a_) ** n + 1, a_ * n],
              f"Manfiy son {'juft' if n % 2 == 0 else 'toq'} darajada {'musbat' if n % 2 == 0 else 'manfiy'}: ${v}$.")

# ---------- 1.2.1 Oddiy kasrlar
def fr(R, lo=2, hi=12):
    q = ri(R, lo, hi); p = ri(R, 1, q - 1)
    return F(p, q)
def ftex(f): return tex(f)
def t121a(R):
    u, v_ = fr(R), fr(R)
    if u == v_: return None
    v = u + v_
    return mc(R, f"${lx(sp.Rational(u.numerator,u.denominator))} + {lx(sp.Rational(v_.numerator,v_.denominator))}$ ni hisoblang.", v, [F(u.numerator + v_.numerator, u.denominator + v_.denominator), u * v_, v + 1],
              f"Umumiy maxrajga keltiramiz: natija ${lx(sp.Rational(v.numerator,v.denominator))}$.")
def t121b(R):
    u, v_ = fr(R), fr(R)
    if u <= v_: return None
    v = u - v_
    return mc(R, f"${lx(sp.Rational(u.numerator,u.denominator))} - {lx(sp.Rational(v_.numerator,v_.denominator))}$ ni hisoblang.", v, [u + v_, v_ - u, u * v_],
              f"Umumiy maxraj ${math.lcm(u.denominator, v_.denominator)}$: natija ${lx(sp.Rational(v.numerator,v.denominator))}$.")
def t121c(R):
    u, v_ = fr(R), fr(R)
    v = u / v_
    if v == 1: return None
    return mc(R, f"${lx(sp.Rational(u.numerator,u.denominator))} : {lx(sp.Rational(v_.numerator,v_.denominator))}$ ni hisoblang.", v, [u * v_, v_ / u, u + v_],
              f"Bo'lish — teskarisiga ko'paytirish: ${lx(sp.Rational(u.numerator,u.denominator))} \\cdot {lx(sp.Rational(v_.denominator,v_.numerator))} = {lx(sp.Rational(v.numerator,v.denominator))}$.")
def t121d(R):
    u, v_, w = fr(R, 2, 9), fr(R, 2, 9), fr(R, 2, 9)
    v = u * v_ + w
    return mc(R, f"${lx(sp.Rational(u.numerator,u.denominator))} \\cdot {lx(sp.Rational(v_.numerator,v_.denominator))} + {lx(sp.Rational(w.numerator,w.denominator))}$ ni hisoblang.", v, [u * (v_ + w), u * v_ - w, (u + w) * v_],
              f"Avval ko'paytirish: ${lx(sp.Rational((u*v_).numerator,(u*v_).denominator))}$, keyin qo'shish: ${lx(sp.Rational(v.numerator,v.denominator))}$.")

# ---------- 1.2.2 Aralash kasrlar
def mx(R):
    return ri(R, 1, 6) + fr(R, 2, 9)
def t122a(R):
    u, v_ = mx(R), mx(R)
    v = u + v_
    return mc(R, f"{mixed(u)[:-1]} + {mixed(v_)[1:]} ni hisoblang.", v, [v - 1, v + 1, u + v_ + F(1, 2)], f"Butun qismlar va kasr qismlar alohida qo'shiladi: {mixed(v)}.", fmt=mixed)
def t122b(R):
    u, v_ = mx(R), mx(R)
    if u <= v_: u, v_ = v_, u
    if u == v_: return None
    v = u - v_
    return mc(R, f"{mixed(u)[:-1]} - {mixed(v_)[1:]} ni hisoblang.", v, [v + 1, u + v_, v + F(1, 2)] if v > F(1, 2) else [v + 1, u + v_, v + 2], f"Noto'g'ri kasrga o'tkazib ayiramiz: {mixed(v)}.", fmt=mixed)
def t122c(R):
    u = mx(R); w = int(u); r = u - w; d = r.denominator; p = r.numerator
    return mc(R, f"{mixed(u)} ni noto'g'ri kasr ko'rinishida yozing.", u, [F(w + p, d), F(w * p + d, d), F(w * d - p, d)],
              f"Butun qismni maxrajga ko'paytirib suratga qo'shamiz: ${w} \\cdot {d} + {p} = {w*d+p}$, ya'ni ${lx(sp.Rational(u.numerator, u.denominator))}$.")
def t122d(R):
    u, v_ = mx(R), fr(R, 2, 6)
    v = u * v_
    return mc(R, f"{mixed(u)[:-1]} \\cdot {tex(v_)[1:]} ni hisoblang.", v, [v + 1, u + v_, int(u) * v_], f"${lx(sp.Rational(u.numerator,u.denominator))} \\cdot {lx(sp.Rational(v_.numerator,v_.denominator))}$ = {mixed(v)}.", fmt=mixed)

# ---------- 1.2.3 O'nli kasrlar
def dd(R, k=2): return F(ri(R, 11, 999), 10 ** ri(R, 1, k))
def t123a(R):
    u, v_ = dd(R), dd(R)
    v = u + v_
    return mc(R, f"{dec(u)[:-1]} + {dec(v_)[1:]} ni hisoblang.", v, [v + F(1, 10), v - F(1, 10), v * 10 if v * 10 != v else v + 1], f"Vergulni vergul ostiga yozib qo'shamiz: {dec(v)}.", fmt=dec)
def t123b(R):
    u, v_ = F(ri(R, 11, 99), 10), F(ri(R, 2, 99), 100)
    v = u * v_
    return mc(R, f"{dec(u)[:-1]} \\cdot {dec(v_)[1:]} ni hisoblang.", v, [v * 10, v / 10, v * 100], f"Butun sonlardek ko'paytirib, verguldan keyin $3$ ta raqam ajratamiz: {dec(v)}.", fmt=dec)
def t123c(R):
    v_ = F(ri(R, 2, 9), 10 ** ri(R, 1, 2)); v = F(ri(R, 2, 99), 10)
    u = v * v_
    return mc(R, f"{dec(u)[:-1]} : {dec(v_)[1:]} ni hisoblang.", v, [v * 10, v / 10, v * 100], f"Bo'luvchidagi vergulni yo'qotish uchun ikkalasini bir xil $10^k$ ga ko'paytiramiz: {dec(v)}.", fmt=dec)
def t123d(R):
    p = R.choice([F(1, 4), F(3, 4), F(1, 8), F(3, 8), F(5, 8), F(2, 5), F(3, 5), F(7, 20), F(9, 25), F(7, 8)])
    return mc(R, f"${lx(sp.Rational(p.numerator,p.denominator))}$ ni o'nli kasr ko'rinishida yozing.", p, [p + F(1, 10), F(p.numerator, 10), p * 10], f"${p.numerator} : {p.denominator} = $ {dec(p)}.", fmt=dec)

# ---------- 1.2.4 Davriy kasrlar
def t124a(R):
    k = ri(R, 1, 2); per = ri(R, 1, 10 ** k - 2)
    s = str(per).zfill(k)
    if len(set(s)) == 1 and k == 2: return None
    v = F(per, 10 ** k - 1)
    return mc(R, f"$0{{,}}({s})$ davriy kasrni oddiy kasrga aylantiring.", v, [F(per, 10 ** k), F(per, 10 ** k + 1) if per < 10 ** k + 1 else v + 1, F(per + 1, 10 ** k - 1) if per + 1 < 10 ** k - 1 else v / 2],
              f"$0{{,}}({s}) = \\dfrac{{{s}}}{{{'9'*k}}}$, qisqartirsak ${lx(sp.Rational(v.numerator,v.denominator))}$.")
def t124b(R):
    a_, b_ = ri(R, 1, 9), ri(R, 0, 9)
    if a_ == b_: return None
    v = F(a_ * 10 + b_ - a_, 90)
    return mc(R, f"$0{{,}}{a_}({b_})$ davriy kasrni oddiy kasrga aylantiring.", v, [F(a_ * 10 + b_, 99), F(a_ * 10 + b_, 90), F(a_ * 10 + b_ - a_, 99)],
              f"$0{{,}}{a_}({b_}) = \\dfrac{{{a_}{b_} - {a_}}}{{90}} = \\dfrac{{{a_*10+b_-a_}}}{{90}}$ = ${lx(sp.Rational(v.numerator,v.denominator))}$.")
def t124c(R):
    p, q = ri(R, 1, 8), ri(R, 1, 8)
    v = F(p, 9) + F(q, 9)
    return mc(R, f"$0{{,}}({p}) + 0{{,}}({q})$ ni oddiy kasr ko'rinishida toping.", v, [F(p + q, 10), F(p + q, 99), v + F(1, 9)],
              f"$\\dfrac{{{p}}}{{9}} + \\dfrac{{{q}}}{{9}} = {lx(sp.Rational(v.numerator,v.denominator))}$.")

# ---------- 1.2.5 Protsent
def t125a(R):
    p = R.choice([5, 10, 12, 15, 20, 25, 30, 35, 40, 45, 60, 75, 80]); n = 20 * ri(R, 3, 60)
    v = F(p * n, 100)
    return mc(R, f"${n}$ ning ${p}\\%$ ini toping.", v, [v * 10, F(n, p) if F(n, p) != v else v + 1, n - v], f"${n} \\cdot {p} : 100 = {tex(v)[1:-1]}$.")
def t125b(R):
    p = R.choice([10, 20, 25, 30, 40, 50]); n = 10 * ri(R, 5, 90)
    up = R.random() < .5
    k = F(100 + p if up else 100 - p, 100)
    v = n * k
    return mc(R, f"${n}$ soni ${p}\\%$ ga {'oshirildi' if up else 'kamaytirildi'}. Natija?", v, [n + p if up else n - p, n * (2 - k), F(n * p, 100)],
              f"${n}$ ni {dec(k)} ga ko'paytiramiz: ${tex(v)[1:-1]}$.")
def t125c(R):
    b_ = R.choice([20, 25, 40, 50, 80, 120, 200, 250]); p = R.choice([10, 15, 20, 25, 30, 40, 60, 75])
    a_ = F(b_ * p, 100)
    if a_.denominator != 1: return None
    return mc(R, f"${a_}$ soni ${b_}$ ning necha foizini tashkil qiladi?", p, [p * 2, 100 - p, p + 5], f"$\\dfrac{{{a_}}}{{{b_}}} \\cdot 100\\% = {p}\\%$.", fmt=lambda v: f"${v}\\%$")
def t125d(R):
    a_, b_, c_ = ri(R, 2, 9), ri(R, 2, 9), ri(R, 2, 15)
    if a_ == b_: return None
    v = F(b_ * c_, a_)
    return mc(R, f"$\\dfrac{{{a_}}}{{{b_}}} = \\dfrac{{{c_}}}{{x}}$ proporsiyadan $x$ ni toping.", v, [F(a_ * c_, b_), F(a_ * b_, c_), v + 1], f"$x = \\dfrac{{{b_} \\cdot {c_}}}{{{a_}}} = {tex(v)[1:-1]}$.")

# ---------- 1.3 Irratsional sonlar
def t13a(R):
    k, m = ri(R, 2, 9), R.choice([2, 3, 5, 6, 7])
    n = k * k * m
    return mc(R, f"$\\sqrt{{{n}}}$ ni soddalashtiring.", k * sp.sqrt(m), [m * sp.sqrt(k), (k + 1) * sp.sqrt(m), k * sp.sqrt(m + 1)], f"${n} = {k*k} \\cdot {m}$, demak $\\sqrt{{{n}}} = {k}\\sqrt{{{m}}}$.")
def t13b(R):
    p, q = ri(R, 2, 9), ri(R, 2, 9)
    if p == q or sp.sqrt(p * q).is_rational: return None
    v = sp.expand((sp.sqrt(p) + sp.sqrt(q)) ** 2)
    return mc(R, f"$(\\sqrt{{{p}}} + \\sqrt{{{q}}})^2$ ni hisoblang.", v, [p + q, v - 2 * sp.sqrt(p * q) + sp.sqrt(p * q), p + q + sp.sqrt(p * q)], f"$a^2 + 2ab + b^2$: ${p} + {q} + 2\\sqrt{{{p*q}}}$.")
def t13c(R):
    sq = [ri(R, 2, 12) ** 2 for _ in range(3)]
    m = R.choice([n for n in range(2, 80) if not sp.sqrt(n).is_rational])
    return mc(R, "Quyidagilardan qaysi biri irratsional son?", f"$\\sqrt{{{m}}}$", [f"$\\sqrt{{{s}}}$" for s in sq] + [f"$\\sqrt{{{s}}}$" for s in (1, 4, 9)], f"${m}$ to'liq kvadrat emas, shuning uchun $\\sqrt{{{m}}}$ irratsional. Qolganlari butun sonlar.")
def t13d(R):
    p, q = ri(R, 2, 15), ri(R, 2, 15)
    if p == q or p * q in (4, 9, 16, 25, 36, 49, 64, 81, 100): return None
    v = sp.Integer(p - q) if True else 0
    return mc(R, f"$(\\sqrt{{{p}}} - \\sqrt{{{q}}})(\\sqrt{{{p}}} + \\sqrt{{{q}}})$ ni hisoblang.", p - q, [p + q, q - p, p * q], f"Kvadratlar ayirmasi: ${p} - {q} = {p-q}$.")

# ---------- 1.4 Haqiqiy sonlar
def t14a(R):
    n = ri(R, 5, 150)
    if sp.sqrt(n).is_rational: return None
    k = math.isqrt(n)
    return mc(R, f"$\\sqrt{{{n}}}$ qaysi ikki ketma-ket butun son orasida joylashgan?", f"${k}$ va ${k+1}$", [f"${k-1}$ va ${k}$", f"${k+1}$ va ${k+2}$", f"${k-2}$ va ${k-1}$"], f"${k}^2 = {k*k} < {n} < {(k+1)**2} = {k+1}^2$.")
def t14b(R):
    vals = []
    while len(vals) < 4:
        t = R.choice(["s", "f"])
        if t == "s":
            n = ri(R, 2, 60)
            if sp.sqrt(n).is_rational: continue
            e = (f"$\\sqrt{{{n}}}$", math.sqrt(n))
        else:
            q = ri(R, 2, 9); p = ri(R, q, 8 * q)
            e = (f"$\\dfrac{{{p}}}{{{q}}}$", p / q)
        if all(abs(e[1] - w[1]) > 0.05 for w in vals): vals.append(e)
    big = max(vals, key=lambda w: w[1])
    return mc(R, "Quyidagilardan qaysi biri eng katta?", big[0], [w[0] for w in vals if w is not big], "Taqqoslash uchun kvadratga ko'taramiz yoki taxminiy qiymat olamiz: " + ", ".join(f"{w[0]} $\\approx {w[1]:.2f}$".replace(".", "{,}") for w in vals) + ".")
def t14c(R):
    n = ri(R, 2, 30)
    if sp.sqrt(n).is_rational: return None
    k = math.isqrt(n); c = ri(R, k + 1, k + 6)
    v = sp.Integer(c) - sp.sqrt(n)
    return mc(R, f"$|\\sqrt{{{n}}} - {c}|$ ni soddalashtiring.", v, [sp.sqrt(n) - c, c + sp.sqrt(n), -c - sp.sqrt(n)], f"$\\sqrt{{{n}}} < {c}$ (chunki ${n} < {c*c}$), shuning uchun modul ${c} - \\sqrt{{{n}}}$ ga teng.")
def t14d(R):
    lo, hi = ri(R, 2, 6), ri(R, 7, 12)
    v = len([k for k in range(lo * lo, hi * hi + 1)]) if False else hi * hi - lo * lo + 1
    v = len([k for k in range(1, 400) if lo <= math.sqrt(k) <= hi])
    return mc(R, f"$\\sqrt{{n}}$ son ${lo}$ va ${hi}$ orasida (chegaralar kiradi) bo'ladigan natural $n$ lar nechta?", v, [hi - lo + 1, v - 1, v + 1], f"${lo}^2 \\le n \\le {hi}^2$, ya'ni ${lo*lo} \\le n \\le {hi*hi}$: ${v}$ ta son.")

# ---------- 1.4.1 Aralash
def t141a(R):
    u, v_ = fr(R, 2, 8), fr(R, 2, 8); k = ri(R, 2, 6)
    v = (u + v_) * k
    return mc(R, f"$\\left({lx(sp.Rational(u.numerator,u.denominator))} + {lx(sp.Rational(v_.numerator,v_.denominator))}\\right) \\cdot {k}$ ni hisoblang.", v, [u + v_ * k, v + k, (u + v_) / k], f"Qavs: ${lx(sp.Rational((u+v_).numerator,(u+v_).denominator))}$; ${k}$ ga ko'paytirsak ${lx(sp.Rational(v.numerator,v.denominator))}$.")
def t141b(R):
    p = R.choice([10, 20, 25, 50]); u = fr(R, 2, 5); n = 40 * ri(R, 2, 10)
    v = F(n * p, 100) * u
    return mc(R, f"${n}$ ning ${p}\\%$ ining ${lx(sp.Rational(u.numerator,u.denominator))}$ qismini toping.", v, [F(n * p, 100), v * 2, n * u], f"${n} \\cdot {p}\\% = {n*p//100}$; uning ${lx(sp.Rational(u.numerator,u.denominator))}$ qismi ${tex(v)[1:-1]}$.")
def t141c(R):
    a_ = F(ri(R, 11, 99), 10); u = fr(R, 2, 5)
    v = a_ + u
    return mc(R, f"{dec(a_)[:-1]} + {tex(u)[1:]} ni oddiy kasr ko'rinishida toping.", v, [a_ * u, v + 1, a_ - u], f"{dec(a_)} $= {lx(sp.Rational(a_.numerator,a_.denominator))}$; yig'indisi ${lx(sp.Rational(v.numerator,v.denominator))}$.")
def t141d(R):
    k = ri(R, 2, 9); m = R.choice([2, 3, 5])
    v = sp.sqrt(k * k * m) - sp.sqrt(m)
    return mc(R, f"$\\sqrt{{{k*k*m}}} - \\sqrt{{{m}}}$ ni soddalashtiring.", v, [sp.sqrt(k * k * m - m), k * sp.sqrt(m), (k + 1) * sp.sqrt(m)], f"$\\sqrt{{{k*k*m}}} = {k}\\sqrt{{{m}}}$; ${k}\\sqrt{{{m}}} - \\sqrt{{{m}}} = {lx(v)}$.")

GEN = {
 "1.1.1": [t111a, t111b, t111c, t111d], "1.1.2": [t112a, t112b, t112c, t112d], "1.1.3": [t113a, t113b, t113c, t113d],
 "1.1.4": [t114a, t114b, t114c, t114d], "1.1.5": [t115a, t115b, t115c, t115d], "1.1.6": [t116a, t116b, t116c],
 "1.1.7": [t117a, t117b, t117c, t117d], "1.2.1": [t121a, t121b, t121c, t121d], "1.2.2": [t122a, t122b, t122c, t122d],
 "1.2.3": [t123a, t123b, t123c, t123d], "1.2.4": [t124a, t124b, t124c], "1.2.5": [t125a, t125b, t125c, t125d],
 "1.3": [t13a, t13b, t13c, t13d], "1.4": [t14a, t14b, t14c, t14d], "1.4.1": [t141a, t141b, t141c, t141d],
}
