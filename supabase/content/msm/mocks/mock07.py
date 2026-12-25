# Imtihon darajasidagi 2-variant (original masalalar).
from figs import Fig, iso
import math

def f24():
    F = Fig(-0.6, 8.8, -0.6, 6.6, w=300)
    C, A, B = (0, 0), (0, 6), (8, 0)
    F.poly([C, A, B]); F.circle((2, 2), 2); F.right(C, A, B, 0.5)
    for p, s, dx, dy in [(C, "C", -14, 14), (A, "A", -14, 0), (B, "B", 4, 14)]: F.dot(p, s, dx, dy)
    T = (3.2, 3.6); F.dot(T)
    F.label_mid(A, T, "4", 12); F.label_mid(T, B, "6", 12)
    return F.svg()

def f26():
    A, B, D = (0, 0), (6, 0), (2, 3.5); C = (8, 3.5); Mx = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    P = (B[0] + (D[0] - B[0]) / 3, B[1] + (D[1] - B[1]) / 3)
    F = Fig(-0.5, 8.6, -0.6, 4.2, w=300)
    F.poly([A, B, C, D]); F.seg(B, D); F.seg(A, Mx); F.poly([B, P, Mx], fill=True)
    for p, s, dx, dy in [(A, "A", -12, 12), (B, "B", 2, 14), (C, "C", 6, -2), (D, "D", -8, -8), (Mx, "M", 6, 4), (P, "P", -4, -8)]: F.dot(p, s, dx, dy)
    return F.svg()

def f33():
    a = 4
    V = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, a, 0), "D": (0, a, 0)}
    V.update({k + "1": (x, y, a) for k, (x, y, z) in list(V.items())})
    Q = {k: iso(v, k=0.45) for k, v in V.items()}
    F = Fig(-0.6, 5.9, -0.5, 5.4, w=280)
    for e in ["AB", "BC", "A1B1", "B1C1", "C1D1", "D1A1"]: F.seg(Q[e[0] if len(e) == 2 else e[:2]], Q[e[1:] if len(e) == 2 else e[2:]])
    for e in [("C", "D"), ("D", "A")]: F.seg(Q[e[0]], Q[e[1]], dash=True)
    for v in "ABC": F.seg(Q[v], Q[v + "1"])
    F.seg(Q["D"], Q["D1"], dash=True)
    for k, (dx, dy) in {"A": (-12, 12), "B": (4, 14), "C": (6, 4), "D": (-14, -2), "A1": (-18, 0), "B1": (4, 12), "C1": (6, -2), "D1": (-6, -8)}.items():
        F.dot(Q[k], k[0] + ("<tspan font-size='10' dy='3'>1</tspan>" if len(k) > 1 else ""), dx, dy)
    return F.svg()

def f40():
    F = Fig(-2.8, 2.6, -0.8, 4.6, w=260)
    F.axes(ticks=[("x", -2, "−2"), ("x", 1, "1"), ("y", 4, "4")])
    F.region(lambda t: 4 - t * t, lambda t: t + 2, -2, 1)
    F.curve(lambda t: 4 - t * t, -2.3, 2.3); F.curve(lambda t: t + 2, -2.6, 2.3)
    return F.svg()

