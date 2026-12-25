# Imtihon darajasidagi 4-variant (original masalalar).
from figs import Fig, iso
import math

def f20():
    F = Fig(-3.4, 3.4, -1.2, 4.6, w=260)
    F.axes(ticks=[("x", -2, "−2"), ("x", 2, "2"), ("y", 3, "3")])
    F.curve(lambda t: abs(3 - 1.5 * abs(t)), -3.3, 3.3)
    F.dot((0, 3), "", 0, 0); F.dot((-2, 0), "", 0, 0); F.dot((2, 0), "", 0, 0)
    return F.svg()

def f26():
    A, B, C = (0, 0), (8, 0), (2.5, 5)
    Mx = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2); Nx = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    F = Fig(-0.6, 8.6, -0.6, 5.6, w=300)
    F.poly([A, B, C]); F.seg(Mx, Nx); F.seg(A, Nx); F.seg(B, Mx)
    for p, s, dx, dy in [(A, "A", -12, 12), (B, "B", 4, 12), (C, "C", -4, -8), (Mx, "M", -16, 0), (Nx, "N", 6, 0)]: F.dot(p, s, dx, dy)
    return F.svg()

def f30():
    a = 4
    V = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, a, 0), "D": (0, a, 0)}
    V.update({k + "1": (x, y, a) for k, (x, y, z) in list(V.items())})
    Q = {k: iso(v, k=0.45) for k, v in V.items()}
    F = Fig(-0.6, 5.9, -0.5, 5.4, w=260)
    for p, q in [("A", "B"), ("B", "C"), ("A1", "B1"), ("B1", "C1"), ("C1", "D1"), ("D1", "A1"), ("A", "A1"), ("B", "B1"), ("C", "C1")]: F.seg(Q[p], Q[q])
    for p, q in [("C", "D"), ("D", "A"), ("D", "D1")]: F.seg(Q[p], Q[q], dash=True)
    F.seg(Q["A"], Q["C1"], dash=True); F.seg(Q["B1"], Q["D"], dash=True)
    for k, (dx, dy) in {"A": (-12, 12), "B": (4, 14), "C": (6, 4), "D": (-14, -2), "A1": (-18, 0), "B1": (4, 12), "C1": (6, -2), "D1": (-6, -8)}.items():
        F.dot(Q[k], k[0] + ("<tspan font-size='10' dy='3'>1</tspan>" if len(k) > 1 else ""), dx, dy)
    return F.svg()

def f40():
    F = Fig(-0.5, 3.4, -0.6, 3.6, w=240)
    F.axes(ticks=[("x", 1, "1"), ("x", 3, "3"), ("y", 3, "3")])
    F.region(lambda t: math.sqrt(3 * t) if t >= 0 else 0, lambda t: 0, 0, 3)
    F.curve(lambda t: math.sqrt(3 * max(t, 0)), 0, 3.3); F.seg((3, 0), (3, 3), dash=True)
    return F.svg()

