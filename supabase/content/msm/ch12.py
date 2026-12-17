# 12-bob. Logarifmik funksiya. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 12, "title": "Logarifmik funksiya",
"topics": [
{"code": "12.1", "title": "Aniqlanish sohasi va xossalari",
 "theory": [
  ("p", "$a > 0$, $a \\ne 1$, $b > 0$ bo'lsa, $\\log_a b$ — $a$ ni $b$ hosil qilish uchun ko'tarish kerak bo'lgan daraja: $a^{\\log_a b} = b$."),
  ("p", "$y = \\log_a x$ funksiyaning aniqlanish sohasi $x > 0$. $a > 1$ da o'suvchi, $0 < a < 1$ da kamayuvchi. $\\log_a 1 = 0$, $\\log_a a = 1$."),
  ("rule", "$\\log_a f(x)$ ifodada uchta shart: $f(x) > 0$, asos $a > 0$ va $a \\ne 1$ (asosda o'zgaruvchi bo'lsa)."),
 ],
 "examples": [
  ("$\\log_2 32$ ni hisoblang.", ["$2^5 = 32$.", "$\\log_2 32 = 5$."], "$5$"),
  ("$y = \\log_3(4 - x)$ ning aniqlanish sohasini toping.", ["$4 - x > 0$.", "$x < 4$."], "$(-\\infty; 4)$"),
 ],
 "practice": [
  ("$\\log_3 81$ ni hisoblang.", ["$3$", "$4$", "$27$", "$9$"], "B", "$3^4 = 81$.", "3**4 == 81"),
  ("$\\log_{1/2} 8$ ni hisoblang.", ["$3$", "$-3$", "$\\dfrac{1}{3}$", "$-\\dfrac{1}{3}$"], "B", "$\\left(\\tfrac{1}{2}\\right)^{-3} = 8$.", "F(1,2)**-3 == 8"),
  ("$5^{\\log_5 7}$ ni hisoblang.", ["$5$", "$7$", "$35$", "$\\log_5 7$"], "B", "Asosiy logarifmik ayniyat.", "close(5**math.log(7, 5), 7)"),
  ("$y = \\log_2(x^2 - 9)$ ning aniqlanish sohasi?", ["$(-3; 3)$", "$(-\\infty; -3) \\cup (3; +\\infty)$", "$(3; +\\infty)$", "$x \\ne \\pm 3$"], "B", "$x^2 - 9 > 0$.", "ineq(x**2 - 9 > 0) == Union(Interval.open(-oo, -3), Interval.open(3, oo))"),
  ("$\\log_7 1 + \\log_4 4$ ni hisoblang.", ["$0$", "$1$", "$2$", "$7$"], "B", "$0 + 1 = 1$.", "close(math.log(1, 7) + math.log(4, 4), 1)"),
  ("$\\log_2 0{,}125$ ni hisoblang.", ["$-3$", "$3$", "$-\\dfrac{1}{3}$", "$-8$"], "A", "$0{,}125 = 2^{-3}$.", "F(1,8) == F(1, 2**3)"),
 ]},
{"code": "12.1.1", "title": "Logarifmik ifodalarda shakl almashtirish",
 "theory": [
  ("ul", ["$\\log_a (bc) = \\log_a b + \\log_a c$", "$\\log_a \\dfrac{b}{c} = \\log_a b - \\log_a c$", "$\\log_a b^k = k \\log_a b$", "$\\log_{a^k} b = \\dfrac{1}{k}\\log_a b$", "$\\log_a b = \\dfrac{\\log_c b}{\\log_c a}$ (yangi asosga o'tish)", "$\\log_a b \\cdot \\log_b a = 1$"]),
  ("rule", "Logarifmlar yig'indisini ko'paytmaning logarifmiga, ayirmasini bo'linmaning logarifmiga aylantirib, hisobni soddalashtiring: $\\log_6 4 + \\log_6 9 = \\log_6 36 = 2$."),
 ],
 "examples": [
  ("$\\log_2 48 - \\log_2 3$ ni hisoblang.", ["$\\log_2 \\dfrac{48}{3} = \\log_2 16$.", "$= 4$."], "$4$"),
  ("$\\log_3 5 \\cdot \\log_5 27$ ni hisoblang.", ["Yangi asosga o'tish: $\\dfrac{\\lg 5}{\\lg 3} \\cdot \\dfrac{\\lg 27}{\\lg 5} = \\log_3 27$.", "$= 3$."], "$3$"),
 ],
 "practice": [
  ("$\\lg 25 + \\lg 4$ ni hisoblang.", ["$1$", "$2$", "$29$", "$100$"], "B", "$\\lg 100 = 2$.", "close(math.log10(25) + math.log10(4), 2)"),
  ("$\\log_3 54 - \\log_3 2$ ni hisoblang.", ["$3$", "$27$", "$2$", "$\\log_3 52$"], "A", "$\\log_3 27 = 3$.", "close(math.log(54, 3) - math.log(2, 3), 3)"),
  ("$\\log_4 8$ ni hisoblang.", ["$2$", "$\\dfrac{3}{2}$", "$\\dfrac{2}{3}$", "$\\dfrac{1}{2}$"], "B", "$\\log_{2^2} 2^3 = \\dfrac{3}{2}$.", "close(math.log(8, 4), 1.5)"),
  ("$\\log_2 3 \\cdot \\log_3 4$ ni hisoblang.", ["$1$", "$2$", "$12$", "$\\log_2 7$"], "B", "$\\log_2 4 = 2$.", "close(math.log(3, 2)*math.log(4, 3), 2)"),
  ("$2\\log_5 10 - \\log_5 4$ ni hisoblang.", ["$1$", "$2$", "$25$", "$\\log_5 16$"], "B", "$\\log_5 \\dfrac{100}{4} = \\log_5 25 = 2$.", "close(2*math.log(10, 5) - math.log(4, 5), 2)"),
  ("$\\log_a 2 = m$ bo'lsa, $\\log_a 32$ ni $m$ orqali ifodalang.", ["$5m$", "$m^5$", "$32m$", "$m + 5$"], "A", "$\\log_a 2^5 = 5\\log_a 2$.", "close(math.log(32, 7), 5*math.log(2, 7))"),
 ]},
{"code": "12.2", "title": "Logarifmik tenglamalar",
 "theory": [
  ("f", "\\log_a f(x) = \\log_a g(x) \\iff \\begin{cases} f(x) = g(x) \\\\ f(x) > 0 \\;(\\text{yoki } g(x) > 0) \\end{cases}"),
  ("ul", ["$\\log_a f(x) = b \\iff f(x) = a^b$.", "Bir xil asosga keltirib, logarifm xossalari bilan birlashtirish.", "Yangi o'zgaruvchi: $t = \\log_a x$."]),
  ("rule", "Topilgan ildizlarni aniqlanish sohasi bilan tekshiring: logarifm ostidagi har bir ifoda musbat bo'lishi shart. Aks holda chet ildiz qoladi."),
 ],
 "examples": [
  ("$\\log_2(x + 3) = 4$ ni yeching.", ["$x + 3 = 2^4 = 16$.", "$x = 13$ (shart $x + 3 > 0$ bajariladi)."], "$x = 13$"),
  ("$\\log_3 x + \\log_3(x - 8) = 2$ ni yeching.", ["$\\log_3 x(x - 8) = 2$, $x^2 - 8x - 9 = 0$.", "$x = 9$ yoki $x = -1$; shart $x > 8$: faqat $9$."], "$x = 9$"),
 ],
 "practice": [
  ("$\\log_5(2x - 1) = 2$ ni yeching.", ["$12$", "$13$", "$5{,}5$", "$26$"], "B", "$2x - 1 = 25$.", "solve(2*x - 1 - 25, x) == [13]"),
  ("$\\lg(x + 2) = \\lg(3x - 4)$ ni yeching.", ["$1$", "$3$", "$2$", "$-3$"], "B", "$x + 2 = 3x - 4$, $x = 3$; $x + 2 = 5 > 0$.", "solve(x + 2 - (3*x - 4), x) == [3]"),
  ("$\\log_2 x + \\log_2(x + 2) = 3$ ni yeching.", ["$2$", "$-4$", "$2$ va $-4$", "$4$"], "A", "$x^2 + 2x - 8 = 0$: $2$ yoki $-4$; $x > 0$ bo'lgani uchun $2$.", "[r for r in solve(x**2 + 2*x - 8, x) if r > 0] == [2]"),
  ("$\\log_3^2 x - 3\\log_3 x + 2 = 0$ ildizlari yig'indisini toping.", ["$3$", "$9$", "$12$", "$2$"], "C", "$t = \\log_3 x$: $t = 1$ yoki $2$; $x = 3$ yoki $9$.", "3 + 9 == 12 and all(t*t - 3*t + 2 == 0 for t in (1, 2))"),
  ("$\\log_x 16 = 2$ ni yeching.", ["$4$", "$-4$", "$\\pm 4$", "$8$"], "A", "$x^2 = 16$, asos $x > 0$, $x \\ne 1$: $x = 4$.", "4**2 == 16"),
  ("$\\log_{1/2}(x - 3) = -2$ ni yeching.", ["$7$", "$5$", "$3{,}25$", "$1$"], "A", "$x - 3 = \\left(\\tfrac{1}{2}\\right)^{-2} = 4$.", "F(1,2)**-2 + 3 == 7"),
 ]},
{"code": "12.3", "title": "Logarifmik tengsizliklar",
 "theory": [
  ("ul", ["$a > 1$: $\\log_a f(x) > \\log_a g(x) \\iff f(x) > g(x) > 0$.", "$0 < a < 1$: $\\log_a f(x) > \\log_a g(x) \\iff 0 < f(x) < g(x)$."]),
  ("rule", "Ikki narsani unutmang: aniqlanish sohasi ($f(x) > 0$) va asos birdan kichik bo'lsa, belgini teskarisiga o'zgartirish."),
 ],
 "examples": [
  ("$\\log_2(x - 1) < 3$ ni yeching.", ["$0 < x - 1 < 8$.", "$1 < x < 9$."], "$(1; 9)$"),
  ("$\\log_{1/3}(x + 2) \\ge -1$ ni yeching.", ["Asos $< 1$: $0 < x + 2 \\le 3$.", "$-2 < x \\le 1$."], "$(-2; 1]$"),
 ],
 "practice": [
  ("$\\log_3 x > 2$ ni yeching.", ["$x > 9$", "$x > 6$", "$0 < x < 9$", "$x > 8$"], "A", "$x > 3^2$.", "ineq(x > 9) == Interval.open(9, oo)"),
  ("$\\log_2(x + 3) \\le 2$ ning butun yechimlari nechta?", ["$3$", "$4$", "$5$", "$7$"], "B", "$0 < x + 3 \\le 4$: $-3 < x \\le 1$; $-2, -1, 0, 1$.", "len([k for k in range(-10, 10) if 0 < k + 3 <= 4]) == 4"),
  ("$\\log_{0{,}5}(2x - 1) > 0$ ni yeching.", ["$x > 1$", "$\\dfrac{1}{2} < x < 1$", "$x < 1$", "$x > \\dfrac{1}{2}$"], "B", "Asos $< 1$: $0 < 2x - 1 < 1$.", "ineq(2*x - 1 > 0).intersect(ineq(2*x - 1 < 1)) == Interval.open(Rational(1, 2), 1)"),
  ("$\\lg(x - 2) < 1$ ning eng katta butun yechimi?", ["$10$", "$11$", "$12$", "$9$"], "B", "$0 < x - 2 < 10$: $2 < x < 12$.", "max(k for k in range(0, 30) if 0 < k - 2 < 10) == 11"),
  ("$\\log_5(x^2 - 4) > \\log_5 5$ ni yeching.", ["$(-3; 3)$", "$(-\\infty; -3) \\cup (3; +\\infty)$", "$(3; +\\infty)$", "$(2; 3)$"], "B", "$x^2 - 4 > 5$, $x^2 > 9$.", "ineq(x**2 - 4 > 5) == Union(Interval.open(-oo, -3), Interval.open(3, oo))"),
  ("$\\log_2 x + \\log_2(x - 6) < 4$ ning butun yechimlari yig'indisini toping.", ["$7$", "$15$", "$21$", "$13$"], "A", "$x > 6$ va $x(x - 6) < 16$: $x^2 - 6x - 16 < 0$, $-2 < x < 8$; $6 < x < 8$, butun yechim faqat $7$.", "sum(k for k in range(7, 20) if k*(k - 6) < 16) == 7"),
 ]},
]}
