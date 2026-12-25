# Imtihon darajasidagi 5-variant (original masalalar).
from figs import Fig, iso
import math

def f20():
    F = Fig(-1.9, 3.9, -1.4, 4.8, w=250)
    F.axes(ticks=[("x", -1, "−1"), ("x", 1, "1"), ("x", 3, "3"), ("y", 3, "3"), ("y", 4, "4")])
    F.curve(lambda t: -(t - 1) ** 2 + 4, -1.6, 3.6)
    F.dot((1, 4), "", 0, 0); F.seg((1, 0), (1, 4), dash=True); F.dot((0, 3), "", 0, 0)
    return F.svg()

def f29():
    F = Fig(-2.8, 4.8, -0.7, 3.8, w=280)
    F.axes(ticks=[("x", -2, "−2"), ("x", 1, "1"), ("x", 4, "4"), ("y", 3, "3")])
    F.region(lambda t: 3, lambda t: abs(t - 1), -2, 4)
    F.curve(lambda t: abs(t - 1), -2.6, 4.6); F.seg((-2.6, 3), (4.6, 3))
    return F.svg()

def f33():
    import math as m
    A, B, C = (0, 0, 0), (6, 0, 0), (3, 3 * m.sqrt(3), 0)
    P = dict(A=A, B=B, C=C, A1=(0, 0, 8), B1=(6, 0, 8), C1=(3, 3 * m.sqrt(3), 8))
    Q = {k: iso(v, k=0.4) for k, v in P.items()}
    F = Fig(-0.6, 8.6, -0.5, 9.6, w=220)
    F.seg(Q["A"], Q["B"]); F.seg(Q["B"], Q["C"]); F.seg(Q["A"], Q["C"], dash=True)
    F.poly([Q["A1"], Q["B1"], Q["C1"]])
    for v in "ABC": F.seg(Q[v], Q[v + "1"])
    for k, (dx, dy) in {"A": (-12, 12), "B": (6, 12), "C": (6, 2), "A1": (-18, 0), "B1": (6, 4), "C1": (6, -4)}.items():
        F.dot(Q[k], k[0] + ("<tspan font-size='10' dy='3'>1</tspan>" if len(k) > 1 else ""), dx, dy)
    return F.svg()

def f40():
    F = Fig(-1.8, 1.8, -0.5, 2.5, w=240)
    F.axes(ticks=[("x", -1, "−1"), ("x", 1, "1"), ("y", 2, "2")])
    F.region(lambda t: 2 - t * t, lambda t: t * t, -1, 1)
    F.curve(lambda t: t * t, -1.5, 1.5); F.curve(lambda t: 2 - t * t, -1.6, 1.6)
    return F.svg()