M = {"n": 9, "title": "4-variant", "sort": 4, "items": [
{"t": "mc", "q": "$360$ sonining natural bo'luvchilari yig'indisini toping.", "o": ["$1170$", "$1080$", "$1200$", "$1260$"], "a": "A",
 "s": "$360 = 2^3 \\cdot 3^2 \\cdot 5$; $\\sigma = (1 + 2 + 4 + 8)(1 + 3 + 9)(1 + 5) = 15 \\cdot 13 \\cdot 6 = 1170$.", "c": "sp.divisor_sigma(360) == 1170"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{1}{1 \\cdot 3} + \\dfrac{1}{3 \\cdot 5} + \\dots + \\dfrac{1}{19 \\cdot 21}$.", "o": ["$\\dfrac{20}{21}$", "$\\dfrac{10}{21}$", "$\\dfrac{19}{42}$", "$\\dfrac{11}{21}$"], "a": "B",
 "s": "$\\dfrac{1}{(2k - 1)(2k + 1)} = \\dfrac12\\left(\\dfrac{1}{2k - 1} - \\dfrac{1}{2k + 1}\\right)$; yig'indi $\\dfrac12\\left(1 - \\dfrac1{21}\\right) = \\dfrac{10}{21}$.", "c": "sum(R(1, (2*i - 1)*(2*i + 1)) for i in range(1, 11)) == R(10,21)"},
{"t": "mc", "q": "Motorli qayiq oqim bo'yicha $48$ km va oqimga qarshi $48$ km ni jami $5$ soatda bosib o'tdi. Oqim tezligi $4$ km/soat. Qayiqning turg'un suvdagi tezligini toping.", "o": ["$16$", "$24$", "$20$", "$22$"], "a": "C",
 "s": "$\\dfrac{48}{v + 4} + \\dfrac{48}{v - 4} = 5$, $5v^2 - 96v - 80 = 0$, $v = 20$.", "c": "[w for w in solve(48/(t + 4) + 48/(t - 4) - 5, t) if w > 4] == [20]"},
{"t": "mc", "q": "Omonatga yillik $10\\%$ murakkab foiz bilan pul qo'yildi. $2$ yildan keyin omonatdagi pul $12\\,100$ so'mga yetdi. Dastlab qancha pul qo'yilgan?", "o": ["$11\\,000$", "$9\\,900$", "$10\\,200$", "$10\\,000$"], "a": "D",
 "s": "$S \\cdot 1{,}1^2 = 12\\,100$, $S = 10\\,000$.", "c": "R(12100) / R(11,10)**2 == 10000"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{6^{12}}{2^{10} \\cdot 3^{11}} + \\dfrac{10^5}{2^4 \\cdot 5^5}$.", "o": ["$14$", "$8$", "$12$", "$10$"], "a": "A",
 "s": "$\\dfrac{2^{12}3^{12}}{2^{10}3^{11}} = 12$, $\\dfrac{2^5 5^5}{2^4 5^5} = 2$; jami $14$.", "c": "R(6**12, 2**10*3**11) + R(10**5, 2**4*5**5) == 14"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{10 + 2\\sqrt6 + 2\\sqrt{10} + 2\\sqrt{15}}$.", "o": ["$\\sqrt2 + \\sqrt3 + \\sqrt{10}$", "$\\sqrt2 + \\sqrt3 + \\sqrt5$", "$\\sqrt6 + \\sqrt{10}$", "$1 + \\sqrt3 + \\sqrt6$"], "a": "B",
 "s": "$(\\sqrt2 + \\sqrt3 + \\sqrt5)^2 = 10 + 2\\sqrt6 + 2\\sqrt{10} + 2\\sqrt{15}$.", "c": "expand((sqrt(2) + sqrt(3) + sqrt(5))**2) == 10 + 2*sqrt(6) + 2*sqrt(10) + 2*sqrt(15)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt[3]{20 + 14\\sqrt2} + \\sqrt[3]{20 - 14\\sqrt2}$.", "o": ["$2\\sqrt2$", "$6$", "$4$", "$2$"], "a": "C",
 "s": "$20 \\pm 14\\sqrt2 = (2 \\pm \\sqrt2)^3$; yig'indi $(2 + \\sqrt2) + (2 - \\sqrt2) = 4$.", "c": "expand((2 + sqrt(2))**3) == 20 + 14*sqrt(2) and close((20 + 14*sqrt(2))**R(1,3) + (20 - 14*sqrt(2))**R(1,3), 4)"},
{"t": "mc", "q": "Hisoblang: $\\lg^2 5 + \\lg 2 \\cdot \\lg 50$.", "o": ["$2$", "$\\lg 5$", "$\\lg 2$", "$1$"], "a": "D",
 "s": "$\\lg 50 = 1 + \\lg 5$: $\\lg^2 5 + \\lg 2 + \\lg 2 \\lg 5 = \\lg 5(\\lg 5 + \\lg 2) + \\lg 2 = \\lg 5 + \\lg 2 = 1$.",
 "c": "close(log(5,10)**2 + log(2,10)*log(50,10), 1)"},
{"t": "mc", "q": "Cheksiz kamayuvchi geometrik progressiyaning yig'indisi $12$, hadlari kvadratlarining yig'indisi $48$. Progressiyaning maxrajini toping.", "o": ["$\\dfrac12$", "$\\dfrac13$", "$\\dfrac14$", "$\\dfrac23$"], "a": "A",
 "s": "$\\dfrac{b_1}{1 - q} = 12$, $\\dfrac{b_1^2}{1 - q^2} = 48$. Bo'lsak: $\\dfrac{b_1}{1 + q} = 4$; $b_1 = 12(1 - q) = 4(1 + q)$, $q = \\dfrac12$.",
 "c": "R(6)/(1 - R(1,2)) == 12 and R(36)/(1 - R(1,4)) == 48 and solve(12*(1 - t) - 4*(1 + t), t) == [R(1,2)]"},
{"t": "mc", "q": "$\\dfrac{a}{b} = 3$ bo'lsa, $\\dfrac{a^2 - 2ab + 3b^2}{a^2 + b^2}$ ni toping.", "o": ["$\\dfrac35$", "$\\dfrac25$", "$\\dfrac{3}{10}$", "$\\dfrac12$"], "a": "A",
 "s": "Surat va maxrajni $b^2$ ga bo'lamiz: $\\dfrac{9 - 6 + 3}{9 + 1} = \\dfrac{6}{10} = \\dfrac35$.", "c": "simplify((a**2 - 2*a*b + 3*b**2)/(a**2 + b**2)).subs(a, 3*b) == R(3,5)"},
{"t": "mc", "q": "$x - \\dfrac1x = 2$ bo'lsa, $x^4 + \\dfrac1{x^4}$ ni toping.", "o": ["$36$", "$34$", "$32$", "$18$"], "a": "B",
 "s": "$x^2 + \\dfrac1{x^2} = 4 + 2 = 6$; $x^4 + \\dfrac1{x^4} = 36 - 2 = 34$.", "c": "all(simplify(r**4 + r**-4) == 34 for r in solve(x - 1/x - 2, x))"},
{"t": "mc", "q": "Hisoblang: $\\cos\\dfrac{\\pi}{7}\\cos\\dfrac{2\\pi}{7}\\cos\\dfrac{4\\pi}{7}$.", "o": ["$\\dfrac18$", "$\\dfrac14$", "$-\\dfrac18$", "$-\\dfrac14$"], "a": "C",
 "s": "$8\\sin\\dfrac\\pi7$ ga ko'paytirib, ikki karra burchak formulasini uch marta qo'llaymiz: $\\sin\\dfrac{8\\pi}{7} = -\\sin\\dfrac\\pi7$, natija $-\\dfrac18$.", "c": "close(cos(pi/7)*cos(2*pi/7)*cos(4*pi/7), R(-1,8))"},
{"t": "mc", "q": "$\\operatorname{tg} x + \\operatorname{ctg} x = \\dfrac{4}{\\sqrt3}$ tenglamaning $(0; 2\\pi)$ oraliqdagi ildizlari nechta?", "o": ["$2$", "$6$", "$8$", "$4$"], "a": "D",
 "s": "$\\dfrac{2}{\\sin 2x} = \\dfrac4{\\sqrt3}$, $\\sin 2x = \\dfrac{\\sqrt3}2$: $x = \\dfrac\\pi6, \\dfrac\\pi3, \\dfrac{7\\pi}6, \\dfrac{4\\pi}3$ — $4$ ta.", "c": "len(roots_in(sin(2*x) - sqrt(3)/2, 0.001, 2*pi - 0.001)) == 4"},
{"t": "mc", "q": "$2^{x + 2} - 2^{x + 1} + 2^{x - 1} = 20$ tenglamani yeching.", "o": ["$3$", "$2$", "$4$", "$1$"], "a": "A",
 "s": "$2^{x - 1}(8 - 4 + 1) = 20$, $2^{x - 1} = 4$, $x = 3$.", "c": "2**5 - 2**4 + 2**2 == 20"},
{"t": "mc", "q": "$\\log_x 2 + \\log_2 x = \\dfrac52$ tenglama ildizlari yig'indisini toping.", "o": ["$\\dfrac52$", "$4 + \\sqrt2$", "$4$", "$2 + \\sqrt2$"], "a": "B",
 "s": "$u = \\log_2 x$: $\\dfrac1u + u = \\dfrac52$, $u = 2$ yoki $\\dfrac12$. $x = 4$ yoki $\\sqrt2$.", "c": "close(log(2,4) + log(4,2), R(5,2)) and close(log(2,sqrt(2)) + log(sqrt(2),2), R(5,2))"},
{"t": "mc", "q": "$(x + 1)(x + 2)(x + 3)(x + 4) = 24$ tenglamaning haqiqiy ildizlari yig'indisini toping.", "o": ["$-10$", "$5$", "$-5$", "$0$"], "a": "C",
 "s": "$(x^2 + 5x + 4)(x^2 + 5x + 6) = 24$, $t = x^2 + 5x + 5$: $t^2 - 1 = 24$, $t = \\pm 5$. $x^2 + 5x = 0$ ($0; -5$) haqiqiy; $x^2 + 5x + 10 = 0$ — haqiqiy ildizi yo'q. Yig'indi $-5$.",
 "c": "sum(r for r in solve((x + 1)*(x + 2)*(x + 3)*(x + 4) - 24, x) if r.is_real) == -5"},
{"t": "mc", "q": "$\\sqrt{x + 2} < x$ tengsizlikning $[-10; 10]$ dagi butun yechimlari nechta?", "o": ["$9$", "$7$", "$10$", "$8$"], "a": "D",
 "s": "$x > 0$ va $x + 2 < x^2$: $x > 2$. Butun yechimlar $3, \\dots, 10$ — $8$ ta.", "c": "len([m for m in range(-10, 11) if m >= -2 and sqrt(m + 2) < m]) == 8"},
{"t": "mc", "q": "$\\sqrt{x - 1} + \\sqrt{x + 4} = 5$ tenglamani yeching.", "o": ["$5$", "$10$", "$4$", "$1$"], "a": "A",
 "s": "Chap tomon o'suvchi, shuning uchun yagona ildiz: $x = 5$ da $2 + 3 = 5$.", "c": "solve(sqrt(x - 1) + sqrt(x + 4) - 5, x) == [5]"},
{"t": "mc", "q": "$(x^2 - x - 6)\\sqrt{x + 1} \\ge 0$ tengsizlikning $[-5; 5]$ oraliqdagi butun yechimlari nechta?", "o": ["$3$", "$5$", "$4$", "$2$"], "a": "C",
 "s": "Aniqlanish sohasi $x \\ge -1$. $x = -1$ da ildiz nolga teng — yechim. $x > -1$ da $x^2 - x - 6 \\ge 0$: $x \\ge 3$. Butun yechimlar $-1, 3, 4, 5$ — $4$ ta.",
 "c": "len([m for m in range(-5, 6) if m >= -1 and (m*m - m - 6)*sqrt(m + 1) >= 0]) == 4"},
{"t": "mc", "q": "Rasmda $y = |3 - 1{,}5|x||$ funksiya grafigi tasvirlangan. $y = c$ tenglama aynan $4$ ta yechimga ega bo'ladigan $c$ ning butun qiymatlari nechta?", "fig": f20(), "o": ["$3$", "$2$", "$1$", "$4$"], "a": "B",
 "s": "Grafik $x = 0$ da $3$ ga teng, $x = \\pm2$ da nolga tushadi. $0 < c < 3$ da to'g'ri chiziq grafikni $4$ nuqtada kesadi; butun $c$: $1$ va $2$.",
 "c": "[cc for cc in range(0, 6) if len(set(v for v in solve(Abs(3 - R(3,2)*Abs(x)) - cc, x))) == 4] == [1, 2]"},
{"t": "mc", "q": "$f(x) = x^3 - 6x^2 + 9x + a$ funksiyaning $[0; 4]$ kesmadagi eng katta qiymati $10$ ga teng. $a$ ni toping.", "o": ["$10$", "$4$", "$6$", "$2$"], "a": "C",
 "s": "$f'(x) = 3(x - 1)(x - 3)$. $f(0) = a$, $f(1) = 4 + a$, $f(3) = a$, $f(4) = 4 + a$. Eng kattasi $4 + a = 10$, $a = 6$.",
 "c": "sp.maximum(x**3 - 6*x**2 + 9*x + 6, x, sp.Interval(0, 4)) == 10"},
{"t": "mc", "q": "$f(x) = (x - 1)(x - 2)(x - 3)(x - 4)(x - 5)$ bo'lsa, $f'(3)$ ni toping.", "o": ["$-4$", "$0$", "$24$", "$4$"], "a": "D",
 "s": "$f(x) = (x - 3)g(x)$, $f'(3) = g(3) = (3 - 1)(3 - 2)(3 - 4)(3 - 5) = 4$.", "c": "diff((x - 1)*(x - 2)*(x - 3)*(x - 4)*(x - 5), x).subs(x, 3) == 4"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\int_1^e \\dfrac{\\ln x}{x}\\,dx$.", "o": ["$\\dfrac12$", "$1$", "$\\dfrac e2$", "$2$"], "a": "A",
 "s": "$t = \\ln x$: $\\displaystyle\\int_0^1 t\\,dt = \\dfrac12$.", "c": "integrate(log(x)/x, (x, 1, E)) == R(1,2)"},
{"t": "mc", "q": "Radiuslari $9$ va $4$ bo'lgan aylanalar tashqi urinadi. Ularning umumiy tashqi urinmasining urinish nuqtalari orasidagi kesma uzunligini toping.", "o": ["$13$", "$12$", "$10$", "$6\\sqrt2$"], "a": "B",
 "s": "$\\sqrt{(R + r)^2 - (R - r)^2} = 2\\sqrt{Rr} = 2\\sqrt{36} = 12$.", "c": "sqrt(13**2 - 5**2) == 12"},
{"t": "mc", "q": "$ABC$ uchburchakda $I$ — bissektrisalar kesishish nuqtasi, $\\angle BIC = 125^\\circ$. $\\angle A$ ni toping.", "o": ["$55^\\circ$", "$35^\\circ$", "$70^\\circ$", "$60^\\circ$"], "a": "C",
 "s": "$\\angle BIC = 180^\\circ - \\dfrac{\\angle B + \\angle C}{2} = 90^\\circ + \\dfrac{\\angle A}{2}$, $\\angle A = 70^\\circ$.", "c": "solve(90 + t/2 - 125, t) == [70]"},
{"t": "mc", "q": "$ABC$ uchburchak yuzi $48$. $M$ va $N$ — mos ravishda $AC$ va $BC$ tomonlar o'rtalari, $AN$ va $BM$ medianalar $G$ nuqtada kesishadi. $CMGN$ to'rtburchak yuzini toping.", "fig": f26(), "o": ["$12$", "$24$", "$8$", "$16$"], "a": "D",
 "s": "Medianalar uchburchakni $6$ ta teng yuzli bo'lakka ajratadi; $CMGN$ ikkita bo'lakdan iborat: $\\dfrac{2}{6} \\cdot 48 = 16$.",
 "c": "(lambda A, B, C: (lambda Mm, Nn: (lambda G: abs(Polygon(C, Mm, G, Nn).area) / abs(Triangle(A, B, C).area) * 48 == 16)(Line(A, Nn).intersection(Line(B, Mm))[0]))((A + C)/2, (B + C)/2))(Point(0,0), Point(8,0), Point(R(5,2),5))"},
{"t": "mc", "q": "Asoslari $4$ va $16$ bo'lgan teng yonli trapetsiyaga aylana ichki chizilgan. Trapetsiya yuzini toping.", "o": ["$80$", "$64$", "$100$", "$160$"], "a": "A",
 "s": "Ichki aylana sharti: yon tomonlar yig'indisi asoslar yig'indisiga teng, yon tomon $10$. Balandlik $\\sqrt{100 - 36} = 8$, $S = \\dfrac{4 + 16}2 \\cdot 8 = 80$.", "c": "sqrt(10**2 - 6**2) == 8 and R(4 + 16, 2)*8 == 80"},
{"t": "mc", "q": "Muntazam ko'pburchakning ichki burchagi $156^\\circ$. Uning nechta diagonali bor?", "o": ["$105$", "$90$", "$75$", "$120$"], "a": "B",
 "s": "Tashqi burchak $24^\\circ$, $n = \\dfrac{360}{24} = 15$. Diagonallar soni $\\dfrac{15 \\cdot 12}{2} = 90$.", "c": "360 % (180 - 156) == 0 and (lambda m: m*(m - 3)//2)(360//(180 - 156)) == 90"},
{"t": "mc", "q": "Uchlari $O(0; 0)$, $A(6; 0)$, $B(0; 8)$ bo'lgan uchburchakka ichki va tashqi chizilgan aylanalar markazlari orasidagi masofani toping.", "o": ["$2\\sqrt2$", "$5$", "$\\sqrt5$", "$3$"], "a": "C",
 "s": "Ichki aylana: $r = \\dfrac{6 + 8 - 10}{2} = 2$, markaz $(2; 2)$. Tashqi aylana markazi gipotenuza o'rtasi $(3; 4)$. Masofa $\\sqrt{1 + 4} = \\sqrt5$.",
 "c": "(lambda T: T.incenter.distance(T.circumcenter) == sqrt(5))(Triangle(Point(0,0), Point(6,0), Point(0,8)))"},
{"t": "mc", "q": "$ABCDA_1B_1C_1D_1$ kubning $AC_1$ va $B_1D$ diagonallari orasidagi burchak kosinusini toping.", "fig": f30(), "o": ["$\\dfrac12$", "$\\dfrac{\\sqrt3}{3}$", "$\\dfrac23$", "$\\dfrac13$"], "a": "D",
 "s": "Qirra $a$: $\\overrightarrow{AC_1} = (a; a; a)$, $\\overrightarrow{B_1D} = (-a; a; -a)$. $\\cos\\varphi = \\dfrac{|-a^2|}{3a^2} = \\dfrac13$.",
 "c": "(lambda u, v: abs(u.dot(v))/(u.norm()*v.norm()) == R(1,3))(Matrix([4,4,4]), Matrix([0,4,0]) - Matrix([4,0,4]))"},
{"t": "mc", "q": "Sinfdagi $30$ o'quvchidan $18$ tasi ingliz tilini, $15$ tasi nemis tilini o'rganadi, $5$ tasi ikkala tilni ham o'rganmaydi. Ikkala tilni o'rganadiganlar nechta?", "o": ["$8$", "$3$", "$5$", "$10$"], "a": "A",
 "s": "Kamida bitta tilni $25$ kishi o'rganadi: $18 + 15 - x = 25$, $x = 8$.", "c": "18 + 15 - (30 - 5) == 8"},
{"t": "mc", "q": "Raqamlari turlicha bo'lgan nechta to'rt xonali son $5$ ga bo'linadi?", "o": ["$1008$", "$952$", "$504$", "$896$"], "a": "B",
 "s": "Oxiri $0$: $9 \\cdot 8 \\cdot 7 = 504$. Oxiri $5$: birinchi raqam $8$ usul ($0$ va $5$ dan tashqari), keyin $8 \\cdot 7$: $448$. Jami $952$.",
 "c": "len([m for m in range(1000, 10000) if m % 5 == 0 and len(set(str(m))) == 4]) == 952"},
{"t": "match", "stem": "Topshiriqlar (33–35) va javob variantlarini (A–F) o'zaro moslashtiring. $SABCD$ muntazam to'rtburchakli piramidaning asos tomoni $6$, balandligi $4$.",
 "o": ["$\\sqrt{34}$", "$5$", "$96$", "$60$", "$48$", "$4\\sqrt2$"],
 "qs": [
  {"q": "Piramida apofemasini toping.", "a": "B", "s": "Apofema $\\sqrt{4^2 + 3^2} = 5$.", "c": "sqrt(16 + 9) == 5"},
  {"q": "Piramidaning yon sirti yuzini toping.", "a": "D", "s": "$4 \\cdot \\dfrac12 \\cdot 6 \\cdot 5 = 60$.", "c": "4*R(1,2)*6*5 == 60"},
  {"q": "Piramida hajmini toping.", "a": "E", "s": "$V = \\dfrac13 \\cdot 36 \\cdot 4 = 48$.", "c": "R(1,3)*36*4 == 48"},
 ]},
{"t": "open", "q": "$xy = x + y + 3$ tenglamaning butun sonlardagi yechimlari $(x; y)$ qaraladi.",
 "pa": ("a) Butun yechimlar juftlari nechta?", "$6$", "6"),
 "pb": ("b) $x + y$ ning eng katta qiymatini toping.", "$7$", "7"),
 "s": "$(x - 1)(y - 1) = 4$. $4$ ning butun bo'luvchilari juftlari: $(1; 4), (4; 1), (2; 2), (-1; -4), (-4; -1), (-2; -2)$ — a) $6$ ta. b) $x + y = (x - 1) + (y - 1) + 2$, eng kattasi $5 + 2 = 7$.",
 "c": "(lambda S: len(S) == 6 and max(p + q for p, q in S) == 7)([(p, q) for p in range(-20, 21) for q in range(-20, 21) if p*q == p + q + 3])"},
{"t": "open", "q": "$2\\cos^2 x + 3\\sin x = 3$ tenglama berilgan.",
 "pa": ("a) Tenglamaning $[0; 2\\pi]$ oraliqdagi ildizlari nechta?", "$3$", "3"),
 "pb": ("b) Shu ildizlar yig'indisini toping.", "$\\dfrac{3\\pi}{2}$", "3*pi/2"),
 "s": "$2\\sin^2 x - 3\\sin x + 1 = 0$: $\\sin x = 1$ yoki $\\dfrac12$. Ildizlar $\\dfrac\\pi6, \\dfrac\\pi2, \\dfrac{5\\pi}6$. a) $3$. b) $\\dfrac{3\\pi}2$.",
 "c": "len(roots_in(2*cos(x)**2 + 3*sin(x) - 3, 0, 2*pi)) == 3 and close(sum(roots_in(2*cos(x)**2 + 3*sin(x) - 3, 0, 2*pi)), 3*pi/2)"},
{"t": "open", "q": "Barcha haqiqiy $x$ uchun $2f(x) + f(1 - x) = x^2$ shartni qanoatlantiruvchi $f$ funksiya berilgan.",
 "pa": ("a) $f(2)$ ni toping.", "$\\dfrac73$", "R(7,3)"),
 "pb": ("b) $f(x) = 0$ tenglama ildizlari yig'indisini toping.", "$-2$", "-2"),
 "s": "$x$ ni $1 - x$ ga almashtirib, sistemadan $f(x) = \\dfrac{2x^2 - (1 - x)^2}{3} = \\dfrac{x^2 + 2x - 1}{3}$. a) $f(2) = \\dfrac73$. b) $x^2 + 2x - 1 = 0$, yig'indi $-2$.",
 "c": "(lambda f: expand(2*f(x) + f(1 - x)) == x**2 and f(R(2)) == R(7,3) and sum(solve(f(x), x)) == -2)(lambda u: (u**2 + 2*u - 1)/3)"},
{"t": "open", "q": "$f(x) = x^3 - 3x^2 + 2$ funksiya berilgan.",
 "pa": ("a) Funksiyaning minimum qiymatini (mahalliy minimumini) toping.", "$-2$", "-2"),
 "pb": ("b) Grafikka abssissasi $x_0 = 1$ nuqtada o'tkazilgan urinma $Oy$ o'qini qaysi ordinatada kesadi?", "$3$", "3"),
 "s": "a) $f'(x) = 3x(x - 2)$, minimum $x = 2$ da: $f(2) = -2$. b) $f(1) = 0$, $f'(1) = -3$: $y = -3(x - 1)$, $x = 0$ da $y = 3$.",
 "c": "(lambda f: f.subs(x, 2) == -2 and diff(f, x, 2).subs(x, 2) > 0 and (f.subs(x, 1) - diff(f, x).subs(x, 1)*1) == 3)(x**3 - 3*x**2 + 2)"},
{"t": "open", "q": "Rasmda $y = \\sqrt{3x}$, $y = 0$ va $x = 3$ chiziqlar bilan chegaralangan soha shtrixlangan.", "fig": f40(),
 "pa": ("a) Soha yuzini toping.", "$6$", "6"),
 "pb": ("b) Sohani $Ox$ o'qi atrofida aylantirishdan hosil bo'lgan jism hajmini toping.", "$\\dfrac{27\\pi}{2}$", "27*pi/2"),
 "s": "a) $\\displaystyle\\int_0^3 \\sqrt{3x}\\,dx = \\sqrt3 \\cdot \\dfrac23 \\cdot 3^{3/2} = 6$. b) $\\pi\\displaystyle\\int_0^3 3x\\,dx = \\dfrac{27\\pi}2$.",
 "c": "simplify(integrate(sqrt(3*x), (x, 0, 3)) - 6) == 0 and pi*integrate(3*x, (x, 0, 3)) == 27*pi/2"},
{"t": "open", "q": "Teng yonli uchburchakning yon tomonlari $5$, asosi $6$.",
 "pa": ("a) Tashqi chizilgan aylana radiusini toping.", "$\\dfrac{25}{8}$", "R(25,8)"),
 "pb": ("b) Ichki chizilgan aylana radiusini toping.", "$\\dfrac32$", "R(3,2)"),
 "s": "Balandlik $4$, $S = 12$, $p = 8$. a) $R = \\dfrac{abc}{4S} = \\dfrac{150}{48} = \\dfrac{25}8$. b) $r = \\dfrac Sp = \\dfrac32$.",
 "c": "(lambda T: T.circumradius == R(25,8) and T.inradius == R(3,2))(Triangle(Point(-3,0), Point(3,0), Point(0,4)))"},
{"t": "open", "q": "Parallelogrammning tomonlari $5$ va $8$, ular orasidagi burchak $60^\\circ$.",
 "pa": ("a) Kichik diagonalni toping.", "$7$", "7"),
 "pb": ("b) Parallelogramm yuzini toping.", "$20\\sqrt3$", "20*sqrt(3)"),
 "s": "a) $d^2 = 25 + 64 - 2 \\cdot 5 \\cdot 8 \\cdot \\dfrac12 = 49$, $d = 7$. b) $S = 5 \\cdot 8 \\cdot \\sin 60^\\circ = 20\\sqrt3$.",
 "c": "sqrt(25 + 64 - 80*cos(60*deg)) == 7 and simplify(40*sin(60*deg) - 20*sqrt(3)) == 0"},
{"t": "open", "q": "Aylananing $AB$ va $CD$ vatarlari $P$ nuqtada o'zaro perpendikulyar kesishadi: $AP = 4$, $PB = 6$, $CP = 3$.",
 "pa": ("a) $PD$ ni toping.", "$8$", "8"),
 "pb": ("b) Aylana radiusini toping.", "$\\dfrac{5\\sqrt5}{2}$", "5*sqrt(5)/2"),
 "s": "a) $AP \\cdot PB = CP \\cdot PD$, $PD = 8$. b) Perpendikulyar vatarlar uchun $4R^2 = AP^2 + PB^2 + CP^2 + PD^2 = 125$, $R = \\dfrac{5\\sqrt5}2$.",
 "c": "R(4*6, 3) == 8 and simplify(Triangle(Point(-4,0), Point(6,0), Point(0,3)).circumradius - 5*sqrt(5)/2) == 0 and Circle(Point(-4,0), Point(6,0), Point(0,3)).encloses_point(Point(0,-8)) is False and simplify(Circle(Point(-4,0), Point(6,0), Point(0,3)).center.distance(Point(0,-8)) - 5*sqrt(5)/2) == 0"},
{"t": "open", "q": "Radiusi $3\\sqrt3$ bo'lgan sharga kub ichki chizilgan.",
 "pa": ("a) Kub qirrasini toping.", "$6$", "6"),
 "pb": ("b) Shu kubga ichki chizilgan shar hajmini toping.", "$36\\pi$", "36*pi"),
 "s": "a) Kub diagonali shar diametriga teng: $a\\sqrt3 = 6\\sqrt3$, $a = 6$. b) Ichki shar radiusi $3$: $V = \\dfrac43\\pi \\cdot 27 = 36\\pi$.",
 "c": "solve(t*sqrt(3) - 6*sqrt(3), t) == [6] and R(4,3)*pi*27 == 36*pi"},
{"t": "open", "q": "Tomoni $12$ ga teng kvadrat shaklidagi tunukaning burchaklaridan bir xil kvadratchalar qirqib olinib, qopqoqsiz quti yasaladi. Qutining hajmi eng katta bo'lishi kerak.",
 "pa": ("a) Qirqiladigan kvadratcha tomonini toping.", "$2$", "2"),
 "pb": ("b) Qutining eng katta hajmini toping.", "$128$", "128"),
 "s": "$V(x) = x(12 - 2x)^2$, $0 < x < 6$. $V'(x) = (12 - 2x)(12 - 6x) = 0$: $x = 2$. a) $2$. b) $V = 2 \\cdot 64 = 128$.",
 "c": "[v for v in solve(diff(x*(12 - 2*x)**2, x), x) if 0 < v < 6] == [2] and (x*(12 - 2*x)**2).subs(x, 2) == 128"},
]}