M = {"n": 7, "title": "2-variant", "sort": 2, "items": [
{"t": "mc", "q": "$50!$ soni $2^n$ ga qoldiqsiz bo'linadigan eng katta natural $n$ ni toping.", "o": ["$48$", "$25$", "$47$", "$46$"], "a": "C",
 "s": "Lejandr formulasi: $\\left[\\dfrac{50}{2}\\right] + \\left[\\dfrac{50}{4}\\right] + \\left[\\dfrac{50}{8}\\right] + \\left[\\dfrac{50}{16}\\right] + \\left[\\dfrac{50}{32}\\right] = 25 + 12 + 6 + 3 + 1 = 47$.", "c": "sp.multiplicity(2, factorial(50)) == 47"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{1}{\\sqrt1 + \\sqrt2} + \\dfrac{1}{\\sqrt2 + \\sqrt3} + \\dots + \\dfrac{1}{\\sqrt{24} + \\sqrt{25}}$.", "o": ["$5$", "$4$", "$3$", "$2\\sqrt6$"], "a": "B",
 "s": "$\\dfrac{1}{\\sqrt k + \\sqrt{k+1}} = \\sqrt{k+1} - \\sqrt k$; yig'indi $\\sqrt{25} - 1 = 4$.", "c": "close(sum(1/(sqrt(i) + sqrt(i+1)) for i in range(1, 25)), 4)"},
{"t": "mc", "q": "$A$ va $B$ ishchilar birgalikda ishni $6$ kunda, $B$ va $C$ — $10$ kunda, $A$ va $C$ — $7{,}5$ kunda bajaradi. Uchalasi birgalikda ishni necha kunda bajaradi?", "o": ["$4$", "$6$", "$7{,}5$", "$5$"], "a": "D",
 "s": "Unumdorliklar yig'indisini ikkilantirsak: $\\dfrac16 + \\dfrac1{10} + \\dfrac2{15} = \\dfrac25$; uchalasiniki $\\dfrac15$ — $5$ kun.", "c": "1/((R(1,6) + R(1,10) + R(2,15))/2) == 5"},
{"t": "mc", "q": "$30\\%$ li va $50\\%$ li kislota eritmalarini aralashtirib, $42\\%$ li $600$ g eritma olindi. $50\\%$ li eritmadan necha gramm olingan?", "o": ["$360$", "$240$", "$300$", "$400$"], "a": "A",
 "s": "$0{,}3x + 0{,}5(600 - x) = 252$, $x = 240$ g ($30\\%$ li); $50\\%$ lisi $600 - 240 = 360$ g.", "c": "600 - solve(R(3,10)*t + R(1,2)*(600 - t) - 252, t)[0] == 360"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{2^{30} + 2^{29}}{2^{28} - 2^{26}}$.", "o": ["$4$", "$8$", "$16$", "$2$"], "a": "B",
 "s": "$\\dfrac{2^{29}(2 + 1)}{2^{26}(4 - 1)} = 2^3 = 8$.", "c": "R(2**30 + 2**29, 2**28 - 2**26) == 8"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{14 - 6\\sqrt5} + \\sqrt{14 + 6\\sqrt5}$.", "o": ["$2\\sqrt5$", "$2\\sqrt{14}$", "$6$", "$4$"], "a": "C",
 "s": "$14 \\pm 6\\sqrt5 = (3 \\pm \\sqrt5)^2$, $3 > \\sqrt5$: yig'indi $(3 - \\sqrt5) + (3 + \\sqrt5) = 6$.", "c": "close(sqrt(14 - 6*sqrt(5)) + sqrt(14 + 6*sqrt(5)), 6)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{3 + \\sqrt5} - \\sqrt{3 - \\sqrt5}$.", "o": ["$2$", "$\\sqrt5 - 1$", "$1$", "$\\sqrt2$"], "a": "D",
 "s": "Ifoda musbat, kvadrati $3 + \\sqrt5 + 3 - \\sqrt5 - 2\\sqrt{9 - 5} = 2$; demak $\\sqrt2$.", "c": "close(sqrt(3 + sqrt(5)) - sqrt(3 - sqrt(5)), sqrt(2))"},
{"t": "mc", "q": "Arifmetik progressiyada $S_{10} = 100$ va $S_{20} = 400$. $S_{30}$ ni toping.", "o": ["$900$", "$800$", "$600$", "$1200$"], "a": "A",
 "s": "$10a_1 + 45d = 100$, $20a_1 + 190d = 400$: $d = 2$, $a_1 = 1$. $S_{30} = 30 + 435 \\cdot 2 = 900$.", "c": "(lambda s: 30*s[a] + 435*s[b])(solve([10*a + 45*b - 100, 20*a + 190*b - 400], [a, b])) == 900"},
{"t": "mc", "q": "Hadlari musbat o'suvchi geometrik progressiyada $b_2 b_8 = 36$ va $b_4 + b_6 = 13$. $b_8$ ni toping.", "o": ["$\\dfrac{27}{2}$", "$\\dfrac{81}{4}$", "$16$", "$\\dfrac{243}{8}$"], "a": "B",
 "s": "$b_4 b_6 = b_2 b_8 = 36$, $b_4 + b_6 = 13$: $b_4 = 4$, $b_6 = 9$ (o'suvchi). $q^2 = \\dfrac94$, $b_8 = 9 \\cdot \\dfrac94 = \\dfrac{81}4$.", "c": "R(9)*R(9,4) == R(81,4) and 4*9 == 36"},
{"t": "mc", "q": "Soddalashtiring: $\\dfrac{x^3 - 1}{x^2 + x + 1} - \\dfrac{x^3 + 1}{x^2 - x + 1}$.", "o": ["$2$", "$2x$", "$-2$", "$0$"], "a": "C",
 "s": "Kublar ayirmasi va yig'indisi: $(x - 1) - (x + 1) = -2$.", "c": "simplify((x**3 - 1)/(x**2 + x + 1) - (x**3 + 1)/(x**2 - x + 1)) == -2"},
{"t": "mc", "q": "$x + y = 3$ va $xy = -1$ bo'lsa, $x^4 + y^4$ ni toping.", "o": ["$121$", "$117$", "$81$", "$119$"], "a": "D",
 "s": "$x^2 + y^2 = 9 + 2 = 11$; $x^4 + y^4 = 11^2 - 2(xy)^2 = 121 - 2 = 119$.", "c": "all(simplify(s[0]**4 + s[1]**4) == 119 for s in solve([x + y - 3, x*y + 1], [x, y]))"},
{"t": "mc", "q": "$\\sin 2\\alpha = \\dfrac23$ bo'lsa, $\\sin^4\\alpha + \\cos^4\\alpha$ ni toping.", "o": ["$\\dfrac79$", "$\\dfrac59$", "$\\dfrac13$", "$\\dfrac89$"], "a": "A",
 "s": "$\\sin^4\\alpha + \\cos^4\\alpha = 1 - 2\\sin^2\\alpha\\cos^2\\alpha = 1 - \\dfrac12\\sin^2 2\\alpha = 1 - \\dfrac29 = \\dfrac79$.", "c": "close(sin(asin(R(2,3))/2)**4 + cos(asin(R(2,3))/2)**4, R(7,9))"},
{"t": "mc", "q": "$\\sin 3x = \\sin x$ tenglamaning $[0; 2\\pi]$ oraliqdagi ildizlari nechta?", "o": ["$5$", "$7$", "$6$", "$8$"], "a": "B",
 "s": "$2\\cos 2x\\sin x = 0$. $\\sin x = 0$: $0, \\pi, 2\\pi$; $\\cos 2x = 0$: $\\dfrac\\pi4, \\dfrac{3\\pi}4, \\dfrac{5\\pi}4, \\dfrac{7\\pi}4$. Jami $7$.", "c": "len(roots_in(sin(3*x) - sin(x), 0, 2*pi)) == 7"},
{"t": "mc", "q": "$x^2 = 2^x$ tenglama nechta haqiqiy ildizga ega?", "o": ["$2$", "$1$", "$3$", "$4$"], "a": "C",
 "s": "$x = 2$ va $x = 4$ — ildizlar. $x < 0$ da $x^2$ kamayadi ($+\\infty$ dan $0$ gacha), $2^x$ esa o'sadi ($0$ dan $1$ gacha) — yana bitta ildiz ($-1$ va $0$ orasida). $x > 4$ da $2^x > x^2$. Jami $3$ ta.",
 "c": "len(roots_in(x**2 - 2**x, -20, 20)) == 3"},
{"t": "mc", "q": "$\\log_3 x \\cdot \\log_3(9x) = 8$ tenglama ildizlari ko'paytmasini toping.", "o": ["$9$", "$81$", "$\\dfrac1{81}$", "$\\dfrac19$"], "a": "D",
 "s": "$u = \\log_3 x$: $u(u + 2) = 8$, $u = 2$ yoki $-4$; $x = 9$ yoki $\\dfrac1{81}$. Ko'paytma $\\dfrac19$.", "c": "close(log(9,3)*log(81,3), 8) and close(log(R(1,81),3)*log(R(9,81),3), 8) and 9*R(1,81) == R(1,9)"},
{"t": "mc", "q": "$(x^2 + x)^2 - 8(x^2 + x) + 12 = 0$ tenglama ildizlari yig'indisini toping.", "o": ["$-2$", "$4$", "$-4$", "$0$"], "a": "A",
 "s": "$t = x^2 + x$: $t = 2$ yoki $6$. $x^2 + x - 2 = 0$ ($1; -2$) va $x^2 + x - 6 = 0$ ($2; -3$). Yig'indi $-2$.", "c": "sum(solve((x**2 + x)**2 - 8*(x**2 + x) + 12, x)) == -2"},
{"t": "mc", "q": "$|x^2 - 2x - 3| < 3x - 3$ tengsizlik nechta butun yechimga ega?", "o": ["$3$", "$2$", "$1$", "$4$"], "a": "B",
 "s": "$x \\le -1$ yoki $x \\ge 3$ da: $x^2 - 5x < 0$, $3 \\le x < 5$. $-1 < x < 3$ da: $x^2 + x - 6 > 0$, $2 < x < 3$. Butun yechimlar $3$ va $4$.", "c": "len([m for m in range(-50, 51) if abs(m*m - 2*m - 3) < 3*m - 3]) == 2"},
{"t": "mc", "q": "$\\sqrt{x + 3} + \\sqrt{6 - x} = 3$ tenglama ildizlari yig'indisini toping.", "o": ["$9$", "$-3$", "$3$", "$6$"], "a": "C",
 "s": "Kvadratga: $9 + 2\\sqrt{(x + 3)(6 - x)} = 9$, $(x + 3)(6 - x) = 0$: $x = -3$ yoki $6$ (ikkalasi ham mos). Yig'indi $3$.", "c": "sum(solve(sqrt(x+3) + sqrt(6-x) - 3, x)) == 3"},
{"t": "mc", "q": "$(x - 3)\\sqrt{x^2 - 5x + 4} \\ge 0$ tengsizlikning eng kichik ikkita butun yechimi yig'indisini toping.", "o": ["$9$", "$4$", "$1$", "$5$"], "a": "D",
 "s": "Aniqlanish sohasi $x \\le 1$ yoki $x \\ge 4$. $x \\ge 4$ da bajariladi; $x < 1$ da $x - 3 < 0$, ildiz musbat — bajarilmaydi; $x = 1$ da ildiz nol. Yechim $\\{1\\} \\cup [4; +\\infty)$; $1 + 4 = 5$.",
 "c": "sorted(m for m in range(-50, 51) if m*m - 5*m + 4 >= 0 and (m - 3)*sqrt(m*m - 5*m + 4) >= 0)[:2] == [1, 4]"},
{"t": "mc", "q": "Bosh koeffitsiyenti $1$ ga teng butun koeffitsiyentli uchinchi darajali $P(x)$ ko'phad uchun $P\\left(1 + \\sqrt[3]{2}\\right) = 0$. $P(2)$ ni toping.", "o": ["$-1$", "$1$", "$3$", "$-3$"], "a": "A",
 "s": "$x = 1 + \\sqrt[3]2 \\Rightarrow (x - 1)^3 = 2$, $P(x) = x^3 - 3x^2 + 3x - 3$. $P(2) = 8 - 12 + 6 - 3 = -1$.", "c": "close((x**3 - 3*x**2 + 3*x - 3).subs(x, 1 + 2**R(1,3)), 0) and (x**3 - 3*x**2 + 3*x - 3).subs(x, 2) == -1"},
{"t": "mc", "q": "$f(x) = \\dfrac{8}{x^2 - 2x + 5}$ funksiyaning eng katta qiymatini toping.", "o": ["$\\dfrac85$", "$2$", "$4$", "$1$"], "a": "B",
 "s": "$x^2 - 2x + 5 = (x - 1)^2 + 4 \\ge 4$; eng katta qiymat $\\dfrac84 = 2$.", "c": "sp.maximum(8/(x**2 - 2*x + 5), x) == 2"},
{"t": "mc", "q": "Limitni hisoblang: $\\displaystyle\\lim_{x \\to +\\infty}\\left(\\sqrt{x^2 + 3x} - x\\right)$.", "o": ["$3$", "$0$", "$\\dfrac32$", "$+\\infty$"], "a": "C",
 "s": "$\\dfrac{3x}{\\sqrt{x^2 + 3x} + x} \\to \\dfrac{3}{2}$.", "c": "limit(sqrt(x**2 + 3*x) - x, x, oo) == R(3,2)"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\int_0^1 x e^{x^2}\\,dx$.", "o": ["$e - 1$", "$\\dfrac e2$", "$\\dfrac{e + 1}{2}$", "$\\dfrac{e - 1}{2}$"], "a": "D",
 "s": "$t = x^2$: $\\dfrac12\\displaystyle\\int_0^1 e^t\\,dt = \\dfrac{e - 1}{2}$.", "c": "simplify(integrate(x*exp(x**2), (x, 0, 1)) - (E - 1)/2) == 0"},
{"t": "mc", "q": "To'g'ri burchakli uchburchakka ichki chizilgan aylana gipotenuzani urinish nuqtasida $4$ va $6$ ga teng kesmalarga ajratadi. Uchburchak yuzini toping.", "fig": f24(), "o": ["$24$", "$20$", "$48$", "$30$"], "a": "A",
 "s": "Katetlar $r + 4$ va $r + 6$: $(r + 4)^2 + (r + 6)^2 = 100$, $r^2 + 10r - 24 = 0$, $r = 2$. Katetlar $6$ va $8$, $S = 24$.", "c": "[v for v in solve((t + 4)**2 + (t + 6)**2 - 100, t) if v > 0] == [2] and R(6*8, 2) == 24"},
{"t": "mc", "q": "$ABC$ uchburchakda $\\angle A = 50^\\circ$, $\\angle B = 70^\\circ$. $C$ uchidan o'tkazilgan balandlik va bissektrisa orasidagi burchakni toping.", "o": ["$20^\\circ$", "$10^\\circ$", "$5^\\circ$", "$15^\\circ$"], "a": "B",
 "s": "$\\angle C = 60^\\circ$, bissektrisa $AC$ bilan $30^\\circ$ hosil qiladi. Balandlik $AC$ bilan $90^\\circ - 50^\\circ = 40^\\circ$. Farq $10^\\circ$.", "c": "abs((90 - 50) - (180 - 50 - 70)/2) == 10"},
{"t": "mc", "q": "$ABCD$ parallelogrammning yuzi $60$. $M$ — $BC$ tomonning o'rtasi, $AM$ kesma $BD$ diagonalni $P$ nuqtada kesadi. $BPM$ uchburchak yuzini toping.", "fig": f26(), "o": ["$10$", "$6$", "$5$", "$15$"], "a": "C",
 "s": "$\\triangle BPM \\sim \\triangle DPA$ ($k = \\dfrac12$), $BP = \\dfrac13 BD$. $S_{BMD} = \\dfrac14 S = 15$, $S_{BPM} = \\dfrac13 \\cdot 15 = 5$.",
 "c": "(lambda P: abs(Triangle(Point(6,0), P, Point(7, R(7,4))).area) * 60 / abs(Polygon(Point(0,0), Point(6,0), Point(8, R(7,2)), Point(2, R(7,2))).area) == 5)(Line(Point(6,0), Point(2, R(7,2))).intersection(Line(Point(0,0), Point(7, R(7,4))))[0])"},
{"t": "mc", "q": "Aylanadan tashqaridagi $P$ nuqtadan o'tkazilgan urinma uzunligi $12$. $P$ dan markaz orqali o'tkazilgan kesuvchining tashqi qismi $8$ ga teng. Aylana radiusini toping.", "o": ["$6$", "$10$", "$4$", "$5$"], "a": "D",
 "s": "$12^2 = 8(8 + 2R)$, $144 = 64 + 16R$, $R = 5$.", "c": "solve(144 - 8*(8 + 2*t), t) == [5]"},
{"t": "mc", "q": "Tomoni $6$ ga teng $ABCDEF$ muntazam oltiburchakda $A$ uchidan $CD$ to'g'ri chiziqqacha bo'lgan masofani toping.", "o": ["$6\\sqrt3$", "$9$", "$6$", "$3\\sqrt3$"], "a": "A",
 "s": "$\\angle ACD = 90^\\circ$ ($AD$ — diametr), shuning uchun masofa $AC = 6\\sqrt3$.", "c": "close(Line(Point(6*cos(2*pi/3), 6*sin(2*pi/3)), Point(-6, 0)).distance(Point(6, 0)), 6*sqrt(3))"},
{"t": "mc", "q": "Uchlari $A(0; 0)$, $B(8; 0)$, $C(0; 6)$ bo'lgan uchburchakka tashqi chizilgan aylana markazi koordinatalari yig'indisini toping.", "o": ["$4$", "$7$", "$\\dfrac{14}{3}$", "$5$"], "a": "B",
 "s": "To'g'ri burchakli uchburchakda markaz gipotenuza o'rtasi: $(4; 3)$, yig'indi $7$.", "c": "(lambda c: c.x + c.y == 7)(Triangle(Point(0,0), Point(8,0), Point(0,6)).circumcenter)"},
{"t": "mc", "q": "Radiusi $13$ bo'lgan shar tekislik bilan kesilgan, kesim yuzi $25\\pi$. Shar markazidan kesim tekisligigacha bo'lgan masofani toping.", "o": ["$10$", "$8$", "$12$", "$5$"], "a": "C",
 "s": "Kesim radiusi $5$; $d = \\sqrt{169 - 25} = 12$.", "c": "sqrt(169 - 25) == 12"},
{"t": "mc", "q": "$A = \\{x \\in \\mathbb Z \\mid x^2 < 10\\}$ va $B = \\{x \\in \\mathbb Z \\mid |x - 2| \\le 2\\}$. $A \\cap B$ to'plamning nechta qism to'plami bor?", "o": ["$8$", "$32$", "$4$", "$16$"], "a": "D",
 "s": "$A = \\{-3; \\dots; 3\\}$, $B = \\{0; \\dots; 4\\}$, $A \\cap B = \\{0; 1; 2; 3\\}$ — $2^4 = 16$ ta qism to'plam.", "c": "2**len({m for m in range(-10, 11) if m*m < 10} & {m for m in range(-10, 11) if abs(m - 2) <= 2}) == 16"},
{"t": "mc", "q": "Uchta o'yin kubigi tashlandi. Tushgan ochkolar yig'indisi $10$ ga teng bo'lish ehtimolini toping.", "o": ["$\\dfrac18$", "$\\dfrac16$", "$\\dfrac5{36}$", "$\\dfrac19$"], "a": "A",
 "s": "Yig'indisi $10$ bo'lgan natijalar $27$ ta, jami $216$: $\\dfrac{27}{216} = \\dfrac18$.", "c": "R(len([1 for p in it.product(range(1,7), repeat=3) if sum(p) == 10]), 216) == R(1,8)"},
{"t": "match", "stem": "Topshiriqlar (33–35) va javob variantlarini (A–F) o'zaro moslashtiring. Qirrasi $4$ ga teng $ABCDA_1B_1C_1D_1$ kub berilgan.", "fig": f33(),
 "o": ["$8\\sqrt3$", "$\\dfrac{4\\sqrt3}{3}$", "$4\\sqrt2$", "$\\dfrac{\\sqrt2}{2}$", "$16$", "$\\sqrt3$"],
 "qs": [
  {"q": "$A$ uchidan $A_1BD$ tekislikkacha bo'lgan masofani toping.", "a": "B", "s": "$V_{AA_1BD} = \\dfrac16 \\cdot 64 = \\dfrac{32}3$; $A_1BD$ teng tomonli, tomoni $4\\sqrt2$, yuzi $8\\sqrt3$. $d = \\dfrac{3V}{S} = \\dfrac{32}{8\\sqrt3} = \\dfrac{4\\sqrt3}3$.",
   "c": "(lambda n: close(abs(n.dot(Matrix([0,0,0]) - Matrix([4,0,0])))/n.norm(), 4*sqrt(3)/3))((Matrix([0,4,0]) - Matrix([4,0,0])).cross(Matrix([0,0,4]) - Matrix([4,0,0])))"},
  {"q": "$A_1C$ diagonal bilan $ABCD$ tekislik orasidagi burchak tangensini toping.", "a": "D", "s": "Proyeksiya $AC = 4\\sqrt2$, balandlik $4$: $\\operatorname{tg}\\varphi = \\dfrac{4}{4\\sqrt2} = \\dfrac{\\sqrt2}2$.", "c": "simplify(4/(4*sqrt(2)) - sqrt(2)/2) == 0"},
  {"q": "Kubning $B$, $D$ va $C_1$ uchlari orqali o'tuvchi kesimi yuzini toping.", "a": "A", "s": "Kesim — tomoni $4\\sqrt2$ bo'lgan teng tomonli uchburchak: $\\dfrac{\\sqrt3}4 \\cdot 32 = 8\\sqrt3$.", "c": "close((Matrix([0,4,0]) - Matrix([4,0,0])).cross(Matrix([4,4,4]) - Matrix([4,0,0])).norm()/2, 8*sqrt(3))"},
 ]},
{"t": "open", "q": "$x^2 + ax + 12 = 0$ tenglamaning ikkala ildizi ham butun son.",
 "pa": ("a) $a$ ning nechta qiymati bunga mos keladi?", "$6$", "6"),
 "pb": ("b) $a$ ning eng katta qiymatini toping.", "$13$", "13"),
 "s": "Ildizlar ko'paytmasi $12$: $\\{1; 12\\}, \\{2; 6\\}, \\{3; 4\\}$ va manfiylari. $a = -(x_1 + x_2) \\in \\{\\pm13; \\pm8; \\pm7\\}$. a) $6$ ta. b) $13$.",
 "c": "len({-(p + 12//p) for p in range(-12, 13) if p != 0 and 12 % p == 0}) == 6 and max(-(p + 12//p) for p in range(-12, 13) if p != 0 and 12 % p == 0) == 13"},
{"t": "open", "q": "$\\cos^2 x - \\sin^2 x = \\cos x$ tenglama berilgan.",
 "pa": ("a) Tenglamaning $[0; 2\\pi]$ oraliqdagi ildizlari nechta?", "$4$", "4"),
 "pb": ("b) Shu ildizlar yig'indisini toping.", "$4\\pi$", "4*pi"),
 "s": "$\\cos 2x = \\cos x$, $2\\cos^2 x - \\cos x - 1 = 0$: $\\cos x = 1$ yoki $-\\dfrac12$. Ildizlar $0, \\dfrac{2\\pi}3, \\dfrac{4\\pi}3, 2\\pi$. a) $4$ ta. b) $4\\pi$.",
 "c": "len(roots_in(cos(2*x) - cos(x), 0, 2*pi)) == 4 and close(sum(roots_in(cos(2*x) - cos(x), 0, 2*pi)), 4*pi)"},
{"t": "open", "q": "$f(x + 1) = x^2 - 3x + 2$ bo'lgan $f$ funksiya berilgan.",
 "pa": ("a) $f(5)$ ni toping.", "$6$", "6"),
 "pb": ("b) $f(x) = 0$ tenglama ildizlari yig'indisini toping.", "$5$", "5"),
 "s": "$f(x) = (x - 1)^2 - 3(x - 1) + 2 = x^2 - 5x + 6$. a) $f(5) = 6$. b) Ildizlar $2$ va $3$, yig'indi $5$.",
 "c": "expand((x - 1)**2 - 3*(x - 1) + 2) == x**2 - 5*x + 6 and (x**2 - 5*x + 6).subs(x, 5) == 6 and sum(solve(x**2 - 5*x + 6, x)) == 5"},
{"t": "open", "q": "$(0; -4)$ nuqtadan $y = x^2$ parabolaga urinmalar o'tkazilgan.",
 "pa": ("a) Nechta urinma o'tkazish mumkin?", "$2$", "2"),
 "pb": ("b) Urinmalarning burchak koeffitsiyentlari ko'paytmasini toping.", "$-16$", "-16"),
 "s": "Urinma $y = 2x_0x - x_0^2$; $(0; -4)$: $-4 = -x_0^2$, $x_0 = \\pm2$. a) $2$ ta. b) Koeffitsiyentlar $\\pm4$, ko'paytma $-16$.",
 "c": "sorted(solve(-x**2 + 4, x)) == [-2, 2] and (2*2)*(2*(-2)) == -16"},
{"t": "open", "q": "Rasmda $y = 4 - x^2$ parabola va $y = x + 2$ to'g'ri chiziq bilan chegaralangan soha shtrixlangan.", "fig": f40(),
 "pa": ("a) Shtrixlangan soha yuzini toping.", "$\\dfrac92$", "R(9,2)"),
 "pb": ("b) Parabola va $Ox$ o'qi bilan chegaralangan soha yuzini toping.", "$\\dfrac{32}{3}$", "R(32,3)"),
 "s": "a) Kesishish $x = -2$ va $x = 1$: $\\displaystyle\\int_{-2}^{1}(2 - x - x^2)\\,dx = \\dfrac92$. b) $\\displaystyle\\int_{-2}^{2}(4 - x^2)\\,dx = \\dfrac{32}3$.",
 "c": "integrate(2 - x - x**2, (x, -2, 1)) == R(9,2) and integrate(4 - x**2, (x, -2, 2)) == R(32,3)"},
{"t": "open", "q": "To'g'ri burchakli $ABC$ uchburchakda ($\\angle C = 90^\\circ$) $CH$ — balandlik, $AH = 9$, $HB = 16$.",
 "pa": ("a) $CH$ ni toping.", "$12$", "12"),
 "pb": ("b) Uchburchakka ichki chizilgan aylana radiusini toping.", "$5$", "5"),
 "s": "a) $CH^2 = AH \\cdot HB = 144$, $CH = 12$. b) $AC = 15$, $BC = 20$, $AB = 25$: $r = \\dfrac{15 + 20 - 25}2 = 5$.",
 "c": "sqrt(9*16) == 12 and Triangle(Point(0,0), Point(15,0), Point(0,20)).inradius == 5 and sqrt(9*25) == 15"},
{"t": "open", "q": "$ABCD$ trapetsiyaning asoslari $AD = 12$ va $BC = 4$, diagonallari $O$ nuqtada kesishadi.",
 "pa": ("a) $AOD$ va $BOC$ uchburchaklar yuzlari nisbatini toping.", "$9$", "9"),
 "pb": ("b) Trapetsiya yuzi $64$ bo'lsa, $AOD$ uchburchak yuzini toping.", "$36$", "36"),
 "s": "$\\triangle AOD \\sim \\triangle COB$, $k = 3$. a) $9$. b) $S_{BOC} = s$, $S_{AOD} = 9s$, $S_{AOB} = S_{COD} = 3s$; $16s = 64$, $s = 4$, $S_{AOD} = 36$.",
 "c": "(lambda O: abs(Triangle(Point(0,0), O, Point(12,0)).area) / abs(Polygon(Point(0,0), Point(12,0), Point(8,8), Point(4,8)).area) * 64 == 36)(Line(Point(0,0), Point(8,8)).intersection(Line(Point(12,0), Point(4,8)))[0])"},
{"t": "open", "q": "Aylanada uzunligi $8$ ga teng $AB$ vatar markazdan $3$ masofada joylashgan, $O$ — markaz.",
 "pa": ("a) Aylana radiusini toping.", "$5$", "5"),
 "pb": ("b) $AOB$ uchburchak yuzini toping.", "$12$", "12"),
 "s": "a) $R = \\sqrt{4^2 + 3^2} = 5$. b) $S = \\dfrac12 \\cdot 8 \\cdot 3 = 12$.", "c": "sqrt(16 + 9) == 5 and R(1,2)*8*3 == 12"},
{"t": "open", "q": "Muntazam uchburchakli prizmaning asos tomoni $6$, balandligi $8$; prizmaga shar tashqi chizilgan.",
 "pa": ("a) Asosga tashqi chizilgan aylana radiusini toping.", "$2\\sqrt3$", "2*sqrt(3)"),
 "pb": ("b) Sharning radiusini toping.", "$2\\sqrt7$", "2*sqrt(7)"),
 "s": "a) $\\dfrac{6}{\\sqrt3} = 2\\sqrt3$. b) Shar markazi prizma o'qining o'rtasida: $R = \\sqrt{12 + 16} = 2\\sqrt7$.",
 "c": "Triangle(Point(0,0), Point(6,0), Point(3, 3*sqrt(3))).circumradius == 2*sqrt(3) and sqrt(12 + 16) == 2*sqrt(7)"},
{"t": "open", "q": "Yuzi $600\\ \\text{m}^2$ bo'lgan to'g'ri to'rtburchak shaklidagi maydon o'raladi va bir tomoniga parallel bo'lgan devor bilan ikki qismga bo'linadi. Jami devor uzunligi eng kichik bo'lishi kerak.",
 "pa": ("a) Devorlarning eng kichik umumiy uzunligini toping (m).", "$120$", "120"),
 "pb": ("b) Shu holda ichki devor uzunligini toping (m).", "$20$", "20"),
 "s": "Tomonlar $x$ va $y$, ichki devor $y$ ga parallel: $L = 2x + 3y$, $xy = 600$. $L = 2x + \\dfrac{1800}{x}$, $L' = 0 \\Rightarrow x = 30$, $y = 20$. a) $L = 120$. b) $20$ m.",
 "c": "[v for v in solve(diff(2*x + 1800/x, x), x) if v > 0] == [30] and (2*x + 1800/x).subs(x, 30) == 120 and R(600, 30) == 20"},
]}
