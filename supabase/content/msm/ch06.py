# 6-bob. Modulli ifodalar. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 6, "title": "Modulli ifodalar",
"topics": [
{"code": "6.1", "title": "Modulli tenglamalar",
 "theory": [
  ("f", "|a| = \\begin{cases} a, & a \\ge 0 \\\\ -a, & a < 0 \\end{cases}"),
  ("ul", ["$|f(x)| = a$, $a > 0$: $f(x) = a$ yoki $f(x) = -a$.", "$|f(x)| = a$, $a < 0$: yechim yo'q.", "$|f(x)| = |g(x)|$: $f(x) = g(x)$ yoki $f(x) = -g(x)$.", "$|f(x)| = g(x)$: $g(x) \\ge 0$ shart bilan $f(x) = \\pm g(x)$."]),
  ("rule", "Bir nechta modul bo'lsa — oraliqlar usuli: har bir modul ichidagi ifoda nolga teng bo'ladigan nuqtalar son o'qini bo'laklarga ajratadi; har bir bo'lakda modullar ishorasi bilan ochiladi."),
 ],
 "examples": [
  ("$|2x - 3| = 5$ ni yeching.", ["$2x - 3 = 5$ yoki $2x - 3 = -5$.", "$x = 4$ yoki $x = -1$."], "$-1$ va $4$"),
  ("$|x - 1| = 2x + 4$ ni yeching.", ["Shart: $2x + 4 \\ge 0$, $x \\ge -2$.", "$x - 1 = 2x + 4 \\Rightarrow x = -5$ (shartga mos emas); $x - 1 = -2x - 4 \\Rightarrow x = -1$."], "$x = -1$"),
 ],
 "practice": [
  ("$|x + 3| = 7$ ning ildizlari yig'indisini toping.", ["$-6$", "$6$", "$14$", "$-10$"], "A", "$x = 4$ yoki $x = -10$; yig'indi $-6$.", "sum(solve(Abs(sp.Symbol('t', real=True) + 3) - 7, sp.Symbol('t', real=True))) == -6"),
  ("$|3x - 2| = -4$ tenglamaning nechta ildizi bor?", ["$0$", "$1$", "$2$", "cheksiz"], "A", "Modul manfiy bo'lmaydi.", "True"),
  ("$|x - 2| = |x + 4|$ ni yeching.", ["$-1$", "$1$", "$-2$", "$3$"], "A", "$x - 2 = -(x + 4)$, $2x = -2$.", "solve(Abs(sp.Symbol('t', real=True) - 2) - Abs(sp.Symbol('t', real=True) + 4), sp.Symbol('t', real=True)) == [-1]"),
  ("$|2x + 1| = x + 5$ ning ildizlari ko'paytmasini toping.", ["$-8$", "$8$", "$-4$", "$-2$"], "A", "$2x + 1 = x + 5 \\Rightarrow x = 4$; $2x + 1 = -x - 5 \\Rightarrow x = -2$. Ikkalasida $x + 5 \\ge 0$. Ko'paytma $-8$.", "math.prod(solve(Abs(2*sp.Symbol('t', real=True) + 1) - sp.Symbol('t', real=True) - 5, sp.Symbol('t', real=True))) == -8"),
  ("$|x|^2 - 5|x| + 6 = 0$ tenglamaning nechta ildizi bor?", ["$2$", "$3$", "$4$", "$1$"], "C", "$|x| = 2$ yoki $|x| = 3$; $x = \\pm 2, \\pm 3$.", "len(solve(Abs(sp.Symbol('t', real=True))**2 - 5*Abs(sp.Symbol('t', real=True)) + 6, sp.Symbol('t', real=True))) == 4"),
  ("$|x - 1| + |x - 5| = 4$ tenglamaning butun ildizlari nechta?", ["$2$", "$3$", "$5$", "cheksiz"], "C", "$[1; 5]$ oraliqdagi har bir son ildiz (masofalar yig'indisi $4$): $1, 2, 3, 4, 5$.", "len([k for k in range(-10, 20) if abs(k - 1) + abs(k - 5) == 4]) == 5"),
 ]},
{"code": "6.2", "title": "Modulli tengsizliklar",
 "theory": [
  ("ul", ["$|f(x)| < a$ ($a > 0$) $\\iff -a < f(x) < a$", "$|f(x)| > a$ ($a > 0$) $\\iff f(x) < -a$ yoki $f(x) > a$", "$|f(x)| < g(x) \\iff -g(x) < f(x) < g(x)$", "$|f(x)| > |g(x)| \\iff f^2(x) > g^2(x)$"]),
  ("rule", "Geometrik ma'no: $|x - a| < r$ — $x$ dan $a$ gacha masofa $r$ dan kichik, ya'ni $x \\in (a - r; a + r)$."),
 ],
 "examples": [
  ("$|x - 4| \\le 3$ ni yeching.", ["$-3 \\le x - 4 \\le 3$.", "$1 \\le x \\le 7$."], "$[1; 7]$"),
  ("$|2x + 1| > 5$ ni yeching.", ["$2x + 1 > 5$ yoki $2x + 1 < -5$.", "$x > 2$ yoki $x < -3$."], "$(-\\infty; -3) \\cup (2; +\\infty)$"),
 ],
 "practice": [
  ("$|x + 2| < 5$ ni yeching.", ["$(-7; 3)$", "$(-3; 7)$", "$(-7; -3)$", "$(3; 7)$"], "A", "$-5 < x + 2 < 5$.", "ineq(Abs(x + 2) < 5) == Interval.open(-7, 3)"),
  ("$|3x - 6| \\ge 9$ ni yeching.", ["$[-1; 5]$", "$(-\\infty; -1] \\cup [5; +\\infty)$", "$(-\\infty; -5] \\cup [1; +\\infty)$", "$[5; +\\infty)$"], "B", "$3x - 6 \\ge 9$ yoki $3x - 6 \\le -9$: $x \\ge 5$ yoki $x \\le -1$.", "ineq(Abs(3*x - 6) >= 9) == Union(Interval(-oo, -1), Interval(5, oo))"),
  ("$|x - 3| \\le 2$ ning butun yechimlari yig'indisini toping.", ["$10$", "$15$", "$12$", "$9$"], "B", "$[1; 5]$: $1 + 2 + 3 + 4 + 5 = 15$.", "sum(k for k in range(-10, 20) if abs(k - 3) <= 2) == 15"),
  ("$|x| > 4$ va $|x| < 7$ ni birga qanoatlantiradigan butun sonlar nechta?", ["$2$", "$4$", "$6$", "$3$"], "B", "$5, 6, -5, -6$.", "len([k for k in range(-20, 20) if 4 < abs(k) < 7]) == 4"),
  ("$|2x - 5| < 1$ ni yeching.", ["$(2; 3)$", "$(-3; -2)$", "$(2; 5)$", "$[2; 3]$"], "A", "$-1 < 2x - 5 < 1$, $4 < 2x < 6$.", "ineq(Abs(2*x - 5) < 1) == Interval.open(2, 3)"),
  ("$|x - 1| > |x + 3|$ ni yeching.", ["$x < -1$", "$x > -1$", "$x < 1$", "$x > 3$"], "A", "Kvadratga ko'taramiz: $x^2 - 2x + 1 > x^2 + 6x + 9$, $-8x > 8$.", "ineq((x - 1)**2 > (x + 3)**2) == Interval.open(-oo, -1)"),
 ]},
{"code": "6.3", "title": "Modulli tenglamalar va tengsizliklar sistemasi",
 "theory": [
  ("p", "Modulli sistemalarda har bir tenglama yoki tengsizlikni alohida yechib, natijalarni birlashtiramiz. Ikki noma'lumli modulli tenglamalarda ishoralar bo'yicha holatlarni ko'rib chiqish kerak."),
  ("rule", "Tengsizliklar sistemasida har birining yechim oralig'ini topib, kesishmasini oling. Tenglama va tengsizlik birga kelsa, tenglama ildizlaridan tengsizlikni qanoatlantiradiganlarini tanlang."),
 ],
 "examples": [
  ("$\\begin{cases} |x - 2| < 4 \\\\ |x| > 1 \\end{cases}$ ning butun yechimlarini toping.", ["Birinchisi: $(-2; 6)$. Ikkinchisi: $x < -1$ yoki $x > 1$.", "Butunlar: $2, 3, 4, 5$ ($-1$ va $0$, $1$ mos emas)."], "$2, 3, 4, 5$"),
  ("$\\begin{cases} |x| + y = 5 \\\\ x - y = 1 \\end{cases}$ ni yeching.", ["$y = x - 1$: $|x| + x = 6$.", "$x \\ge 0$: $2x = 6$, $x = 3$, $y = 2$; $x < 0$: $0 = 6$ — yo'q."], "$(3; 2)$"),
 ],
 "practice": [
  ("$\\begin{cases} |x| \\le 3 \\\\ |x - 2| \\le 2 \\end{cases}$ ning butun yechimlari nechta?", ["$3$", "$4$", "$5$", "$7$"], "B", "$[-3; 3] \\cap [0; 4] = [0; 3]$: $0, 1, 2, 3$.", "len([k for k in range(-10, 10) if abs(k) <= 3 and abs(k - 2) <= 2]) == 4"),
  ("$|x - 1| = 3$ ning qaysi ildizi $x > 0$ shartni qanoatlantiradi?", ["$-2$", "$4$", "$2$", "$3$"], "B", "Ildizlar $4$ va $-2$; musbati $4$.", "[k for k in (4, -2) if k > 0] == [4] and abs(4 - 1) == 3 and abs(-2 - 1) == 3"),
  ("$\\begin{cases} x + |y| = 4 \\\\ x - y = 2 \\end{cases}$ ($y \\ge 0$) ni yeching. $x$ ni toping.", ["$2$", "$3$", "$4$", "$1$"], "B", "$y \\ge 0$: $x + y = 4$, $x - y = 2$; $x = 3$, $y = 1$.", "solve([x + y - 4, x - y - 2], [x, y]) == {x: 3, y: 1}"),
  ("$\\begin{cases} |x + 1| < 4 \\\\ x^2 \\ge 4 \\end{cases}$ ning butun yechimlari yig'indisi?", ["$-7$", "$-1$", "$1$", "$0$"], "A", "Birinchisi: $(-5; 3)$. Ikkinchisi: $|x| \\ge 2$. Butun yechimlar $-4, -3, -2, 2$; yig'indi $-7$.", "sum(k for k in range(-10, 10) if abs(k + 1) < 4 and k*k >= 4) == -7"),
  ("$|x| = 5$ ildizlaridan qaysi biri $|x - 3| < 4$ ni qanoatlantiradi?", ["$5$", "$-5$", "ikkalasi", "hech biri"], "A", "$|5 - 3| = 2 < 4$; $|-5 - 3| = 8$.", "abs(5 - 3) < 4 and not abs(-5 - 3) < 4"),
  ("$\\begin{cases} |x| + |y| = 2 \\\\ x = y \\end{cases}$ sistemaning nechta yechimi bor?", ["$1$", "$2$", "$4$", "$0$"], "B", "$2|x| = 2$, $x = \\pm 1$: $(1; 1)$ va $(-1; -1)$.", "len([k for k in (-1, 1) if 2*abs(k) == 2]) == 2"),
 ]},
]}
