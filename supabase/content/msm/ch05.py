# 5-bob. Tengsizliklar. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 5, "title": "Tengsizliklar",
"groups": [("5.3", "Oraliqlar usuli")],
"topics": [
{"code": "5.1", "title": "Chiziqli tengsizliklar",
 "theory": [
  ("p", "$ax + b > 0$ (yoki $<$, $\\ge$, $\\le$) ko'rinishidagi tengsizlik chiziqli tengsizlik deyiladi. U tenglama kabi yechiladi, faqat bitta muhim qoida bor:"),
  ("rule", "Tengsizlikning ikkala tomonini <b>manfiy</b> songa ko'paytirsak yoki bo'lsak, tengsizlik belgisi <b>teskarisiga</b> o'zgaradi: $-2x > 6 \\Rightarrow x < -3$."),
  ("p", "Javob oraliq ko'rinishida yoziladi: $x > 3$ — $(3; +\\infty)$; $x \\le -1$ — $(-\\infty; -1]$."),
 ],
 "examples": [
  ("$3x - 7 > 5x + 1$ ni yeching.", ["$3x - 5x > 1 + 7$, $-2x > 8$.", "Manfiyga bo'lamiz, belgi o'zgaradi: $x < -4$."], "$(-\\infty; -4)$"),
  ("$\\dfrac{x - 1}{2} \\le \\dfrac{x + 2}{3}$ ning eng katta butun yechimini toping.", ["$6$ ga ko'paytiramiz: $3x - 3 \\le 2x + 4$.", "$x \\le 7$; eng katta butun yechim $7$."], "$7$"),
 ],
 "practice": [
  ("$5x + 3 < 2x - 9$ ni yeching.", ["$x < -4$", "$x > -4$", "$x < 4$", "$x < -2$"], "A", "$3x < -12$.", "ineq(5*x + 3 < 2*x - 9) == Interval.open(-oo, -4)"),
  ("$-3x \\ge 12$ ni yeching.", ["$x \\ge -4$", "$x \\le -4$", "$x \\ge 4$", "$x \\le 4$"], "B", "$-3$ ga bo'lamiz, belgi o'zgaradi: $x \\le -4$.", "ineq(-3*x >= 12) == Interval(-oo, -4)"),
  ("$2(x - 3) > 3x - 4$ ning eng katta butun yechimini toping.", ["$-1$", "$-2$", "$-3$", "$0$"], "C", "$2x - 6 > 3x - 4$, $-x > 2$, $x < -2$; eng katta butun $-3$.", "ineq(2*(x - 3) > 3*x - 4) == Interval.open(-oo, -2)"),
  ("$\\dfrac{2x + 1}{3} \\ge x - 1$ ning natural yechimlari nechta?", ["$2$", "$3$", "$4$", "$5$"], "C", "$2x + 1 \\ge 3x - 3$, $x \\le 4$: $1, 2, 3, 4$.", "len([k for k in range(1, 20) if F(2*k + 1, 3) >= k - 1]) == 4"),
  ("$7 - 2x \\le 1$ ni yeching.", ["$x \\le 3$", "$x \\ge 3$", "$x \\ge -3$", "$x \\le 4$"], "B", "$-2x \\le -6$, $x \\ge 3$.", "ineq(7 - 2*x <= 1) == Interval(3, oo)"),
  ("$0{,}5x - 2 > 0{,}2x + 1$ ni yeching.", ["$x > 10$", "$x > 1$", "$x < 10$", "$x > 3$"], "A", "$0{,}3x > 3$.", "ineq(Rational(1,2)*x - 2 > Rational(1,5)*x + 1) == Interval.open(10, oo)"),
 ]},
{"code": "5.2", "title": "Chiziqli tengsizliklar sistemasi",
 "theory": [
  ("p", "Tengsizliklar sistemasining yechimi — sistemadagi har bir tengsizlikni qanoatlantiradigan qiymatlar, ya'ni yechimlar oraliqlarining <b>kesishmasi</b>."),
  ("rule", "Har bir tengsizlikni alohida yeching, natijalarni son o'qida belgilang va umumiy qismini oling. Umumiy qism bo'lmasa, sistemaning yechimi yo'q."),
  ("p", "Qo'sh tengsizlik $a < f(x) < b$ — sistemaning qisqa yozuvi; uni barcha qismlarga bir xil amal qo'llab yechish mumkin."),
 ],
 "examples": [
  ("$\\begin{cases} 2x - 1 > 3 \\\\ x + 4 \\le 9 \\end{cases}$ ni yeching.", ["$x > 2$ va $x \\le 5$.", "Kesishma: $(2; 5]$."], "$(2; 5]$"),
  ("$-3 < 2x + 1 \\le 7$ ni yeching.", ["Hamma qismdan $1$ ni ayiramiz: $-4 < 2x \\le 6$.", "$2$ ga bo'lamiz: $-2 < x \\le 3$."], "$(-2; 3]$"),
 ],
 "practice": [
  ("$\\begin{cases} x - 2 > 0 \\\\ 3x < 18 \\end{cases}$ sistemaning butun yechimlari nechta?", ["$2$", "$3$", "$4$", "$5$"], "B", "$2 < x < 6$: $3, 4, 5$.", "len([k for k in range(-20, 20) if k - 2 > 0 and 3*k < 18]) == 3"),
  ("$-1 \\le 3x + 2 < 11$ ni yeching.", ["$[-1; 3)$", "$(-1; 3]$", "$[-1; 3]$", "$[1; 3)$"], "A", "$-3 \\le 3x < 9$, $-1 \\le x < 3$.", "ineq(3*x + 2 >= -1).intersect(ineq(3*x + 2 < 11)) == Interval.Ropen(-1, 3)"),
  ("$\\begin{cases} 2x + 3 \\ge 7 \\\\ 5 - x > 0 \\end{cases}$ sistemaning yechimlari ichidagi eng kichik butun son?", ["$1$", "$2$", "$3$", "$5$"], "B", "$x \\ge 2$ va $x < 5$; eng kichik butun $2$.", "min(k for k in range(-20, 20) if 2*k + 3 >= 7 and 5 - k > 0) == 2"),
  ("$\\begin{cases} x > 4 \\\\ x < 1 \\end{cases}$ sistemaning yechimi qanday?", ["$(1; 4)$", "$(-\\infty; 1) \\cup (4; +\\infty)$", "yechim yo'q", "$(4; +\\infty)$"], "C", "Ikki oraliq kesishmaydi.", "Interval.open(4, oo).intersect(Interval.open(-oo, 1)) == sp.EmptySet"),
  ("$\\begin{cases} 3(x - 1) \\le 2x + 1 \\\\ \\dfrac{x}{2} > 1 \\end{cases}$ ning butun yechimlari yig'indisini toping.", ["$7$", "$9$", "$12$", "$5$"], "A", "Birinchisi: $3x - 3 \\le 2x + 1$, $x \\le 4$. Ikkinchisi: $x > 2$. Butun yechimlar $3$ va $4$, yig'indisi $7$.", "sum(k for k in range(-10, 10) if 3*(k - 1) <= 2*k + 1 and F(k, 2) > 1) == 7"),
  ("$-5 < 1 - 2x < 3$ ni yeching.", ["$(-1; 3)$", "$(-3; 1)$", "$(1; 3)$", "$(-1; 2)$"], "A", "$-6 < -2x < 2$; $-2$ ga bo'lamiz, belgilar o'zgaradi: $-1 < x < 3$.", "ineq(1 - 2*x > -5).intersect(ineq(1 - 2*x < 3)) == Interval.open(-1, 3)"),
 ]},
{"code": "5.3", "group": "5.3", "title": "Oraliqlar usuli",
 "theory": [
  ("p", "$\\dfrac{(x - a)(x - b)}{x - c} > 0$ kabi tengsizliklar oraliqlar usuli bilan yechiladi:"),
  ("ul", ["Barcha ko'paytuvchilarni nolga tenglab, nuqtalarni toping (surat — ildizlar, maxraj — teshik nuqtalar).", "Nuqtalarni son o'qiga qo'ying, ular o'qni oraliqlarga bo'ladi.", "Eng o'ngdagi oraliqdan boshlab ishoralarni aniqlang; har bir oddiy ildizdan o'tganda ishora o'zgaradi.", "Kerakli ishorali oraliqlarni yozing. Maxraj nollari hech qachon javobga kirmaydi."]),
  ("rule", "Juft darajali ko'paytuvchi (masalan, $(x - 2)^2$) nolidan o'tganda ishora o'zgarmaydi."),
 ],
 "examples": [
  ("$x^2 - x - 6 < 0$ ni yeching.", ["$(x - 3)(x + 2) < 0$; nuqtalar $-2$ va $3$.", "Ishoralar: $+, -, +$. Manfiy oraliq: $(-2; 3)$."], "$(-2; 3)$"),
  ("$\\dfrac{x - 1}{x + 3} \\ge 0$ ni yeching.", ["Nuqtalar: $1$ (kiradi) va $-3$ (maxraj, kirmaydi).", "Ishoralar: $+, -, +$."], "$(-\\infty; -3) \\cup [1; +\\infty)$"),
 ],
 "practice": [
  ("$x^2 - 9 > 0$ ni yeching.", ["$(-3; 3)$", "$(-\\infty; -3) \\cup (3; +\\infty)$", "$(3; +\\infty)$", "$(-\\infty; 3)$"], "B", "$(x - 3)(x + 3) > 0$.", "ineq(x**2 - 9 > 0) == Union(Interval.open(-oo, -3), Interval.open(3, oo))"),
  ("$x^2 - 5x + 4 \\le 0$ ning butun yechimlari nechta?", ["$2$", "$3$", "$4$", "$5$"], "C", "$[1; 4]$: $1, 2, 3, 4$.", "ineq(x**2 - 5*x + 4 <= 0) == Interval(1, 4)"),
  ("$\\dfrac{x + 2}{x - 4} < 0$ ni yeching.", ["$(-2; 4)$", "$[-2; 4)$", "$(-\\infty; -2)$", "$(4; +\\infty)$"], "A", "Nuqtalar $-2$ va $4$; manfiy oraliq o'rtada.", "ineq((x + 2)/(x - 4) < 0) == Interval.open(-2, 4)"),
  ("$(x - 1)(x + 2)(x - 5) > 0$ ning yechimi qaysi?", ["$(-2; 1) \\cup (5; +\\infty)$", "$(-\\infty; -2) \\cup (1; 5)$", "$(1; 5)$", "$(-2; 5)$"], "A", "Nuqtalar $-2, 1, 5$; o'ngdan ishoralar: $+, -, +, -$.", "ineq((x - 1)*(x + 2)*(x - 5) > 0) == Union(Interval.open(-2, 1), Interval.open(5, oo))"),
  ("$(x - 3)^2(x + 1) \\le 0$ ni yeching.", ["$(-\\infty; -1]$", "$(-\\infty; -1] \\cup \\{3\\}$", "$[-1; 3]$", "$\\{3\\}$"], "B", "$(x - 3)^2 \\ge 0$, $x = 3$ da nol — u ham yechim.", "ineq((x - 3)**2*(x + 1) <= 0) == Union(Interval(-oo, -1), FiniteSet(3))"),
  ("$-x^2 + 4x > 0$ ning butun yechimlari yig'indisini toping.", ["$3$", "$6$", "$10$", "$4$"], "B", "$x(x - 4) < 0$: $(0; 4)$; $1 + 2 + 3 = 6$.", "ineq(-x**2 + 4*x > 0) == Interval.open(0, 4)"),
 ]},
{"code": "5.3.1", "group": "5.3", "title": "Parametrli tengsizliklar",
 "theory": [
  ("p", "Parametrli kvadrat tengsizliklarda ko'pincha \"barcha $x$ uchun bajariladi\" sharti so'raladi."),
  ("ul", ["$ax^2 + bx + c > 0$ barcha $x$ da: $a > 0$ va $D < 0$.", "$ax^2 + bx + c < 0$ barcha $x$ da: $a < 0$ va $D < 0$.", "$ax^2 + bx + c \\ge 0$ barcha $x$ da: $a > 0$ va $D \\le 0$."]),
  ("rule", "Bosh koeffitsiyentda parametr bo'lsa, $a = 0$ holini alohida tekshiring: unda tengsizlik chiziqli bo'lib qoladi."),
 ],
 "examples": [
  ("$m$ ning qanday qiymatlarida $x^2 + 4x + m > 0$ barcha $x$ da bajariladi?", ["$a = 1 > 0$; $D = 16 - 4m < 0$.", "$m > 4$."], "$m > 4$"),
  ("$k$ ning qanday qiymatlarida $x^2 - kx + 9 \\ge 0$ barcha $x$ da bajariladi?", ["$D = k^2 - 36 \\le 0$.", "$-6 \\le k \\le 6$."], "$[-6; 6]$"),
 ],
 "practice": [
  ("$a$ ning qanday qiymatlarida $x^2 - 6x + a > 0$ barcha $x$ da bajariladi?", ["$a > 9$", "$a \\ge 9$", "$a < 9$", "$a > 6$"], "A", "$D = 36 - 4a < 0$.", "ineq(36 - 4*x < 0) == Interval.open(9, oo)"),
  ("$x^2 + 2x + m \\ge 0$ barcha $x$ da bajarilishi uchun $m$ ning eng kichik qiymati?", ["$0$", "$1$", "$2$", "$-1$"], "B", "$D = 4 - 4m \\le 0$, $m \\ge 1$.", "ineq(4 - 4*x <= 0) == Interval(1, oo)"),
  ("$-x^2 + 4x + k < 0$ barcha $x$ da bajarilishi uchun $k$ qanday bo'lishi kerak?", ["$k < -4$", "$k > -4$", "$k < 4$", "$k < 0$"], "A", "$a = -1 < 0$; $D = 16 + 4k < 0$, $k < -4$.", "ineq(16 + 4*x < 0) == Interval.open(-oo, -4)"),
  ("$x^2 - mx + 4 > 0$ barcha $x$ da bajariladigan $m$ ning butun qiymatlari nechta?", ["$3$", "$4$", "$5$", "$7$"], "D", "$D = m^2 - 16 < 0$: $-4 < m < 4$. Butun qiymatlar $-3, -2, \\dots, 3$ — $7$ ta.", "len([m for m in range(-10, 10) if m*m - 16 < 0]) == 7"),
  ("$mx > 3$ tengsizlik $m < 0$ bo'lganda qanday yechiladi?", ["$x > \\dfrac{3}{m}$", "$x < \\dfrac{3}{m}$", "$x > 3m$", "yechim yo'q"], "B", "Manfiy $m$ ga bo'lganda belgi o'zgaradi.", "ineq(-2*x > 3) == Interval.open(-oo, Rational(-3, 2))"),
  ("$(a - 1)x^2 + 2x + 1 > 0$ tengsizlik $a = 1$ da qanday yechimga ega?", ["$x > -\\dfrac{1}{2}$", "$x < -\\dfrac{1}{2}$", "barcha $x$", "yechim yo'q"], "A", "$a = 1$ da: $2x + 1 > 0$.", "ineq(2*x + 1 > 0) == Interval.open(Rational(-1, 2), oo)"),
 ]},
{"code": "5.3.2", "group": "5.3", "title": "Shartli tengsizliklar",
 "theory": [
  ("p", "Bu turdagi masalalarda tengsizlik qo'shimcha shart bilan beriladi: yechimlar ichidan butun, natural, eng katta/eng kichik qiymat yoki yechimlar soni so'raladi."),
  ("rule", "Avval tengsizlikni to'liq yeching va javobni oraliq ko'rinishida yozing. Keyin shartni (butun son, musbat son va hokazo) shu oraliqqa qo'llang. Chegaraviy nuqtalar kirish-kirmasligiga e'tibor bering."),
 ],
 "examples": [
  ("$x^2 < 10$ tengsizlikni qanoatlantiradigan butun sonlar nechta?", ["$-\\sqrt{10} < x < \\sqrt{10}$, $\\sqrt{10} \\approx 3{,}16$.", "$-3, -2, \\dots, 3$ — $7$ ta."], "$7$"),
  ("$\\dfrac{x - 5}{x} \\le 0$ ning natural yechimlari yig'indisini toping.", ["Yechim: $(0; 5]$.", "$1 + 2 + 3 + 4 + 5 = 15$."], "$15$"),
 ],
 "practice": [
  ("$x^2 \\le 20$ ning butun yechimlari nechta?", ["$7$", "$8$", "$9$", "$10$"], "C", "$|x| \\le \\sqrt{20} \\approx 4{,}47$: $-4, \\dots, 4$.", "len([k for k in range(-10, 11) if k*k <= 20]) == 9"),
  ("$(x + 1)(x - 6) < 0$ ning eng katta butun yechimini toping.", ["$4$", "$5$", "$6$", "$7$"], "B", "$(-1; 6)$; eng kattasi $5$.", "max(k for k in range(-10, 20) if (k + 1)*(k - 6) < 0) == 5"),
  ("$\\dfrac{3 - x}{x + 2} \\ge 0$ ning butun yechimlari yig'indisi?", ["$3$", "$5$", "$6$", "$4$"], "B", "$(-2; 3]$: $-1 + 0 + 1 + 2 + 3 = 5$.", "sum(k for k in range(-10, 10) if k != -2 and F(3 - k, k + 2) >= 0) == 5"),
  ("$2x^2 - 7x + 3 < 0$ ning butun yechimlari nechta?", ["$1$", "$2$", "$3$", "$0$"], "B", "Ildizlar $0{,}5$ va $3$; $(0{,}5; 3)$: $1, 2$.", "len([k for k in range(-10, 10) if 2*k*k - 7*k + 3 < 0]) == 2"),
  ("$x^2 - 4x \\le 0$ ning musbat butun yechimlari ko'paytmasini toping.", ["$6$", "$24$", "$12$", "$0$"], "B", "$[0; 4]$: $1 \\cdot 2 \\cdot 3 \\cdot 4 = 24$.", "math.prod(k for k in range(1, 10) if k*k - 4*k <= 0) == 24"),
  ("$|x| < 3$ va $x^2 - x > 0$ ni birga qanoatlantiradigan butun sonlar nechta?", ["$2$", "$3$", "$4$", "$5$"], "B", "$(-3; 3)$ dagi butunlardan $x(x - 1) > 0$ bo'lganlar: $-2, -1, 2$.", "len([k for k in range(-2, 3) if k*k - k > 0]) == 3"),
 ]},
]}
