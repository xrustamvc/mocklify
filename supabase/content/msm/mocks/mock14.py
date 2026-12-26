# Imtihon darajasidagi 9-variant (original masalalar).
from figs import Fig, iso
import math

def f20():
    F = Fig(-3.4, 3.2, -2.8, 6.6, w=240)
    F.axes(ticks=[("x", 1, "1"), ("x", 2, "2"), ("y", -1, "−1"), ("y", -2, "−2"), ("y", 2, "2")])
    F.curve(lambda t: 2 ** t - 2, -3.3, 3.1)
    F.seg((-3.3, -2), (3.1, -2), dash=True); F.dot((0, -1), "", 0, 0); F.dot((2, 2), "", 0, 0)
    return F.svg()

def f30():
    a, b, h = 4, 3, 5
    V = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, b, 0), "D": (0, b, 0)}
    V.update({k + "1": (x, y, h) for k, (x, y, z) in list(V.items())})
    Q = {k: iso(v, k=0.5) for k, v in V.items()}
    F = Fig(-0.6, 5.8, -0.5, 6.6, w=240)
    for p, q in [("A", "B"), ("B", "C"), ("A1", "B1"), ("B1", "C1"), ("C1", "D1"), ("D1", "A1"), ("A", "A1"), ("B", "B1"), ("C", "C1")]: F.seg(Q[p], Q[q])
    for p, q in [("C", "D"), ("D", "A"), ("D", "D1"), ("B", "D")]: F.seg(Q[p], Q[q], dash=True)
    for k, (dx, dy) in {"A": (-12, 12), "B": (4, 14), "C": (6, 4), "D": (-14, -2), "A1": (-18, 0), "B1": (4, 12), "C1": (6, -2), "D1": (-6, -8)}.items():
        F.dot(Q[k], k[0] + ("<tspan font-size='10' dy='3'>1</tspan>" if len(k) > 1 else ""), dx, dy)
    return F.svg()

def f40():
    F = Fig(-0.4, 4.8, -0.4, 4.6, w=240)
    F.axes(ticks=[("x", 2, "2"), ("x", 4, "4"), ("y", 2, "2"), ("y", 4, "4")])
    F.region(lambda t: t, lambda t: 4 / t, 2, 4)
    F.curve(lambda t: 4 / t, 0.9, 4.7); F.curve(lambda t: t, 0, 4.5); F.seg((4, 0), (4, 4), dash=True)
    return F.svg()

