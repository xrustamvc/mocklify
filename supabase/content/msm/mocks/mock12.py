# Imtihon darajasidagi 7-variant (original masalalar).
from figs import Fig, iso
import math

def f20():
    F = Fig(-0.9, 4.9, -0.8, 3.6, w=260)
    F.axes(ticks=[("x", 1, "1"), ("x", 2, "2"), ("x", 3, "3"), ("y", 1, "1"), ("y", 3, "3")])
    F.curve(lambda t: abs(t * t - 4 * t + 3), -0.25, 4.25)
    F.dot((2, 1), "", 0, 0); F.dot((0, 3), "", 0, 0)
    return F.svg()

def f26():
    A, B, C = (2, 5), (0, 0), (9, 0); D = (6, 0); E = (4, 2.5)
    F = Fig(-0.6, 9.6, -0.8, 5.6, w=290)
    F.poly([A, B, C]); F.seg(A, D); F.poly([A, B, E], fill=True)
    for p, s, dx, dy in [(A, "A", -4, -8), (B, "B", -12, 12), (C, "C", 6, 12), (D, "D", -2, 14), (E, "E", 6, -2)]: F.dot(p, s, dx, dy)
    return F.svg()

def f29():
    F = Fig(-2.6, 2.6, -0.8, 2.6, w=250)
    F.axes(ticks=[("x", -2, "−2"), ("x", 2, "2"), ("y", 2, "2")])
    r = 2
    F.region(lambda u: math.sqrt(max(r * r - u * u, 0)), lambda u: abs(u), -math.sqrt(2), math.sqrt(2))
    F.curve(lambda u: math.sqrt(max(r * r - u * u, 0)), -2, 2); F.curve(lambda u: abs(u), -2.2, 2.2)
    return F.svg()

def f40():
    F = Fig(-0.4, 1.5, -0.3, 1.5, w=230)
    F.axes(ticks=[("x", 1, "1"), ("y", 1, "1")])
    F.region(lambda t: t, lambda t: t ** 3, 0, 1)
    F.curve(lambda t: t ** 3, -0.2, 1.13); F.curve(lambda t: t, -0.2, 1.4)
    return F.svg()

