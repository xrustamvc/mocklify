# 7-bob. Irratsional tenglama va tengsizliklar. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 7, "title": "Irratsional tenglama va tengsizliklar",
"topics": [
{"code": "7.1", "title": "Irratsional tenglamalar",
 "theory": [
  ("p", "Noma'lum ildiz ostida qatnashgan tenglamalar irratsional tenglamalar deyiladi. Asosiy usul — ikkala tomonni kvadratga ko'tarish."),
  ("f", "\\sqrt{f(x)} = g(x) \\iff \\begin{cases} f(x) = g^2(x) \\\\ g(x) \\ge 0 \\end{cases}"),
  ("rule", "Kvadratga ko'tarish chet ildizlar paydo qilishi mumkin. Shuning uchun topilgan har bir ildizni dastlabki tenglamaga qo'yib tekshiring yoki $g(x) \\ge 0$ shartni qo'llang."),
 ],
 "examples": [
  ("$\\sqrt{x + 7} = x + 1$ ni yeching.", ["Shart: $x + 1 \\ge 0$. Kvadratga: $x + 7 = x^2 + 2x + 1$, $x^2 + x - 6 = 0$.", "$x = 2$ yoki $x = -3$; shartga faqat $x = 2$ mos."], "$x = 2$"),
  ("$\\sqrt{2x - 1} = 3$ ni yeching.", ["$2x - 1 = 9$.", "$x = 5$."], "$x = 5$"),
 ],
 "practice": [
  ("$\\sqrt{3x + 1} = 4$ ni yeching.", ["$3$", "$5$", "$\\dfrac{17}{3}$", "$15$"], "B", "$3x + 1 = 16$.", "solve(nsqrt(3*x + 1) - 4, x) == [5]"),
  ("$\\sqrt{x + 5} = x - 1$ ni yeching.", ["$-1$", "$4$", "$-1$ va $4$", "ildiz yo'q"], "B", "$x + 5 = x^2 - 2x + 1$, $x^2 - 3x - 4 = 0$: $4$ yoki $-1$; $x - 1 \\ge 0$ shart bilan faqat $4$.", "solve(nsqrt(x + 5) - (x - 1), x) == [4]"),
  ("$\\sqrt{x^2 - 9} = 4$ ning ildizlari yig'indisini toping.", ["$0$", "$5$", "$10$", "$-5$"], "A", "$x^2 = 25$, $x = \\pm 5$.", "sum(solve(nsqrt(x**2 - 9) - 4, x)) == 0"),
  ("$\\sqrt{2x + 3} = -2$ tenglamaning nechta ildizi bor?", ["$0$", "$1$", "$2$", "cheksiz"], "A", "Arifmetik ildiz manfiy bo'lmaydi.", "solve(nsqrt(2*x + 3) + 2, x) == []"),
  ("$\\sqrt{x + 1} + \\sqrt{x - 2} = 3$ ni yeching.", ["$2$", "$3$", "$5$", "$8$"], "B", "$x = 3$: $\\sqrt{4} + \\sqrt{1} = 3$.", "solve(nsqrt(x + 1) + nsqrt(x - 2) - 3, x) == [3]"),
  ("$x - 5\\sqrt{x} + 6 = 0$ ning ildizlari ko'paytmasini toping.", ["$6$", "$36$", "$13$", "$5$"], "B", "$\\sqrt{x} = t$: $t^2 - 5t + 6 = 0$, $t = 2$ yoki $3$; $x = 4$ yoki $9$; $4 \\cdot 9 = 36$.", "math.prod(solve(x - 5*nsqrt(x) + 6, x)) == 36"),
 ]},
{"code": "7.2", "title": "Irratsional tengsizliklar",
 "theory": [
  ("ul", ["$\\sqrt{f(x)} < g(x) \\iff f(x) \\ge 0,\\; g(x) > 0,\\; f(x) < g^2(x)$", "$\\sqrt{f(x)} > g(x) \\iff$ ($f(x) \\ge 0$ va $g(x) < 0$) yoki ($g(x) \\ge 0$ va $f(x) > g^2(x)$)", "$\\sqrt{f(x)} < a$ ($a > 0$) $\\iff 0 \\le f(x) < a^2$"]),
  ("rule", "Ildiz ostidagi ifoda manfiy bo'lmasligi shartini ($f(x) \\ge 0$) hech qachon unutmang — bu eng ko'p uchraydigan xato."),
 ],
 "examples": [
  ("$\\sqrt{x - 2} < 3$ ni yeching.", ["$0 \\le x - 2 < 9$.", "$2 \\le x < 11$."], "$[2; 11)$"),
  ("$\\sqrt{x + 4} > 2$ ni yeching.", ["$x + 4 > 4$ (ildiz osti avtomatik musbat).", "$x > 0$."], "$(0; +\\infty)$"),
 ],
 "practice": [
  ("$\\sqrt{x + 1} < 2$ ni yeching.", ["$[-1; 3)$", "$(-1; 3)$", "$(-\\infty; 3)$", "$[-1; 3]$"], "A", "$0 \\le x + 1 < 4$.", "ineq(x + 1 >= 0).intersect(ineq(x + 1 < 4)) == Interval.Ropen(-1, 3)"),
  ("$\\sqrt{2x - 4} \\le 2$ ning butun yechimlari nechta?", ["$2$", "$3$", "$4$", "$5$"], "B", "$0 \\le 2x - 4 \\le 4$: $2 \\le x \\le 4$; $2, 3, 4$.", "len([k for k in range(-10, 20) if 0 <= 2*k - 4 <= 4]) == 3"),
  ("$\\sqrt{x} > 3$ ni yeching.", ["$x > 3$", "$x > 9$", "$x \\ge 9$", "$x > \\sqrt{3}$"], "B", "$x > 9$.", "ineq(x > 9) == Interval.open(9, oo)"),
  ("$\\sqrt{5 - x} \\ge 1$ ning natural yechimlari nechta?", ["$3$", "$4$", "$5$", "$6$"], "B", "$5 - x \\ge 1$, $x \\le 4$: $1, 2, 3, 4$.", "len([k for k in range(1, 20) if 5 - k >= 1]) == 4"),
  ("$\\sqrt{x + 3} < x + 1$ ni yeching.", ["$x > 1$", "$x \\ge -3$", "$x > -1$", "$-3 \\le x < 1$"], "A", "$x + 1 > 0$ va $x + 3 < (x + 1)^2$: $x^2 + x - 2 > 0$, $x > 1$ yoki $x < -2$; $x > -1$ bilan $x > 1$.", "all((math.sqrt(t/10 + 3) < t/10 + 1) == (t/10 > 1) for t in range(-30, 80) if t != 10)"),
  ("$\\sqrt{x - 1} \\le 0$ tengsizlikning nechta yechimi bor?", ["$0$", "$1$", "$2$", "cheksiz"], "B", "Ildiz faqat nolga teng bo'lishi mumkin: $x = 1$.", "solve(nsqrt(x - 1), x) == [1]"),
 ]},
]}
