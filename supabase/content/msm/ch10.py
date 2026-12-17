# 10-bob. Funksiyalar. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 10, "title": "Funksiyalar",
"topics": [
{"code": "10.1", "title": "Tekislikda koordinatalar sistemasi",
 "theory": [
  ("p", "Tekislikdagi har bir nuqta $(x; y)$ koordinatalar juftligi bilan aniqlanadi. $Ox$ — abssissalar o'qi, $Oy$ — ordinatalar o'qi."),
  ("f", "d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}, \\qquad M\\left(\\frac{x_1 + x_2}{2}; \\frac{y_1 + y_2}{2}\\right)"),
  ("rule", "Choraklar: I — $x > 0, y > 0$; II — $x < 0, y > 0$; III — $x < 0, y < 0$; IV — $x > 0, y < 0$. $Ox$ o'qidagi nuqtada $y = 0$, $Oy$ o'qidagi nuqtada $x = 0$."),
 ],
 "examples": [
  ("$A(1; 2)$ va $B(7; 10)$ orasidagi masofani toping.", ["$\\sqrt{6^2 + 8^2} = \\sqrt{100}$.", "$10$."], "$10$"),
  ("$A(-2; 5)$ va $B(4; -1)$ kesmaning o'rtasini toping.", ["$x = \\dfrac{-2 + 4}{2} = 1$.", "$y = \\dfrac{5 - 1}{2} = 2$."], "$(1; 2)$"),
 ],
 "practice": [
  ("$A(-3; 1)$ va $B(1; 4)$ orasidagi masofa?", ["$4$", "$5$", "$7$", "$\\sqrt{7}$"], "B", "$\\sqrt{16 + 9} = 5$.", "math.hypot(1 + 3, 4 - 1) == 5"),
  ("$(-4; -7)$ nuqta qaysi chorakda yotadi?", ["I", "II", "III", "IV"], "C", "Ikkala koordinata manfiy.", "-4 < 0 and -7 < 0"),
  ("$A(2; -3)$, $B(8; 5)$ kesma o'rtasining koordinatalari yig'indisini toping.", ["$5$", "$6$", "$7$", "$12$"], "B", "O'rtasi $(5; 1)$; yig'indi $6$.", "F(2 + 8, 2) + F(-3 + 5, 2) == 6"),
  ("$(3; 4)$ nuqtadan koordinatalar boshigacha masofa?", ["$5$", "$7$", "$25$", "$\\sqrt{7}$"], "A", "$\\sqrt{9 + 16} = 5$.", "math.hypot(3, 4) == 5"),
  ("$(5; -2)$ nuqtaga $Ox$ o'qiga nisbatan simmetrik nuqta qaysi?", ["$(-5; -2)$", "$(5; 2)$", "$(-5; 2)$", "$(2; 5)$"], "B", "$Ox$ ga nisbatan simmetriyada $y$ ning ishorasi o'zgaradi.", "True"),
  ("$A(1; 1)$, $B(4; 5)$, $C(4; 1)$ uchburchakning perimetrini toping.", ["$10$", "$12$", "$14$", "$9$"], "B", "$AC = 3$, $BC = 4$, $AB = 5$; $3 + 4 + 5 = 12$.", "math.hypot(3, 4) + 3 + 4 == 12"),
 ]},
{"code": "10.2", "title": "Chiziqli funksiya",
 "theory": [
  ("p", "$y = kx + b$ ko'rinishidagi funksiya chiziqli funksiya deyiladi; grafigi to'g'ri chiziq. $k$ — burchak koeffitsiyenti, $b$ — $Oy$ o'qini kesish nuqtasi $(0; b)$."),
  ("ul", ["$k > 0$ — o'suvchi, $k < 0$ — kamayuvchi, $k = 0$ — o'zgarmas.", "$y = k_1x + b_1$ va $y = k_2x + b_2$ parallel: $k_1 = k_2$, $b_1 \\ne b_2$.", "Perpendikulyar: $k_1 k_2 = -1$.", "Ikki nuqtadan o'tuvchi to'g'ri chiziq: $k = \\dfrac{y_2 - y_1}{x_2 - x_1}$."]),
  ("rule", "Grafikning $Ox$ o'qi bilan kesishishi: $y = 0$ deb $x$ ni toping; $Oy$ bilan — $x = 0$ deb $y$ ni toping."),
 ],
 "examples": [
  ("$(1; 3)$ va $(3; 7)$ nuqtalardan o'tuvchi to'g'ri chiziq tenglamasini toping.", ["$k = \\dfrac{7 - 3}{3 - 1} = 2$.", "$3 = 2 \\cdot 1 + b$, $b = 1$: $y = 2x + 1$."], "$y = 2x + 1$"),
  ("$y = -3x + 6$ grafigi $Ox$ o'qini qayerda kesadi?", ["$0 = -3x + 6$.", "$x = 2$."], "$(2; 0)$"),
 ],
 "practice": [
  ("$y = 4x - 8$ grafigi $Ox$ o'qini qaysi nuqtada kesadi?", ["$(2; 0)$", "$(-2; 0)$", "$(0; -8)$", "$(8; 0)$"], "A", "$4x - 8 = 0$, $x = 2$.", "solve(4*x - 8, x) == [2]"),
  ("$(0; 2)$ va $(4; 10)$ nuqtalardan o'tuvchi to'g'ri chiziqning burchak koeffitsiyenti?", ["$2$", "$4$", "$\\dfrac{1}{2}$", "$8$"], "A", "$\\dfrac{10 - 2}{4 - 0} = 2$.", "F(10 - 2, 4 - 0) == 2"),
  ("Qaysi to'g'ri chiziq $y = 3x - 1$ ga parallel?", ["$y = -3x - 1$", "$y = 3x + 5$", "$y = \\dfrac{1}{3}x$", "$y = -\\dfrac{1}{3}x + 1$"], "B", "Burchak koeffitsiyenti bir xil ($3$), ozod had har xil.", "True"),
  ("$y = 2x + 1$ va $y = -x + 7$ to'g'ri chiziqlar kesishish nuqtasining ordinatasini toping.", ["$2$", "$3$", "$5$", "$7$"], "C", "$2x + 1 = -x + 7$, $x = 2$, $y = 5$.", "solve([y - 2*x - 1, y + x - 7], [x, y]) == {x: 2, y: 5}"),
  ("$y = kx + 3$ grafigi $(2; 11)$ nuqtadan o'tadi. $k$ ni toping.", ["$3$", "$4$", "$5$", "$7$"], "B", "$11 = 2k + 3$.", "solve(2*a + 3 - 11, a) == [4]"),
  ("$y = 2x - 5$ ga perpendikulyar to'g'ri chiziqning burchak koeffitsiyenti?", ["$2$", "$-2$", "$\\dfrac{1}{2}$", "$-\\dfrac{1}{2}$"], "D", "$k_1 k_2 = -1$: $k_2 = -\\dfrac{1}{2}$.", "2*F(-1,2) == -1"),
 ]},
{"code": "10.3", "title": "Kvadratik funksiya",
 "theory": [
  ("p", "$y = ax^2 + bx + c$ ($a \\ne 0$) — kvadratik funksiya; grafigi parabola. $a > 0$ da tarmoqlari yuqoriga, $a < 0$ da pastga qaragan."),
  ("f", "x_0 = -\\frac{b}{2a}, \\qquad y_0 = y(x_0) = -\\frac{D}{4a}"),
  ("ul", ["$(x_0; y_0)$ — parabola uchi; $x = x_0$ — simmetriya o'qi.", "$a > 0$ da eng kichik qiymat $y_0$; $a < 0$ da eng katta qiymat $y_0$.", "$Ox$ bilan kesishish nuqtalari — $ax^2 + bx + c = 0$ ning ildizlari."]),
  ("rule", "Qiymatlar to'plami: $a > 0$ bo'lsa $[y_0; +\\infty)$, $a < 0$ bo'lsa $(-\\infty; y_0]$."),
 ],
 "examples": [
  ("$y = x^2 - 6x + 5$ parabola uchini toping.", ["$x_0 = \\dfrac{6}{2} = 3$.", "$y_0 = 9 - 18 + 5 = -4$."], "$(3; -4)$"),
  ("$y = -2x^2 + 8x - 1$ ning eng katta qiymatini toping.", ["$x_0 = -\\dfrac{8}{-4} = 2$.", "$y_0 = -8 + 16 - 1 = 7$."], "$7$"),
 ],
 "practice": [
  ("$y = x^2 + 4x + 1$ parabola uchining abssissasini toping.", ["$2$", "$-2$", "$4$", "$-4$"], "B", "$x_0 = -\\dfrac{4}{2} = -2$.", "F(-4, 2) == -2"),
  ("$y = x^2 - 2x - 3$ ning eng kichik qiymati?", ["$-3$", "$-4$", "$1$", "$0$"], "B", "$x_0 = 1$, $y_0 = 1 - 2 - 3 = -4$.", "min(t*t - 2*t - 3 for t in range(-10, 10)) == -4"),
  ("$y = x^2 - 5x + 6$ grafigi $Ox$ o'qini qaysi nuqtalarda kesadi?", ["$x = 2$ va $x = 3$", "$x = -2$ va $x = -3$", "$x = 1$ va $x = 6$", "kesmaydi"], "A", "$x^2 - 5x + 6 = 0$.", "set(solve(x**2 - 5*x + 6, x)) == {2, 3}"),
  ("$y = -x^2 + 6x$ funksiyaning qiymatlar to'plami?", ["$(-\\infty; 9]$", "$[9; +\\infty)$", "$(-\\infty; 3]$", "$(-\\infty; +\\infty)$"], "A", "$a < 0$, $y_0 = -9 + 18 = 9$.", "max(-t*t + 6*t for t in range(-10, 20)) == 9"),
  ("$y = 2x^2 - 8x + 3$ grafigining simmetriya o'qi qaysi?", ["$x = 2$", "$x = -2$", "$x = 4$", "$x = 8$"], "A", "$x_0 = \\dfrac{8}{4} = 2$.", "F(8, 4) == 2"),
  ("$y = x^2 + bx + 9$ parabola $Ox$ o'qiga urinadi ($b > 0$). $b$ ni toping.", ["$3$", "$6$", "$9$", "$18$"], "B", "$D = b^2 - 36 = 0$.", "[r for r in solve(a**2 - 36, a) if r > 0] == [6]"),
 ]},
{"code": "10.4", "title": "Teskari funksiya",
 "theory": [
  ("p", "Agar $y = f(x)$ funksiya har bir qiymatni faqat bir marta qabul qilsa (o'zaro bir qiymatli bo'lsa), unga teskari funksiya $x = f^{-1}(y)$ mavjud."),
  ("rule", "Teskari funksiyani topish: $y = f(x)$ dan $x$ ni $y$ orqali ifodalang, keyin $x$ va $y$ harflarini almashtiring."),
  ("p", "$f$ va $f^{-1}$ grafiklari $y = x$ to'g'ri chiziqqa nisbatan simmetrik. $f$ ning aniqlanish sohasi $f^{-1}$ ning qiymatlar to'plami bo'ladi va aksincha."),
 ],
 "examples": [
  ("$y = 2x - 6$ ga teskari funksiyani toping.", ["$x = \\dfrac{y + 6}{2}$.", "Harflarni almashtiramiz: $y = \\dfrac{x + 6}{2} = \\dfrac{x}{2} + 3$."], "$y = \\dfrac{x}{2} + 3$"),
  ("$f(x) = \\dfrac{x + 1}{x - 2}$ uchun $f^{-1}(3)$ ni toping.", ["$f(x) = 3$ tenglamani yechamiz: $x + 1 = 3x - 6$.", "$x = 3{,}5$."], "$3{,}5$"),
 ],
 "practice": [
  ("$y = 3x + 2$ ga teskari funksiya qaysi?", ["$y = \\dfrac{x - 2}{3}$", "$y = \\dfrac{x + 2}{3}$", "$y = 3x - 2$", "$y = \\dfrac{1}{3x + 2}$"], "A", "$x = \\dfrac{y - 2}{3}$.", "simplify(3*((x - 2)/3) + 2 - x) == 0"),
  ("$f(x) = 5x - 4$ bo'lsa, $f^{-1}(11)$ ni toping.", ["$3$", "$51$", "$\\dfrac{7}{5}$", "$-3$"], "A", "$5x - 4 = 11$, $x = 3$.", "solve(5*x - 4 - 11, x) == [3]"),
  ("$y = \\dfrac{1}{x}$ ga teskari funksiya qaysi?", ["$y = x$", "$y = \\dfrac{1}{x}$", "$y = -\\dfrac{1}{x}$", "$y = x^2$"], "B", "$x = \\dfrac{1}{y}$ — o'ziga teskari.", "simplify(1/(1/x) - x) == 0"),
  ("$f(x) = \\dfrac{2x - 1}{x + 3}$ bo'lsa, $f^{-1}(1)$ ni toping.", ["$4$", "$-4$", "$2$", "$\\dfrac{1}{4}$"], "A", "$2x - 1 = x + 3$, $x = 4$.", "solve((2*x - 1)/(x + 3) - 1, x) == [4]"),
  ("$y = x^3 + 1$ ga teskari funksiya qaysi?", ["$y = \\sqrt[3]{x - 1}$", "$y = \\sqrt[3]{x} - 1$", "$y = x^3 - 1$", "$y = \\dfrac{1}{x^3 + 1}$"], "A", "$x^3 = y - 1$, $x = \\sqrt[3]{y - 1}$.", "all(close(((t**3 + 1) - 1)**(1/3), t) for t in (1, 2, 3))"),
  ("$f(x) = 2x + 1$, $g$ — unga teskari. $g(f(5))$ nechaga teng?", ["$5$", "$11$", "$2$", "$10$"], "A", "Funksiya va teskarisining kompozitsiyasi argumentni o'zgartirmaydi.", "F((2*5 + 1) - 1, 2) == 5"),
 ]},
{"code": "10.5", "title": "Aralash tipdagi masalalar",
 "theory": [
  ("p", "Funksiyalarga oid aralash masalalar: aniqlanish sohasi, qiymatlar to'plami, juft-toqlik va grafiklarning kesishishi."),
  ("ul", ["Aniqlanish sohasi: maxraj $\\ne 0$, juft darajali ildiz ostidagi ifoda $\\ge 0$.", "Juft funksiya: $f(-x) = f(x)$ (grafigi $Oy$ ga simmetrik). Toq funksiya: $f(-x) = -f(x)$ (koordinata boshiga simmetrik).", "Grafiklar kesishishi: $f(x) = g(x)$ tenglamani yeching."]),
  ("rule", "Aniqlanish sohasida bir nechta shart bo'lsa, ularning hammasini birga (kesishmasini) oling."),
 ],
 "examples": [
  ("$y = \\sqrt{x - 2} + \\dfrac{1}{x - 5}$ ning aniqlanish sohasini toping.", ["$x - 2 \\ge 0$ va $x \\ne 5$.", "$[2; 5) \\cup (5; +\\infty)$."], "$[2; 5) \\cup (5; +\\infty)$"),
  ("$f(x) = x^3 - x$ juftmi, toqmi?", ["$f(-x) = -x^3 + x = -(x^3 - x)$.", "$f(-x) = -f(x)$."], "Toq"),
 ],
 "practice": [
  ("$y = \\dfrac{3}{x^2 - 4}$ ning aniqlanish sohasiga qaysi son kirmaydi?", ["$0$", "$2$", "$1$", "$4$"], "B", "$x^2 - 4 \\ne 0$, $x \\ne \\pm 2$.", "set(solve(x**2 - 4, x)) == {2, -2}"),
  ("$y = \\sqrt{6 - 2x}$ ning aniqlanish sohasi?", ["$x \\le 3$", "$x \\ge 3$", "$x \\le 6$", "$x < 3$"], "A", "$6 - 2x \\ge 0$.", "ineq(6 - 2*x >= 0) == Interval(-oo, 3)"),
  ("Qaysi funksiya juft?", ["$y = x^3$", "$y = x^2 + 1$", "$y = x + 1$", "$y = \\dfrac{1}{x}$"], "B", "$(-x)^2 + 1 = x^2 + 1$.", "simplify(((-x)**2 + 1) - (x**2 + 1)) == 0"),
  ("$y = x^2$ va $y = x + 2$ grafiklari nechta nuqtada kesishadi?", ["$0$", "$1$", "$2$", "$3$"], "C", "$x^2 - x - 2 = 0$: $x = 2$ va $x = -1$.", "len(solve(x**2 - x - 2, x)) == 2"),
  ("$f(x) = x^2 - 3x$ bo'lsa, $f(f(1))$ ni toping.", ["$-2$", "$10$", "$4$", "$-10$"], "B", "$f(1) = -2$; $f(-2) = 4 + 6 = 10$.", "(lambda f: f(f(1)))(lambda t: t*t - 3*t) == 10"),
  ("$y = \\sqrt{x + 1} + \\sqrt{3 - x}$ ning aniqlanish sohasidagi butun sonlar nechta?", ["$3$", "$4$", "$5$", "$6$"], "C", "$[-1; 3]$: $-1, 0, 1, 2, 3$.", "len([k for k in range(-10, 10) if k + 1 >= 0 and 3 - k >= 0]) == 5"),
 ]},
]}
