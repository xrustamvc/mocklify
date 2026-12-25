# Imtihon darajasidagi 1-variant (original masalalar; daraja va mavzular haqiqiy imtihon o'rinlariga moslangan).
from figs import Fig, iso
import math

def f20():
    F = Fig(-1.5, 5.5, -1.5, 5.2, w=300)
    F.axes(ticks=[("x", 2, "2"), ("x", 4, "4"), ("y", 4, "4")])
    F.poly([(-0.6, -1.2), (2, 4), (4.6, -1.2)], close=False)
    F.dot((2, 4), "A", 6, -4); F.seg((2, 0), (2, 4), dash=True)
    return F.svg()

def f26():
    A, B, C = (0, 0), (6, 0), (2, 4.5)
    D = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2); E = ((A[0] + D[0]) / 2, (A[1] + D[1]) / 2)
    Fp = (A[0] + (C[0] - A[0]) / 3, A[1] + (C[1] - A[1]) / 3)
    F = Fig(-0.5, 6.6, -0.6, 5.0, w=300)
    F.poly([A, B, C]); F.seg(A, D); F.seg(B, Fp)
    for p, s, dx, dy in [(A, "A", -14, 12), (B, "B", 6, 12), (C, "C", -4, -8), (D, "D", 6, -2), (E, "E", -4, -8), (Fp, "F", -16, -2)]:
        F.dot(p, s, dx, dy)
    return F.svg()

def f29():
    F = Fig(-3, 3, -1.6, 3.6, w=280)
    F.axes(ticks=[("x", -2, "−2"), ("x", 2, "2"), ("y", 3, "3")])
    F.region(lambda t: 3 - abs(t), lambda t: max(0, abs(t) - 1), -2, 2)
    F.poly([(-2, 1), (0, 3), (2, 1), (0, -1)], dash=True)
    return F.svg()

def f33():
    a = 2; h = math.sqrt(2)
    P = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, a, 0), "D": (0, a, 0), "S": (a / 2, a / 2, h)}
    Q = {k: iso(v) for k, v in P.items()}
    F = Fig(-0.4, 2.9, -0.3, 2.0, w=300)
    F.seg(Q["A"], Q["B"]); F.seg(Q["B"], Q["C"]); F.seg(Q["C"], Q["D"], dash=True); F.seg(Q["D"], Q["A"], dash=True)
    for v in "ABC": F.seg(Q["S"], Q[v])
    F.seg(Q["S"], Q["D"], dash=True)
    for k, (dx, dy) in {"A": (-12, 12), "B": (6, 12), "C": (6, 4), "D": (-14, -2), "S": (-4, -8)}.items(): F.dot(Q[k], k, dx, dy)
    return F.svg()

def f40():
    F = Fig(-0.6, 2.8, -0.5, 4.6, w=240)
    F.axes(ticks=[("x", 2, "2"), ("y", 4, "4")])
    F.region(lambda t: 2 * t, lambda t: t * t, 0, 2)
    F.curve(lambda t: t * t, -0.4, 2.15); F.curve(lambda t: 2 * t, -0.2, 2.3)
    return F.svg()

