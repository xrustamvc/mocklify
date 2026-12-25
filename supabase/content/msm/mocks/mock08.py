# Imtihon darajasidagi 3-variant (original masalalar).
from figs import Fig, iso
import math

def f20():
    F = Fig(-0.8, 6.2, -4.8, 5.4, w=260)
    F.axes(ticks=[("x", 1, "1"), ("x", 3, "3"), ("y", -4, "−4")])
    F.curve(lambda t: (t - 3) ** 2 - 4, -0.3, 6.1)
    F.dot((3, -4), "", 0, 0); F.seg((3, 0), (3, -4), dash=True); F.seg((0, -4), (3, -4), dash=True); F.dot((1, 0), "", 0, 0)
    return F.svg()

def f24():
    h = 1 / math.tan(math.radians(10))
    A, B, C = (0, h), (-1.0, 0), (1.0, 0)
    dc = 2 * 2 * math.cos(math.radians(80)); ac = math.hypot(1, h)
    D = (C[0] + (A[0] - C[0]) * dc / ac, C[1] + (A[1] - C[1]) * dc / ac)
    F = Fig(-1.8, 1.8, -0.6, h + 0.5, w=190)
    F.poly([A, B, C]); F.seg(B, D)
    for p, s_, dx, dy in [(A, "A", -4, -8), (B, "B", -14, 12), (C, "C", 6, 12), (D, "D", 6, 0)]: F.dot(p, s_, dx, dy)
    return F.svg()

def f29():
    F = Fig(-2.3, 2.3, -0.6, 2.5, w=260)
    F.axes(ticks=[("x", -1, "−1"), ("x", 1, "1"), ("y", 2, "2")])
    F.region(lambda u: 2 - abs(u), lambda u: u * u, -1, 1)
    F.curve(lambda u: u * u, -1.5, 1.5); F.poly([(-2.2, -0.2), (0, 2), (2.2, -0.2)], close=False)
    return F.svg()

def f33():
    import math as m
    A, B = (0, 0, 0), (6, 0, 0); C = (0.6, 3 * m.sqrt(3), 0); O = ((0 + 6 + 0.6) / 3, m.sqrt(3), 0); S = (O[0], O[1], 1.6 * m.sqrt(13))
    Q = {k: iso(v, k=0.42) for k, v in dict(A=A, B=B, C=C, S=S, O=O).items()}
    F = Fig(-0.6, 7.2, -0.5, 6.9, w=250)
    F.seg(Q["A"], Q["B"]); F.seg(Q["B"], Q["C"], dash=True); F.seg(Q["A"], Q["C"], dash=True)
    F.seg(Q["S"], Q["A"]); F.seg(Q["S"], Q["B"]); F.seg(Q["S"], Q["C"], dash=True)
    F.seg(Q["S"], Q["O"], dash=True)
    for k, (dx, dy) in {"A": (-12, 12), "B": (6, 12), "C": (6, -2), "S": (-4, -8), "O": (6, 10)}.items(): F.dot(Q[k], k, dx, dy)
    return F.svg()

def f42():
    F = Fig(-0.6, 6.8, -0.6, 6.8, w=240)
    A, B, C, D = (0, 0), (6, 0), (6, 6), (0, 6); E, Fp = (3, 6), (6, 2)
    F.poly([A, B, C, D]); F.poly([A, E, Fp], fill=True)
    for p, s, dx, dy in [(A, "A", -12, 12), (B, "B", 4, 12), (C, "C", 4, -4), (D, "D", -14, -4), (E, "E", -4, -8), (Fp, "F", 6, 4)]: F.dot(p, s, dx, dy)
    return F.svg()

