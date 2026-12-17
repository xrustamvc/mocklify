# 8-bob. Progressiyalar. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 8, "title": "Progressiyalar",
"topics": [
{"code": "8.1", "title": "Arifmetik progressiya",
 "theory": [
  ("p", "Har bir hadi oldingisiga bir xil $d$ sonni (ayirmani) qo'shish bilan hosil bo'ladigan ketma-ketlik arifmetik progressiya deyiladi."),
  ("f", "a_n = a_1 + (n - 1)d, \\qquad S_n = \\frac{a_1 + a_n}{2} \\cdot n = \\frac{2a_1 + (n - 1)d}{2} \\cdot n"),
  ("rule", "Har bir hadi (birinchisidan boshqa) qo'shnilarining o'rta arifmetigiga teng: $a_n = \\dfrac{a_{n-1} + a_{n+1}}{2}$. Shuningdek $a_m + a_k = a_p + a_q$, agar $m + k = p + q$."),
 ],
 "examples": [
  ("$a_1 = 3$, $d = 4$. $a_{10}$ va $S_{10}$ ni toping.", ["$a_{10} = 3 + 9 \\cdot 4 = 39$.", "$S_{10} = \\dfrac{3 + 39}{2} \\cdot 10 = 210$."], "$39$ va $210$"),
  ("$a_3 = 8$, $a_7 = 20$. $d$ ni toping.", ["$a_7 - a_3 = 4d = 12$.", "$d = 3$."], "$d = 3$"),
 ],
 "practice": [
  ("$a_1 = 5$, $d = -2$. $a_{12}$ ni toping.", ["$-17$", "$-19$", "$17$", "$-22$"], "A", "$5 + 11 \\cdot (-2) = -17$.", "5 + 11*(-2) == -17"),
  ("$2, 5, 8, \\dots$ progressiyaning dastlabki $20$ ta hadi yig'indisini toping.", ["$590$", "$610$", "$620$", "$600$"], "B", "$a_{20} = 2 + 19 \\cdot 3 = 59$; $S = \\dfrac{2 + 59}{2} \\cdot 20 = 610$.", "sum(2 + 3*k for k in range(20)) == 610"),
  ("$a_2 = 7$, $a_5 = 16$. $a_1$ ni toping.", ["$3$", "$4$", "$5$", "$1$"], "B", "$3d = 9$, $d = 3$; $a_1 = 7 - 3 = 4$.", "solve([a + b - 7, a + 4*b - 16], [a, b])[a] == 4"),
  ("$1$ dan $100$ gacha bo'lgan natural sonlar yig'indisini toping.", ["$5000$", "$5050$", "$5100$", "$10100$"], "B", "$\\dfrac{1 + 100}{2} \\cdot 100 = 5050$.", "sum(range(1, 101)) == 5050"),
  ("$a_4 + a_8 = 30$ bo'lsa, $a_6$ ni toping.", ["$10$", "$15$", "$30$", "$12$"], "B", "$a_6$ — $a_4$ va $a_8$ ning o'rta arifmetigi: $15$.", "all((a + 3*b) + (a + 7*b) == 2*(a + 5*b) for _ in [0])"),
  ("Ikki xonali sonlar ichida $7$ ga karralilari yig'indisini toping.", ["$728$", "$735$", "$700$", "$742$"], "A", "$14, 21, \\dots, 98$: $13$ ta had; $\\dfrac{14 + 98}{2} \\cdot 13 = 728$.", "sum(k for k in range(10, 100) if k % 7 == 0) == 728"),
 ]},
{"code": "8.2", "title": "Geometrik progressiya",
 "theory": [
  ("p", "Har bir hadi oldingisini bir xil $q \\ne 0$ songa (maxrajga) ko'paytirishdan hosil bo'ladigan ketma-ketlik geometrik progressiya deyiladi."),
  ("f", "b_n = b_1 q^{n-1}, \\qquad S_n = \\frac{b_1(q^n - 1)}{q - 1} \\;(q \\ne 1)"),
  ("rule", "$|q| < 1$ bo'lsa, cheksiz kamayuvchi geometrik progressiya yig'indisi: $S = \\dfrac{b_1}{1 - q}$. Har bir had qo'shnilarining o'rta geometrigi: $b_n^2 = b_{n-1} b_{n+1}$."),
 ],
 "examples": [
  ("$b_1 = 3$, $q = 2$. $b_6$ va $S_6$ ni toping.", ["$b_6 = 3 \\cdot 2^5 = 96$.", "$S_6 = \\dfrac{3(2^6 - 1)}{2 - 1} = 189$."], "$96$ va $189$"),
  ("$12 + 6 + 3 + \\dots$ cheksiz yig'indini toping.", ["$b_1 = 12$, $q = \\dfrac{1}{2}$.", "$S = \\dfrac{12}{1 - 1/2} = 24$."], "$24$"),
 ],
 "practice": [
  ("$b_1 = 2$, $q = 3$. $b_5$ ni toping.", ["$54$", "$162$", "$486$", "$30$"], "B", "$2 \\cdot 3^4 = 162$.", "2*3**4 == 162"),
  ("$1, 2, 4, \\dots$ progressiyaning dastlabki $8$ ta hadi yig'indisi?", ["$127$", "$255$", "$256$", "$511$"], "B", "$\\dfrac{2^8 - 1}{1} = 255$.", "sum(2**k for k in range(8)) == 255"),
  ("$b_2 = 6$, $b_4 = 54$, $q > 0$. $b_1$ ni toping.", ["$1$", "$2$", "$3$", "$18$"], "B", "$q^2 = 9$, $q = 3$; $b_1 = 2$.", "2*3 == 6 and 2*3**3 == 54"),
  ("$27 + 9 + 3 + \\dots$ cheksiz yig'indini toping.", ["$36$", "$39$", "$40{,}5$", "$54$"], "C", "$\\dfrac{27}{1 - 1/3} = 40{,}5$.", "F(27) / (1 - F(1,3)) == F(81, 2)"),
  ("$4, x, 9$ geometrik progressiya tashkil qiladi ($x > 0$). $x$ ni toping.", ["$6$", "$6{,}5$", "$5$", "$36$"], "A", "$x^2 = 36$.", "6**2 == 4*9"),
  ("$b_1 = 81$, $q = -\\dfrac{1}{3}$. $b_5$ ni toping.", ["$1$", "$-1$", "$3$", "$\\dfrac{1}{3}$"], "A", "$81 \\cdot \\left(-\\dfrac{1}{3}\\right)^4 = 1$.", "81*F(-1,3)**4 == 1"),
 ]},
]}