M = {"n": 6, "title": "1-variant", "sort": 1, "items": [
{"t": "mc", "q": "$20^{20}$ sonining natural bo'luvchilari nechta?", "o": ["$441$", "$861$", "$840$", "$420$"], "a": "B",
 "s": "$20^{20} = 2^{40} \\cdot 5^{20}$. Bo'luvchi $2^a 5^b$ ko'rinishida, $a = 0, \\dots, 40$ ($41$ ta), $b = 0, \\dots, 20$ ($21$ ta): $41 \\cdot 21 = 861$.", "c": "sp.divisor_count(20**20) == 861"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{1}{1 \\cdot 2 \\cdot 3} + \\dfrac{1}{2 \\cdot 3 \\cdot 4} + \\dots + \\dfrac{1}{9 \\cdot 10 \\cdot 11}$.", "o": ["$\\dfrac{27}{55}$", "$\\dfrac{9}{40}$", "$\\dfrac{27}{110}$", "$\\dfrac14$"], "a": "C",
 "s": "$\\dfrac{1}{k(k+1)(k+2)} = \\dfrac12\\left(\\dfrac{1}{k(k+1)} - \\dfrac{1}{(k+1)(k+2)}\\right)$. Yig'indi $\\dfrac12\\left(\\dfrac12 - \\dfrac{1}{110}\\right) = \\dfrac{27}{110}$.", "c": "sum(R(1, i*(i+1)*(i+2)) for i in range(1, 10)) == R(27,110)"},
{"t": "mc", "q": "Ikki quvur birgalikda hovuzni $12$ soatda to'ldiradi. Birinchi quvur yolg'iz o'zi hovuzni ikkinchisiga qaraganda $10$ soat tezroq to'ldiradi. Birinchi quvur hovuzni necha soatda to'ldiradi?", "o": ["$30$", "$15$", "$24$", "$20$"], "a": "D",
 "s": "$\\dfrac1t + \\dfrac1{t + 10} = \\dfrac1{12}$, $t^2 - 14t - 120 = 0$, $t = 20$.", "c": "[r for r in solve(1/t + 1/(t+10) - R(1,12), t) if r > 0] == [20]"},
{"t": "mc", "q": "Mahsulot narxi ketma-ket ikki marta $20\\%$ dan oshirildi, so'ng $44\\%$ ga arzonlashtirildi. Yakuniy narx dastlabkisiga nisbatan qanday o'zgargan?", "o": ["$19{,}36\\%$ ga kamaygan", "$4\\%$ ga kamaygan", "o'zgarmagan", "$20{,}64\\%$ ga kamaygan"], "a": "A",
 "s": "$1{,}2^2 \\cdot 0{,}56 = 0{,}8064$, ya'ni narx $19{,}36\\%$ ga kamaygan.", "c": "R(12,10)**2 * R(56,100) == 1 - R(1936,10000)"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{3^{2027} - 3^{2025}}{3^{2026} + 3^{2024}}$.", "o": ["$3$", "$\\dfrac{12}{5}$", "$\\dfrac45$", "$\\dfrac85$"], "a": "B",
 "s": "Surat $3^{2025}(9 - 1) = 8 \\cdot 3^{2025}$, maxraj $3^{2024}(9 + 1) = 10 \\cdot 3^{2024}$; nisbat $\\dfrac{24}{10} = \\dfrac{12}5$.", "c": "R(3**2027 - 3**2025, 3**2026 + 3**2024) == R(12,5)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{12 + 2\\sqrt{21} - 2\\sqrt{14} - 2\\sqrt6}$.", "o": ["$\\sqrt7 - \\sqrt3 + \\sqrt2$", "$\\sqrt3 + \\sqrt2 - \\sqrt7$", "$\\sqrt7 + \\sqrt3 - \\sqrt2$", "$\\sqrt7 + \\sqrt3 + \\sqrt2$"], "a": "C",
 "s": "$(\\sqrt7 + \\sqrt3 - \\sqrt2)^2 = 7 + 3 + 2 + 2\\sqrt{21} - 2\\sqrt{14} - 2\\sqrt6$ va $\\sqrt7 + \\sqrt3 - \\sqrt2 > 0$.", "c": "close(sqrt(12 + 2*sqrt(21) - 2*sqrt(14) - 2*sqrt(6)), sqrt(7) + sqrt(3) - sqrt(2))"},
{"t": "mc", "q": "Hisoblang: $\\sqrt[3]{10 + 6\\sqrt3} + \\sqrt[3]{10 - 6\\sqrt3}$.", "o": ["$2\\sqrt3$", "$1$", "$20$", "$2$"], "a": "D",
 "s": "$(1 \\pm \\sqrt3)^3 = 1 \\pm 3\\sqrt3 + 9 \\pm 3\\sqrt3 = 10 \\pm 6\\sqrt3$. Yig'indi $(1 + \\sqrt3) + (1 - \\sqrt3) = 2$.", "c": "expand((1+sqrt(3))**3) == 10 + 6*sqrt(3) and expand((1-sqrt(3))**3) == 10 - 6*sqrt(3)"},
{"t": "mc", "q": "$(a_n)$ arifmetik progressiyada $a_3 + a_5 + a_7 + a_9 + a_{11} = 40$. $S_{13}$ ni toping.", "o": ["$104$", "$96$", "$112$", "$52$"], "a": "A",
 "s": "Simmetrik hadlar: $a_3 + a_{11} = a_5 + a_9 = 2a_7$, demak $5a_7 = 40$, $a_7 = 8$. $S_{13} = 13a_7 = 104$.", "c": "all(sum(c + i*d for i in range(13)) == 104 for c, d in [(R(8) - 6*dd, dd) for dd in (R(0), R(1), R(-3), R(5,2))])"},
{"t": "mc", "q": "$(b_n)$ geometrik progressiyada $S_3 = 7$ va $S_6 = 63$. $b_5$ ni toping.", "o": ["$8$", "$16$", "$32$", "$31$"], "a": "B",
 "s": "$S_6 - S_3 = q^3 S_3$: $56 = 7q^3$, $q = 2$. $b_1(1 + 2 + 4) = 7$, $b_1 = 1$; $b_5 = 16$.", "c": "sum(2**i for i in range(3)) == 7 and sum(2**i for i in range(6)) == 63 and 2**4 == 16"},
{"t": "mc", "q": "$a = 2 + \\sqrt5$, $b = 1 - \\sqrt5$, $c = -3$ bo'lsa, $\\dfrac{a^3 + b^3 + c^3}{abc}$ ifodaning qiymatini toping.", "o": ["$1$", "$0$", "$3$", "$-3$"], "a": "C",
 "s": "$a + b + c = 0$, bunday holda $a^3 + b^3 + c^3 = 3abc$; qiymat $3$.", "c": "simplify(((2+sqrt(5))**3 + (1-sqrt(5))**3 + (-3)**3)/((2+sqrt(5))*(1-sqrt(5))*(-3))) == 3"},
{"t": "mc", "q": "$x^2 - 3x + 1 = 0$ bo'lsa, $x^5 + \\dfrac{1}{x^5}$ ni toping.", "o": ["$125$", "$118$", "$243$", "$123$"], "a": "D",
 "s": "$s_n = x^n + x^{-n}$, $s_1 = 3$, $s_{n+1} = 3s_n - s_{n-1}$: $s_2 = 7$, $s_3 = 18$, $s_4 = 47$, $s_5 = 123$.", "c": "all(simplify(r**5 + r**-5) == 123 for r in solve(x**2 - 3*x + 1, x))"},
{"t": "mc", "q": "Soddalashtiring: $\\dfrac{\\sin 3\\alpha}{\\sin\\alpha} - \\dfrac{\\cos 3\\alpha}{\\cos\\alpha}$.", "o": ["$2$", "$1$", "$4\\cos 2\\alpha$", "$0$"], "a": "A",
 "s": "Umumiy maxraj: $\\dfrac{\\sin 3\\alpha\\cos\\alpha - \\cos 3\\alpha\\sin\\alpha}{\\sin\\alpha\\cos\\alpha} = \\dfrac{\\sin 2\\alpha}{\\frac12\\sin 2\\alpha} = 2$.", "c": "all(close(sin(3*v)/sin(v) - cos(3*v)/cos(v), 2) for v in (0.3, 0.9, 2.2))"},
{"t": "mc", "q": "$\\cos 2x + 3\\sin x = 2$ tenglama $\\left[-\\dfrac{\\pi}{2}; \\dfrac{7\\pi}{2}\\right]$ oraliqda nechta yechimga ega?", "o": ["$5$", "$6$", "$4$", "$7$"], "a": "B",
 "s": "$2\\sin^2 x - 3\\sin x + 1 = 0$: $\\sin x = 1$ yoki $\\dfrac12$. Oraliqda $\\sin x = 1$: $\\dfrac\\pi2, \\dfrac{5\\pi}2$; $\\sin x = \\dfrac12$: $\\dfrac\\pi6, \\dfrac{5\\pi}6, \\dfrac{13\\pi}6, \\dfrac{17\\pi}6$. Jami $6$ ta.",
 "c": "len(roots_in(cos(2*x) + 3*sin(x) - 2, -pi/2, 7*pi/2)) == 6"},
{"t": "mc", "q": "$3^{2x+1} - 28 \\cdot 3^x + 9 = 0$ tenglama ildizlari yig'indisini toping.", "o": ["$3$", "$-1$", "$1$", "$2$"], "a": "C",
 "s": "$t = 3^x$: $3t^2 - 28t + 9 = 0$, $t = 9$ yoki $\\dfrac13$; $x = 2$ yoki $-1$. Yig'indi $1$.", "c": "close(sum(roots_in(3**(2*x+1) - 28*3**x + 9, -10, 10)), 1) and len(roots_in(3**(2*x+1) - 28*3**x + 9, -10, 10)) == 2"},
{"t": "mc", "q": "$\\begin{cases} \\log_2 x + \\log_2 y = 6, \\\\ \\log_x y + \\log_y x = \\dfrac52 \\end{cases}$ sistemaning har bir yechimi uchun $x + y$ qanchaga teng?", "o": ["$12$", "$16$", "$24$", "$20$"], "a": "D",
 "s": "$u = \\log_2 x$, $v = \\log_2 y$: $u + v = 6$, $\\dfrac vu + \\dfrac uv = \\dfrac52$, ya'ni $v = 2u$ yoki $u = 2v$. Yechimlar $(4; 16)$ va $(16; 4)$; har ikkisida $x + y = 20$.",
 "c": "all(close(log(p,2) + log(q,2), 6) and close(log(q,p) + log(p,q), R(5,2)) for p, q in [(4,16), (16,4)])"},
{"t": "mc", "q": "$\\dfrac{1}{x+1} + \\dfrac{1}{x+2} + \\dfrac{1}{x+3} + \\dfrac{1}{x+4} = 0$ tenglama ildizlari yig'indisini toping.", "o": ["$-\\dfrac{15}{2}$", "$-\\dfrac52$", "$-5$", "$-10$"], "a": "A",
 "s": "Chetki va o'rtadagi qo'shiluvchilarni juftlaymiz: $(2x + 5)\\left(\\dfrac{1}{x^2 + 5x + 4} + \\dfrac{1}{x^2 + 5x + 6}\\right) = 0$. $x = -\\dfrac52$ yoki $x^2 + 5x + 5 = 0$ (yig'indisi $-5$). Jami $-\\dfrac{15}2$.",
 "c": "simplify(sum(solve(1/(x+1) + 1/(x+2) + 1/(x+3) + 1/(x+4), x)) + R(15,2)) == 0 and len(solve(1/(x+1) + 1/(x+2) + 1/(x+3) + 1/(x+4), x)) == 3"},
{"t": "mc", "q": "$\\sqrt{x + 6} > x$ tengsizlik nechta butun yechimga ega?", "o": ["$8$", "$9$", "$3$", "$6$"], "a": "B",
 "s": "$-6 \\le x < 0$ da tengsizlik bajariladi ($6$ ta butun son). $x \\ge 0$ da $x + 6 > x^2$, $0 \\le x < 3$: $0, 1, 2$. Jami $9$ ta.", "c": "len([m for m in range(-6, 50) if sqrt(m + 6) > m]) == 9"},
{"t": "mc", "q": "$\\sqrt{x^2 - 3x + 3} + x^2 - 3x = 3$ tenglama ildizlari ko'paytmasini toping.", "o": ["$1$", "$3$", "$-1$", "$-3$"], "a": "C",
 "s": "$t = \\sqrt{x^2 - 3x + 3} \\ge 0$: $t + t^2 - 3 = 3$, $t = 2$. $x^2 - 3x - 1 = 0$, ko'paytma $-1$ (ikkala ildiz ham haqiqiy).", "c": "simplify(sp.prod(solve(sqrt(x**2 - 3*x + 3) + x**2 - 3*x - 3, x))) == -1"},
{"t": "mc", "q": "$(x^2 - 4)\\sqrt{6 - x - x^2} \\ge 0$ tengsizlikning butun yechimlari yig'indisini toping.", "o": ["$-5$", "$0$", "$-1$", "$-3$"], "a": "D",
 "s": "Aniqlanish sohasi $-3 \\le x \\le 2$. Ildiz nolga teng bo'lganda ($x = -3$, $x = 2$) bajariladi; qolgan nuqtalarda $x^2 - 4 \\ge 0$ kerak: $-3 < x \\le -2$. Butun yechimlar $-3, -2, 2$; yig'indi $-3$.",
 "c": "sum(m for m in range(-10, 11) if 6 - m - m*m >= 0 and (m*m - 4)*sqrt(6 - m - m*m) >= 0) == -3"},
{"t": "mc", "q": "Rasmda $y = a|x - b| + c$ funksiya grafigi tasvirlangan: uchi $A(2; 4)$, grafik koordinata boshidan o'tadi. $abc$ ni toping.", "fig": f20(), "o": ["$-16$", "$16$", "$-8$", "$8$"], "a": "A",
 "s": "Uchi $(b; c) = (2; 4)$. $(0; 0)$ dan o'tadi: $a \\cdot 2 + 4 = 0$, $a = -2$. $abc = -2 \\cdot 2 \\cdot 4 = -16$.", "c": "solve(a*2 + 4, a) == [-2] and -2*2*4 == -16"},
{"t": "mc", "q": "$x^3 - 3x = a$ tenglama uchta turli haqiqiy ildizga ega bo'ladigan $a$ ning nechta butun qiymati bor?", "o": ["$5$", "$3$", "$4$", "$2$"], "a": "B",
 "s": "$f(x) = x^3 - 3x$ ning maksimumi $f(-1) = 2$, minimumi $f(1) = -2$. Uchta ildiz uchun $-2 < a < 2$: $a = -1, 0, 1$.", "c": "len([v for v in range(-10, 11) if len(roots_in(x**3 - 3*x - v, -5, 5)) == 3]) == 3"},
{"t": "mc", "q": "$F(x) = x(x - 1)(x - 2) \\cdots (x - 10)$ bo'lsa, $F'(0)$ ni toping.", "o": ["$-10!$", "$0$", "$10!$", "$11!$"], "a": "C",
 "s": "$F(x) = x \\cdot G(x)$, $F'(0) = G(0) = (-1)(-2) \\cdots (-10) = 10!$ (ko'paytuvchilar soni juft).", "c": "diff(sp.prod([x - i for i in range(11)]), x).subs(x, 0) == factorial(10)"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\int_0^{\\pi/4} \\operatorname{tg}^2 x\\,dx$.", "o": ["$\\dfrac\\pi4$", "$1 + \\dfrac\\pi4$", "$\\dfrac\\pi4 - \\dfrac12$", "$1 - \\dfrac\\pi4$"], "a": "D",
 "s": "$\\operatorname{tg}^2 x = \\dfrac{1}{\\cos^2 x} - 1$; $[\\operatorname{tg} x - x]_0^{\\pi/4} = 1 - \\dfrac\\pi4$.", "c": "simplify(integrate(tan(x)**2, (x, 0, pi/4)) - (1 - pi/4)) == 0"},
{"t": "mc", "q": "Radiuslari $2$, $3$ va $10$ bo'lgan uchta aylana o'zaro tashqi tomondan urinadi. Markazlarni tutashtirishdan hosil bo'lgan uchburchak yuzini toping.", "o": ["$30$", "$60$", "$15$", "$\\dfrac{65}{2}$"], "a": "A",
 "s": "Tomonlar $2 + 3 = 5$, $3 + 10 = 13$, $2 + 10 = 12$; $5^2 + 12^2 = 13^2$ — to'g'ri burchakli. $S = \\dfrac{5 \\cdot 12}2 = 30$.", "c": "abs(Triangle(sss=(5, 12, 13)).area) == 30"},
{"t": "mc", "q": "$ABC$ uchburchakda $AB = 6$, $AC = 9$ va $\\angle A = 120^\\circ$. $A$ burchak bissektrisasi $AL$ ning uzunligini toping.", "o": ["$3$", "$\\dfrac{18}{5}$", "$4$", "$\\dfrac{27}{5}$"], "a": "B",
 "s": "Yuzlar: $S_{ABL} + S_{ACL} = S_{ABC}$: $\\dfrac12 \\cdot 6 \\cdot l \\sin 60^\\circ + \\dfrac12 \\cdot 9 \\cdot l \\sin 60^\\circ = \\dfrac12 \\cdot 54 \\sin 120^\\circ$, ya'ni $15l = 54$, $l = \\dfrac{18}5$.",
 "c": "solve(R(1,2)*6*t*sin(60*deg) + R(1,2)*9*t*sin(60*deg) - R(1,2)*54*sin(120*deg), t) == [R(18,5)]"},
{"t": "mc", "q": "$ABC$ uchburchakda $AD$ — mediana, $E$ — $AD$ ning o'rtasi. $BE$ to'g'ri chiziq $AC$ tomonni $F$ nuqtada kesadi. $AF : FC$ nisbatni toping.", "fig": f26(), "o": ["$1 : 3$", "$2 : 3$", "$1 : 2$", "$1 : 1$"], "a": "C",
 "s": "$D$ orqali $BF$ ga parallel to'g'ri chiziq o'tkazamiz, u $AC$ ni $G$ da kessin. $\\triangle CBF$ da $DG$ o'rta chiziq: $FG = GC$. $\\triangle ADG$ da $EF$ o'rta chiziq: $AF = FG$. Demak $AF : FC = 1 : 2$.",
 "c": "(lambda P: P.distance(Point(0,0))/P.distance(Point(2,R(9,2))) == R(1,2))(Line(Point(6,0), Point(R(4,2), R(9,8))).intersection(Line(Point(0,0), Point(2, R(9,2))))[0])"},
{"t": "mc", "q": "Teng yonli trapetsiyaning diagonallari o'zaro perpendikulyar, asoslari $6$ va $14$. Trapetsiya yuzini toping.", "o": ["$80$", "$120$", "$50$", "$100$"], "a": "D",
 "s": "Diagonallar perpendikulyar bo'lgan teng yonli trapetsiyada balandlik o'rta chiziqqa teng: $h = \\dfrac{6 + 14}2 = 10$. $S = 10 \\cdot 10 = 100$.",
 "c": "(lambda P: abs(P.area) == 100 and Line(Point(-7,0), Point(3,10)).is_perpendicular(Line(Point(7,0), Point(-3,10))))(Polygon(Point(-7,0), Point(7,0), Point(3,10), Point(-3,10)))"},
{"t": "mc", "q": "Tomoni $2$ ga teng muntazam sakkizburchakning yuzini toping.", "o": ["$8 + 8\\sqrt2$", "$8\\sqrt2$", "$4 + 4\\sqrt2$", "$16$"], "a": "A",
 "s": "Sakkizburchakni tomoni $2 + 2\\sqrt2$ bo'lgan kvadratdan katetlari $\\sqrt2$ bo'lgan $4$ ta burchak uchburchagini kesib olish orqali hosil qilamiz: $(2 + 2\\sqrt2)^2 - 4 \\cdot 1 = 8 + 8\\sqrt2$.",
 "c": "close(abs(Polygon(*[Point(cos(pi/8 + i*pi/4), sin(pi/8 + i*pi/4)) for i in range(8)]).area) * (2/(2*sin(pi/8)))**2, 8 + 8*sqrt(2))"},
{"t": "mc", "q": "Koordinatalar tekisligida $|x| + |y - 1| \\le 2$ va $y \\ge 0$ shartlarni qanoatlantiruvchi nuqtalar to'plami yuzini toping.", "fig": f29(), "o": ["$8$", "$7$", "$6$", "$7{,}5$"], "a": "B",
 "s": "$|x| + |y - 1| \\le 2$ — markazi $(0; 1)$, diagonallari $4$ bo'lgan kvadrat, yuzi $8$. $y < 0$ qism — uchlari $(-1; 0)$, $(1; 0)$, $(0; -1)$ bo'lgan uchburchak, yuzi $1$. Javob $7$.",
 "c": "abs(Polygon(Point(-2,1), Point(-1,0), Point(1,0), Point(2,1), Point(0,3)).area) == 7"},
{"t": "mc", "q": "To'g'ri burchakli uchburchakning katetlari $6$ va $8$. Gipotenuzasi $\\alpha$ tekislikda yotadi, uchburchak tekisligi $\\alpha$ bilan $45^\\circ$ li burchak tashkil qiladi. To'g'ri burchak uchidan $\\alpha$ tekislikkacha bo'lgan masofani toping.", "o": ["$\\dfrac{24}{5}$", "$\\dfrac{12}{5}$", "$\\dfrac{12\\sqrt2}{5}$", "$\\dfrac{6\\sqrt2}{5}$"], "a": "C",
 "s": "Gipotenuzaga tushirilgan balandlik $\\dfrac{6 \\cdot 8}{10} = \\dfrac{24}5$; masofa $\\dfrac{24}5 \\sin 45^\\circ = \\dfrac{12\\sqrt2}5$.", "c": "close(R(48,10)*sin(45*deg), 12*sqrt(2)/5)"},
{"t": "mc", "q": "$U = \\{1; 2; \\dots; 20\\}$, $A$ — $U$ dagi $2$ ga karrali, $B$ — $3$ ga karrali sonlar to'plami. $(A \\cup B)'$ to'plam ($U$ ga nisbatan to'ldiruvchi) nechta elementdan iborat?", "o": ["$13$", "$4$", "$10$", "$7$"], "a": "D",
 "s": "$|A \\cup B| = 10 + 6 - 3 = 13$; to'ldiruvchida $20 - 13 = 7$ ta element.", "c": "len([m for m in range(1, 21) if m % 2 and m % 3]) == 7"},
{"t": "mc", "q": "Raqamlari yig'indisi $4$ ga teng bo'lgan nechta to'rt xonali son bor?", "o": ["$20$", "$35$", "$15$", "$10$"], "a": "A",
 "s": "Birinchi raqam $a \\ge 1$: $a' = a - 1$ bilan $a' + b + c + d = 3$ — $C_6^3 = 20$ ta yechim.", "c": "len([m for m in range(1000, 10000) if sum(map(int, str(m))) == 4]) == 20"},
{"t": "match", "stem": "Topshiriqlar (33–35) va javob variantlarini (A–F) o'zaro moslashtiring. Barcha qirralari $2$ ga teng $SABCD$ muntazam to'rtburchakli piramida berilgan.", "fig": f33(),
 "o": ["$1$", "$\\sqrt2$", "$\\dfrac{4\\sqrt6}{3}$", "$\\sqrt3$", "$\\dfrac{2\\sqrt6}{3}$", "$\\dfrac{\\sqrt6}{2}$"],
 "qs": [
  {"q": "Piramida balandligini toping.", "a": "B", "s": "Asos diagonalining yarmi $\\sqrt2$; $h = \\sqrt{4 - 2} = \\sqrt2$.", "c": "sqrt(4 - 2) == sqrt(2)"},
  {"q": "Yon qirra bilan asos tekisligi orasidagi burchak tangensini toping.", "a": "A", "s": "$\\operatorname{tg}\\varphi = \\dfrac{h}{\\sqrt2} = 1$.", "c": "sqrt(2)/sqrt(2) == 1"},
  {"q": "$A$ uchidan $SBC$ tekislikkacha bo'lgan masofani toping.", "a": "E",
   "s": "$AD \\parallel (SBC)$, shuning uchun masofa $AD$ o'rtasi $M$ dan $(SBC)$ gacha. $\\triangle SMN$ ($N$ — $BC$ o'rtasi): $MN = 2$, $SM = SN = \\sqrt3$, balandlik $\\sqrt2$. $d = \\dfrac{2 \\cdot \\sqrt2}{\\sqrt3} = \\dfrac{2\\sqrt6}3$.",
   "c": "(lambda n: close(abs(n.dot(Matrix([0,0,0]) - Matrix([2,0,0])))/n.norm(), 2*sqrt(6)/3))((Matrix([2,2,0]) - Matrix([2,0,0])).cross(Matrix([1,1,sqrt(2)]) - Matrix([2,0,0])))"},
 ]},
{"t": "open", "q": "$x^2 - y^2 = a$ tenglama berilgan ($x, y$ — butun sonlar).",
 "pa": ("a) $a = 15$ bo'lganda tenglama nechta butun $(x; y)$ yechimga ega?", "$8$", "8"),
 "pb": ("b) Tenglama butun yechimga ega bo'lmaydigan eng kichik natural $a$ ni toping.", "$2$", "2"),
 "s": "$(x - y)(x + y) = a$, ko'paytuvchilar bir xil juftlikda bo'lishi kerak. a) $15 = 1 \\cdot 15 = 3 \\cdot 5$ va ularning ishora/tartib almashtirishlari: $8$ ta yechim. b) $a \\equiv 2 \\pmod 4$ bo'lsa yechim yo'q; eng kichigi $a = 2$ ($a = 1$ uchun $(\\pm1; 0)$ bor).",
 "c": "len([(p, q) for p in range(-20, 21) for q in range(-20, 21) if p*p - q*q == 15]) == 8 and min(v for v in range(1, 20) if not any(p*p - q*q == v for p in range(-30, 31) for q in range(-30, 31))) == 2"},
{"t": "open", "q": "$\\sin x + \\sin 3x = \\sin 2x$ tenglama berilgan.",
 "pa": ("a) Tenglamaning $[0; 2\\pi]$ oraliqdagi ildizlari nechta?", "$7$", "7"),
 "pb": ("b) Shu ildizlar yig'indisini toping.", "$7\\pi$", "7*pi"),
 "s": "$2\\sin 2x\\cos x = \\sin 2x$, ya'ni $\\sin 2x(2\\cos x - 1) = 0$. $\\sin 2x = 0$: $0, \\dfrac\\pi2, \\pi, \\dfrac{3\\pi}2, 2\\pi$; $\\cos x = \\dfrac12$: $\\dfrac\\pi3, \\dfrac{5\\pi}3$. a) $7$ ta. b) $5\\pi + 2\\pi = 7\\pi$.",
 "c": "len(roots_in(sin(x) + sin(3*x) - sin(2*x), 0, 2*pi)) == 7 and close(sum(roots_in(sin(x) + sin(3*x) - sin(2*x), 0, 2*pi)), 7*pi)"},
{"t": "open", "q": "$f(x) = \\dfrac{2x - 1}{x + 3}$ funksiya berilgan.",
 "pa": ("a) $f^{-1}(1)$ ni toping.", "$4$", "4"),
 "pb": ("b) $f(x)$ butun son bo'ladigan nechta butun $x$ bor?", "$4$", "4"),
 "s": "a) $\\dfrac{2x - 1}{x + 3} = 1$, $x = 4$. b) $f(x) = 2 - \\dfrac{7}{x + 3}$; $x + 3 \\in \\{\\pm1; \\pm7\\}$ — $4$ ta.",
 "c": "solve((2*x-1)/(x+3) - 1, x) == [4] and len([m for m in range(-100, 101) if m != -3 and (2*m - 1) % (m + 3) == 0]) == 4"},
{"t": "open", "q": "$f(x) = x^3 - 6x^2 + 9x + 1$ funksiya grafigiga egilish nuqtasida urinma o'tkazilgan.",
 "pa": ("a) Urinmaning burchak koeffitsiyentini toping.", "$-3$", "-3"),
 "pb": ("b) Urinma $Oy$ o'qini qanday ordinatali nuqtada kesadi?", "$9$", "9"),
 "s": "$f''(x) = 6x - 12 = 0$, $x = 2$; $f(2) = 3$. a) $f'(2) = 12 - 24 + 9 = -3$. b) $y = 3 - 3(x - 2) = -3x + 9$; ordinata $9$.",
 "c": "solve(diff(x**3-6*x**2+9*x+1, x, 2), x) == [2] and diff(x**3-6*x**2+9*x+1, x).subs(x, 2) == -3 and (x**3-6*x**2+9*x+1).subs(x, 2) + 3*2 == 9"},
{"t": "open", "q": "Rasmda $y = x^2$ parabola va $y = 2x$ to'g'ri chiziq bilan chegaralangan soha shtrixlangan.", "fig": f40(),
 "pa": ("a) Shtrixlangan soha yuzini toping.", "$\\dfrac43$", "R(4,3)"),
 "pb": ("b) Sohani $Ox$ o'qi atrofida aylantirishdan hosil bo'lgan jism hajmini toping.", "$\\dfrac{64\\pi}{15}$", "64*pi/15"),
 "s": "Kesishish $x = 0$ va $x = 2$. a) $\\displaystyle\\int_0^2 (2x - x^2)\\,dx = \\dfrac43$. b) $\\pi\\displaystyle\\int_0^2 (4x^2 - x^4)\\,dx = \\pi\\left(\\dfrac{32}3 - \\dfrac{32}5\\right) = \\dfrac{64\\pi}{15}$.",
 "c": "integrate(2*x - x**2, (x, 0, 2)) == R(4,3) and pi*integrate(4*x**2 - x**4, (x, 0, 2)) == 64*pi/15"},
{"t": "open", "q": "$ABC$ uchburchakda $AB = 13$, $BC = 14$, $AC = 15$.",
 "pa": ("a) $A$ uchidan $BC$ ga tushirilgan balandlikni toping.", "$12$", "12"),
 "pb": ("b) Shu balandlik asosi bilan $BC$ tomon o'rtasi orasidagi masofani toping.", "$2$", "2"),
 "s": "$B(0; 0)$, $C(14; 0)$, $A(5; 12)$. a) $h = 12$. b) Balandlik asosi $(5; 0)$, o'rta $(7; 0)$: masofa $2$.",
 "c": "Point(0,0).distance(Point(5,12)) == 13 and Point(14,0).distance(Point(5,12)) == 15 and abs(7 - 5) == 2"},
{"t": "open", "q": "Rombning diagonallari $30$ va $40$ ga teng.",
 "pa": ("a) Romb tomonini toping.", "$25$", "25"),
 "pb": ("b) Rombga ichki chizilgan aylana radiusini toping.", "$12$", "12"),
 "s": "a) $\\sqrt{15^2 + 20^2} = 25$. b) $S = \\dfrac{30 \\cdot 40}2 = 600 = 25h$, $h = 24$, $r = \\dfrac h2 = 12$.",
 "c": "sqrt(15**2 + 20**2) == 25 and Line(Point(15,0), Point(0,20)).distance(Point(0,0)) == 12"},
{"t": "open", "q": "Uchburchakning tomonlari $7$, $8$ va $9$.",
 "pa": ("a) Uzunligi $8$ bo'lgan tomonga tushirilgan medianani toping.", "$7$", "7"),
 "pb": ("b) Uchburchak yuzini toping.", "$12\\sqrt5$", "12*sqrt(5)"),
 "s": "a) $m = \\dfrac12\\sqrt{2 \\cdot 7^2 + 2 \\cdot 9^2 - 8^2} = \\dfrac12\\sqrt{196} = 7$. b) $p = 12$, $S = \\sqrt{12 \\cdot 5 \\cdot 4 \\cdot 3} = 12\\sqrt5$.",
 "c": "R(1,2)*sqrt(2*49 + 2*81 - 64) == 7 and sqrt(12*5*4*3) == 12*sqrt(5)"},
{"t": "open", "q": "Radiusi $5$ bo'lgan sharga balandligi $8$ ga teng konus ichki chizilgan.",
 "pa": ("a) Konus asosining radiusini toping.", "$4$", "4"),
 "pb": ("b) Konus hajmini toping.", "$\\dfrac{128\\pi}{3}$", "128*pi/3"),
 "s": "a) Markazdan asosgacha $8 - 5 = 3$; $r = \\sqrt{25 - 9} = 4$. b) $V = \\dfrac13\\pi \\cdot 16 \\cdot 8 = \\dfrac{128\\pi}3$.",
 "c": "sqrt(25 - (8 - 5)**2) == 4 and R(1,3)*pi*16*8 == 128*pi/3"},
{"t": "open", "q": "Hajmi $54\\pi$ bo'lgan yopiq silindr shaklidagi idish yasash uchun eng kam material sarflanishi kerak.",
 "pa": ("a) Silindr asosining radiusini toping.", "$3$", "3"),
 "pb": ("b) To'la sirtning eng kichik qiymatini toping.", "$54\\pi$", "54*pi"),
 "s": "$h = \\dfrac{54}{r^2}$, $S = 2\\pi r^2 + \\dfrac{108\\pi}{r}$, $S' = 4\\pi r - \\dfrac{108\\pi}{r^2} = 0$, $r^3 = 27$. a) $r = 3$ ($h = 6$). b) $S = 18\\pi + 36\\pi = 54\\pi$.",
 "c": "[v for v in solve(diff(2*pi*x**2 + 108*pi/x, x), x) if v.is_real] == [3] and (2*pi*x**2 + 108*pi/x).subs(x, 3) == 54*pi"},
]}