M = {"n": 8, "title": "3-variant", "sort": 3, "items": [
{"t": "mc", "q": "$2026^{2027}$ ni $7$ ga bo'lgandagi qoldiqni toping.", "o": ["$3$", "$6$", "$5$", "$2$"], "a": "C",
 "s": "$2026 = 7 \\cdot 289 + 3$, demak $3^{2027}$ ning qoldig'i. $3^6 \\equiv 1 \\pmod 7$, $2027 = 6 \\cdot 337 + 5$; $3^5 = 243 \\equiv 5$.", "c": "pow(2026, 2027, 7) == 5"},
{"t": "mc", "q": "$a = \\sqrt7 + \\sqrt3$, $b = \\sqrt6 + 2$, $c = 2\\sqrt5$ sonlarini taqqoslang.", "o": ["$a > b > c$", "$b > c > a$", "$c > a > b$", "$c > b > a$"], "a": "D",
 "s": "Kvadratlar: $a^2 = 10 + 2\\sqrt{21} = 10 + \\sqrt{84}$, $b^2 = 10 + 4\\sqrt6 = 10 + \\sqrt{96}$, $c^2 = 20 = 10 + \\sqrt{100}$. Demak $c > b > a$.", "c": "N(2*sqrt(5)) > N(sqrt(6) + 2) > N(sqrt(7) + sqrt(3))"},
{"t": "mc", "q": "$A$ nasos hovuzni $6$ soatda bo'shatadi, $A$ va $B$ birgalikda $4$ soatda bo'shatadi. Avval $2$ soat faqat $A$ ishladi, keyin $B$ ham qo'shildi. Hovuz jami necha soatda bo'shadi?", "o": ["$\\dfrac{14}{3}$", "$5$", "$4$", "$\\dfrac{13}{3}$"], "a": "A",
 "s": "$2$ soatda $\\dfrac13$ qism. Qolgan $\\dfrac23$ ni birgalikda $\\dfrac23 \\cdot 4 = \\dfrac83$ soatda. Jami $2 + \\dfrac83 = \\dfrac{14}3$.", "c": "2 + (1 - R(2,6))/R(1,4) == R(14,3)"},
{"t": "mc", "q": "Son $25\\%$ ga oshirildi. Hosil bo'lgan sonni necha foizga kamaytirsak, dastlabki son qaytadi?", "o": ["$25\\%$", "$20\\%$", "$15\\%$", "$30\\%$"], "a": "B",
 "s": "$1{,}25 \\cdot (1 - p) = 1$, $p = 0{,}2 = 20\\%$.", "c": "solve(R(125,100)*(1 - t) - 1, t) == [R(1,5)]"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{5^{100} + 5^{98}}{5^{99} - 5^{97}}$.", "o": ["$5$", "$\\dfrac{13}{12}$", "$\\dfrac{65}{12}$", "$\\dfrac{26}{5}$"], "a": "C",
 "s": "$\\dfrac{5^{98}(25 + 1)}{5^{97}(25 - 1)} = \\dfrac{5 \\cdot 26}{24} = \\dfrac{65}{12}$.", "c": "R(5**100 + 5**98, 5**99 - 5**97) == R(65,12)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{2 + \\sqrt3} \\cdot (\\sqrt6 - \\sqrt2)$.", "o": ["$1$", "$4$", "$\\sqrt3$", "$2$"], "a": "D",
 "s": "$\\sqrt{2 + \\sqrt3} = \\dfrac{\\sqrt6 + \\sqrt2}{2}$, ko'paytma $\\dfrac{6 - 2}{2} = 2$.", "c": "close(sqrt(2 + sqrt(3))*(sqrt(6) - sqrt(2)), 2)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{12 + \\sqrt{12 + \\sqrt{12 + \\dots}}}$ (cheksiz davom etadi).", "o": ["$4$", "$3$", "$2\\sqrt3$", "$12$"], "a": "A",
 "s": "Qiymat $t > 0$: $t = \\sqrt{12 + t}$, $t^2 - t - 12 = 0$, $t = 4$.", "c": "[v for v in solve(t**2 - t - 12, t) if v > 0] == [4]"},
{"t": "mc", "q": "Uchta son yig'indisi $15$ ga teng o'suvchi arifmetik progressiya tashkil qiladi. Agar ularga mos ravishda $1$, $1$ va $4$ qo'shilsa, geometrik progressiya hosil bo'ladi. Shu uchta sonning ko'paytmasini toping.", "o": ["$120$", "$80$", "$64$", "$70$"], "a": "B",
 "s": "Sonlar $5 - d$, $5$, $5 + d$. $(6 - d)(9 + d) = 36$, $d^2 + 3d - 18 = 0$, $d = 3$ (o'suvchi). Sonlar $2, 5, 8$; ko'paytma $80$.", "c": "[v for v in solve((6 - t)*(9 + t) - 36, t) if v > 0] == [3] and 2*5*8 == 80"},
{"t": "mc", "q": "Geometrik progressiyada $b_1 + b_3 + b_5 = 63$ va $b_2 + b_4 + b_6 = 126$. $S_6$ ni toping.", "o": ["$192$", "$381$", "$189$", "$93$"], "a": "C",
 "s": "Ikkinchi yig'indi birinchisining $q$ barobari: $q = 2$. $b_1(1 + 4 + 16) = 63$, $b_1 = 3$; $S_6 = 3 \\cdot 63 = 189$.", "c": "sum(3*2**i for i in range(0, 6, 2)) == 63 and sum(3*2**i for i in range(1, 6, 2)) == 126 and sum(3*2**i for i in range(6)) == 189"},
{"t": "mc", "q": "$x > 0$, $x \\ne 1$ bo'lsa, soddalashtiring: $\\dfrac{\\sqrt x + 1}{x\\sqrt x + x + \\sqrt x} : \\dfrac{1}{x^2 - \\sqrt x}$.", "o": ["$x + 1$", "$\\sqrt x - 1$", "$1$", "$x - 1$"], "a": "D",
 "s": "$x\\sqrt x + x + \\sqrt x = \\sqrt x(x + \\sqrt x + 1)$, $x^2 - \\sqrt x = \\sqrt x(\\sqrt x - 1)(x + \\sqrt x + 1)$. Natija $(\\sqrt x + 1)(\\sqrt x - 1) = x - 1$.", "c": "simplify(((y + 1)/(y**3 + y**2 + y)) / (1/(y**4 - y)) - (y**2 - 1)) == 0"},
{"t": "mc", "q": "$3x - 2y + z = 5$ va $x + y - z = 1$ bo'lsa, $4x - y$ ni toping.", "o": ["$6$", "$4$", "$5$", "aniqlab bo'lmaydi"], "a": "A",
 "s": "Tengliklarni qo'shsak: $4x - y = 6$.", "c": "all((lambda s: simplify(4*s[x] - s[y]) == 6)(solve([3*x - 2*y + z - 5, x + y - z - 1], [x, y])) for _ in [0])"},
{"t": "mc", "q": "Hisoblang: $\\operatorname{tg} 15^\\circ + \\operatorname{ctg} 15^\\circ$.", "o": ["$2\\sqrt3$", "$4$", "$2$", "$4\\sqrt3$"], "a": "B",
 "s": "$\\operatorname{tg}\\alpha + \\operatorname{ctg}\\alpha = \\dfrac{2}{\\sin 2\\alpha} = \\dfrac{2}{\\sin 30^\\circ} = 4$.", "c": "close(tan(15*deg) + cot(15*deg), 4)"},
{"t": "mc", "q": "$2\\sin^2 x + \\sin 2x = 2$ tenglama $[0; 3\\pi]$ oraliqda nechta yechimga ega?", "o": ["$4$", "$5$", "$6$", "$7$"], "a": "C",
 "s": "$2\\sin x\\cos x - 2\\cos^2 x = 0$, $\\cos x(\\sin x - \\cos x) = 0$. $\\cos x = 0$: $\\dfrac\\pi2, \\dfrac{3\\pi}2, \\dfrac{5\\pi}2$; $\\operatorname{tg} x = 1$: $\\dfrac\\pi4, \\dfrac{5\\pi}4, \\dfrac{9\\pi}4$. Jami $6$.",
 "c": "len(roots_in(2*sin(x)**2 + sin(2*x) - 2, 0, 3*pi)) == 6"},
{"t": "mc", "q": "$4^x + 6^x = 2 \\cdot 9^x$ tenglamani yeching.", "o": ["$1$", "$-1$", "$2$", "$0$"], "a": "D",
 "s": "$9^x$ ga bo'lamiz, $t = \\left(\\dfrac23\\right)^x > 0$: $t^2 + t - 2 = 0$, $t = 1$, $x = 0$.", "c": "roots_in(4**x + 6**x - 2*9**x, -10, 10) == [0.0] or (len(roots_in(4**x + 6**x - 2*9**x, -10, 10)) == 1 and abs(roots_in(4**x + 6**x - 2*9**x, -10, 10)[0]) < 1e-9)"},
{"t": "mc", "q": "$\\log_2 x + \\log_4 x + \\log_{16} x = 7$ tenglamani yeching.", "o": ["$16$", "$8$", "$4$", "$256$"], "a": "A",
 "s": "$\\left(1 + \\dfrac12 + \\dfrac14\\right)\\log_2 x = 7$, $\\log_2 x = 4$, $x = 16$.", "c": "close(log(16,2) + log(16,4) + log(16,16), 7)"},
{"t": "mc", "q": "$x^3 - 7x + 6 = 0$ tenglama ildizlari kvadratlarining yig'indisini toping.", "o": ["$0$", "$14$", "$7$", "$49$"], "a": "B",
 "s": "Viyet: $\\sum x_i = 0$, $\\sum x_ix_j = -7$. $\\sum x_i^2 = 0 - 2(-7) = 14$ (ildizlar $1, 2, -3$).", "c": "sum(r**2 for r in solve(x**3 - 7*x + 6, x)) == 14"},
{"t": "mc", "q": "$\\dfrac{(x^2 - 1)(x - 4)}{x + 2} \\le 0$ tengsizlikning butun yechimlari nechta?", "o": ["$4$", "$6$", "$5$", "$3$"], "a": "C",
 "s": "Oraliqlar usuli: $(-2; -1] \\cup [1; 4]$. Butun yechimlar $-1, 1, 2, 3, 4$ — $5$ ta.", "c": "len(ints_in(ineq((x**2 - 1)*(x - 4)/(x + 2) <= 0), -100, 100)) == 5"},
{"t": "mc", "q": "$\\sqrt{x + 5 - 4\\sqrt{x + 1}} + \\sqrt{x + 10 - 6\\sqrt{x + 1}} = 1$ tenglama nechta butun yechimga ega?", "o": ["$2$", "$5$", "cheksiz ko'p", "$6$"], "a": "D",
 "s": "$t = \\sqrt{x + 1}$: $\\sqrt{(t - 2)^2} + \\sqrt{(t - 3)^2} = |t - 2| + |t - 3| = 1$, bu $2 \\le t \\le 3$ da bajariladi: $3 \\le x \\le 8$ — $6$ ta butun yechim.",
 "c": "len([m for m in range(-1, 100) if close(sqrt(m + 5 - 4*sqrt(m + 1)) + sqrt(m + 10 - 6*sqrt(m + 1)), 1)]) == 6"},
{"t": "mc", "q": "$\\log_{0{,}5}(x^2 - 3x) \\ge -2$ tengsizlikning butun yechimlari nechta?", "o": ["$2$", "$4$", "$3$", "$1$"], "a": "A",
 "s": "$0 < x^2 - 3x \\le 4$. $x^2 - 3x > 0$: $x < 0$ yoki $x > 3$; $x^2 - 3x - 4 \\le 0$: $-1 \\le x \\le 4$. Yechim $[-1; 0) \\cup (3; 4]$; butun yechimlar $-1$ va $4$.",
 "c": "len([m for m in range(-50, 51) if m*m - 3*m > 0 and math.log(m*m - 3*m, 0.5) >= -2 - 1e-12]) == 2"},
{"t": "mc", "q": "Rasmda $y = x^2 + bx + c$ parabola tasvirlangan: uchi $(3; -4)$, parabola $(1; 0)$ nuqtadan o'tadi. $b + c$ ni toping.", "fig": f20(), "o": ["$1$", "$-1$", "$11$", "$-11$"], "a": "B",
 "s": "$y = (x - 3)^2 - 4 = x^2 - 6x + 5$ ($(1; 0)$ dan o'tadi). $b + c = -6 + 5 = -1$.", "c": "expand((x - 3)**2 - 4) == x**2 - 6*x + 5 and (x**2 - 6*x + 5).subs(x, 1) == 0"},
{"t": "mc", "q": "$x^3 - 3x^2 - 9x + a = 0$ tenglama aynan ikkita turli haqiqiy ildizga ega bo'ladigan $a$ ning barcha qiymatlari yig'indisini toping.", "o": ["$32$", "$-22$", "$22$", "$27$"], "a": "C",
 "s": "Ikki ildiz — grafik $Ox$ ga ekstremum nuqtasida urinadi. $f'(x) = 3(x - 3)(x + 1)$; $f(-1) = 5 + a = 0$ yoki $f(3) = -27 + a = 0$: $a = -5$ yoki $27$. Yig'indi $22$.",
 "c": "sum(v for v in range(-60, 61) if len(roots_in(x**3 - 3*x**2 - 9*x + v, -10, 10)) == 2) == 22"},
{"t": "mc", "q": "$x^2 + xy + y^2 = 7$ egri chiziqning $(1; 2)$ nuqtasida $\\dfrac{dy}{dx}$ ni toping.", "o": ["$\\dfrac45$", "$-\\dfrac54$", "$-1$", "$-\\dfrac45$"], "a": "D",
 "s": "Differensiallaymiz: $2x + y + xy' + 2yy' = 0$. $(1; 2)$ da $4 + 5y' = 0$, $y' = -\\dfrac45$.", "c": "simplify(sp.idiff(x**2 + x*y + y**2 - 7, y, x).subs({x: 1, y: 2})) == R(-4,5)"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\int_0^{\\pi/2} \\sin^3 x\\,dx$.", "o": ["$\\dfrac23$", "$\\dfrac13$", "$\\dfrac34$", "$\\dfrac\\pi4$"], "a": "A",
 "s": "$\\sin^3 x = \\sin x(1 - \\cos^2 x)$, $t = \\cos x$: $\\displaystyle\\int_0^1 (1 - t^2)\\,dt = \\dfrac23$.", "c": "integrate(sin(x)**3, (x, 0, pi/2)) == R(2,3)"},
{"t": "mc", "q": "$ABC$ teng yonli uchburchakda $AB = AC$, $\\angle A = 20^\\circ$. $AC$ tomonda $D$ nuqta shunday olinganki, $BD = BC$. $\\angle ABD$ ni toping.", "fig": f24(), "o": ["$70^\\circ$", "$60^\\circ$", "$50^\\circ$", "$40^\\circ$"], "a": "B",
 "s": "$\\angle B = \\angle C = 80^\\circ$. $\\triangle BDC$ teng yonli: $\\angle BDC = \\angle C = 80^\\circ$, $\\angle DBC = 20^\\circ$. $\\angle ABD = 80^\\circ - 20^\\circ = 60^\\circ$.", "c": "80 - (180 - 2*80) == 60"},
{"t": "mc", "q": "Tomonlari $5$, $6$ va $7$ bo'lgan uchburchakning eng kichik burchagi kosinusini toping.", "o": ["$\\dfrac15$", "$\\dfrac{19}{35}$", "$\\dfrac57$", "$\\dfrac27$"], "a": "C",
 "s": "Eng kichik burchak $5$ ga qarshi: $\\cos = \\dfrac{36 + 49 - 25}{2 \\cdot 6 \\cdot 7} = \\dfrac{60}{84} = \\dfrac57$.", "c": "R(36 + 49 - 25, 84) == R(5,7)"},
{"t": "mc", "q": "$ABC$ uchburchakda $K \\in AB$, $AK : KB = 1 : 2$, $M \\in BC$, $BM : MC = 3 : 1$. $AM$ va $CK$ kesmalar $O$ nuqtada kesishadi. $AO : OM$ ni toping.", "o": ["$3 : 1$", "$3 : 2$", "$4 : 3$", "$2 : 1$"], "a": "D",
 "s": "Massalar usuli: $A$ ga $2$, $B$ ga $1$ ($AK : KB = 1 : 2$), $C$ ga $3$ ($BM : MC = 3 : 1$). $M$ massasi $4$; $AO : OM = 4 : 2 = 2 : 1$.",
 "c": "(lambda O: O.distance(Point(0,0)) / O.distance(Point(R(9,4)*0 + 3 + R(3,4)*(1 - 3), R(3,4)*4)) == 2)(Line(Point(0,0), Point(3 + R(3,4)*(1 - 3), R(3,4)*4)).intersection(Line(Point(1,4), Point(1,0)))[0]) if False else (lambda A, B, C: (lambda K, Mm: (lambda O: O.distance(A)/O.distance(Mm) == 2)(Line(A, Mm).intersection(Line(C, K))[0]))(A + (B - A)*R(1,3), B + (C - B)*R(3,4)))(Point(0,0), Point(6,0), Point(1,5))"},
{"t": "mc", "q": "Rombning tomoni $10$, o'tkir burchagi $60^\\circ$. Rombga ichki chizilgan aylana radiusini toping.", "o": ["$\\dfrac{5\\sqrt3}{2}$", "$5\\sqrt3$", "$5$", "$\\dfrac{10\\sqrt3}{3}$"], "a": "A",
 "s": "Balandlik $h = 10\\sin 60^\\circ = 5\\sqrt3$, $r = \\dfrac h2 = \\dfrac{5\\sqrt3}2$.", "c": "close(10*sin(60*deg)/2, 5*sqrt(3)/2)"},
{"t": "mc", "q": "Radiusi $6$ bo'lgan aylanaga tashqi nuqtadan o'tkazilgan ikki urinma orasidagi burchak $60^\\circ$. Urinma kesma uzunligini toping.", "o": ["$12$", "$6\\sqrt3$", "$6$", "$3\\sqrt3$"], "a": "B",
 "s": "Markaz va nuqta orasidagi masofa $\\dfrac{6}{\\sin 30^\\circ} = 12$; urinma $\\sqrt{144 - 36} = 6\\sqrt3$.", "c": "sqrt((6/sin(30*deg))**2 - 36) == 6*sqrt(3)"},
{"t": "mc", "q": "Koordinatalar tekisligida $y \\ge x^2$ va $y \\le 2 - |x|$ shartlar bilan berilgan soha yuzini toping.", "fig": f29(), "o": ["$\\dfrac53$", "$\\dfrac83$", "$\\dfrac73$", "$2$"], "a": "C",
 "s": "$x^2 = 2 - |x|$ dan $|x| = 1$. $S = 2\\displaystyle\\int_0^1 (2 - x - x^2)\\,dx = 2 \\cdot \\dfrac76 = \\dfrac73$.", "c": "2*integrate(2 - x - x**2, (x, 0, 1)) == R(7,3)"},
{"t": "mc", "q": "Tekislikdan $6$ masofadagi $A$ nuqtadan tekislikka $AB$ va $AC$ og'malar o'tkazilgan; ular tekislik bilan mos ravishda $30^\\circ$ va $45^\\circ$ li burchak hosil qiladi, proyeksiyalari orasidagi burchak $90^\\circ$. $BC$ ni toping.", "o": ["$6\\sqrt3$", "$6\\sqrt2$", "$18$", "$12$"], "a": "D",
 "s": "Proyeksiyalar: $6\\operatorname{ctg}30^\\circ = 6\\sqrt3$ va $6\\operatorname{ctg}45^\\circ = 6$. $BC = \\sqrt{108 + 36} = 12$.", "c": "sqrt((6*cot(30*deg))**2 + (6*cot(45*deg))**2) == 12"},
{"t": "mc", "q": "$|A| = 10$, $|B| = 15$, $|C| = 20$, $|A \\cap B| = 3$, $|A \\cap C| = 4$, $|B \\cap C| = 5$, $|A \\cap B \\cap C| = 2$. $|A \\cup B \\cup C|$ ni toping.", "o": ["$35$", "$33$", "$45$", "$37$"], "a": "A",
 "s": "Kiritish-chiqarish formulasi: $10 + 15 + 20 - 3 - 4 - 5 + 2 = 35$.", "c": "10 + 15 + 20 - 3 - 4 - 5 + 2 == 35"},
{"t": "mc", "q": "$5$ kishini bir qatorga necha xil usulda o'tqazish mumkin, agar ulardan ikkitasi ($A$ va $B$) yonma-yon o'tirmasligi kerak bo'lsa?", "o": ["$48$", "$72$", "$96$", "$60$"], "a": "B",
 "s": "Jami $5! = 120$; $A$ va $B$ yonma-yon: $2 \\cdot 4! = 48$. $120 - 48 = 72$.", "c": "len([p for p in it.permutations(range(5)) if abs(p.index(0) - p.index(1)) != 1]) == 72"},
{"t": "match", "stem": "Topshiriqlar (33–35) va javob variantlarini (A–F) o'zaro moslashtiring. $SABC$ muntazam uchburchakli piramida asosining tomoni $6$, yon qirrasi $5$; $O$ — asos markazi.", "fig": f33(),
 "o": ["$4$", "$\\sqrt{13}$", "$\\dfrac{\\sqrt{39}}{3}$", "$3\\sqrt3$", "$\\sqrt3$", "$\\dfrac{5\\sqrt3}{3}$"],
 "qs": [
  {"q": "Piramida balandligi $SO$ ni toping.", "a": "B", "s": "$OA = \\dfrac{6}{\\sqrt3} = 2\\sqrt3$; $SO = \\sqrt{25 - 12} = \\sqrt{13}$.", "c": "sqrt(25 - (6/sqrt(3))**2) == sqrt(13)"},
  {"q": "Piramida apofemasini toping.", "a": "A", "s": "Yon yoq teng yonli, asosi $6$: apofema $\\sqrt{25 - 9} = 4$.", "c": "sqrt(25 - 9) == 4"},
  {"q": "Asosdagi ikki yoqli burchak tangensini toping.", "a": "C", "s": "Asosga ichki aylana radiusi $\\sqrt3$; $\\operatorname{tg}\\varphi = \\dfrac{\\sqrt{13}}{\\sqrt3} = \\dfrac{\\sqrt{39}}3$.", "c": "simplify(sqrt(13)/Triangle(Point(0,0), Point(6,0), Point(3, 3*sqrt(3))).inradius - sqrt(39)/3) == 0"},
 ]},
{"t": "open", "q": "$|x^2 - 4x| = a$ tenglama berilgan.",
 "pa": ("a) $a = 3$ bo'lganda tenglama nechta ildizga ega?", "$4$", "4"),
 "pb": ("b) Tenglama aynan $3$ ta ildizga ega bo'ladigan $a$ ni toping.", "$4$", "4"),
 "s": "a) $x^2 - 4x = 3$ ($2 \\pm \\sqrt7$) yoki $x^2 - 4x = -3$ ($1; 3$) — $4$ ta. b) $y = |x^2 - 4x|$ grafigi $x = 2$ da mahalliy maksimum $4$ ga ega; $a = 4$ da $x = 2$ va $x^2 - 4x = 4$ ning ikki ildizi — $3$ ta.",
 "c": "len(solve(Abs(x**2 - 4*x) - 3, x)) == 4 and [v for v in range(1, 20) if len(solve(Abs(x**2 - 4*x) - v, x)) == 3] == [4]"},
{"t": "open", "q": "$\\sin 2x + \\sqrt3\\cos 2x = 1$ tenglama berilgan.",
 "pa": ("a) Tenglamaning $[0; 2\\pi]$ oraliqdagi ildizlari nechta?", "$4$", "4"),
 "pb": ("b) Tenglamaning eng kichik musbat ildizini toping.", "$\\dfrac{\\pi}{4}$", "pi/4"),
 "s": "$2\\sin\\left(2x + \\dfrac\\pi3\\right) = 1$: $x = -\\dfrac{\\pi}{12} + \\pi k$ yoki $x = \\dfrac\\pi4 + \\pi k$. $[0; 2\\pi]$ da: $\\dfrac\\pi4, \\dfrac{11\\pi}{12}, \\dfrac{5\\pi}4, \\dfrac{23\\pi}{12}$. a) $4$. b) $\\dfrac\\pi4$.",
 "c": "len(roots_in(sin(2*x) + sqrt(3)*cos(2*x) - 1, 0, 2*pi)) == 4 and close(min(r for r in roots_in(sin(2*x) + sqrt(3)*cos(2*x) - 1, 0, 2*pi) if r > 1e-9), pi/4)"},
{"t": "open", "q": "$f(x) = 2^x - 2^{-x}$ funksiya berilgan.",
 "pa": ("a) $f^{-1}\\left(\\dfrac32\\right)$ ni toping.", "$1$", "1"),
 "pb": ("b) $f(2)$ ni toping.", "$\\dfrac{15}{4}$", "R(15,4)"),
 "s": "a) $t - \\dfrac1t = \\dfrac32$, $2t^2 - 3t - 2 = 0$, $t = 2$, $x = 1$. b) $4 - \\dfrac14 = \\dfrac{15}4$.",
 "c": "R(2) - R(1,2) == R(3,2) and R(2)**2 - R(2)**-2 == R(15,4)"},
{"t": "open", "q": "$f(x) = x e^{-x}$ funksiya berilgan.",
 "pa": ("a) Funksiyaning maksimum nuqtasini toping.", "$1$", "1"),
 "pb": ("b) Funksiyaning eng katta qiymatini toping.", "$\\dfrac{1}{e}$", "exp(-1)"),
 "s": "$f'(x) = e^{-x}(1 - x)$: $x = 1$ da ishora $+ \\to -$. a) $1$. b) $f(1) = \\dfrac1e$.",
 "c": "solve(diff(x*exp(-x), x), x) == [1] and diff(x*exp(-x), x, 2).subs(x, 1) < 0"},
{"t": "open", "q": "$y = \\dfrac1x$ giperbola, $y = x$ to'g'ri chiziq va $x = 3$ chiziq bilan chegaralangan soha berilgan ($x \\ge 1$).",
 "pa": ("a) Soha yuzini toping.", "$4 - \\ln 3$", "4 - log(3)"),
 "pb": ("b) $y = \\dfrac1x$, $y = 0$, $x = 1$, $x = 3$ bilan chegaralangan sohani $Ox$ atrofida aylantirishdan hosil bo'lgan jism hajmini toping.", "$\\dfrac{2\\pi}{3}$", "2*pi/3"),
 "s": "a) $\\displaystyle\\int_1^3 \\left(x - \\dfrac1x\\right)dx = 4 - \\ln 3$. b) $\\pi\\displaystyle\\int_1^3 \\dfrac{dx}{x^2} = \\pi\\left(1 - \\dfrac13\\right) = \\dfrac{2\\pi}3$.",
 "c": "simplify(integrate(x - 1/x, (x, 1, 3)) - (4 - log(3))) == 0 and pi*integrate(1/x**2, (x, 1, 3)) == 2*pi/3"},
{"t": "open", "q": "$ABC$ uchburchakda $AB = 7$, $AC = 5$, $BC = 8$, $AD$ — bissektrisa ($D \\in BC$).",
 "pa": ("a) $BD$ ni toping.", "$\\dfrac{14}{3}$", "R(14,3)"),
 "pb": ("b) Bissektrisa $AD$ uzunligini toping.", "$\\dfrac{5\\sqrt7}{3}$", "5*sqrt(7)/3"),
 "s": "a) $\\dfrac{BD}{DC} = \\dfrac75$, $BD = \\dfrac{7}{12} \\cdot 8 = \\dfrac{14}3$. b) $AD^2 = AB \\cdot AC - BD \\cdot DC = 35 - \\dfrac{14}3 \\cdot \\dfrac{10}3 = \\dfrac{175}9$, $AD = \\dfrac{5\\sqrt7}3$.",
 "c": "(lambda A: (lambda D: Point(0,0).distance(D) == R(14,3) and simplify(A.distance(D) - 5*sqrt(7)/3) == 0)(Point(R(14,3), 0)) and A.distance(Point(0,0)) == 7 and simplify(A.distance(Point(8,0)) - 5) == 0)(Point(R(11,2), 5*sqrt(3)/2))"},
{"t": "open", "q": "Rasmda tomoni $6$ ga teng $ABCD$ kvadrat tasvirlangan: $E$ — $CD$ tomon o'rtasi, $F$ nuqta $BC$ tomonda, $BF = 2$.", "fig": f42(),
 "pa": ("a) $AEF$ uchburchak yuzini toping.", "$15$", "15"),
 "pb": ("b) $EF$ kesma uzunligini toping.", "$5$", "5"),
 "s": "a) $36 - \\dfrac12 \\cdot 6 \\cdot 2 - \\dfrac12 \\cdot 3 \\cdot 4 - \\dfrac12 \\cdot 3 \\cdot 6 = 36 - 6 - 6 - 9 = 15$. b) $EF = \\sqrt{3^2 + 4^2} = 5$.",
 "c": "abs(Triangle(Point(0,0), Point(3,6), Point(6,2)).area) == 15 and Point(3,6).distance(Point(6,2)) == 5"},
{"t": "open", "q": "Tomonlari $AB = 13$, $BC = 14$, $CA = 15$ bo'lgan uchburchakka aylana ichki chizilgan, $I$ — uning markazi.",
 "pa": ("a) Ichki aylana radiusini toping.", "$4$", "4"),
 "pb": ("b) $BI$ masofani toping.", "$2\\sqrt{13}$", "2*sqrt(13)"),
 "s": "a) $S = 84$, $p = 21$, $r = 4$. b) $B$ dan urinish nuqtalarigacha masofa $p - AC = 6$; $BI = \\sqrt{6^2 + 4^2} = 2\\sqrt{13}$.",
 "c": "(lambda T: T.inradius == 4 and T.incenter.distance(Point(0,0)) == 2*sqrt(13))(Triangle(Point(0,0), Point(14,0), Point(5,12)))"},
{"t": "open", "q": "Radiusi $5$ bo'lgan sharga balandligi $6$ ga teng silindr ichki chizilgan.",
 "pa": ("a) Silindr asosining radiusini toping.", "$4$", "4"),
 "pb": ("b) Silindr hajmini toping.", "$96\\pi$", "96*pi"),
 "s": "a) $r = \\sqrt{25 - 9} = 4$. b) $V = \\pi \\cdot 16 \\cdot 6 = 96\\pi$.", "c": "sqrt(25 - 9) == 4 and pi*16*6 == 96*pi"},
{"t": "open", "q": "$y = \\sqrt x$ funksiya grafigida $(2; 0)$ nuqtaga eng yaqin nuqta izlanmoqda.",
 "pa": ("a) Eng yaqin nuqtaning abssissasini toping.", "$\\dfrac32$", "R(3,2)"),
 "pb": ("b) Eng qisqa masofani toping.", "$\\dfrac{\\sqrt7}{2}$", "sqrt(7)/2"),
 "s": "$d^2 = (x - 2)^2 + x$, $(d^2)' = 2(x - 2) + 1 = 0$, $x = \\dfrac32$. a) $\\dfrac32$. b) $d^2 = \\dfrac14 + \\dfrac32 = \\dfrac74$, $d = \\dfrac{\\sqrt7}2$.",
 "c": "solve(diff((x - 2)**2 + x, x), x) == [R(3,2)] and sqrt(((x - 2)**2 + x).subs(x, R(3,2))) == sqrt(7)/2"},
]}