M = {"n": 14, "title": "9-variant", "sort": 9, "items": [
{"t": "mc", "q": "$100!$ soni $3^n$ ga qoldiqsiz bo'linadigan eng katta natural $n$ ni toping.", "o": ["$47$", "$33$", "$48$", "$49$"], "a": "C",
 "s": "$\\left[\\dfrac{100}3\\right] + \\left[\\dfrac{100}9\\right] + \\left[\\dfrac{100}{27}\\right] + \\left[\\dfrac{100}{81}\\right] = 33 + 11 + 3 + 1 = 48$.", "c": "sp.multiplicity(3, factorial(100)) == 48"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{2}{1 \\cdot 3} + \\dfrac{2}{2 \\cdot 4} + \\dfrac{2}{3 \\cdot 5} + \\dots + \\dfrac{2}{18 \\cdot 20}$.", "o": ["$\\dfrac32$", "$\\dfrac{531}{380}$", "$\\dfrac{19}{20}$", "$\\dfrac{511}{380}$"], "a": "B",
 "s": "$\\dfrac{2}{k(k + 2)} = \\dfrac1k - \\dfrac1{k + 2}$; yig'indi $1 + \\dfrac12 - \\dfrac1{19} - \\dfrac1{20} = \\dfrac{531}{380}$.", "c": "sum(R(2, i*(i + 2)) for i in range(1, 19)) == R(531,380)"},
{"t": "mc", "q": "Birinchi quvur hovuzni $6$ soatda, ikkinchisi $8$ soatda to'ldiradi, uchinchisi to'la hovuzni $12$ soatda bo'shatadi. Uchalasi birdan ochilsa, bo'sh hovuz necha soatda to'ladi?", "o": ["$5$", "$4$", "$\\dfrac{26}{5}$", "$\\dfrac{24}{5}$"], "a": "D",
 "s": "$\\dfrac16 + \\dfrac18 - \\dfrac1{12} = \\dfrac5{24}$; vaqt $\\dfrac{24}5$ soat.", "c": "1/(R(1,6) + R(1,8) - R(1,12)) == R(24,5)"},
{"t": "mc", "q": "Ish haqi avval $10\\%$ ga oshirildi, so'ng yangi ish haqi $10\\%$ ga kamaytirildi. Natijada ish haqi qanday o'zgardi?", "o": ["$1\\%$ ga kamaydi", "o'zgarmadi", "$1\\%$ ga oshdi", "$2\\%$ ga kamaydi"], "a": "A",
 "s": "$1{,}1 \\cdot 0{,}9 = 0{,}99$ — $1\\%$ ga kamaydi.", "c": "R(11,10)*R(9,10) == R(99,100)"},
{"t": "mc", "q": "Ixtiyoriy natural $n$ uchun $\\dfrac{4^{n + 1} - 4^n}{2^{2n + 1}}$ ni hisoblang.", "o": ["$2$", "$\\dfrac32$", "$3$", "$\\dfrac12$"], "a": "B",
 "s": "$\\dfrac{4^n(4 - 1)}{2 \\cdot 4^n} = \\dfrac32$.", "c": "all(R(4**(m + 1) - 4**m, 2**(2*m + 1)) == R(3,2) for m in range(1, 8))"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{11 + 6\\sqrt2 - 4\\sqrt3 - 2\\sqrt6}$.", "o": ["$\\sqrt6 - \\sqrt3 + \\sqrt2$", "$3 + \\sqrt2 - \\sqrt3$", "$\\sqrt6 + \\sqrt3 - \\sqrt2$", "$\\sqrt6 + \\sqrt2 - 1$"], "a": "C",
 "s": "$(\\sqrt6 + \\sqrt3 - \\sqrt2)^2 = 11 + 2\\sqrt{18} - 2\\sqrt{12} - 2\\sqrt6 = 11 + 6\\sqrt2 - 4\\sqrt3 - 2\\sqrt6$.", "c": "expand((sqrt(6) + sqrt(3) - sqrt(2))**2) == 11 + 6*sqrt(2) - 4*sqrt(3) - 2*sqrt(6)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt[3]{45 + 29\\sqrt2} - \\sqrt2$.", "o": ["$2$", "$\\sqrt2$", "$4$", "$3$"], "a": "D",
 "s": "$(3 + \\sqrt2)^3 = 27 + 27\\sqrt2 + 18 + 2\\sqrt2 = 45 + 29\\sqrt2$; natija $3$.", "c": "expand((3 + sqrt(2))**3) == 45 + 29*sqrt(2)"},
{"t": "mc", "q": "$7$ ga karrali barcha ikki xonali sonlar yig'indisini toping.", "o": ["$728$", "$735$", "$714$", "$700$"], "a": "A",
 "s": "$14, 21, \\dots, 98$ — $13$ ta had: $\\dfrac{(14 + 98) \\cdot 13}2 = 728$.", "c": "sum(m for m in range(10, 100) if m % 7 == 0) == 728"},
{"t": "mc", "q": "Geometrik progressiyaning dastlabki uchta hadi yig'indisi $7$, kvadratlari yig'indisi $21$. Shu uchta had ko'paytmasini toping.", "o": ["$6$", "$8$", "$4$", "$16$"], "a": "B",
 "s": "$b_1b_3 = b_2^2$ bo'lgani uchun $b_1^2 + b_2^2 + b_3^2 = (b_1 + b_2 + b_3)(b_1 - b_2 + b_3)$: $b_1 - b_2 + b_3 = 3$, $b_2 = 2$. Ko'paytma $b_2^3 = 8$.",
 "c": "1 + 2 + 4 == 7 and 1 + 4 + 16 == 21 and 1*2*4 == 8"},
{"t": "mc", "q": "$x + \\dfrac1x = 3$ bo'lsa, $\\dfrac{x^2}{x^4 + x^2 + 1}$ ni toping.", "o": ["$\\dfrac17$", "$\\dfrac19$", "$\\dfrac18$", "$\\dfrac1{10}$"], "a": "C",
 "s": "$\\dfrac{1}{x^2 + 1 + \\frac1{x^2}} = \\dfrac{1}{7 + 1} = \\dfrac18$.", "c": "all(simplify(r**2/(r**4 + r**2 + 1)) == R(1,8) for r in solve(x + 1/x - 3, x))"},
{"t": "mc", "q": "$a + b = 1$ va $ab = -1$ bo'lsa, $a^5 + b^5$ ni toping.", "o": ["$7$", "$18$", "$13$", "$11$"], "a": "D",
 "s": "$s_n = s_{n - 1} + s_{n - 2}$ ($s_n = a^n + b^n$): $s_1 = 1$, $s_2 = 3$, $s_3 = 4$, $s_4 = 7$, $s_5 = 11$.", "c": "all(simplify(s[0]**5 + s[1]**5) == 11 for s in solve([x + y - 1, x*y + 1], [x, y]))"},
{"t": "mc", "q": "Hisoblang: $\\cos 36^\\circ - \\cos 72^\\circ$.", "o": ["$\\dfrac12$", "$\\dfrac{\\sqrt5}{4}$", "$1$", "$\\dfrac{\\sqrt5 - 1}{4}$"], "a": "A",
 "s": "$\\cos 36^\\circ = \\dfrac{\\sqrt5 + 1}4$, $\\cos 72^\\circ = \\dfrac{\\sqrt5 - 1}4$; ayirma $\\dfrac12$.", "c": "close(cos(36*deg) - cos(72*deg), R(1,2))"},
{"t": "mc", "q": "$\\cos 3x = \\cos x$ tenglamaning $[-\\pi; 2\\pi]$ oraliqdagi ildizlari nechta?", "o": ["$6$", "$7$", "$5$", "$9$"], "a": "B",
 "s": "$-2\\sin 2x\\sin x = 0 \\Leftrightarrow \\sin 2x = 0$: $x = \\dfrac{\\pi k}2$, $k = -2, \\dots, 4$ — $7$ ta.",
 "c": "simplify(sp.expand_trig(cos(3*x) - cos(x) + 2*sin(2*x)*sin(x))) == 0 and len(roots_in(sin(2*x), -pi, 2*pi)) == 7"},
{"t": "mc", "q": "$2^x + 2^{-x} = \\dfrac52$ tenglama ildizlari ko'paytmasini toping.", "o": ["$1$", "$0$", "$-1$", "$2$"], "a": "C",
 "s": "$t = 2^x$: $t + \\dfrac1t = \\dfrac52$, $t = 2$ yoki $\\dfrac12$; $x = \\pm1$. Ko'paytma $-1$.", "c": "R(2) + R(1,2) == R(5,2) and len(roots_in(2**x + 2**(-x) - R(5,2), -10, 10)) == 2"},
{"t": "mc", "q": "$x^{\\lg x} = 100x$ tenglama ildizlari ko'paytmasini toping.", "o": ["$100$", "$1$", "$1000$", "$10$"], "a": "D",
 "s": "Logarifmlaymiz: $\\lg^2 x = 2 + \\lg x$, $\\lg x = 2$ yoki $-1$; $x = 100$ yoki $0{,}1$. Ko'paytma $10$.", "c": "close(100**log(100, 10), 100*100) and close(R(1,10)**log(R(1,10), 10), 100*R(1,10))"},
{"t": "mc", "q": "$(x^2 + x + 1)(x^2 + x + 2) = 12$ tenglamaning haqiqiy ildizlari ko'paytmasini toping.", "o": ["$-2$", "$2$", "$-1$", "$10$"], "a": "A",
 "s": "$t = x^2 + x$: $(t + 1)(t + 2) = 12$, $t = 2$ yoki $-5$. $x^2 + x - 2 = 0$: $1; -2$. $x^2 + x + 5 = 0$ — haqiqiy ildiz yo'q. Ko'paytma $-2$.",
 "c": "sp.prod([r for r in solve((x**2 + x + 1)*(x**2 + x + 2) - 12, x) if r.is_real]) == -2"},
{"t": "mc", "q": "$\\sqrt{x + 1} \\ge x - 1$ tengsizlik nechta butun yechimga ega?", "o": ["$4$", "$5$", "$3$", "$6$"], "a": "B",
 "s": "Soha $x \\ge -1$. $x < 1$ da bajariladi: $-1; 0$. $x \\ge 1$ da $x + 1 \\ge (x - 1)^2$: $0 \\le x \\le 3$ — $1, 2, 3$. Jami $5$.",
 "c": "len([m for m in range(-1, 100) if sqrt(m + 1) >= m - 1]) == 5"},
{"t": "mc", "q": "$x^2 - 3x - 13 = \\sqrt{x^2 - 3x + 7}$ tenglama ildizlari yig'indisini toping.", "o": ["$-3$", "$6$", "$3$", "$9$"], "a": "C",
 "s": "$t = \\sqrt{x^2 - 3x + 7} \\ge 0$: $t^2 - 20 = t$, $t = 5$. $x^2 - 3x - 18 = 0$: $6; -3$. Yig'indi $3$.", "c": "sum(solve(x**2 - 3*x - 13 - sqrt(x**2 - 3*x + 7), x)) == 3"},
{"t": "mc", "q": "$(4 - x^2)\\sqrt{x + 1} \\ge 0$ tengsizlikning butun yechimlari nechta?", "o": ["$5$", "$3$", "$6$", "$4$"], "a": "D",
 "s": "Soha $x \\ge -1$; $x = -1$ — yechim. $x > -1$ da $x^2 \\le 4$: $-1 < x \\le 2$. Butun yechimlar $-1, 0, 1, 2$.",
 "c": "len([m for m in range(-1, 100) if (4 - m*m)*sqrt(m + 1) >= 0]) == 4"},
{"t": "mc", "q": "Rasmda $y = 2^x + c$ funksiya grafigi tasvirlangan: asimptotasi $y = -2$, grafik $(0; -1)$ nuqtadan o'tadi. $y(3)$ ni toping.", "fig": f20(), "o": ["$6$", "$8$", "$5$", "$7$"], "a": "A",
 "s": "$c = -2$: $y = 2^x - 2$, $y(3) = 8 - 2 = 6$.", "c": "2**0 - 2 == -1 and 2**3 - 2 == 6"},
{"t": "mc", "q": "$2x^3 - 3x^2 - 12x + a = 0$ tenglama aynan ikkita turli haqiqiy ildizga ega bo'ladigan $a$ ning barcha qiymatlari yig'indisini toping.", "o": ["$-13$", "$13$", "$27$", "$7$"], "a": "B",
 "s": "$g(x) = 2x^3 - 3x^2 - 12x$: $g(-1) = 7$ (maksimum), $g(2) = -20$ (minimum). Ikki ildiz: $-a = 7$ yoki $-a = -20$, ya'ni $a = -7$ yoki $20$. Yig'indi $13$.",
 "c": "sum(v for v in range(-40, 41) if len(roots_in(2*x**3 - 3*x**2 - 12*x + v, -10, 10)) == 2) == 13"},
{"t": "mc", "q": "$x^3 + y^3 = 9$ egri chiziqning $(1; 2)$ nuqtasida $\\dfrac{dy}{dx}$ ni toping.", "o": ["$-\\dfrac12$", "$\\dfrac14$", "$-\\dfrac14$", "$-4$"], "a": "C",
 "s": "$3x^2 + 3y^2y' = 0$, $y' = -\\dfrac{x^2}{y^2} = -\\dfrac14$.", "c": "sp.idiff(x**3 + y**3 - 9, y, x).subs({x: 1, y: 2}) == R(-1,4)"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\int_0^2 |x - 1|\\,dx$.", "o": ["$2$", "$0$", "$\\dfrac12$", "$1$"], "a": "D",
 "s": "Ikkita yuzi $\\dfrac12$ dan bo'lgan uchburchak: $1$.", "c": "integrate(Abs(x - 1), (x, 0, 2)) == 1"},
{"t": "mc", "q": "Katetlari $6$ va $8$ bo'lgan to'g'ri burchakli uchburchakning gipotenuzasiga va katetlarining davomlariga urinadigan aylana radiusini toping.", "o": ["$12$", "$10$", "$2$", "$6$"], "a": "A",
 "s": "To'g'ri burchak qarshisidagi tashqi aylana: $r_c = \\dfrac{S}{p - c} = \\dfrac{24}{12 - 10} = 12$ ($= p$).", "c": "R(24, 12 - 10) == 12"},
{"t": "mc", "q": "$ABCDE$ muntazam beshburchakda $AC$ va $BD$ diagonallar orasidagi burchakni (o'tkirini) toping.", "o": ["$36^\\circ$", "$72^\\circ$", "$54^\\circ$", "$60^\\circ$"], "a": "B",
 "s": "$\\angle BAC = \\angle CBD = 36^\\circ$; $\\triangle ABK$ da ($K$ — kesishish nuqtasi) $\\angle ABK = 108^\\circ - 36^\\circ = 72^\\circ$, $\\angle AKB = 180^\\circ - 36^\\circ - 72^\\circ = 72^\\circ$.",
 "c": "(lambda P: close(acos(abs((P[2] - P[0]).dot(P[3] - P[1]))/(P[0].distance(P[2])*P[1].distance(P[3]))), 72*deg))([Point(cos(2*pi*i/5), sin(2*pi*i/5)) for i in range(5)])"},
{"t": "mc", "q": "Tomonlari $13$, $14$ va $15$ bo'lgan uchburchak tomonlarining o'rtalari tutashtirildi. Hosil bo'lgan uchburchak yuzini toping.", "o": ["$42$", "$28$", "$21$", "$84$"], "a": "C",
 "s": "Dastlabki yuz $84$; o'rta chiziqlar uchburchagi yuzi $\\dfrac14$ qismi — $21$.",
 "c": "(lambda A, B, C: abs(Triangle((A + B)/2, (B + C)/2, (C + A)/2).area) == 21)(Point(0,0), Point(14,0), Point(5,12))"},
{"t": "mc", "q": "To'g'ri burchakli trapetsiyaning asoslari $4$ va $10$, katta yon tomoni $10$. Trapetsiya yuzini toping.", "o": ["$70$", "$48$", "$112$", "$56$"], "a": "D",
 "s": "Balandlik $\\sqrt{100 - 36} = 8$; $S = \\dfrac{4 + 10}2 \\cdot 8 = 56$.", "c": "abs(Polygon(Point(0,0), Point(10,0), Point(4,8), Point(0,8)).area) == 56 and Point(10,0).distance(Point(4,8)) == 10"},
{"t": "mc", "q": "Muntazam uchburchakka tashqi va ichki chizilgan doiralar yuzlarining nisbatini toping.", "o": ["$4$", "$2$", "$3$", "$\\sqrt3$"], "a": "A",
 "s": "$R = 2r$, yuzlar nisbati $4$.", "c": "(lambda T: (T.circumradius/T.inradius)**2 == 4)(Triangle(Point(0,0), Point(2,0), Point(1, sqrt(3))))"},
{"t": "mc", "q": "Uchlari $A(1; 1)$, $B(7; 3)$, $C(3; 7)$ bo'lgan uchburchak yuzini toping.", "o": ["$32$", "$16$", "$18$", "$20$"], "a": "B",
 "s": "$S = \\dfrac12|(7 - 1)(7 - 1) - (3 - 1)(3 - 1)| = \\dfrac12|36 - 4| = 16$.", "c": "abs(Triangle(Point(1,1), Point(7,3), Point(3,7)).area) == 16"},
{"t": "mc", "q": "$ABCDA_1B_1C_1D_1$ to'g'ri burchakli parallelepipedda $AB = 4$, $AD = 3$, $AA_1 = 5$. $AA_1$ qirra va $BD$ diagonal orasidagi masofani toping.", "fig": f30(), "o": ["$3$", "$4$", "$\\dfrac{12}{5}$", "$\\dfrac52$"], "a": "C",
 "s": "$AA_1 \\perp ABCD$, shuning uchun masofa $A$ dan $BD$ gacha bo'lgan balandlik: $\\dfrac{3 \\cdot 4}{5} = \\dfrac{12}5$.",
 "c": "Line(Point(4,0), Point(0,3)).distance(Point(0,0)) == R(12,5)"},
{"t": "mc", "q": "$1$ dan $50$ gacha bo'lgan natural sonlardan nechtasi $2$ ga ham, $3$ ga ham, $5$ ga ham bo'linmaydi?", "o": ["$13$", "$15$", "$16$", "$14$"], "a": "D",
 "s": "Kiritish-chiqarish: $25 + 16 + 10 - 8 - 5 - 3 + 1 = 36$ ta son kamida bittasiga bo'linadi; $50 - 36 = 14$.", "c": "len([m for m in range(1, 51) if m % 2 and m % 3 and m % 5]) == 14"},
{"t": "mc", "q": "$6$ erkak va $5$ ayoldan $4$ kishilik guruh tuzilishi kerak, guruhda kamida $2$ ayol bo'lsin. Buni necha xil usulda qilish mumkin?", "o": ["$215$", "$210$", "$225$", "$200$"], "a": "A",
 "s": "$C_5^2C_6^2 + C_5^3C_6^1 + C_5^4 = 150 + 60 + 5 = 215$.", "c": "sum(binomial(5, w)*binomial(6, 4 - w) for w in range(2, 5)) == 215"},
{"t": "match", "stem": "Topshiriqlar (33–35) va javob variantlarini (A–F) o'zaro moslashtiring. To'g'ri burchakli parallelepipedning o'lchamlari $3$, $4$ va $12$.",
 "o": ["$13$", "$192$", "$144$", "$12$", "$96$", "$5$"],
 "qs": [
  {"q": "Parallelepiped diagonalini toping.", "a": "A", "s": "$\\sqrt{9 + 16 + 144} = 13$.", "c": "sqrt(9 + 16 + 144) == 13"},
  {"q": "Parallelepipedning to'la sirti yuzini toping.", "a": "B", "s": "$2(12 + 36 + 48) = 192$.", "c": "2*(3*4 + 3*12 + 4*12) == 192"},
  {"q": "Parallelepiped hajmini toping.", "a": "C", "s": "$3 \\cdot 4 \\cdot 12 = 144$.", "c": "3*4*12 == 144"},
 ]},
{"t": "open", "q": "$|x - 2| + |x + 1| = a$ tenglama berilgan.",
 "pa": ("a) $a = 5$ bo'lganda tenglama nechta ildizga ega?", "$2$", "2"),
 "pb": ("b) Tenglama cheksiz ko'p yechimga ega bo'ladigan $a$ ni toping.", "$3$", "3"),
 "s": "$g(x) = |x - 2| + |x + 1|$: $[-1; 2]$ da $g = 3$, tashqarida chiziqli o'sadi. a) $a = 5$: $x = -2$ va $x = 3$ — $2$ ta. b) $a = 3$ da butun $[-1; 2]$ kesma yechim.",
 "c": "sorted(solve(Abs(x - 2) + Abs(x + 1) - 5, x)) == [-2, 3] and all(abs(v - 2) + abs(v + 1) == 3 for v in [-1, 0, R(1,2), 2])"},
{"t": "open", "q": "$\\cos^2 x + 3\\sin x - 3 = 0$ tenglama berilgan.",
 "pa": ("a) Tenglamaning $[0; 4\\pi]$ oraliqdagi ildizlari nechta?", "$2$", "2"),
 "pb": ("b) Shu ildizlar yig'indisini toping.", "$3\\pi$", "3*pi"),
 "s": "$\\sin^2 x - 3\\sin x + 2 = 0$: $\\sin x = 1$ ($\\sin x = 2$ mumkin emas). Ildizlar $\\dfrac\\pi2, \\dfrac{5\\pi}2$. a) $2$. b) $3\\pi$.",
 "c": "len(roots_in(cos(x)**2 + 3*sin(x) - 3, 0, 4*pi)) == 2 and close(sum(roots_in(cos(x)**2 + 3*sin(x) - 3, 0, 4*pi)), 3*pi)"},
{"t": "open", "q": "$f(x) = \\log_2(x + 3)$ funksiya va unga teskari $f^{-1}$ funksiya berilgan.",
 "pa": ("a) $f^{-1}(2)$ ni toping.", "$1$", "1"),
 "pb": ("b) $f^{-1}(x) = 5$ tenglamani yeching.", "$3$", "3"),
 "s": "$f^{-1}(x) = 2^x - 3$. a) $4 - 3 = 1$. b) $2^x = 8$, $x = 3$.", "c": "close(log(1 + 3, 2), 2) and close(log(5 + 3, 2), 3)"},
{"t": "open", "q": "$y = \\sqrt x$ funksiya grafigiga abssissasi $x_0 = 4$ bo'lgan nuqtada urinma o'tkazilgan.",
 "pa": ("a) Urinmaning burchak koeffitsiyentini toping.", "$\\dfrac14$", "R(1,4)"),
 "pb": ("b) Urinma $Ox$ o'qini qaysi abssissada kesadi?", "$-4$", "-4"),
 "s": "$y' = \\dfrac{1}{2\\sqrt x}$, $y'(4) = \\dfrac14$; urinma $y = \\dfrac14(x - 4) + 2 = \\dfrac x4 + 1$. a) $\\dfrac14$. b) $x = -4$.",
 "c": "diff(sqrt(x), x).subs(x, 4) == R(1,4) and solve(R(1,4)*(t - 4) + 2, t) == [-4]"},
{"t": "open", "q": "Rasmda $y = \\dfrac4x$, $y = x$ va $x = 4$ chiziqlar bilan chegaralangan soha shtrixlangan.", "fig": f40(),
 "pa": ("a) Soha yuzini toping.", "$6 - 4\\ln 2$", "6 - 4*log(2)"),
 "pb": ("b) $y = \\dfrac4x$, $y = 0$, $x = 1$, $x = 4$ bilan chegaralangan sohani $Ox$ atrofida aylantirishdan hosil bo'lgan jism hajmini toping.", "$12\\pi$", "12*pi"),
 "s": "a) Kesishish $x = 2$: $\\displaystyle\\int_2^4 \\left(x - \\dfrac4x\\right)dx = 6 - 4\\ln 2$. b) $\\pi\\displaystyle\\int_1^4 \\dfrac{16}{x^2}\\,dx = 16\\pi \\cdot \\dfrac34 = 12\\pi$.",
 "c": "simplify(integrate(x - 4/x, (x, 2, 4)) - (6 - 4*log(2))) == 0 and pi*integrate(16/x**2, (x, 1, 4)) == 12*pi"},
{"t": "open", "q": "Uchburchakning tomonlari $AB = 13$, $BC = 14$, $AC = 15$.",
 "pa": ("a) $BC$ tomonga tushirilgan balandlikni toping.", "$12$", "12"),
 "pb": ("b) $BC$ tomonga tushirilgan medianani toping.", "$2\\sqrt{37}$", "2*sqrt(37)"),
 "s": "a) $S = 84$, $h = \\dfrac{168}{14} = 12$. b) $m^2 = \\dfrac{2 \\cdot 169 + 2 \\cdot 225 - 196}4 = 148$, $m = 2\\sqrt{37}$.",
 "c": "Line(Point(0,0), Point(14,0)).distance(Point(5,12)) == 12 and Point(5,12).distance(Point(7,0)) == 2*sqrt(37)"},
{"t": "open", "q": "Tomoni $6$ ga teng $ABCD$ kvadratda $E$ nuqta $BC$ tomonda va $BE = 2$; $DE$ kesma $AC$ diagonalni $F$ nuqtada kesadi.",
 "pa": ("a) $DE$ ni toping.", "$2\\sqrt{13}$", "2*sqrt(13)"),
 "pb": ("b) $AF : FC$ nisbatni toping.", "$\\dfrac32$", "R(3,2)"),
 "s": "a) $CE = 4$, $DE = \\sqrt{36 + 16} = 2\\sqrt{13}$. b) $\\triangle AFD \\sim \\triangle CFE$: $\\dfrac{AF}{FC} = \\dfrac{AD}{CE} = \\dfrac64 = \\dfrac32$.",
 "c": "(lambda Fp: Point(0,6).distance(Point(6,2)) == 2*sqrt(13) and Fp.distance(Point(0,0))/Fp.distance(Point(6,6)) == R(3,2))(Line(Point(0,0), Point(6,6)).intersection(Line(Point(0,6), Point(6,2)))[0])"},
{"t": "open", "q": "Aylanadan tashqaridagi $P$ nuqtadan $PA$ va $PB$ urinmalar o'tkazilgan, $PA = 12$, aylana radiusi $5$, $O$ — markaz.",
 "pa": ("a) $OP$ ni toping.", "$13$", "13"),
 "pb": ("b) $AB$ vatar uzunligini toping.", "$\\dfrac{120}{13}$", "R(120,13)"),
 "s": "a) $\\sqrt{144 + 25} = 13$. b) $AB = 2 \\cdot \\dfrac{PA \\cdot OA}{OP} = 2 \\cdot \\dfrac{60}{13} = \\dfrac{120}{13}$.",
 "c": "sqrt(144 + 25) == 13 and 2*R(12*5, 13) == R(120,13)"},
{"t": "open", "q": "Qirrasi $2$ ga teng kubga shar tashqi chizilgan.",
 "pa": ("a) Shar sirti yuzini toping.", "$12\\pi$", "12*pi"),
 "pb": ("b) Shar hajmini toping.", "$4\\sqrt3\\pi$", "4*sqrt(3)*pi"),
 "s": "$R = \\dfrac{2\\sqrt3}{2} = \\sqrt3$. a) $4\\pi R^2 = 12\\pi$. b) $\\dfrac43\\pi R^3 = 4\\sqrt3\\pi$.", "c": "4*pi*3 == 12*pi and simplify(R(4,3)*pi*sqrt(3)**3 - 4*sqrt(3)*pi) == 0"},
{"t": "open", "q": "$y = x^2$ parabolada $(0; 3)$ nuqtaga eng yaqin nuqtalar izlanmoqda.",
 "pa": ("a) Eng yaqin nuqtalarning ordinatasini toping.", "$\\dfrac52$", "R(5,2)"),
 "pb": ("b) Eng qisqa masofani toping.", "$\\dfrac{\\sqrt{11}}{2}$", "sqrt(11)/2"),
 "s": "$y = x^2$ deb, $d^2 = y + (y - 3)^2$, $(d^2)' = 1 + 2(y - 3) = 0$: $y = \\dfrac52$. a) $\\dfrac52$. b) $d^2 = \\dfrac52 + \\dfrac14 = \\dfrac{11}4$, $d = \\dfrac{\\sqrt{11}}2$.",
 "c": "solve(diff(t + (t - 3)**2, t), t) == [R(5,2)] and sqrt((t + (t - 3)**2).subs(t, R(5,2))) == sqrt(11)/2"},
]}