M = {"n": 10, "title": "5-variant", "sort": 5, "items": [
{"t": "mc", "q": "$125!$ soni nechta nol bilan tugaydi?", "o": ["$25$", "$30$", "$31$", "$32$"], "a": "C",
 "s": "$5$ ning darajasi: $\\left[\\dfrac{125}{5}\\right] + \\left[\\dfrac{125}{25}\\right] + \\left[\\dfrac{125}{125}\\right] = 25 + 5 + 1 = 31$; ikkilar yetarli.", "c": "sp.multiplicity(10, factorial(125)) == 31"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\sum_{k=1}^{99} \\dfrac{1}{k\\sqrt{k + 1} + (k + 1)\\sqrt k}$.", "o": ["$\\dfrac{9}{10}$", "$\\dfrac{99}{100}$", "$\\dfrac{1}{10}$", "$1$"], "a": "A",
 "s": "$\\dfrac{1}{\\sqrt k\\sqrt{k + 1}(\\sqrt k + \\sqrt{k + 1})} = \\dfrac{\\sqrt{k + 1} - \\sqrt k}{\\sqrt k\\sqrt{k + 1}} = \\dfrac{1}{\\sqrt k} - \\dfrac{1}{\\sqrt{k + 1}}$. Yig'indi $1 - \\dfrac1{10} = \\dfrac9{10}$.",
 "c": "close(sum(1/(i*sqrt(i + 1) + (i + 1)*sqrt(i)) for i in range(1, 100)), R(9,10))"},
{"t": "mc", "q": "Ikki brigada birgalikda ishni $8$ kunda bajaradi. Birinchi brigada yolg'iz o'zi ishni ikkinchisidan $12$ kun tezroq bajaradi. Birinchi brigada ishni necha kunda bajaradi?", "o": ["$24$", "$12$", "$16$", "$10$"], "a": "B",
 "s": "$\\dfrac1x + \\dfrac1{x + 12} = \\dfrac18$, $x^2 - 4x - 96 = 0$, $x = 12$.", "c": "[v for v in solve(1/t + 1/(t + 12) - R(1,8), t) if v > 0] == [12]"},
{"t": "mc", "q": "Tovar narxi avval $20\\%$ ga arzonlashtirildi, so'ng yangi narx $25\\%$ ga oshirildi. Natijada narx qanday o'zgardi?", "o": ["$5\\%$ ga oshdi", "$5\\%$ ga kamaydi", "o'zgarmadi", "$4\\%$ ga kamaydi"], "a": "C",
 "s": "$0{,}8 \\cdot 1{,}25 = 1$ — narx o'zgarmadi.", "c": "R(8,10)*R(125,100) == 1"},
{"t": "mc", "q": "Hisoblang: $\\dfrac{2^{2025} \\cdot 3^{2026} - 6^{2025}}{6^{2025}}$.", "o": ["$3$", "$6$", "$1$", "$2$"], "a": "D",
 "s": "$2^{2025} 3^{2026} = 3 \\cdot 6^{2025}$, natija $3 - 1 = 2$.", "c": "R(2**2025*3**2026 - 6**2025, 6**2025) == 2"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{6 + 2\\sqrt2 + 2\\sqrt3 + 2\\sqrt6}$.", "o": ["$1 + \\sqrt2 + \\sqrt3$", "$\\sqrt2 + \\sqrt3 + \\sqrt6$", "$2 + \\sqrt6$", "$1 + \\sqrt6$"], "a": "A",
 "s": "$(1 + \\sqrt2 + \\sqrt3)^2 = 6 + 2\\sqrt2 + 2\\sqrt3 + 2\\sqrt6$.", "c": "expand((1 + sqrt(2) + sqrt(3))**2) == 6 + 2*sqrt(2) + 2*sqrt(3) + 2*sqrt(6)"},
{"t": "mc", "q": "Hisoblang: $\\sqrt[3]{26 + 15\\sqrt3} - \\sqrt3$.", "o": ["$1$", "$2$", "$\\sqrt3$", "$3$"], "a": "B",
 "s": "$(2 + \\sqrt3)^3 = 8 + 12\\sqrt3 + 18 + 3\\sqrt3 = 26 + 15\\sqrt3$, natija $2$.", "c": "expand((2 + sqrt(3))**3) == 26 + 15*sqrt(3) and close((26 + 15*sqrt(3))**R(1,3) - sqrt(3), 2)"},
{"t": "mc", "q": "$\\lg 2$, $\\lg(2^x - 1)$, $\\lg(2^x + 3)$ sonlari shu tartibda arifmetik progressiya tashkil qiladi. $x$ ni toping.", "o": ["$2$", "$\\log_2 3$", "$\\log_2 5$", "$3$"], "a": "C",
 "s": "$(2^x - 1)^2 = 2(2^x + 3)$, $t = 2^x$: $t^2 - 4t - 5 = 0$, $t = 5$ ($t > 1$). $x = \\log_2 5$.",
 "c": "[v for v in solve((t - 1)**2 - 2*(t + 3), t) if v > 1] == [5]"},
{"t": "mc", "q": "Geometrik progressiyaning dastlabki uchta hadi yig'indisi $26$, ko'paytmasi $216$. Progressiyaning to'rtinchi hadi eng ko'pi bilan nechaga teng bo'lishi mumkin?", "o": ["$162$", "$18$", "$\\dfrac23$", "$54$"], "a": "D",
 "s": "$b_2^3 = 216$, $b_2 = 6$; $b_1 + b_3 = 20$, $b_1 b_3 = 36$: $\\{2; 18\\}$. $q = 3$ da $b_4 = 54$, $q = \\dfrac13$ da $b_4 = \\dfrac23$. Eng kattasi $54$.",
 "c": "2 + 6 + 18 == 26 and 2*6*18 == 216 and max(2*3**3, 18*R(1,3)**3) == 54"},
{"t": "mc", "q": "$a, b, c$ noldan farqli va $\\dfrac1a + \\dfrac1b + \\dfrac1c = 0$, $a + b + c \\ne 0$. $\\dfrac{a^2 + b^2 + c^2}{(a + b + c)^2}$ ni toping.", "o": ["$1$", "$2$", "$\\dfrac12$", "$3$"], "a": "A",
 "s": "Shartdan $ab + bc + ca = 0$, shuning uchun $(a + b + c)^2 = a^2 + b^2 + c^2$; nisbat $1$.",
 "c": "(lambda c_: simplify((a**2 + b**2 + c_**2)/(a + b + c_)**2) == 1 and simplify(1/a + 1/b + 1/c_) == 0)(-a*b/(a + b))"},
{"t": "mc", "q": "$x + \\dfrac1x = \\sqrt5$ bo'lsa, $x^6 + \\dfrac1{x^6}$ ni toping.", "o": ["$20$", "$18$", "$16$", "$22$"], "a": "B",
 "s": "$x^3 + \\dfrac1{x^3} = (\\sqrt5)^3 - 3\\sqrt5 = 2\\sqrt5$; $x^6 + \\dfrac1{x^6} = 20 - 2 = 18$.", "c": "all(close(r**6 + r**-6, 18) for r in solve(x + 1/x - sqrt(5), x))"},
{"t": "mc", "q": "Soddalashtiring: $\\dfrac{\\sin\\alpha + \\sin 3\\alpha}{\\cos\\alpha + \\cos 3\\alpha}$.", "o": ["$\\operatorname{tg}\\alpha$", "$\\operatorname{ctg} 2\\alpha$", "$\\operatorname{tg} 2\\alpha$", "$2\\operatorname{tg}\\alpha$"], "a": "C",
 "s": "$\\dfrac{2\\sin 2\\alpha\\cos\\alpha}{2\\cos 2\\alpha\\cos\\alpha} = \\operatorname{tg} 2\\alpha$.", "c": "all(close(((sin(v) + sin(3*v))/(cos(v) + cos(3*v))), tan(2*v)) for v in [R(1,7), R(2,5), R(3,10)])"},
{"t": "mc", "q": "$\\cos x \\cos 2x = \\cos 3x$ tenglama $\\left[-\\pi; \\dfrac{5\\pi}{2}\\right]$ oraliqda nechta ildizga ega?", "o": ["$6$", "$7$", "$9$", "$8$"], "a": "D",
 "s": "$\\cos 3x = \\cos 2x\\cos x - \\sin 2x\\sin x$, tenglama $\\sin 2x\\sin x = 0$ ga keladi, bu $\\sin 2x = 0$ ga teng kuchli: $x = \\dfrac{\\pi k}{2}$, $k = -2, \\dots, 5$ — $8$ ta.",
 "c": "simplify(sp.expand_trig(cos(x)*cos(2*x) - cos(3*x) - sin(2*x)*sin(x))) == 0 and len(roots_in(sin(2*x), -pi, 5*pi/2)) == 8"},
{"t": "mc", "q": "$4^x - 3 \\cdot 2^{x + 1} + 8 = 0$ tenglama ildizlari ko'paytmasini toping.", "o": ["$2$", "$3$", "$8$", "$1$"], "a": "A",
 "s": "$t = 2^x$: $t^2 - 6t + 8 = 0$, $t = 2$ yoki $4$; $x = 1$ yoki $2$. Ko'paytma $2$.", "c": "sorted(solve(t**2 - 6*t + 8, t)) == [2, 4] and 4**1 - 3*2**2 + 8 == 0 and 4**2 - 3*2**3 + 8 == 0"},
{"t": "mc", "q": "$\\begin{cases} \\log_x y + \\log_y x = \\dfrac52 \\\\ xy = 27 \\end{cases}$ sistemaning yechimida $x + y$ ni toping.", "o": ["$9$", "$12$", "$27$", "$30$"], "a": "B",
 "s": "$\\log_x y = 2$ yoki $\\dfrac12$. $y = x^2$: $x^3 = 27$, $(3; 9)$; $x = y^2$: $(9; 3)$. Ikkala holda $x + y = 12$.",
 "c": "close(log(9,3) + log(3,9), R(5,2)) and 3*9 == 27"},
{"t": "mc", "q": "$\\dfrac{x^2 + 1}{x} + \\dfrac{x}{x^2 + 1} = \\dfrac52$ tenglama nechta haqiqiy ildizga ega?", "o": ["$2$", "$3$", "$1$", "$4$"], "a": "C",
 "s": "$t = \\dfrac{x^2 + 1}{x}$: $t + \\dfrac1t = \\dfrac52$, $t = 2$ yoki $\\dfrac12$. $x^2 - 2x + 1 = 0$: $x = 1$. $2x^2 - x + 2 = 0$ — haqiqiy ildizi yo'q. Bitta ildiz.",
 "c": "len([r for r in solve((x**2 + 1)/x + x/(x**2 + 1) - R(5,2), x) if r.is_real]) == 1"},
{"t": "mc", "q": "$\\sqrt{x + 4} > x - 2$ tengsizlik nechta butun yechimga ega?", "o": ["$8$", "$6$", "$3$", "$9$"], "a": "D",
 "s": "$x < 2$ da (sohada $x \\ge -4$) bajariladi: $-4, \\dots, 1$ — $6$ ta. $x \\ge 2$ da $x + 4 > (x - 2)^2$: $0 < x < 5$ — $2, 3, 4$. Jami $9$.",
 "c": "len([m for m in range(-4, 100) if sqrt(m + 4) > m - 2]) == 9"},
{"t": "mc", "q": "$x^2 + 3x - 2\\sqrt{x^2 + 3x} = 3$ tenglama ildizlari ko'paytmasini toping.", "o": ["$-9$", "$9$", "$-3$", "$3$"], "a": "A",
 "s": "$t = \\sqrt{x^2 + 3x} \\ge 0$: $t^2 - 2t - 3 = 0$, $t = 3$. $x^2 + 3x - 9 = 0$, ko'paytma $-9$.", "c": "(lambda rs: len(rs) == 2 and simplify(rs[0]*rs[1]) == -9)(solve(x**2 + 3*x - 2*sqrt(x**2 + 3*x) - 3, x))"},
{"t": "mc", "q": "$(x - 2)\\sqrt{x^2 - 9} \\le 0$ tengsizlikning $[-6; 6]$ oraliqdagi butun yechimlari nechta?", "o": ["$4$", "$5$", "$1$", "$6$"], "a": "B",
 "s": "Soha $|x| \\ge 3$. $x = \\pm3$ da ildiz nol — yechim. $x > 3$ da ifoda musbat; $x < -3$ da manfiy — yechim. Butun yechimlar $-6, -5, -4, -3, 3$ — $5$ ta.",
 "c": "len([m for m in range(-6, 7) if m*m >= 9 and (m - 2)*sqrt(m*m - 9) <= 0]) == 5"},
{"t": "mc", "q": "Rasmda $y = -x^2 + bx + c$ parabola tasvirlangan: uchi $(1; 4)$, $Oy$ o'qini $(0; 3)$ nuqtada kesadi. $bc$ ni toping.", "fig": f20(), "o": ["$-6$", "$5$", "$6$", "$8$"], "a": "C",
 "s": "$y = -(x - 1)^2 + 4 = -x^2 + 2x + 3$: $b = 2$, $c = 3$, $bc = 6$.", "c": "expand(-(x - 1)**2 + 4) == -x**2 + 2*x + 3"},
{"t": "mc", "q": "$x^3 - 12x = a$ tenglama uchta turli haqiqiy ildizga ega bo'ladigan $a$ ning butun qiymatlari nechta?", "o": ["$33$", "$32$", "$15$", "$31$"], "a": "D",
 "s": "$f(x) = x^3 - 12x$: $f(-2) = 16$ (maksimum), $f(2) = -16$ (minimum). Uchta ildiz $-16 < a < 16$ da: $31$ ta butun qiymat.",
 "c": "len([v for v in range(-40, 41) if len(roots_in(x**3 - 12*x - v, -10, 10)) == 3]) == 31"},
{"t": "mc", "q": "Limitni hisoblang: $\\displaystyle\\lim_{x \\to 0} \\dfrac{1 - \\cos 4x}{x^2}$.", "o": ["$8$", "$4$", "$16$", "$2$"], "a": "A",
 "s": "$1 - \\cos 4x = 2\\sin^2 2x$, $\\dfrac{2\\sin^2 2x}{x^2} \\to 2 \\cdot 4 = 8$.", "c": "limit((1 - cos(4*x))/x**2, x, 0) == 8"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\int_0^1 \\dfrac{x}{x^2 + 1}\\,dx$.", "o": ["$\\ln 2$", "$\\dfrac{\\ln 2}{2}$", "$\\dfrac12$", "$\\dfrac\\pi4$"], "a": "B",
 "s": "$t = x^2 + 1$: $\\dfrac12\\displaystyle\\int_1^2 \\dfrac{dt}{t} = \\dfrac{\\ln 2}2$.", "c": "simplify(integrate(x/(x**2 + 1), (x, 0, 1)) - log(2)/2) == 0"},
{"t": "mc", "q": "Radiuslari $3$ va $1$ bo'lgan aylanalar tashqi urinadi. Ularning ikkita umumiy tashqi urinmasi orasidagi burchakni toping.", "o": ["$30^\\circ$", "$45^\\circ$", "$60^\\circ$", "$90^\\circ$"], "a": "C",
 "s": "Urinmalar kesishish nuqtasi markazlar chizig'ida yotadi; $\\sin\\dfrac\\varphi2 = \\dfrac{R - r}{R + r} = \\dfrac12$, $\\varphi = 60^\\circ$.", "c": "2*asin(R(3 - 1, 3 + 1)) == pi/3"},
{"t": "mc", "q": "$ABCD$ to'rtburchak aylanaga ichki chizilgan, $\\angle ABD = 40^\\circ$, $\\angle ADB = 70^\\circ$. $\\angle BCD$ ni toping.", "o": ["$70^\\circ$", "$100^\\circ$", "$120^\\circ$", "$110^\\circ$"], "a": "D",
 "s": "$\\triangle ABD$ da $\\angle BAD = 180^\\circ - 40^\\circ - 70^\\circ = 70^\\circ$. Ichki chizilgan to'rtburchakda $\\angle BCD = 180^\\circ - \\angle BAD = 110^\\circ$.", "c": "180 - (180 - 40 - 70) == 110"},
{"t": "mc", "q": "$ABC$ uchburchak yuzi $60$. $D \\in AB$, $AD : DB = 1 : 3$; $E \\in AC$, $AE : EC = 2 : 1$. $ADE$ uchburchak yuzini toping.", "o": ["$10$", "$15$", "$20$", "$12$"], "a": "A",
 "s": "$S_{ADE} = \\dfrac{AD}{AB} \\cdot \\dfrac{AE}{AC} \\cdot S = \\dfrac14 \\cdot \\dfrac23 \\cdot 60 = 10$.",
 "c": "(lambda A, B, C: abs(Triangle(A, A + (B - A)*R(1,4), A + (C - A)*R(2,3)).area) / abs(Triangle(A, B, C).area) * 60 == 10)(Point(0,0), Point(8,0), Point(3,6))"},
{"t": "mc", "q": "Trapetsiyaning asoslari $25$ va $4$, yon tomonlari $13$ va $20$. Trapetsiya yuzini toping.", "o": ["$348$", "$174$", "$156$", "$186$"], "a": "B",
 "s": "Kichik asos uchlaridan balandliklar tushiramiz: proyeksiyalar $p + q = 21$, $13^2 - p^2 = 20^2 - q^2$: $p = 5$, $q = 16$, $h = 12$. $S = \\dfrac{25 + 4}{2} \\cdot 12 = 174$.",
 "c": "(lambda s: s[t] == 5 and sqrt(169 - 25) == 12)(solve([t + y - 21, 169 - t**2 - (400 - y**2)], [t, y], dict=True)[0]) and R(29,2)*12 == 174"},
{"t": "mc", "q": "Tomoni $4$ ga teng $ABCDEF$ muntazam oltiburchakda $ACE$ uchburchak yuzini toping.", "o": ["$8\\sqrt3$", "$16\\sqrt3$", "$12\\sqrt3$", "$24\\sqrt3$"], "a": "C",
 "s": "$AC = 4\\sqrt3$, $ACE$ teng tomonli: $S = \\dfrac{\\sqrt3}4 \\cdot 48 = 12\\sqrt3$ (oltiburchak yuzining yarmi).",
 "c": "(lambda P: simplify(abs(Triangle(P[0], P[2], P[4]).area) - 12*sqrt(3)) == 0)([Point(4*cos(pi*i/3), 4*sin(pi*i/3)) for i in range(6)])"},
{"t": "mc", "q": "Rasmda $y = |x - 1|$ va $y = 3$ chiziqlar bilan chegaralangan soha shtrixlangan. Uning yuzini toping.", "fig": f29(), "o": ["$6$", "$12$", "$18$", "$9$"], "a": "D",
 "s": "Soha uchlari $(-2; 3)$, $(4; 3)$, $(1; 0)$ bo'lgan uchburchak: $S = \\dfrac12 \\cdot 6 \\cdot 3 = 9$.", "c": "integrate(3 - Abs(x - 1), (x, -2, 4)) == 9"},
{"t": "mc", "q": "Tekislikdan $12$ masofadagi $M$ nuqtadan $MA = 15$ va $MB = 12\\sqrt2$ og'malar o'tkazilgan, ularning proyeksiyalari o'zaro perpendikulyar. $AB$ ni toping.", "o": ["$15$", "$21$", "$12$", "$9$"], "a": "A",
 "s": "Proyeksiyalar: $\\sqrt{225 - 144} = 9$ va $\\sqrt{288 - 144} = 12$. $AB = \\sqrt{81 + 144} = 15$.", "c": "sqrt((225 - 144) + (288 - 144)) == 15"},
{"t": "mc", "q": "$U = \\{1; 2; \\dots; 30\\}$, $A$ — $U$ dagi juft sonlar, $B$ — $U$ dagi $5$ ga karralilar. $\\overline{A} \\cap B$ to'plam nechta elementdan iborat?", "o": ["$6$", "$3$", "$12$", "$15$"], "a": "B",
 "s": "$5$ ga karrali toq sonlar: $5, 15, 25$ — $3$ ta.", "c": "len({m for m in range(1, 31) if m % 2} & {m for m in range(1, 31) if m % 5 == 0}) == 3"},
{"t": "mc", "q": "$10$ kishidan $3$ kishilik komissiya tuziladi, ulardan biri rais etib tayinlanadi. Buni necha xil usulda qilish mumkin?", "o": ["$120$", "$720$", "$360$", "$240$"], "a": "C",
 "s": "Rais $10$ usulda, qolgan ikki a'zo $C_9^2 = 36$ usulda: $360$.", "c": "10*binomial(9, 2) == 360"},
{"t": "match", "stem": "Topshiriqlar (33–35) va javob variantlarini (A–F) o'zaro moslashtiring. $ABCA_1B_1C_1$ muntazam uchburchakli prizmaning asos tomoni $6$, yon qirrasi $8$.", "fig": f33(),
 "o": ["$72\\sqrt3$", "$\\sqrt{91}$", "$144 + 18\\sqrt3$", "$144 + 9\\sqrt3$", "$24\\sqrt3$", "$\\sqrt{73}$"],
 "qs": [
  {"q": "Prizmaning to'la sirti yuzini toping.", "a": "C", "s": "Asoslar $2 \\cdot 9\\sqrt3$, yon yoqlar $3 \\cdot 48 = 144$: jami $144 + 18\\sqrt3$.", "c": "simplify(2*Triangle(Point(0,0), Point(6,0), Point(3, 3*sqrt(3))).area + 3*6*8 - (144 + 18*sqrt(3))) == 0"},
  {"q": "$A_1$ uchidan $BC$ to'g'ri chiziqqacha bo'lgan masofani toping.", "a": "B", "s": "$A$ dan $BC$ gacha $3\\sqrt3$; uch perpendikulyar teoremasi: $\\sqrt{27 + 64} = \\sqrt{91}$.",
   "c": "close(sp.Line3D(sp.Point3D(6,0,0), sp.Point3D(3, 3*sqrt(3), 0)).distance(sp.Point3D(0,0,8)), sqrt(91))"},
  {"q": "Prizma hajmini toping.", "a": "A", "s": "$V = 9\\sqrt3 \\cdot 8 = 72\\sqrt3$.", "c": "simplify(Triangle(Point(0,0), Point(6,0), Point(3, 3*sqrt(3))).area*8 - 72*sqrt(3)) == 0"},
 ]},
{"t": "open", "q": "$x^2 - 2ax + a^2 - 1 = 0$ tenglama berilgan.",
 "pa": ("a) Ikkala ildiz ham $(-2; 4)$ oraliqda yotadigan $a$ ning nechta butun qiymati bor?", "$3$", "3"),
 "pb": ("b) Shu shartda ildizlar kvadratlarining yig'indisi $10$ ga teng bo'ladigan $a$ ni toping.", "$2$", "2"),
 "s": "Ildizlar $a - 1$ va $a + 1$. a) $-2 < a - 1$, $a + 1 < 4$: $-1 < a < 3$ — $0; 1; 2$, ya'ni $3$ ta. b) $(a - 1)^2 + (a + 1)^2 = 2a^2 + 2 = 10$, $a = \\pm2$; shartga $a = 2$ mos.",
 "c": "sorted(solve(x**2 - 2*a*x + a**2 - 1, x), key=str) and len([v for v in range(-10, 11) if -2 < v - 1 and v + 1 < 4]) == 3 and [v for v in solve(2*t**2 + 2 - 10, t) if -1 < v < 3] == [2]"},
{"t": "open", "q": "$\\sin x + \\cos x = 1 + \\sin 2x$ tenglama berilgan.",
 "pa": ("a) Tenglamaning $[0; 2\\pi]$ oraliqdagi ildizlari nechta?", "$5$", "5"),
 "pb": ("b) Shu ildizlar yig'indisini toping.", "$5\\pi$", "5*pi"),
 "s": "$t = \\sin x + \\cos x$, $\\sin 2x = t^2 - 1$: $t = t^2$, $t = 0$ yoki $1$. $t = 0$: $\\dfrac{3\\pi}4, \\dfrac{7\\pi}4$. $t = 1$: $0, \\dfrac\\pi2, 2\\pi$. a) $5$ ta. b) $5\\pi$.",
 "c": "len(roots_in(sin(x) + cos(x) - 1 - sin(2*x), 0, 2*pi)) == 5 and close(sum(roots_in(sin(x) + cos(x) - 1 - sin(2*x), 0, 2*pi)), 5*pi)"},
{"t": "open", "q": "$f(x) = \\dfrac{3x - 1}{x + 2}$ funksiya berilgan, $f^{-1}$ — unga teskari funksiya.",
 "pa": ("a) $f^{-1}(2)$ ni toping.", "$5$", "5"),
 "pb": ("b) $f^{-1}(-1)$ ni toping.", "$-\\dfrac14$", "R(-1,4)"),
 "s": "$y = \\dfrac{3x - 1}{x + 2} \\Rightarrow x = \\dfrac{2y + 1}{3 - y}$. a) $\\dfrac{5}{1} = 5$. b) $\\dfrac{-1}{4} = -\\dfrac14$.",
 "c": "(lambda f: f(R(5)) == 2 and f(R(-1,4)) == -1)(lambda u: (3*u - 1)/(u + 2))"},
{"t": "open", "q": "$y = x^2 - 4x + 5$ parabolaga abssissasi $x_0 = 3$ bo'lgan nuqtada normal o'tkazilgan.",
 "pa": ("a) Normalning burchak koeffitsiyentini toping.", "$-\\dfrac12$", "R(-1,2)"),
 "pb": ("b) Normal $Ox$ o'qini qaysi abssissada kesadi?", "$7$", "7"),
 "s": "$y'(3) = 2$, $y(3) = 2$. a) Normal koeffitsiyenti $-\\dfrac12$. b) $y - 2 = -\\dfrac12(x - 3)$, $y = 0$ da $x = 7$.",
 "c": "(lambda f: -1/diff(f, x).subs(x, 3) == R(-1,2) and solve(f.subs(x, 3) - R(1,2)*(t - 3), t) == [7])(x**2 - 4*x + 5)"},
{"t": "open", "q": "Rasmda $y = x^2$ va $y = 2 - x^2$ parabolalar bilan chegaralangan soha shtrixlangan.", "fig": f40(),
 "pa": ("a) Soha yuzini toping.", "$\\dfrac83$", "R(8,3)"),
 "pb": ("b) $y = x^2$, $y = 0$, $x = 2$ chiziqlar bilan chegaralangan sohani $Ox$ atrofida aylantirishdan hosil bo'lgan jism hajmini toping.", "$\\dfrac{32\\pi}{5}$", "32*pi/5"),
 "s": "a) Kesishish $x = \\pm1$: $\\displaystyle\\int_{-1}^{1}(2 - 2x^2)\\,dx = \\dfrac83$. b) $\\pi\\displaystyle\\int_0^2 x^4\\,dx = \\dfrac{32\\pi}5$.",
 "c": "integrate(2 - 2*x**2, (x, -1, 1)) == R(8,3) and pi*integrate(x**4, (x, 0, 2)) == 32*pi/5"},
{"t": "open", "q": "$ABC$ uchburchakda $AB = 8$, $BC = 7$, $AC = 5$.",
 "pa": ("a) $\\angle A$ ni gradusda toping.", "$60$", "60"),
 "pb": ("b) Tashqi chizilgan aylana radiusini toping.", "$\\dfrac{7\\sqrt3}{3}$", "7*sqrt(3)/3"),
 "s": "a) $\\cos A = \\dfrac{64 + 25 - 49}{80} = \\dfrac12$, $\\angle A = 60^\\circ$. b) $R = \\dfrac{BC}{2\\sin A} = \\dfrac{7}{\\sqrt3} = \\dfrac{7\\sqrt3}3$.",
 "c": "R(64 + 25 - 49, 80) == R(1,2) and simplify(Triangle(Point(0,0), Point(8,0), Point(R(5,2), 5*sqrt(3)/2)).circumradius - 7*sqrt(3)/3) == 0 and simplify(Point(8,0).distance(Point(R(5,2), 5*sqrt(3)/2)) - 7) == 0"},
{"t": "open", "q": "$ABCD$ to'g'ri to'rtburchakda $AB = 8$, $BC = 6$; $BH$ — $B$ uchidan $AC$ diagonalga tushirilgan perpendikulyar.",
 "pa": ("a) $BH$ ni toping.", "$\\dfrac{24}{5}$", "R(24,5)"),
 "pb": ("b) $AH$ ni toping.", "$\\dfrac{32}{5}$", "R(32,5)"),
 "s": "$AC = 10$. a) $BH = \\dfrac{8 \\cdot 6}{10} = \\dfrac{24}5$. b) $AH = \\dfrac{AB^2}{AC} = \\dfrac{64}{10} = \\dfrac{32}5$.",
 "c": "(lambda L: L.distance(Point(8,0)) == R(24,5) and Point(0,0).distance(L.projection(Point(8,0))) == R(32,5))(Line(Point(0,0), Point(8,6)))"},
{"t": "open", "q": "Katetlari $9$ va $12$ bo'lgan to'g'ri burchakli uchburchak berilgan.",
 "pa": ("a) Ichki aylana markazidan to'g'ri burchak uchigacha bo'lgan masofani toping.", "$3\\sqrt2$", "3*sqrt(2)"),
 "pb": ("b) Gipotenuzaga tushirilgan balandlikni toping.", "$\\dfrac{36}{5}$", "R(36,5)"),
 "s": "Gipotenuza $15$. a) $r = \\dfrac{9 + 12 - 15}2 = 3$, masofa $r\\sqrt2 = 3\\sqrt2$. b) $h = \\dfrac{9 \\cdot 12}{15} = \\dfrac{36}5$.",
 "c": "(lambda T: T.incenter.distance(Point(0,0)) == 3*sqrt(2) and Line(Point(9,0), Point(0,12)).distance(Point(0,0)) == R(36,5))(Triangle(Point(0,0), Point(9,0), Point(0,12)))"},
{"t": "open", "q": "Konusning asos radiusi $6$, balandligi $8$; konusga shar ichki chizilgan.",
 "pa": ("a) Sharning radiusini toping.", "$3$", "3"),
 "pb": ("b) Konusning yon sirti yuzini toping.", "$60\\pi$", "60*pi"),
 "s": "Yasovchi $10$. a) Eksial kesim — asosi $12$, yon tomonlari $10$ bo'lgan uchburchak: $S = 48$, $p = 16$, $r = 3$. b) $\\pi \\cdot 6 \\cdot 10 = 60\\pi$.",
 "c": "Triangle(Point(-6,0), Point(6,0), Point(0,8)).inradius == 3 and pi*6*sqrt(36 + 64) == 60*pi"},
{"t": "open", "q": "Radiusi $10$ bo'lgan yarim doiraga to'g'ri to'rtburchak ichki chizilgan: uning bir tomoni diametrda yotadi. To'g'ri to'rtburchak yuzi eng katta bo'lishi kerak.",
 "pa": ("a) Eng katta yuzni toping.", "$100$", "100"),
 "pb": ("b) Shu holda to'g'ri to'rtburchakning uzun tomonini toping.", "$10\\sqrt2$", "10*sqrt(2)"),
 "s": "Tomonlar $2x$ va $y = \\sqrt{100 - x^2}$: $S = 2x\\sqrt{100 - x^2}$. $S' = 0 \\Rightarrow x = 5\\sqrt2$, $y = 5\\sqrt2$. a) $S = 100$. b) $2x = 10\\sqrt2$.",
 "c": "[v for v in solve(diff(2*x*sqrt(100 - x**2), x), x) if v > 0] == [5*sqrt(2)] and simplify((2*x*sqrt(100 - x**2)).subs(x, 5*sqrt(2))) == 100"},
]}
