# 3-bob. Ildizlar. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 3, "title": "Ildizlar",
"groups": [("3.1", "Arifmetik ildiz. Kvadrat ildiz"), ("3.2", "n-darajali ildiz")],
"topics": [
{"code": "3.1.1", "group": "3.1", "title": "Hisoblashga oid misollar",
 "theory": [
  ("p", "Manfiy bo'lmagan $a$ sonning <b>arifmetik kvadrat ildizi</b> $\\sqrt{a}$ — kvadrati $a$ ga teng bo'lgan manfiy bo'lmagan son: $\\sqrt{a} \\ge 0$ va $(\\sqrt{a})^2 = a$."),
  ("ul", ["$\\sqrt{ab} = \\sqrt{a}\\sqrt{b}$ ($a, b \\ge 0$)", "$\\sqrt{\\dfrac{a}{b}} = \\dfrac{\\sqrt{a}}{\\sqrt{b}}$ ($a \\ge 0$, $b > 0$)", "$\\sqrt{a^2} = |a|$ — har qanday $a$ uchun"]),
  ("rule", "$\\sqrt{a^2} = |a|$, ya'ni $\\sqrt{(-5)^2} = 5$, $-5$ emas. Ildiz ostidagi ifoda manfiy bo'lmasligi kerak."),
 ],
 "examples": [
  ("$\\sqrt{2} \\cdot \\sqrt{18} + \\sqrt{0{,}49}$ ni hisoblang.", ["$\\sqrt{2 \\cdot 18} = \\sqrt{36} = 6$.", "$\\sqrt{0{,}49} = 0{,}7$; $6 + 0{,}7 = 6{,}7$."], "$6{,}7$"),
  ("$\\sqrt{(3 - \\sqrt{10})^2}$ ni soddalashtiring.", ["$\\sqrt{10} > 3$, demak $3 - \\sqrt{10} < 0$.", "$|3 - \\sqrt{10}| = \\sqrt{10} - 3$."], "$\\sqrt{10} - 3$"),
 ],
 "practice": [
  ("$\\sqrt{144} - \\sqrt{0{,}81}$ ni hisoblang.", ["$11{,}1$", "$11{,}9$", "$3{,}9$", "$12{,}9$"], "A", "$12 - 0{,}9 = 11{,}1$.", "F(12) - F('0.9') == F('11.1')"),
  ("$\\sqrt{3} \\cdot \\sqrt{27}$ ni hisoblang.", ["$3$", "$9$", "$81$", "$9\\sqrt{3}$"], "B", "$\\sqrt{81} = 9$.", "simplify(nsqrt(3)*nsqrt(27)) == 9"),
  ("$\\dfrac{\\sqrt{72}}{\\sqrt{2}}$ ni hisoblang.", ["$6$", "$36$", "$\\sqrt{70}$", "$3\\sqrt{2}$"], "A", "$\\sqrt{36} = 6$.", "simplify(nsqrt(72)/nsqrt(2)) == 6"),
  ("$\\sqrt{(-7)^2} + \\sqrt{(-3)^2}$ ni hisoblang.", ["$-10$", "$10$", "$4$", "$-4$"], "B", "$|-7| + |-3| = 10$.", "abs(-7) + abs(-3) == 10"),
  ("$\\sqrt{1\\tfrac{9}{16}}$ ni hisoblang.", ["$1\\tfrac{3}{4}$", "$1\\tfrac{1}{4}$", "$1\\tfrac{1}{2}$", "$1\\tfrac{3}{16}$"], "B", "$\\sqrt{\\dfrac{25}{16}} = \\dfrac{5}{4} = 1\\tfrac{1}{4}$.", "F(5,4)**2 == 1 + F(9,16)"),
  ("$\\sqrt{17^2 - 8^2}$ ni hisoblang.", ["$9$", "$15$", "$25$", "$3$"], "B", "$\\sqrt{(17 - 8)(17 + 8)} = \\sqrt{225} = 15$.", "math.isqrt(17**2 - 8**2) == 15 and 15**2 == 17**2 - 8**2"),
 ]},
{"code": "3.1.2", "group": "3.1", "title": "Ildizli ifodalarni soddalashtirish",
 "theory": [
  ("p", "Ko'paytuvchini ildiz ostidan chiqarish: $\\sqrt{50} = \\sqrt{25 \\cdot 2} = 5\\sqrt{2}$. Ildiz ostiga kiritish: $3\\sqrt{2} = \\sqrt{18}$."),
  ("p", "O'xshash ildizlar (ildiz ostidagi son bir xil) qo'shiladi: $2\\sqrt{3} + 5\\sqrt{3} = 7\\sqrt{3}$."),
  ("rule", "Maxrajdagi irratsionallikdan qutulish: $\\dfrac{1}{\\sqrt{a}} = \\dfrac{\\sqrt{a}}{a}$; $\\;\\dfrac{1}{\\sqrt{a} - \\sqrt{b}} = \\dfrac{\\sqrt{a} + \\sqrt{b}}{a - b}$ (qo'shmaga ko'paytirish)."),
 ],
 "examples": [
  ("$\\sqrt{12} + \\sqrt{27} - \\sqrt{48}$ ni soddalashtiring.", ["$2\\sqrt{3} + 3\\sqrt{3} - 4\\sqrt{3}$.", "$= \\sqrt{3}$."], "$\\sqrt{3}$"),
  ("$\\dfrac{4}{\\sqrt{5} - 1}$ maxrajini irratsionallikdan qutqaring.", ["Qo'shmasi $\\sqrt{5} + 1$ ga ko'paytiramiz: $\\dfrac{4(\\sqrt{5} + 1)}{5 - 1}$.", "$= \\sqrt{5} + 1$."], "$\\sqrt{5} + 1$"),
 ],
 "practice": [
  ("$\\sqrt{75}$ ni soddalashtiring.", ["$3\\sqrt{5}$", "$5\\sqrt{3}$", "$25\\sqrt{3}$", "$15\\sqrt{5}$"], "B", "$\\sqrt{25 \\cdot 3} = 5\\sqrt{3}$.", "simplify(nsqrt(75) - 5*nsqrt(3)) == 0"),
  ("$\\sqrt{8} + \\sqrt{18} - \\sqrt{32}$ ni soddalashtiring.", ["$\\sqrt{2}$", "$2\\sqrt{2}$", "$0$", "$\\sqrt{6}$"], "A", "$2\\sqrt{2} + 3\\sqrt{2} - 4\\sqrt{2} = \\sqrt{2}$.", "simplify(nsqrt(8) + nsqrt(18) - nsqrt(32) - nsqrt(2)) == 0"),
  ("$\\dfrac{6}{\\sqrt{3}}$ ni soddalashtiring.", ["$2$", "$2\\sqrt{3}$", "$3\\sqrt{2}$", "$\\sqrt{3}$"], "B", "$\\dfrac{6\\sqrt{3}}{3} = 2\\sqrt{3}$.", "simplify(6/nsqrt(3) - 2*nsqrt(3)) == 0"),
  ("$(\\sqrt{7} + \\sqrt{3})(\\sqrt{7} - \\sqrt{3})$ ni hisoblang.", ["$4$", "$10$", "$2\\sqrt{21}$", "$16$"], "A", "$7 - 3 = 4$.", "simplify((nsqrt(7) + nsqrt(3))*(nsqrt(7) - nsqrt(3))) == 4"),
  ("$(\\sqrt{5} - \\sqrt{2})^2$ ni soddalashtiring.", ["$3$", "$7 - 2\\sqrt{10}$", "$7 - \\sqrt{10}$", "$3 - 2\\sqrt{10}$"], "B", "$5 - 2\\sqrt{10} + 2$.", "simplify((nsqrt(5) - nsqrt(2))**2 - (7 - 2*nsqrt(10))) == 0"),
  ("$\\dfrac{1}{\\sqrt{3} - \\sqrt{2}} - \\sqrt{3}$ ni soddalashtiring.", ["$\\sqrt{2}$", "$-\\sqrt{2}$", "$2\\sqrt{3}$", "$1$"], "A", "$\\dfrac{1}{\\sqrt{3} - \\sqrt{2}} = \\sqrt{3} + \\sqrt{2}$; ayirma $\\sqrt{2}$.", "simplify(1/(nsqrt(3) - nsqrt(2)) - nsqrt(3) - nsqrt(2)) == 0"),
 ]},
{"code": "3.2.1", "group": "3.2", "title": "Hisoblashga oid misollar",
 "theory": [
  ("p", "$a$ sonning $n$-darajali ildizi $\\sqrt[n]{a}$ — $n$-darajasi $a$ ga teng son. Juft $n$ da $a \\ge 0$ bo'lishi va ildiz manfiy bo'lmasligi kerak; toq $n$ da $a$ istalgan: $\\sqrt[3]{-8} = -2$."),
  ("ul", ["$\\sqrt[n]{ab} = \\sqrt[n]{a}\\,\\sqrt[n]{b}$", "$\\sqrt[n]{a^m} = a^{m/n}$", "$\\sqrt[n]{\\sqrt[k]{a}} = \\sqrt[nk]{a}$", "$\\sqrt[nk]{a^{mk}} = \\sqrt[n]{a^m}$"]),
  ("rule", "Ildizlarni kasr ko'rsatkichli daraja ko'rinishida yozish ko'pincha qulay: $\\sqrt[3]{x^2} = x^{2/3}$, $\\sqrt{x} \\cdot \\sqrt[3]{x} = x^{1/2 + 1/3} = x^{5/6}$."),
 ],
 "examples": [
  ("$\\sqrt[3]{54} : \\sqrt[3]{2} + \\sqrt[4]{16}$ ni hisoblang.", ["$\\sqrt[3]{27} = 3$.", "$\\sqrt[4]{16} = 2$; $3 + 2 = 5$."], "$5$"),
  ("$8^{2/3}$ ni hisoblang.", ["$8^{2/3} = (\\sqrt[3]{8})^2$.", "$2^2 = 4$."], "$4$"),
 ],
 "practice": [
  ("$\\sqrt[3]{-125} + \\sqrt[4]{81}$ ni hisoblang.", ["$-2$", "$2$", "$8$", "$-8$"], "A", "$-5 + 3 = -2$.", "-5 + 3 == -2 and (-5)**3 == -125 and 3**4 == 81"),
  ("$\\sqrt[3]{4} \\cdot \\sqrt[3]{16}$ ni hisoblang.", ["$4$", "$8$", "$\\sqrt[3]{20}$", "$2$"], "A", "$\\sqrt[3]{64} = 4$.", "4**3 == 4*16"),
  ("$27^{2/3}$ ni hisoblang.", ["$6$", "$9$", "$18$", "$3$"], "B", "$(\\sqrt[3]{27})^2 = 9$.", "close(27**(2/3), 9)"),
  ("$16^{-3/4}$ ni hisoblang.", ["$\\dfrac{1}{8}$", "$8$", "$-8$", "$\\dfrac{1}{12}$"], "A", "$16^{3/4} = 2^3 = 8$, teskarisi $\\dfrac{1}{8}$.", "close(16**(-3/4), 1/8)"),
  ("$\\sqrt{\\sqrt[3]{64}}$ ni hisoblang.", ["$2$", "$4$", "$8$", "$\\sqrt{8}$"], "A", "$\\sqrt[6]{64} = 2$.", "2**6 == 64"),
  ("$x > 0$ uchun $\\sqrt{x} \\cdot \\sqrt[4]{x}$ ni daraja ko'rinishida yozing.", ["$x^{3/4}$", "$x^{1/8}$", "$x^{2/3}$", "$x^{3/2}$"], "A", "$x^{1/2 + 1/4} = x^{3/4}$.", "F(1,2) + F(1,4) == F(3,4)"),
 ]},
{"code": "3.3", "title": "O'rta qiymatlar",
 "theory": [
  ("p", "$a$ va $b$ musbat sonlar uchun:"),
  ("ul", ["o'rta arifmetik: $\\dfrac{a + b}{2}$", "o'rta geometrik: $\\sqrt{ab}$", "$n$ ta sonning o'rta arifmetigi: $\\dfrac{a_1 + a_2 + \\dots + a_n}{n}$"]),
  ("rule", "Musbat sonlar uchun o'rta arifmetik o'rta geometrikdan kichik emas: $\\dfrac{a + b}{2} \\ge \\sqrt{ab}$; tenglik faqat $a = b$ da."),
  ("p", "Bu tengsizlikdan eng kichik va eng katta qiymatlarni topishda foydalaniladi: $x > 0$ da $x + \\dfrac{1}{x} \\ge 2$."),
 ],
 "examples": [
  ("$4$ va $25$ sonlarining o'rta arifmetigi va o'rta geometrigini toping.", ["O'rta arifmetik: $\\dfrac{4 + 25}{2} = 14{,}5$.", "O'rta geometrik: $\\sqrt{100} = 10$."], "$14{,}5$ va $10$"),
  ("$5$ ta sonning o'rta arifmetigi $12$. Ularga yana bir son qo'shilgandan keyin o'rta arifmetik $13$ bo'ldi. Qo'shilgan sonni toping.", ["Avvalgi yig'indi $5 \\cdot 12 = 60$, yangi yig'indi $6 \\cdot 13 = 78$.", "$78 - 60 = 18$."], "$18$"),
 ],
 "practice": [
  ("$9$ va $16$ sonlarining o'rta geometrigini toping.", ["$12{,}5$", "$12$", "$25$", "$7$"], "B", "$\\sqrt{144} = 12$.", "math.isqrt(9*16) == 12 and 12**2 == 144"),
  ("$3, 7, 8, 10, 12$ sonlarining o'rta arifmetigini toping.", ["$7$", "$8$", "$9$", "$10$"], "B", "$\\dfrac{40}{5} = 8$.", "F(3 + 7 + 8 + 10 + 12, 5) == 8"),
  ("Ikki sonning o'rta arifmetigi $15$, ulardan biri $11$. Ikkinchisini toping.", ["$4$", "$19$", "$26$", "$13$"], "B", "Yig'indi $30$; $30 - 11 = 19$.", "2*15 - 11 == 19"),
  ("$x > 0$ bo'lsa, $x + \\dfrac{9}{x}$ ning eng kichik qiymati nechaga teng?", ["$3$", "$6$", "$9$", "$10$"], "B", "$x + \\dfrac{9}{x} \\ge 2\\sqrt{9} = 6$; tenglik $x = 3$ da.", "min(t/100 + 9/(t/100) for t in range(1, 2000)) >= 6 - 1e-9 and close(3 + 9/3, 6)"),
  ("$10$ ta o'quvchining o'rtacha bahosi $4{,}2$. Yana $5$ ta o'quvchining o'rtacha bahosi $3{,}6$. $15$ ta o'quvchining o'rtacha bahosini toping.", ["$3{,}9$", "$4{,}0$", "$4{,}1$", "$3{,}8$"], "B", "$\\dfrac{42 + 18}{15} = \\dfrac{60}{15} = 4$.", "(10*F('4.2') + 5*F('3.6'))/15 == 4"),
  ("Musbat $a, b$ sonlar uchun $ab = 36$. $a + b$ ning eng kichik qiymati nechaga teng?", ["$6$", "$12$", "$18$", "$37$"], "B", "$a + b \\ge 2\\sqrt{ab} = 12$; tenglik $a = b = 6$ da.", "2*math.isqrt(36) == 12"),
 ]},
]}
