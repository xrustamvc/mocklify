# 11-bob. Ko'rsatkichli tenglama va tengsizliklar. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 11, "title": "Ko'rsatkichli tenglama va tengsizliklar",
"topics": [
{"code": "11.1", "title": "Ko'rsatkichli funksiya",
 "theory": [
  ("p", "$y = a^x$ ($a > 0$, $a \\ne 1$) — ko'rsatkichli funksiya. Aniqlanish sohasi — barcha haqiqiy sonlar, qiymatlar to'plami — $(0; +\\infty)$. Grafigi $(0; 1)$ nuqtadan o'tadi."),
  ("ul", ["$a > 1$: funksiya o'suvchi ($2^x$, $3^x$).", "$0 < a < 1$: funksiya kamayuvchi ($\\left(\\tfrac{1}{2}\\right)^x$).", "$a^x > 0$ har doim."]),
  ("rule", "Darajalarni taqqoslash: $a > 1$ da $a^m > a^n \\iff m > n$; $0 < a < 1$ da $a^m > a^n \\iff m < n$."),
 ],
 "examples": [
  ("$2^{0{,}7}$ va $2^{0{,}5}$ ni taqqoslang.", ["Asos $2 > 1$ — funksiya o'suvchi.", "$0{,}7 > 0{,}5$, demak $2^{0{,}7} > 2^{0{,}5}$."], "$2^{0{,}7} > 2^{0{,}5}$"),
  ("$y = 3^x + 2$ ning qiymatlar to'plamini toping.", ["$3^x > 0$.", "$3^x + 2 > 2$."], "$(2; +\\infty)$"),
 ],
 "practice": [
  ("Qaysi funksiya kamayuvchi?", ["$y = 5^x$", "$y = (0{,}3)^x$", "$y = 1{,}5^x$", "$y = 10^x$"], "B", "Asos $0 < 0{,}3 < 1$.", "0 < 0.3 < 1"),
  ("$y = 2^x - 4$ ning qiymatlar to'plami?", ["$(-4; +\\infty)$", "$(0; +\\infty)$", "$[-4; +\\infty)$", "$(-\\infty; +\\infty)$"], "A", "$2^x > 0$, demak $2^x - 4 > -4$.", "all(2**(t/10) - 4 > -4 for t in range(-100, 100))"),
  ("$\\left(\\tfrac{1}{3}\\right)^{2}$ va $\\left(\\tfrac{1}{3}\\right)^{5}$ dan qaysi biri katta?", ["birinchisi", "ikkinchisi", "teng", "aniqlab bo'lmaydi"], "A", "Asos $< 1$: kichik ko'rsatkichda qiymat katta.", "F(1,3)**2 > F(1,3)**5"),
  ("$y = 4^x$ grafigi $Oy$ o'qini qaysi nuqtada kesadi?", ["$(0; 0)$", "$(0; 1)$", "$(0; 4)$", "$(1; 0)$"], "B", "$4^0 = 1$.", "4**0 == 1"),
  ("$2^x = 2^{3x - 4}$ tenglik qaysi $x$ da bajariladi?", ["$1$", "$2$", "$4$", "$0$"], "B", "$x = 3x - 4$.", "solve(x - (3*x - 4), x) == [2]"),
  ("$y = 5^{x} + 5^{-x}$ ning eng kichik qiymati?", ["$0$", "$1$", "$2$", "$5$"], "C", "O'rta arifmetik va o'rta geometrik: $5^x + 5^{-x} \\ge 2$, tenglik $x = 0$ da.", "min(5**(t/100) + 5**(-t/100) for t in range(-300, 300)) == 2"),
 ]},
{"code": "11.2", "title": "Ko'rsatkichli tenglamalar",
 "theory": [
  ("p", "Asosiy usul — ikkala tomonni bir xil asosga keltirish: $a^{f(x)} = a^{g(x)} \\iff f(x) = g(x)$."),
  ("ul", ["Umumiy ko'paytuvchini chiqarish: $2^{x+2} - 2^x = 3 \\cdot 2^x$.", "Yangi o'zgaruvchi: $4^x - 3 \\cdot 2^x + 2 = 0$ da $t = 2^x > 0$.", "$a^{f(x)} = b$ da $f(x) = \\log_a b$."]),
  ("rule", "Yangi o'zgaruvchi kiritilganda $t = a^x > 0$ shartini unutmang: manfiy $t$ qiymatlar tashlanadi."),
 ],
 "examples": [
  ("$9^{x - 1} = 27$ ni yeching.", ["$3^{2(x - 1)} = 3^3$.", "$2x - 2 = 3$, $x = 2{,}5$."], "$x = 2{,}5$"),
  ("$4^x - 6 \\cdot 2^x + 8 = 0$ ni yeching.", ["$t = 2^x$: $t^2 - 6t + 8 = 0$, $t = 2$ yoki $t = 4$.", "$x = 1$ yoki $x = 2$."], "$1$ va $2$"),
 ],
 "practice": [
  ("$2^{x + 3} = 64$ ni yeching.", ["$2$", "$3$", "$6$", "$4$"], "B", "$x + 3 = 6$.", "2**(3 + 3) == 64"),
  ("$5^{2x - 1} = 125$ ni yeching.", ["$1$", "$2$", "$1{,}5$", "$3$"], "B", "$2x - 1 = 3$.", "5**(2*2 - 1) == 125"),
  ("$\\left(\\tfrac{1}{2}\\right)^x = 8$ ni yeching.", ["$3$", "$-3$", "$\\dfrac{1}{3}$", "$-\\dfrac{1}{3}$"], "B", "$2^{-x} = 2^3$.", "F(1,2)**-3 == 8"),
  ("$3^{x + 1} + 3^x = 108$ ni yeching.", ["$2$", "$3$", "$4$", "$1$"], "B", "$3^x(3 + 1) = 108$, $3^x = 27$.", "3**(3 + 1) + 3**3 == 108"),
  ("$4^x - 5 \\cdot 2^x + 4 = 0$ ildizlari yig'indisini toping.", ["$1$", "$2$", "$3$", "$5$"], "B", "$t = 2^x$: $t = 1$ yoki $4$; $x = 0$ yoki $2$.", "all(4**k - 5*2**k + 4 == 0 for k in (0, 2)) and 0 + 2 == 2"),
  ("$2^{x^2 - 3x} = \\dfrac{1}{4}$ ildizlari ko'paytmasini toping.", ["$2$", "$-2$", "$3$", "$1$"], "A", "$x^2 - 3x = -2$, $x^2 - 3x + 2 = 0$: $1$ va $2$.", "math.prod(solve(x**2 - 3*x + 2, x)) == 2"),
 ]},
{"code": "11.3", "title": "Ko'rsatkichli tengsizliklar",
 "theory": [
  ("ul", ["$a > 1$: $a^{f(x)} > a^{g(x)} \\iff f(x) > g(x)$ (belgi saqlanadi).", "$0 < a < 1$: $a^{f(x)} > a^{g(x)} \\iff f(x) < g(x)$ (belgi teskarisiga o'zgaradi)."]),
  ("rule", "Asos birdan kichik bo'lsa, belgini almashtirishni unutmang: $(0{,}5)^x > 0{,}25 \\iff x < 2$."),
 ],
 "examples": [
  ("$3^{x - 2} > 9$ ni yeching.", ["$3^{x - 2} > 3^2$, asos $> 1$.", "$x - 2 > 2$, $x > 4$."], "$(4; +\\infty)$"),
  ("$\\left(\\tfrac{1}{2}\\right)^{x} \\le 4$ ni yeching.", ["$\\left(\\tfrac{1}{2}\\right)^x \\le \\left(\\tfrac{1}{2}\\right)^{-2}$, asos $< 1$.", "$x \\ge -2$."], "$[-2; +\\infty)$"),
 ],
 "practice": [
  ("$2^x > 32$ ni yeching.", ["$x > 5$", "$x < 5$", "$x > 16$", "$x \\ge 5$"], "A", "$2^x > 2^5$.", "ineq(x > 5) == Interval.open(5, oo)"),
  ("$(0{,}2)^x < 25$ ni yeching.", ["$x > -2$", "$x < -2$", "$x > 2$", "$x < 2$"], "A", "$0{,}2^x < 0{,}2^{-2}$, asos $< 1$: $x > -2$.", "all(((F(1,5))**k < 25) == (k > -2) for k in range(-6, 6))"),
  ("$5^{2x - 3} \\le 5$ ning eng katta butun yechimi?", ["$1$", "$2$", "$3$", "$0$"], "B", "$2x - 3 \\le 1$, $x \\le 2$.", "max(k for k in range(-10, 10) if 2*k - 3 <= 1) == 2"),
  ("$3^{x^2} < 81$ ning butun yechimlari nechta?", ["$1$", "$3$", "$4$", "$5$"], "B", "$x^2 < 4$: $-1, 0, 1$.", "len([k for k in range(-10, 10) if 3**(k*k) < 81]) == 3"),
  ("$4^x \\ge 2^{x + 3}$ ni yeching.", ["$x \\ge 3$", "$x \\le 3$", "$x \\ge 1$", "$x \\ge -3$"], "A", "$2^{2x} \\ge 2^{x + 3}$, $2x \\ge x + 3$.", "ineq(2*x >= x + 3) == Interval(3, oo)"),
  ("$\\left(\\tfrac{1}{3}\\right)^{x - 1} > \\dfrac{1}{27}$ ning natural yechimlari nechta?", ["$2$", "$3$", "$4$", "cheksiz ko'p"], "B", "$x - 1 < 3$, $x < 4$: $1, 2, 3$.", "len([k for k in range(1, 20) if F(1,3)**(k - 1) > F(1,27)]) == 3"),
 ]},
]}
