# Imtihon darajasidagi 6-variant (original masalalar).
from figs import Fig, iso
import math

def f20():
    F = Fig(-1.4, 6.4, -2.6, 6.4, w=260)
    F.axes(ticks=[("x", 2, "2"), ("x", 3, "3"), ("y", 1, "1"), ("y", 4, "4")])
    F.curve(lambda t: 3 / (t - 2) + 1, 2.36, 6.3); F.curve(lambda t: 3 / (t - 2) + 1, -1.3, 1.6)
    F.seg((2, -2.5), (2, 6.3), dash=True); F.seg((-1.3, 1), (6.3, 1), dash=True); F.dot((3, 4), "", 0, 0)
    return F.svg()

def f26():
    A, B, C, D = (0, 0), (6, 0), (6, 12), (0, 12); E, Fp = (3, 12), (0, 4)
    F = Fig(-0.8, 6.8, -0.8, 12.8, w=170)
    F.poly([A, B, C, D]); F.poly([B, E, Fp], fill=True)
    for p, s, dx, dy in [(A, "A", -12, 12), (B, "B", 4, 12), (C, "C", 4, -4), (D, "D", -14, -4), (E, "E", -4, -8), (Fp, "F", -14, 4)]: F.dot(p, s, dx, dy)
    return F.svg()

def f30():
    a = 4
    V = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, a, 0), "D": (0, a, 0)}
    V.update({k + "1": (x, y, a) for k, (x, y, z) in list(V.items())})
    Q = {k: iso(v, k=0.45) for k, v in V.items()}
    F = Fig(-0.6, 5.9, -0.5, 5.4, w=260)
    for p, q in [("A", "B"), ("B", "C"), ("A1", "B1"), ("B1", "C1"), ("C1", "D1"), ("D1", "A1"), ("A", "A1"), ("B", "B1"), ("C", "C1")]: F.seg(Q[p], Q[q])
    for p, q in [("C", "D"), ("D", "A"), ("D", "D1")]: F.seg(Q[p], Q[q], dash=True)
    F.seg(Q["B"], Q["D1"], dash=True)
    for k, (dx, dy) in {"A": (-12, 12), "B": (4, 14), "C": (6, 4), "D": (-14, -2), "A1": (-18, 0), "B1": (4, 12), "C1": (6, -2), "D1": (-6, -8)}.items():
        F.dot(Q[k], k[0] + ("<tspan font-size='10' dy='3'>1</tspan>" if len(k) > 1 else ""), dx, dy)
    return F.svg()

def f40():
    F = Fig(-0.6, 6.6, -0.6, 9.8, w=230)
    F.axes(ticks=[("x", 4, "4"), ("x", 6, "6"), ("y", 8, "8")])
    F.region(lambda t: 6 * t - t * t, lambda t: 2 * t, 0, 4)
    F.curve(lambda t: 6 * t - t * t, -0.2, 6.2); F.curve(lambda t: 2 * t, -0.2, 4.8)
    return F.svg()