M = {"n": 12, "title": "7-variant", "sort": 7, "items": [
{"t": "mc", "q": "$2^{100}$ ni $13$ ga bo'lgandagi qoldiqni toping.", "o": ["$9$", "$3$", "$1$", "$12$"], "a": "B",
 "s": "$2^{12} \\equiv 1 \\pmod{13}$, $100 = 12 \\cdot 8 + 4$; $2^4 = 16 \\equiv 3$.", "c": "pow(2, 100, 13) == 3"},
{"t": "mc", "q": "$a = \\sqrt{11} - \\sqrt{10}$, $b = \\sqrt{12} - \\sqrt{11}$, $c = \\sqrt{10} - 3$ sonlarini taqqoslang.", "o": ["$a > b > c$", "$b > a > c$", "$c > a > b$", "$c > b > a$"], "a": "C",
 "s": "$\\sqrt{n + 1} - \\sqrt n = \\dfrac{1}{\\sqrt{n + 1} + \\sqrt n}$ — $n$ o'sgani sari kamayadi. $c = \\sqrt{10} - \\sqrt9$ ($n = 9$), $a$ ($n = 10$), $b$ ($n = 11$): $c > a > b$.",
 "c": "N(sqrt(10) - 3) > N(sqrt(11) - sqrt(10)) > N(sqrt(12) - sqrt(11))"},
{"t": "mc", "q": "Birinchi ishchi ishning $\\dfrac13$ qismini yolg'iz o'zi $5$ kunda bajardi, so'ng ikkinchi ishchi qo'shilib, qolgan ishni ular birgalikda $4$ kunda tugatdi. Ikkinchi ishchi butun ishni yolg'iz necha kunda bajarar edi?", "o": ["$12$", "$15$", "$20$", "$10$"], "a": "D",
 "s": "Birinchisining unumdorligi $\\dfrac1{15}$. Birgalikda $\\dfrac23 : 4 = \\dfrac16$. Ikkinchisiniki $\\dfrac16 - \\dfrac1{15} = \\dfrac1{10}$ — $10$ kun.", "c": "1/(R(2,3)/4 - R(1,3)/5) == 10"},
{"t": "mc", "q": "Tovar narxi ikki marta bir xil foizga oshirilgach, jami $44\\%$ ga oshdi. Har safar necha foizga oshirilgan?", "o": ["$20\\%$", "$22\\%$", "$21\\%$", "$24\\%$"], "a": "A",
 "s": "$(1 + p)^2 = 1{,}44$, $p = 0{,}2$.", "c": "[v for v in solve((1 + t)**2 - R(144,100), t) if v > 0] == [R(1,5)]"},
{"t": "mc", "q": "Hisoblang: $0{,}25^{-2} \\cdot 8^{-\\frac13} + 16^{\\frac34}$.", "o": ["$12$", "$16$", "$10$", "$8$"], "a": "B",
 "s": "$16 \\cdot \\dfrac12 + 8 = 16$.", "c": "R(1,4)**-2*R(8)**R(-1,3) + R(16)**R(3,4) == 16"},
{"t": "mc", "q": "Hisoblang: $\\sqrt{17 - 4\\sqrt{15}} + \\sqrt5$.", "o": ["$\\sqrt3$", "$4$", "$2\\sqrt3$", "$2\\sqrt5$"], "a": "C",
 "s": "$17 - 4\\sqrt{15} = (2\\sqrt3 - \\sqrt5)^2$, $2\\sqrt3 > \\sqrt5$: natija $2\\sqrt3$.", "c": "close(sqrt(17 - 4*sqrt(15)) + sqrt(5), 2*sqrt(3))"},
{"t": "mc", "q": "Hisoblang: $\\sqrt[3]{2 + \\sqrt5} + \\sqrt[3]{2 - \\sqrt5}$.", "o": ["$2$", "$\\sqrt5$", "$4$", "$1$"], "a": "D",
 "s": "$2 \\pm \\sqrt5 = \\left(\\dfrac{1 \\pm \\sqrt5}{2}\\right)^3$; yig'indi $\\dfrac{1 + \\sqrt5}2 + \\dfrac{1 - \\sqrt5}2 = 1$.", "c": "expand(((1 + sqrt(5))/2)**3) == 2 + sqrt(5) and expand(((1 - sqrt(5))/2)**3) == 2 - sqrt(5)"},
{"t": "mc", "q": "Arifmetik progressiyada $a_1 = 5$, $d = 3$. Nechta dastlabki hadlar yig'indisi $220$ ga teng?", "o": ["$11$", "$10$", "$12$", "$13$"], "a": "A",
 "s": "$\\dfrac{n(10 + 3(n - 1))}{2} = 220$, $3n^2 + 7n - 440 = 0$, $n = 11$.", "c": "[v for v in solve(t*(10 + 3*(t - 1))/2 - 220, t) if v > 0] == [11]"},
{"t": "mc", "q": "Hadlari musbat geometrik progressiyada $b_3 = 12$, $b_5 = 48$. Progressiyaning nechanchi hadi $768$ ga teng?", "o": ["$8$", "$9$", "$10$", "$7$"], "a": "B",
 "s": "$q^2 = 4$, $q = 2$, $b_1 = 3$. $3 \\cdot 2^{n - 1} = 768$, $2^{n - 1} = 256$, $n = 9$.", "c": "3*2**8 == 768 and 3*2**2 == 12 and 3*2**4 == 48"},
{"t": "mc", "q": "$a + b + c = 0$ va $abc \\ne 0$ bo'lsa, $\\dfrac{(a + b)(b + c)(c + a)}{abc}$ ni toping.", "o": ["$1$", "$0$", "$-1$", "$3$"], "a": "C",
 "s": "$a + b = -c$, $b + c = -a$, $c + a = -b$: $\\dfrac{-abc}{abc} = -1$.", "c": "simplify(((a + b)*(b + (-a - b))*((-a - b) + a))/(a*b*(-a - b))) == -1"},
{"t": "mc", "q": "$x + y = 4$ va $x^2 + y^2 = 10$ bo'lsa, $x^3 + y^3$ ni toping.", "o": ["$34$", "$22$", "$40$", "$28$"], "a": "D",
 "s": "$xy = \\dfrac{16 - 10}{2} = 3$; $x^3 + y^3 = (x + y)^3 - 3xy(x + y) = 64 - 36 = 28$.", "c": "all(simplify(s[0]**3 + s[1]**3) == 28 for s in solve([x + y - 4, x**2 + y**2 - 10], [x, y]))"},
{"t": "mc", "q": "Hisoblang: $\\operatorname{tg} 20^\\circ \\cdot \\operatorname{tg} 40^\\circ \\cdot \\operatorname{tg} 80^\\circ$.", "o": ["$\\sqrt3$", "$1$", "$\\dfrac{\\sqrt3}{3}$", "$2$"], "a": "A",
 "s": "$\\operatorname{tg}\\alpha\\operatorname{tg}(60^\\circ - \\alpha)\\operatorname{tg}(60^\\circ + \\alpha) = \\operatorname{tg} 3\\alpha$; $\\alpha = 20^\\circ$: $\\operatorname{tg} 60^\\circ = \\sqrt3$.", "c": "close(tan(20*deg)*tan(40*deg)*tan(80*deg), sqrt(3))"},
{"t": "mc", "q": "$\\cos^2 x - \\sin x = 1$ tenglamaning $\\left[-\\dfrac{\\pi}{2}; 3\\pi\\right]$ oraliqdagi ildizlari nechta?", "o": ["$5$", "$6$", "$4$", "$7$"], "a": "B",
 "s": "$\\sin x(\\sin x + 1) = 0$. $\\sin x = 0$: $0, \\pi, 2\\pi, 3\\pi$; $\\sin x = -1$: $-\\dfrac\\pi2, \\dfrac{3\\pi}2$. Jami $6$.",
 "c": "len(roots_in(sin(x), -pi/2, 3*pi)) == 4 and close(sin(-pi/2), -1) and close(sin(3*pi/2), -1)"},
{"t": "mc", "q": "$2^{x^2 - 3x} = \\dfrac14$ tenglama ildizlari yig'indisini toping.", "o": ["$2$", "$-3$", "$3$", "$1$"], "a": "C",
 "s": "$x^2 - 3x = -2$, $x = 1$ yoki $2$; yig'indi $3$.", "c": "sum(solve(t**2 - 3*t + 2, t)) == 3"},
{"t": "mc", "q": "$\\log_2(4^x + 4) = x + \\log_2 5$ tenglama ildizlari yig'indisini toping.", "o": ["$4$", "$0$", "$3$", "$2$"], "a": "D",
 "s": "$4^x + 4 = 5 \\cdot 2^x$, $t = 2^x$: $t^2 - 5t + 4 = 0$, $t = 1$ yoki $4$; $x = 0$ yoki $2$. Yig'indi $2$.", "c": "4**0 + 4 == 5*2**0 and 4**2 + 4 == 5*2**2 and sorted(solve(t**2 - 5*t + 4, t)) == [1, 4]"},
{"t": "mc", "q": "$\\dfrac{1}{x(x + 2)} - \\dfrac{1}{(x + 1)^2} = \\dfrac{1}{12}$ tenglamaning haqiqiy ildizlari yig'indisini toping.", "o": ["$-2$", "$2$", "$-4$", "$0$"], "a": "A",
 "s": "$t = x^2 + 2x$: $\\dfrac1t - \\dfrac1{t + 1} = \\dfrac1{12}$, $t(t + 1) = 12$, $t = 3$ yoki $-4$. $x^2 + 2x - 3 = 0$: $1; -3$. $x^2 + 2x + 4 = 0$ — haqiqiy ildiz yo'q. Yig'indi $-2$.",
 "c": "sum(r for r in solve(1/(x*(x + 2)) - 1/(x + 1)**2 - R(1,12), x) if r.is_real) == -2"},
{"t": "mc", "q": "$\\sqrt{x + 3} < 3 - x$ tengsizlik nechta butun yechimga ega?", "o": ["$3$", "$4$", "$5$", "$6$"], "a": "B",
 "s": "Soha $x \\ge -3$, o'ng tomon musbat: $x < 3$. $x + 3 < (3 - x)^2$: $x^2 - 7x + 6 > 0$, $x < 1$ yoki $x > 6$. Yechim $[-3; 1)$: $-3, -2, -1, 0$.",
 "c": "len([m for m in range(-3, 100) if sqrt(m + 3) < 3 - m]) == 4"},
{"t": "mc", "q": "$x^2 + \\sqrt{x^2 + 20} = 22$ tenglama ildizlari ko'paytmasini toping.", "o": ["$16$", "$-4$", "$-16$", "$4$"], "a": "C",
 "s": "$t = \\sqrt{x^2 + 20}$: $t^2 + t - 42 = 0$, $t = 6$; $x^2 = 16$, ildizlar $\\pm4$, ko'paytma $-16$.", "c": "sorted(solve(x**2 + sqrt(x**2 + 20) - 22, x)) == [-4, 4]"},
{"t": "mc", "q": "$(x + 1)\\sqrt{x^2 - x - 2} \\le 0$ tengsizlikning $[-5; 5]$ oraliqdagi butun yechimlari nechta?", "o": ["$5$", "$7$", "$4$", "$6$"], "a": "D",
 "s": "Soha $x \\le -1$ yoki $x \\ge 2$. Ildiz nolga teng: $x = -1; 2$ — yechimlar. $x < -1$ da ifoda manfiy — yechim; $x > 2$ da musbat. Butun yechimlar $-5, \\dots, -1$ va $2$ — $6$ ta.",
 "c": "len([m for m in range(-5, 6) if m*m - m - 2 >= 0 and (m + 1)*sqrt(m*m - m - 2) <= 0]) == 6"},
{"t": "mc", "q": "Rasmda $y = |x^2 - 4x + 3|$ funksiya grafigi tasvirlangan. $y = m$ tenglama aynan $3$ ta yechimga ega bo'ladigan $m$ ni toping.", "fig": f20(), "o": ["$1$", "$3$", "$2$", "$0$"], "a": "A",
 "s": "Grafikning $x = 2$ dagi mahalliy maksimumi $|4 - 8 + 3| = 1$. $m = 1$ da gorizontal chiziq shu nuqtaga urinadi va yana ikki nuqtada kesadi — $3$ ta yechim.",
 "c": "[v for v in range(0, 6) if len(set(solve(Abs(x**2 - 4*x + 3) - v, x))) == 3] == [1]"},
{"t": "mc", "q": "$f(x) = \\dfrac{x + 1}{x^2 + 3}$ funksiyaning eng katta qiymatini toping.", "o": ["$\\dfrac13$", "$\\dfrac12$", "$1$", "$\\dfrac16$"], "a": "B",
 "s": "$f'(x) = \\dfrac{-x^2 - 2x + 3}{(x^2 + 3)^2} = 0$: $x = 1$ (maksimum) yoki $x = -3$ (minimum). $f(1) = \\dfrac24 = \\dfrac12$.", "c": "sp.maximum((x + 1)/(x**2 + 3), x) == R(1,2)"},
{"t": "mc", "q": "$f(x) = \\ln\\left(x + \\sqrt{x^2 + 1}\\right)$ bo'lsa, $f'(\\sqrt3)$ ni toping.", "o": ["$\\dfrac{\\sqrt3}{2}$", "$\\dfrac14$", "$\\dfrac12$", "$2$"], "a": "C",
 "s": "$f'(x) = \\dfrac{1}{\\sqrt{x^2 + 1}}$, $f'(\\sqrt3) = \\dfrac12$.", "c": "simplify(diff(log(x + sqrt(x**2 + 1)), x).subs(x, sqrt(3))) == R(1,2)"},
{"t": "mc", "q": "Hisoblang: $\\displaystyle\\int_0^1 (2x + 1)^3\\,dx$.", "o": ["$20$", "$\\dfrac{81}{8}$", "$40$", "$10$"], "a": "D",
 "s": "$\\left.\\dfrac{(2x + 1)^4}{8}\\right|_0^1 = \\dfrac{81 - 1}{8} = 10$.", "c": "integrate((2*x + 1)**3, (x, 0, 1)) == 10"},
{"t": "mc", "q": "Radiuslari $4$ va $9$ bo'lgan aylanalar tashqi urinadi va bitta to'g'ri chiziqqa urinadi. Ular orasidagi bo'shliqqa ikkala aylanaga va shu to'g'ri chiziqqa urinadigan uchinchi aylana chizilgan. Uning radiusini toping.", "o": ["$\\dfrac{36}{25}$", "$\\dfrac65$", "$1$", "$\\dfrac{13}{12}$"], "a": "A",
 "s": "To'g'ri chiziqqa urinadigan, o'zaro tashqi urinuvchi aylanalarning urinish nuqtalari orasidagi masofa $2\\sqrt{Rr}$: $2\\sqrt{4r} + 2\\sqrt{9r} = 2\\sqrt{36}$, $5\\sqrt r = 6$, $r = \\dfrac{36}{25}$.",
 "c": "solve(2*sqrt(4*t) + 2*sqrt(9*t) - 12, t) == [R(36,25)]"},
{"t": "mc", "q": "Aylanada $AB$ vatarga mos markaziy burchak $100^\\circ$. $A$ va $B$ nuqtalarda aylanaga o'tkazilgan urinmalar orasidagi burchakni toping.", "o": ["$50^\\circ$", "$80^\\circ$", "$100^\\circ$", "$40^\\circ$"], "a": "B",
 "s": "Urinmalar va radiuslar hosil qilgan to'rtburchakda ikki burchak $90^\\circ$: $360^\\circ - 180^\\circ - 100^\\circ = 80^\\circ$.", "c": "360 - 180 - 100 == 80"},
{"t": "mc", "q": "$ABC$ uchburchak yuzi $36$. $D$ nuqta $BC$ da va $BD : DC = 2 : 1$; $E$ — $AD$ ning o'rtasi. $ABE$ uchburchak yuzini toping.", "fig": f26(), "o": ["$18$", "$9$", "$12$", "$6$"], "a": "C",
 "s": "$S_{ABD} = \\dfrac23 \\cdot 36 = 24$; $BE$ — $\\triangle ABD$ ning medianasi: $S_{ABE} = 12$.",
 "c": "(lambda A, B, C: (lambda D: abs(Triangle(A, B, (A + D)/2).area)/abs(Triangle(A, B, C).area)*36 == 12)(B + (C - B)*R(2,3)))(Point(2,5), Point(0,0), Point(9,0))"},
{"t": "mc", "q": "Teng yonli trapetsiyaning asoslari $7$ va $17$, diagonali yon tomoniga perpendikulyar. Trapetsiya yuzini toping.", "o": ["$12\\sqrt{15}$", "$60$", "$120$", "$24\\sqrt{15}$"], "a": "D",
 "s": "Yon tomon proyeksiyasi $5$, diagonal proyeksiyasi $12$; to'g'ri burchakli uchburchakda $h^2 = 5 \\cdot 12$, $h = 2\\sqrt{15}$. $S = 12 \\cdot 2\\sqrt{15} = 24\\sqrt{15}$.",
 "c": "(lambda h: (Point(17,0) - Point(5,h)).dot(Point(0,0) - Point(5,h)) == 0 and simplify(R(7 + 17, 2)*h - 24*sqrt(15)) == 0)(2*sqrt(15))"},
{"t": "mc", "q": "Tomoni $6$ ga teng muntazam oltiburchakka ichki chizilgan doira yuzini toping.", "o": ["$27\\pi$", "$36\\pi$", "$9\\pi$", "$18\\pi$"], "a": "A",
 "s": "Ichki aylana radiusi $\\dfrac{6\\sqrt3}{2} = 3\\sqrt3$, yuz $27\\pi$.", "c": "(6*sqrt(3)/2)**2*pi == 27*pi"},
{"t": "mc", "q": "Koordinatalar tekisligida $x^2 + y^2 \\le 4$ va $y \\ge |x|$ shartlar bilan berilgan soha yuzini toping.", "fig": f29(), "o": ["$2\\pi$", "$\\pi$", "$\\dfrac\\pi2$", "$4$"], "a": "B",
 "s": "$y = \\pm x$ chiziqlar orasidagi to'g'ri burchakli sektor — doiraning to'rtdan biri: $\\dfrac{4\\pi}{4} = \\pi$.",
 "c": "simplify(integrate(sqrt(4 - x**2) - Abs(x), (x, -sqrt(2), sqrt(2))) - pi) == 0"},
{"t": "mc", "q": "Silindrning asos radiusi $5$, balandligi $10$. Silindr o'qiga parallel va undan $3$ masofada o'tuvchi tekislik bilan kesilgan. Kesim yuzini toping.", "o": ["$100$", "$60$", "$80$", "$40$"], "a": "C",
 "s": "Kesim — to'g'ri to'rtburchak: asosdagi vatar $2\\sqrt{25 - 9} = 8$, yuz $8 \\cdot 10 = 80$.", "c": "2*sqrt(25 - 9)*10 == 80"},
{"t": "mc", "q": "$40$ o'quvchidan $25$ tasi futbol, $18$ tasi basketbol, $10$ tasi voleybol o'ynaydi; futbol va basketbolni $8$ tasi, futbol va voleybolni $5$ tasi, basketbol va voleybolni $4$ tasi, uchalasini $2$ tasi o'ynaydi. Hech qaysi o'yinni o'ynamaydiganlar nechta?", "o": ["$4$", "$0$", "$6$", "$2$"], "a": "D",
 "s": "$|F \\cup B \\cup V| = 25 + 18 + 10 - 8 - 5 - 4 + 2 = 38$; $40 - 38 = 2$.", "c": "40 - (25 + 18 + 10 - 8 - 5 - 4 + 2) == 2"},
{"t": "mc", "q": "Raqamlari chapdan o'ngga qat'iy o'sib boradigan nechta besh xonali son bor?", "o": ["$126$", "$252$", "$120$", "$84$"], "a": "A",
 "s": "Raqamlar $1$–$9$ dan tanlanadi ($0$ birinchi bo'la olmaydi va boshqa o'rinda ham kelmaydi), tartib yagona: $C_9^5 = 126$.",
 "c": "len([m for m in range(10000, 100000) if list(str(m)) == sorted(set(str(m))) and len(set(str(m))) == 5]) == 126"},
{"t": "match", "stem": "Topshiriqlar (33–35) va javob variantlarini (A–F) o'zaro moslashtiring. $SABCD$ muntazam to'rtburchakli piramidaning barcha qirralari $4$ ga teng.",
 "o": ["$2\\sqrt3$", "$16\\sqrt2$", "$\\dfrac{32\\sqrt2}{3}$", "$4\\sqrt3$", "$2\\sqrt2$", "$16 + 16\\sqrt3$"],
 "qs": [
  {"q": "Piramida balandligini toping.", "a": "E", "s": "Asos diagonalining yarmi $2\\sqrt2$; $h = \\sqrt{16 - 8} = 2\\sqrt2$.", "c": "sqrt(16 - 8) == 2*sqrt(2)"},
  {"q": "Piramidaning to'la sirti yuzini toping.", "a": "F", "s": "Asos $16$, yon yoqlar $4 \\cdot 4\\sqrt3 = 16\\sqrt3$.", "c": "simplify(16 + 4*Triangle(Point(0,0), Point(4,0), Point(2, 2*sqrt(3))).area - (16 + 16*sqrt(3))) == 0"},
  {"q": "Piramida hajmini toping.", "a": "C", "s": "$V = \\dfrac13 \\cdot 16 \\cdot 2\\sqrt2 = \\dfrac{32\\sqrt2}3$.", "c": "R(1,3)*16*2*sqrt(2) == 32*sqrt(2)/3"},
 ]},
{"t": "open", "q": "$x^2 - y^2 = 45$ tenglamaning natural sonlardagi yechimlari $(x; y)$ qaraladi.",
 "pa": ("a) Yechimlar juftlari nechta?", "$3$", "3"),
 "pb": ("b) $x$ ning eng katta qiymatini toping.", "$23$", "23"),
 "s": "$(x - y)(x + y) = 45$: $1 \\cdot 45$, $3 \\cdot 15$, $5 \\cdot 9$ — juftlar $(23; 22)$, $(9; 6)$, $(7; 2)$. a) $3$. b) $23$.",
 "c": "(lambda S: len(S) == 3 and max(p for p, q in S) == 23)([(p, q) for p in range(1, 60) for q in range(1, 60) if p*p - q*q == 45])"},
{"t": "open", "q": "$2\\sin^2 x + 3\\cos x = 0$ tenglama berilgan.",
 "pa": ("a) Tenglamaning $[0; 2\\pi]$ oraliqdagi ildizlari nechta?", "$2$", "2"),
 "pb": ("b) Shu ildizlar yig'indisini toping.", "$2\\pi$", "2*pi"),
 "s": "$2\\cos^2 x - 3\\cos x - 2 = 0$: $\\cos x = -\\dfrac12$ ($\\cos x = 2$ mumkin emas). Ildizlar $\\dfrac{2\\pi}3, \\dfrac{4\\pi}3$. a) $2$. b) $2\\pi$.",
 "c": "len(roots_in(2*sin(x)**2 + 3*cos(x), 0, 2*pi)) == 2 and close(sum(roots_in(2*sin(x)**2 + 3*cos(x), 0, 2*pi)), 2*pi)"},
{"t": "open", "q": "$f(x) = x^3 + x$ funksiya va unga teskari $f^{-1}$ funksiya berilgan.",
 "pa": ("a) $f^{-1}(10)$ ni toping.", "$2$", "2"),
 "pb": ("b) $\\left(f^{-1}\\right)'(10)$ ni toping.", "$\\dfrac{1}{13}$", "R(1,13)"),
 "s": "a) $x^3 + x = 10$ — $f$ o'suvchi, yagona ildiz $x = 2$. b) $\\left(f^{-1}\\right)'(10) = \\dfrac{1}{f'(2)} = \\dfrac{1}{13}$.",
 "c": "[r for r in solve(x**3 + x - 10, x) if r.is_real] == [2] and 1/diff(x**3 + x, x).subs(x, 2) == R(1,13)"},
{"t": "open", "q": "$y = x^3 - 3x$ funksiya grafigiga $y = 9x$ to'g'ri chiziqqa parallel urinmalar o'tkazilgan.",
 "pa": ("a) Bunday urinmalar nechta?", "$2$", "2"),
 "pb": ("b) Urinmalar $Oy$ o'qini kesadigan ordinatalardan musbatini toping.", "$16$", "16"),
 "s": "$3x^2 - 3 = 9$, $x = \\pm2$. a) $2$ ta. b) $x = -2$: $y = -2$, urinma $y = 9x + 16$; $x = 2$: $y = 9x - 16$. Musbati $16$.",
 "c": "sorted(solve(3*x**2 - 3 - 9, x)) == [-2, 2] and ((x**3 - 3*x) - 9*x).subs(x, -2) == 16 and ((x**3 - 3*x) - 9*x).subs(x, 2) == -16"},
{"t": "open", "q": "Rasmda birinchi chorakda $y = x$ va $y = x^3$ chiziqlar bilan chegaralangan soha shtrixlangan.", "fig": f40(),
 "pa": ("a) Soha yuzini toping.", "$\\dfrac14$", "R(1,4)"),
 "pb": ("b) Sohani $Ox$ o'qi atrofida aylantirishdan hosil bo'lgan jism hajmini toping.", "$\\dfrac{4\\pi}{21}$", "4*pi/21"),
 "s": "a) $\\displaystyle\\int_0^1 (x - x^3)\\,dx = \\dfrac14$. b) $\\pi\\displaystyle\\int_0^1 (x^2 - x^6)\\,dx = \\pi\\left(\\dfrac13 - \\dfrac17\\right) = \\dfrac{4\\pi}{21}$.",
 "c": "integrate(x - x**3, (x, 0, 1)) == R(1,4) and pi*integrate(x**2 - x**6, (x, 0, 1)) == 4*pi/21"},
{"t": "open", "q": "Uchburchakning ikki tomoni $6$ va $10$, ular orasidagi burchak $120^\\circ$.",
 "pa": ("a) Uchinchi tomonni toping.", "$14$", "14"),
 "pb": ("b) Uchburchak yuzini toping.", "$15\\sqrt3$", "15*sqrt(3)"),
 "s": "a) $c^2 = 36 + 100 + 60 = 196$, $c = 14$. b) $S = \\dfrac12 \\cdot 6 \\cdot 10 \\cdot \\dfrac{\\sqrt3}2 = 15\\sqrt3$.",
 "c": "sqrt(36 + 100 - 120*cos(120*deg)) == 14 and simplify(30*sin(120*deg) - 15*sqrt(3)) == 0"},
{"t": "open", "q": "To'g'ri burchakli uchburchakning katetlari $15$ va $20$.",
 "pa": ("a) Gipotenuzaga tushirilgan medianani toping.", "$\\dfrac{25}{2}$", "R(25,2)"),
 "pb": ("b) To'g'ri burchak bissektrisasining uzunligini toping.", "$\\dfrac{60\\sqrt2}{7}$", "60*sqrt(2)/7"),
 "s": "a) Mediana gipotenuzaning yarmi: $\\dfrac{25}2$. b) $l = \\dfrac{2ab\\cos 45^\\circ}{a + b} = \\dfrac{600 \\cdot \\frac{\\sqrt2}2}{35} = \\dfrac{60\\sqrt2}7$.",
 "c": "(lambda D: simplify(Point(0,0).distance(D) - 60*sqrt(2)/7) == 0)(Line(Point(0,0), Point(1,1)).intersection(Line(Point(15,0), Point(0,20)))[0]) and Point(0,0).distance(Point(R(15,2), 10)) == R(25,2)"},
{"t": "open", "q": "Radiusi $13$ bo'lgan aylanada uzunligi $24$ ga teng $AB$ vatar o'tkazilgan.",
 "pa": ("a) Markazdan vatargacha masofani toping.", "$5$", "5"),
 "pb": ("b) Kichik yoy o'rtasidan vatargacha masofani toping.", "$8$", "8"),
 "s": "a) $\\sqrt{169 - 144} = 5$. b) $13 - 5 = 8$.", "c": "sqrt(169 - 144) == 5 and 13 - sqrt(169 - 144) == 8"},
{"t": "open", "q": "Radiusi $6$ bo'lgan shar silindrga ichki chizilgan (shar silindrning ikkala asosiga va yon sirtiga urinadi).",
 "pa": ("a) Silindr hajmining shar hajmiga nisbatini toping.", "$\\dfrac32$", "R(3,2)"),
 "pb": ("b) Silindrning to'la sirti yuzini toping.", "$216\\pi$", "216*pi"),
 "s": "Silindr: $r = 6$, $h = 12$. a) $\\dfrac{432\\pi}{288\\pi} = \\dfrac32$. b) $2\\pi \\cdot 36 + 2\\pi \\cdot 6 \\cdot 12 = 216\\pi$.",
 "c": "(pi*36*12)/(R(4,3)*pi*216) == R(3,2) and 2*pi*36 + 2*pi*6*12 == 216*pi"},
{"t": "open", "q": "Daryo bo'yidagi to'g'ri to'rtburchak shaklidagi maydon uch tomondan $200$ m panjara bilan o'raladi (daryo tomoni o'ralmaydi). Maydon yuzi eng katta bo'lishi kerak.",
 "pa": ("a) Eng katta yuzni toping ($\\text{m}^2$).", "$5000$", "5000"),
 "pb": ("b) Daryoga parallel tomon uzunligini toping (m).", "$100$", "100"),
 "s": "Daryoga perpendikulyar tomon $x$: $S = x(200 - 2x)$, $S' = 200 - 4x = 0$, $x = 50$. a) $50 \\cdot 100 = 5000$. b) $100$ m.",
 "c": "solve(diff(x*(200 - 2*x), x), x) == [50] and (x*(200 - 2*x)).subs(x, 50) == 5000"},
]}