M = {"n": 11, "title": "6-variant", "sort": 6, "items": [
{"t": "mc", "q": "$72^{10}$ sonining natural bo'luvchilari nechta?", "o": ["$640$", "$651$", "$682$", "$620$"], "a": "B",
 "s": "$72^{10} = 2^{30} \\cdot 3^{20}$; bo'luvchilar soni $31 \\cdot 21 = 651$.", "c": "sp.divisor_count(72**10) == 651"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{1}{2^2 - 1} + \\dfrac{1}{3^2 - 1} + \\dots + \\dfrac{1}{20^2 - 1}$.", "o": ["$\\dfrac{19}{20}$", "$\\dfrac34$", "$\\dfrac{589}{840}$", "$\\dfrac{571}{840}$"], "a": "C",
 "s": "$\\dfrac{1}{k^2 - 1} = \\dfrac12\\left(\\dfrac1{k - 1} - \\dfrac1{k + 1}\\right)$; yig'indi $\\dfrac12\\left(1 + \\dfrac12 - \\dfrac1{20} - \\dfrac1{21}\\right) = \\dfrac{589}{840}$.", "c": "sum(R(1, i*i - 1) for i in range(2, 21)) == R(589,840)"},
{"t": "mc", "q": "Birinchi kran hovuzni $10$ soatda to'ldiradi, ikkala kran birgalikda — $6$ soatda. Ikkinchi kran yolg'iz o'zi hovuzni necha soatda to'ldiradi?", "o": ["$12$", "$16$", "$4$", "$15$"], "a": "D",
 "s": "$\\dfrac16 - \\dfrac1{10} = \\dfrac1{15}$ — $15$ soat.", "c": "1/(R(1,6) - R(1,10)) == 15"},
{"t": "mc", "q": "$40$ kg $20\\%$ li tuz eritmasidan qancha suv bug'latilsa, $25\\%$ li eritma hosil bo'ladi?", "o": ["$8$ kg", "$10$ kg", "$5$ kg", "$12$ kg"], "a": "A",
 "s": "Tuz $8$ kg; $25\\%$ li eritma $32$ kg bo'lishi kerak: $40 - 32 = 8$ kg.", "c": "40 - R(8, R(1,4)) == 8"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{27^5 \\cdot 9^4}{81^6}$.", "o": ["$3$", "$\\dfrac13$", "$\\dfrac19$", "$9$"], "a": "B",
 "s": "$\\dfrac{3^{15} \\cdot 3^8}{3^{24}} = 3^{-1} = \\dfrac13$.", "c": "R(27**5*9**4, 81**6) == R(1,3)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{10 + 2\\sqrt{15} - 2\\sqrt{10} - 2\\sqrt6}$.", "o": ["$\\sqrt5 - \\sqrt3 + \\sqrt2$", "$\\sqrt{10} - \\sqrt6$", "$\\sqrt5 + \\sqrt3 - \\sqrt2$", "$\\sqrt5 + \\sqrt2 - \\sqrt3$"], "a": "C",
 "s": "$(\\sqrt5 + \\sqrt3 - \\sqrt2)^2 = 10 + 2\\sqrt{15} - 2\\sqrt{10} - 2\\sqrt6$, va $\\sqrt5 + \\sqrt3 - \\sqrt2 > 0$.", "c": "expand((sqrt(5) + sqrt(3) - sqrt(2))**2) == 10 + 2*sqrt(15) - 2*sqrt(10) - 2*sqrt(6)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt[3]{7 + 5\\sqrt2} - \\sqrt[3]{5\\sqrt2 - 7}$.", "o": ["$2\\sqrt2$", "$1$", "$0$", "$2$"], "a": "D",
 "s": "$7 + 5\\sqrt2 = (1 + \\sqrt2)^3$, $5\\sqrt2 - 7 = (\\sqrt2 - 1)^3$; ayirma $(1 + \\sqrt2) - (\\sqrt2 - 1) = 2$.", "c": "expand((1 + sqrt(2))**3) == 7 + 5*sqrt(2) and expand((sqrt(2) - 1)**3) == 5*sqrt(2) - 7"},
{"t": "mc", "q": "O'suvchi arifmetik progressiyada $a_2 + a_4 + a_6 + a_8 + a_{10} = 35$ va $a_3 \\cdot a_9 = 13$. $S_{20}$ ni toping.", "o": ["$320$", "$300$", "$340$", "$360$"], "a": "A",
 "s": "$5a_6 = 35$, $a_6 = 7$. $(7 - 3d)(7 + 3d) = 13$, $d = 2$. $a_1 = -3$, $S_{20} = -60 + 190 \\cdot 2 = 320$.", "c": "[v for v in solve(49 - 9*t**2 - 13, t) if v > 0] == [2] and 20*(7 - 10) + 190*2 == 320"},
{"t": "mc", "q": "Geometrik progressiyada $b_1 + b_4 = 27$ va $b_2 + b_3 = 18$. $b_1$ ning mumkin bo'lgan barcha qiymatlari yig'indisini toping.", "o": ["$3$", "$27$", "$24$", "$21$"], "a": "B",
 "s": "$\\dfrac{1 + q^3}{q + q^2} = \\dfrac32 \\Rightarrow 2q^2 - 5q + 2 = 0$: $q = 2$ ($b_1 = 3$) yoki $q = \\dfrac12$ ($b_1 = 24$). Yig'indi $27$.",
 "c": "sum(s[a] for s in solve([a*(1 + b**3) - 27, a*(b + b**2) - 18], [a, b], dict=True)) == 27"},
{"t": "mc", "q": "Soddalashtiring: $\\left(\\dfrac{1}{a(a + 1)} + \\dfrac{1}{(a + 1)(a + 2)} + \\dfrac{1}{(a + 2)(a + 3)}\\right)(a + 3)$.", "o": ["$\\dfrac1a$", "$\\dfrac{3}{a + 3}$", "$\\dfrac3a$", "$\\dfrac a3$"], "a": "C",
 "s": "Yig'indi $\\dfrac1a - \\dfrac1{a + 3} = \\dfrac{3}{a(a + 3)}$, ko'paytma $\\dfrac3a$.", "c": "simplify((1/(a*(a + 1)) + 1/((a + 1)*(a + 2)) + 1/((a + 2)*(a + 3)))*(a + 3) - 3/a) == 0"},
{"t": "mc", "q": "$x - \\dfrac1x = 1$ bo'lsa, $x^8 + \\dfrac1{x^8}$ ni toping.", "o": ["$49$", "$45$", "$51$", "$47$"], "a": "D",
 "s": "$x^2 + \\dfrac1{x^2} = 3$, $x^4 + \\dfrac1{x^4} = 7$, $x^8 + \\dfrac1{x^8} = 49 - 2 = 47$.", "c": "all(simplify(r**8 + r**-8) == 47 for r in solve(x - 1/x - 1, x))"},
{"t": "mc", "q": "$\\sin 2\\alpha = \\dfrac12$ bo'lsa, $\\sin^6\\alpha + \\cos^6\\alpha$ ni toping.", "o": ["$\\dfrac{13}{16}$", "$\\dfrac34$", "$\\dfrac{15}{16}$", "$\\dfrac78$"], "a": "A",
 "s": "$\\sin^6\\alpha + \\cos^6\\alpha = 1 - 3\\sin^2\\alpha\\cos^2\\alpha = 1 - \\dfrac34\\sin^2 2\\alpha = 1 - \\dfrac3{16} = \\dfrac{13}{16}$.", "c": "close(sin(pi/12)**6 + cos(pi/12)**6, R(13,16))"},
{"t": "mc", "q": "$\\sin x + \\sin 2x = 0$ tenglamaning $\\left[0; \\dfrac{5\\pi}{2}\\right]$ oraliqdagi ildizlari nechta?", "o": ["$6$", "$5$", "$4$", "$7$"], "a": "B",
 "s": "$\\sin x(1 + 2\\cos x) = 0$. $\\sin x = 0$: $0, \\pi, 2\\pi$; $\\cos x = -\\dfrac12$: $\\dfrac{2\\pi}3, \\dfrac{4\\pi}3$ ($\\dfrac{8\\pi}3 > \\dfrac{5\\pi}2$). Jami $5$.", "c": "len(roots_in(sin(x) + sin(2*x), 0, 5*pi/2)) == 5"},
{"t": "mc", "q": "$3^x + 3^{1 - x} = 4$ tenglama ildizlari ko'paytmasini toping.", "o": ["$1$", "$3$", "$0$", "$-1$"], "a": "C",
 "s": "$t = 3^x$: $t + \\dfrac3t = 4$, $t = 1$ yoki $3$; $x = 0$ yoki $1$. Ko'paytma $0$.", "c": "len(roots_in(3**x + 3**(1 - x) - 4, -10, 10)) == 2 and 3**0 + 3**1 == 4 and 3**1 + 3**0 == 4"},
{"t": "mc", "q": "$\\log_2(x - 1) = \\log_4(x + 5)$ tenglamani yeching.", "o": ["$-1$", "$5$", "$3$", "$4$"], "a": "D",
 "s": "$(x - 1)^2 = x + 5$, $x^2 - 3x - 4 = 0$: $x = 4$ yoki $-1$; shart $x > 1$: $x = 4$.", "c": "close(log(3, 2), log(9, 4)) and [v for v in solve((t - 1)**2 - (t + 5), t) if v > 1] == [4]"},
{"t": "mc", "q": "$(x^2 - 3x + 1)(x^2 - 3x + 3) = 3$ tenglamaning haqiqiy ildizlari yig'indisini toping.", "o": ["$3$", "$6$", "$0$", "$-3$"], "a": "A",
 "s": "$t = x^2 - 3x + 2$: $t^2 - 1 = 3$, $t = \\pm2$. $x^2 - 3x = 0$: $0; 3$. $x^2 - 3x + 4 = 0$ — haqiqiy ildiz yo'q. Yig'indi $3$.",
 "c": "sum(r for r in solve((x**2 - 3*x + 1)*(x**2 - 3*x + 3) - 3, x) if r.is_real) == 3"},
{"t": "mc", "q": "$\\sqrt{5 - x} > x + 1$ tengsizlikning $[-5; 5]$ oraliqdagi butun yechimlari nechta?", "o": ["$4$", "$6$", "$5$", "$7$"], "a": "B",
 "s": "$x < -1$ da bajariladi: $-5, -4, -3, -2$. $-1 \\le x \\le 5$ da $5 - x > (x + 1)^2$: $-4 < x < 1$ — $-1; 0$. Jami $6$.",
 "c": "len([m for m in range(-5, 6) if sqrt(5 - m) > m + 1]) == 6"},
{"t": "mc", "q": "$\\sqrt{x + 3} - \\sqrt{x - 2} = 1$ tenglamani yeching.", "o": ["$2$", "$7$", "$6$", "$3$"], "a": "C",
 "s": "$\\sqrt{x + 3} = 1 + \\sqrt{x - 2}$, kvadratga: $4 = 2\\sqrt{x - 2}$, $x = 6$.", "c": "solve(sqrt(x + 3) - sqrt(x - 2) - 1, x) == [6]"},
{"t": "mc", "q": "$(x^2 - 16)\\sqrt{5 - x} \\ge 0$ tengsizlikning $[-6; 5]$ oraliqdagi butun yechimlari nechta?", "o": ["$4$", "$3$", "$6$", "$5$"], "a": "D",
 "s": "Soha $x \\le 5$. $x = 5$ — yechim. $x < 5$ da $x^2 \\ge 16$: $x \\le -4$ yoki $4 \\le x$. Butun yechimlar $-6, -5, -4, 4, 5$ — $5$ ta.",
 "c": "len([m for m in range(-6, 6) if (m*m - 16)*sqrt(5 - m) >= 0]) == 5"},
{"t": "mc", "q": "Rasmda $y = \\dfrac{a}{x - b} + c$ funksiya grafigi tasvirlangan: asimptotalari $x = 2$ va $y = 1$, grafik $(3; 4)$ nuqtadan o'tadi. $a + b + c$ ni toping.", "fig": f20(), "o": ["$6$", "$4$", "$5$", "$7$"], "a": "A",
 "s": "$b = 2$, $c = 1$; $4 = \\dfrac{a}{1} + 1$, $a = 3$. Yig'indi $6$.", "c": "solve(t/(3 - 2) + 1 - 4, t) == [3] and 3 + 2 + 1 == 6"},
{"t": "mc", "q": "$x^3 - 3x^2 + a = 0$ tenglama uchta turli haqiqiy ildizga ega bo'ladigan $a$ ning butun qiymatlari nechta?", "o": ["$4$", "$3$", "$5$", "$2$"], "a": "B",
 "s": "$g(x) = x^3 - 3x^2$: maksimum $g(0) = 0$, minimum $g(2) = -4$. $-a \\in (-4; 0)$, ya'ni $0 < a < 4$: $1, 2, 3$.",
 "c": "[v for v in range(-20, 21) if len(roots_in(x**3 - 3*x**2 + v, -10, 10)) == 3] == [1, 2, 3]"},
{"t": "mc", "q": "Limitni hisoblang: $\\displaystyle\\lim_{x \\to 2} \\dfrac{x^3 - 8}{x^2 - 4}$.", "o": ["$2$", "$12$", "$3$", "$4$"], "a": "C",
 "s": "$\\dfrac{(x - 2)(x^2 + 2x + 4)}{(x - 2)(x + 2)} \\to \\dfrac{12}{4} = 3$.", "c": "limit((x**3 - 8)/(x**2 - 4), x, 2) == 3"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\int_0^{\\pi} |\\cos x|\\,dx$.", "o": ["$0$", "$1$", "$\\pi$", "$2$"], "a": "D",
 "s": "$\\displaystyle\\int_0^{\\pi/2}\\cos x\\,dx - \\int_{\\pi/2}^{\\pi}\\cos x\\,dx = 1 + 1 = 2$.", "c": "integrate(cos(x), (x, 0, pi/2)) - integrate(cos(x), (x, pi/2, pi)) == 2"},
{"t": "mc", "q": "Tomoni $10$ ga teng kvadratga aylana ichki chizilgan. Kvadrat burchagida ikki tomonga va shu aylanaga urinadigan kichik aylana chizilgan. Kichik aylana radiusini toping.", "o": ["$15 - 10\\sqrt2$", "$5\\sqrt2 - 5$", "$10 - 5\\sqrt2$", "$\\dfrac52$"], "a": "A",
 "s": "Burchakdan markazlargacha: $r\\sqrt2$ va $5\\sqrt2$; $5\\sqrt2 - r\\sqrt2 = 5 + r$, $r = \\dfrac{5(\\sqrt2 - 1)}{\\sqrt2 + 1} = 15 - 10\\sqrt2$.",
 "c": "simplify(solve(5*sqrt(2) - t*sqrt(2) - 5 - t, t)[0] - (15 - 10*sqrt(2))) == 0"},
{"t": "mc", "q": "$ABC$ uchburchakda $AB = AC$, $\\angle A = 36^\\circ$, $BD$ — bissektrisa ($D \\in AC$). $\\angle BDC$ ni toping.", "o": ["$36^\\circ$", "$72^\\circ$", "$54^\\circ$", "$108^\\circ$"], "a": "B",
 "s": "$\\angle B = \\angle C = 72^\\circ$, $\\angle DBC = 36^\\circ$; $\\angle BDC = 180^\\circ - 36^\\circ - 72^\\circ = 72^\\circ$.", "c": "180 - 72//2 - 72 == 72"},
{"t": "mc", "q": "Yuzi $72$ bo'lgan $ABCD$ to'g'ri to'rtburchakda $AB = 6$; $E$ — $CD$ ning o'rtasi, $F$ nuqta $AD$ da va $AF : FD = 1 : 2$. $BEF$ uchburchak yuzini toping.", "fig": f26(), "o": ["$24$", "$36$", "$30$", "$27$"], "a": "C",
 "s": "$72 - S_{ABF} - S_{BCE} - S_{EDF} = 72 - 12 - 18 - 12 = 30$.", "c": "abs(Triangle(Point(6,0), Point(3,12), Point(0,4)).area) == 30"},
{"t": "mc", "q": "Trapetsiyaning diagonallari $12$ va $16$ ga teng va o'zaro perpendikulyar. Trapetsiya yuzini toping.", "o": ["$192$", "$48$", "$100$", "$96$"], "a": "D",
 "s": "Perpendikulyar diagonalli to'rtburchak yuzi $\\dfrac12 d_1 d_2 = 96$.", "c": "abs(Polygon(Point(12,0), Point(0,9), Point(-4,0), Point(0,-3)).area) == 96 and Line(Point(12,0), Point(0,9)).is_parallel(Line(Point(0,-3), Point(-4,0)))"},
{"t": "mc", "q": "Radiusi $4$ bo'lgan aylanaga muntazam o'n ikkiburchak ichki chizilgan. Uning yuzini toping.", "o": ["$48$", "$24\\sqrt3$", "$16\\pi$", "$32$"], "a": "A",
 "s": "$S = 12 \\cdot \\dfrac12 R^2 \\sin 30^\\circ = 3R^2 = 48$.", "c": "simplify(abs(Polygon(*[Point(4*cos(pi*i/6), 4*sin(pi*i/6)) for i in range(12)]).area) - 48) == 0"},
{"t": "mc", "q": "Uchlari $O(0; 0)$, $A(12; 0)$, $B(0; 5)$ bo'lgan uchburchakka ichki chizilgan aylana markazidan $A$ uchigacha bo'lgan masofani toping.", "o": ["$10$", "$2\\sqrt{26}$", "$2\\sqrt{29}$", "$11$"], "a": "B",
 "s": "$r = \\dfrac{12 + 5 - 13}{2} = 2$, markaz $(2; 2)$. Masofa $\\sqrt{100 + 4} = 2\\sqrt{26}$.", "c": "Triangle(Point(0,0), Point(12,0), Point(0,5)).incenter.distance(Point(12,0)) == 2*sqrt(26)"},
{"t": "mc", "q": "Qirrasi $6$ ga teng $ABCDA_1B_1C_1D_1$ kubda $A$ uchidan $BD_1$ diagonalgacha bo'lgan masofani toping.", "fig": f30(), "o": ["$3\\sqrt2$", "$6$", "$2\\sqrt6$", "$2\\sqrt3$"], "a": "C",
 "s": "$\\triangle ABD_1$ da $\\angle A = 90^\\circ$: $AB = 6$, $AD_1 = 6\\sqrt2$, $BD_1 = 6\\sqrt3$. Masofa $\\dfrac{6 \\cdot 6\\sqrt2}{6\\sqrt3} = 2\\sqrt6$.",
 "c": "close(sp.Line3D(sp.Point3D(6,0,0), sp.Point3D(0,6,6)).distance(sp.Point3D(0,0,0)), 2*sqrt(6))"},
{"t": "mc", "q": "$|A| = 12$, $|B| = 9$, $|A \\cup B| = 17$. Simmetrik ayirma $A \\triangle B$ necha elementdan iborat?", "o": ["$17$", "$4$", "$21$", "$13$"], "a": "D",
 "s": "$|A \\cap B| = 12 + 9 - 17 = 4$; $|A \\triangle B| = 17 - 4 = 13$.", "c": "17 - (12 + 9 - 17) == 13"},
{"t": "mc", "q": "$5$ o'g'il va $4$ qiz boladan tasodifan $3$ kishi tanlandi. Ulardan aynan ikkitasi qiz bo'lish ehtimolini toping.", "o": ["$\\dfrac5{14}$", "$\\dfrac37$", "$\\dfrac5{21}$", "$\\dfrac13$"], "a": "A",
 "s": "$\\dfrac{C_4^2 \\cdot C_5^1}{C_9^3} = \\dfrac{30}{84} = \\dfrac5{14}$.", "c": "R(binomial(4,2)*5, binomial(9,3)) == R(5,14)"},
{"t": "match", "stem": "Topshiriqlar (33–35) va javob variantlarini (A–F) o'zaro moslashtiring. Qirrasi $6$ ga teng muntazam tetraedr $ABCD$ berilgan.",
 "o": ["$18\\sqrt2$", "$2\\sqrt6$", "$9\\sqrt3$", "$3\\sqrt2$", "$36\\sqrt3$", "$\\sqrt6$"],
 "qs": [
  {"q": "Tetraedr balandligini toping.", "a": "B", "s": "Asos markazigacha $2\\sqrt3$; $h = \\sqrt{36 - 12} = 2\\sqrt6$.", "c": "sqrt(36 - (6/sqrt(3))**2) == 2*sqrt(6)"},
  {"q": "Qarama-qarshi $AB$ va $CD$ qirralar orasidagi masofani toping.", "a": "D", "s": "Umumiy perpendikulyar qirralar o'rtalarini tutashtiradi: $\\sqrt{(3\\sqrt3)^2 - 3^2} = 3\\sqrt2$.",
   "c": "(lambda A, B, C, D: close(sp.Line3D(A, B).distance(sp.Point3D(*[(c + d)/2 for c, d in zip(C, D)])), 3*sqrt(2)))(sp.Point3D(0,0,0), sp.Point3D(6,0,0), sp.Point3D(3, 3*sqrt(3), 0), sp.Point3D(3, sqrt(3), 2*sqrt(6)))"},
  {"q": "Tetraedr hajmini toping.", "a": "A", "s": "$V = \\dfrac13 \\cdot 9\\sqrt3 \\cdot 2\\sqrt6 = 18\\sqrt2$.", "c": "simplify(R(1,3)*9*sqrt(3)*2*sqrt(6) - 18*sqrt(2)) == 0"},
 ]},
{"t": "open", "q": "$x^2 + (a - 2)x + a = 0$ tenglamaning ikkala ildizi ham butun son.",
 "pa": ("a) $a$ ning nechta qiymati bunga mos keladi?", "$2$", "2"),
 "pb": ("b) Shu qiymatlar yig'indisini toping.", "$8$", "8"),
 "s": "Viyet: $x_1 + x_2 = 2 - a$, $x_1x_2 = a$, demak $(x_1 + 1)(x_2 + 1) = 3$. Ildizlar $\\{0; 2\\}$ ($a = 0$) yoki $\\{-2; -4\\}$ ($a = 8$). a) $2$ ta. b) $8$.",
 "c": "(lambda S: S == {0, 8})({-(p + q) + 2 for p in range(-20, 21) for q in range(-20, 21) if p*q == -(p + q) + 2})"},
{"t": "open", "q": "$\\cos 2x + \\cos x = 0$ tenglama berilgan.",
 "pa": ("a) Tenglamaning $[0; 2\\pi]$ oraliqdagi ildizlari nechta?", "$3$", "3"),
 "pb": ("b) Shu ildizlar yig'indisini toping.", "$3\\pi$", "3*pi"),
 "s": "$2\\cos^2 x + \\cos x - 1 = 0$: $\\cos x = \\dfrac12$ yoki $-1$. Ildizlar $\\dfrac\\pi3, \\pi, \\dfrac{5\\pi}3$. a) $3$. b) $3\\pi$.",
 "c": "len(roots_in(cos(2*x) + cos(x), 0, 2*pi)) == 3 and close(sum(roots_in(cos(2*x) + cos(x), 0, 2*pi)), 3*pi)"},
{"t": "open", "q": "Barcha $x \\ne 0$ uchun $f(x) + 2f\\left(\\dfrac1x\\right) = 3x$ shartni qanoatlantiruvchi $f$ funksiya berilgan.",
 "pa": ("a) $f(2)$ ni toping.", "$-1$", "-1"),
 "pb": ("b) $f(x) = 1$ tenglama ildizlari ko'paytmasini toping.", "$-2$", "-2"),
 "s": "$x$ ni $\\dfrac1x$ ga almashtirib sistemadan: $f(x) = \\dfrac2x - x$. a) $1 - 2 = -1$. b) $x^2 + x - 2 = 0$, ko'paytma $-2$.",
 "c": "(lambda f: simplify(f(x) + 2*f(1/x) - 3*x) == 0 and f(R(2)) == -1 and sorted(solve(f(x) - 1, x)) == [-2, 1])(lambda u: 2/u - u)"},
{"t": "open", "q": "$f(x) = x^4 - 8x^2 + 3$ funksiya berilgan.",
 "pa": ("a) Funksiyaning mahalliy minimum qiymatini toping.", "$-13$", "-13"),
 "pb": ("b) Funksiyaning mahalliy maksimum qiymatini toping.", "$3$", "3"),
 "s": "$f'(x) = 4x(x^2 - 4)$: $x = 0$ — maksimum, $x = \\pm2$ — minimum. a) $f(\\pm2) = -13$. b) $f(0) = 3$.",
 "c": "(lambda f: f.subs(x, 2) == -13 and diff(f, x, 2).subs(x, 2) > 0 and f.subs(x, 0) == 3 and diff(f, x, 2).subs(x, 0) < 0)(x**4 - 8*x**2 + 3)"},
{"t": "open", "q": "Rasmda $y = 6x - x^2$ parabola va $y = 2x$ to'g'ri chiziq bilan chegaralangan soha shtrixlangan.", "fig": f40(),
 "pa": ("a) Shtrixlangan soha yuzini toping.", "$\\dfrac{32}{3}$", "R(32,3)"),
 "pb": ("b) $y = \\sqrt x$, $y = 0$, $x = 4$ chiziqlar bilan chegaralangan sohani $Ox$ atrofida aylantirishdan hosil bo'lgan jism hajmini toping.", "$8\\pi$", "8*pi"),
 "s": "a) Kesishish $x = 0$ va $x = 4$: $\\displaystyle\\int_0^4 (4x - x^2)\\,dx = \\dfrac{32}3$. b) $\\pi\\displaystyle\\int_0^4 x\\,dx = 8\\pi$.",
 "c": "integrate(4*x - x**2, (x, 0, 4)) == R(32,3) and pi*integrate(x, (x, 0, 4)) == 8*pi"},
{"t": "open", "q": "Teng yonli uchburchakning yon tomonlari $10$, asosi $12$.",
 "pa": ("a) Asosga tushirilgan balandlikni toping.", "$8$", "8"),
 "pb": ("b) Ichki va tashqi chizilgan aylanalar markazlari orasidagi masofani toping.", "$\\dfrac54$", "R(5,4)"),
 "s": "a) $\\sqrt{100 - 36} = 8$. b) $S = 48$, $r = \\dfrac{48}{16} = 3$, $R = \\dfrac{1200}{192} = \\dfrac{25}4$. Markazlar balandlikda: $3$ va $8 - \\dfrac{25}4 = \\dfrac74$; masofa $\\dfrac54$.",
 "c": "(lambda T: T.incenter.distance(T.circumcenter) == R(5,4))(Triangle(Point(-6,0), Point(6,0), Point(0,8)))"},
{"t": "open", "q": "Tomoni $8$ ga teng $ABCD$ kvadratda $M$ — $BC$ ning o'rtasi, $AM$ kesma $BD$ diagonalni $K$ nuqtada kesadi.",
 "pa": ("a) $ABK$ uchburchak yuzini toping.", "$\\dfrac{32}{3}$", "R(32,3)"),
 "pb": ("b) $AK$ ni toping.", "$\\dfrac{8\\sqrt5}{3}$", "8*sqrt(5)/3"),
 "s": "$\\triangle KBM \\sim \\triangle KDA$, $k = \\dfrac12$: $BK = \\dfrac13 BD$, $AK = \\dfrac23 AM$. a) $\\dfrac13 \\cdot 32 = \\dfrac{32}3$. b) $AM = 4\\sqrt5$, $AK = \\dfrac{8\\sqrt5}3$.",
 "c": "(lambda K: abs(Triangle(Point(0,0), Point(8,0), K).area) == R(32,3) and simplify(K.distance(Point(0,0)) - 8*sqrt(5)/3) == 0)(Line(Point(0,0), Point(8,4)).intersection(Line(Point(8,0), Point(0,8)))[0])"},
{"t": "open", "q": "Radiusi $10$ bo'lgan aylanada uzunliklari $12$ va $16$ ga teng ikkita parallel vatar o'tkazilgan.",
 "pa": ("a) Vatarlar markazning turli tomonida bo'lsa, ular orasidagi masofani toping.", "$14$", "14"),
 "pb": ("b) Vatarlar markazning bir tomonida bo'lsa, ular orasidagi masofani toping.", "$2$", "2"),
 "s": "Markazdan vatarlargacha: $\\sqrt{100 - 36} = 8$ va $\\sqrt{100 - 64} = 6$. a) $8 + 6 = 14$. b) $8 - 6 = 2$.",
 "c": "sqrt(100 - 36) + sqrt(100 - 64) == 14 and sqrt(100 - 36) - sqrt(100 - 64) == 2"},
{"t": "open", "q": "Muntazam to'rtburchakli piramidaning asos tomoni $4\\sqrt2$, balandligi $6$; piramidaga shar tashqi chizilgan.",
 "pa": ("a) Shar radiusini toping.", "$\\dfrac{13}{3}$", "R(13,3)"),
 "pb": ("b) Piramida hajmini toping.", "$64$", "64"),
 "s": "Asosga tashqi aylana radiusi $4$. a) $(6 - R)^2 + 16 = R^2$, $R = \\dfrac{13}3$. b) $V = \\dfrac13 \\cdot 32 \\cdot 6 = 64$.",
 "c": "solve((6 - t)**2 + 16 - t**2, t) == [R(13,3)] and R(1,3)*(4*sqrt(2))**2*6 == 64"},
{"t": "open", "q": "Yig'indisi $12$ ga teng ikkita musbat son $x$ va $y$ uchun $x^2 y$ ko'paytma eng katta bo'lishi kerak.",
 "pa": ("a) $x$ ni toping.", "$8$", "8"),
 "pb": ("b) $x^2y$ ning eng katta qiymatini toping.", "$256$", "256"),
 "s": "$g(x) = x^2(12 - x)$, $g'(x) = 24x - 3x^2 = 0$: $x = 8$. a) $8$. b) $64 \\cdot 4 = 256$.",
 "c": "[v for v in solve(diff(x**2*(12 - x), x), x) if 0 < v < 12] == [8] and (x**2*(12 - x)).subs(x, 8) == 256"},
]}
