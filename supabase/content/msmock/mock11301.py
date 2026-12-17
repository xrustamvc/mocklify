# Milliy sertifikat · Matematika — 30-noyabr 2026, 1-smena (original test).
# Manba: "MS ORGINAL TEST yechimlar 30.11.2026 1-smena.pdf" — "Milliy sertifikat original test topshiriqlari kitobi",
# Jamshid Saidxonov Academy (saidxonov.academy). Savollar, javoblar va yechimlar manbadagidek, o'zgartirilmagan.
# Matematik yozuv $...$ ichida (KaTeX). <b>...</b> — manbadagi qalin matn.
#
# CLOSED: (savol, [A, B, C, D], javob harfi, rasm yoki None, yechim)      — 1–32
# MATCH:  {"stem", "options": [A..F], "image", "items": [(savol, javob harfi, yechim)]}   — 33–35
# OPEN:   (savol, [a) qism, b) qism], [a) javob, b) javob], rasm yoki None, yechim) — 36–45
#         javob — (ifoda, kalitdagi LaTeX ko'rinishi); build_msmock.py qiymatini hisoblaydi.

META = {
    "n": 11301,
    "label": "30-noyabr, 1-smena",
    "title": "Milliy sertifikat original test (30.11.2026, 1-smena)",
    "source": "Jamshid Saidxonov Academy",
    "date": "2026-11-30",
    "duration": 150,
}

CLOSED = [
# 1
(r"$2027^{2025}$ sonini $5$ ga bo‘lgandagi qoldiqni toping.",
 ["$1$", "$4$", "$3$", "$2$"], "D", None,
 r"Sonning $5$ ga bo‘lgandagi qoldig‘i oxirgi raqamga bog‘liq. $2027$ ning oxirgi raqami $7$, $7^n$ ning oxirgi raqamlari $7, 9, 3, 1$ bo‘lib, har $4$ qadamda takrorlanadi."
 r"$$2025 = 4 \cdot 506 + 1 \ \Rightarrow\ 2027^{2025} \text{ ning oxirgi raqami } 7.$$"
 r"$7$ ni $5$ ga bo‘lgandagi qoldiq $2$."),
# 2
(r"Hisoblang: $\dfrac{1}{2\sqrt{1} + 1\sqrt{2}} + \dfrac{1}{3\sqrt{2} + 2\sqrt{3}} + \dots + \dfrac{1}{100\sqrt{99} + 99\sqrt{100}}$.",
 [r"$\dfrac{9}{10}$", r"$\dfrac{8}{10}$", r"$\dfrac{7}{10}$", r"$\dfrac{6}{10}$"], "A", None,
 r"Umumiy had ($n = 1, 2, \dots, 99$):"
 r"$$\frac{1}{(n+1)\sqrt{n} + n\sqrt{n+1}} = \frac{1}{\sqrt{n}\sqrt{n+1}\,(\sqrt{n+1} + \sqrt{n})} = \frac{\sqrt{n+1} - \sqrt{n}}{\sqrt{n}\sqrt{n+1}} = \frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n+1}}.$$"
 r"Yig‘indi “teleskopik”:"
 r"$$\left(1 - \frac{1}{\sqrt{2}}\right) + \left(\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}}\right) + \dots + \left(\frac{1}{\sqrt{99}} - \frac{1}{\sqrt{100}}\right) = 1 - \frac{1}{10} = \frac{9}{10}.$$"),
# 3
(r"Ot va aravaning birgalikdagi narxi $56$ ming so‘m. Ot narxi necha ming so‘m bo‘lsa, arava narxi ot narxining shuncha foiziga teng. Ot va arava narxlari orasidagi farq necha ming so‘m?",
 ["$20$", "$40$", "$24$", "$16$"], "C", None,
 r"Ot narxi $x$ ming so‘m bo‘lsin. Arava narxi $x$ ning $x\,\%$ i: $\dfrac{x \cdot x}{100} = \dfrac{x^2}{100}$."
 r"$$x + \frac{x^2}{100} = 56 \ \Rightarrow\ x^2 + 100x - 5600 = 0 \ \Rightarrow\ x = 40 \ (x > 0).$$"
 r"Arava narxi $\dfrac{1600}{100} = 16$ ming so‘m. Farq: $40 - 16 = 24$ ming so‘m."),
# 4
(r"Mahsulot narxi avval $10\,\%$ ga, keyin esa $20\,\%$ ga oshirildi. Mahsulot narxi dastlabkiga nisbatan necha foizga oshgan?",
 ["$30$", "$32$", "$35$", "$40$"], "B", None,
 r"Dastlabki narx $100$ bo‘lsin. $10\,\%$ oshgach: $110$. Yana $20\,\%$ oshgach: $110 \cdot 1{,}2 = 132$. Narx $132 - 100 = 32$ ga, ya’ni $32\,\%$ ga oshgan. ($30\,\%$ — foizlarni oddiy qo‘shgan o‘quvchining xatosi.)"),
# 5
(r"Hisoblang: $\left(\left(-1^2\right)^3\right)^5 + \left(\left((-1)^3\right)^2\right)^5 + \left(\left((-1)^3\right)^5\right)^2$.",
 ["$1$", "$3$", "$-3$", "$-1$"], "A", None,
 r"<b>1.</b> $-1^2 = -(1^2) = -1$ (daraja faqat $1$ ga tegishli), demak $\left((-1)^3\right)^5 = (-1)^{15} = -1$." "\n"
 r"<b>2.</b> $\left((-1)^3\right)^2 = (-1)^6 = 1$, demak $1^5 = 1$." "\n"
 r"<b>3.</b> $\left((-1)^3\right)^5 = (-1)^{15} = -1$, demak $(-1)^2 = 1$." "\n"
 r"Yig‘indi: $-1 + 1 + 1 = 1$."),
# 6
(r"Hisoblang: $\sqrt{12 + \sqrt{12 + \sqrt{12 + \sqrt{12 + \dots}}}}$.",
 ["$3$", "$4$", r"$2\sqrt{3}$", "$12$"], "B", None,
 r"Ifoda qiymati $x > 0$ bo‘lsin. Birinchi ildiz ostidagi “dum” yana $x$ ga teng:"
 r"$$x = \sqrt{12 + x} \ \Rightarrow\ x^2 - x - 12 = 0 \ \Rightarrow\ (x - 4)(x + 3) = 0 \ \Rightarrow\ x = 4.$$"),
# 7
(r"Hisoblang: $\dfrac{1}{\sqrt{2} + \sqrt{3}} + \dfrac{1}{2 + \sqrt{3}} + \dfrac{1}{\sqrt{2} + 1}$.",
 [r"$2 + \sqrt{3} - 2\sqrt{2}$", r"$2 - \sqrt{3}$", "$1$", r"$\sqrt{3} - \sqrt{2}$"], "C", None,
 r"Har bir kasrni qo‘shmasiga ko‘paytiramiz (maxrajlar $1$ ga aylanadi):"
 r"$$\frac{1}{\sqrt{3} + \sqrt{2}} = \sqrt{3} - \sqrt{2}, \qquad \frac{1}{2 + \sqrt{3}} = 2 - \sqrt{3}, \qquad \frac{1}{\sqrt{2} + 1} = \sqrt{2} - 1.$$"
 r"Yig‘indi: $(\sqrt{3} - \sqrt{2}) + (2 - \sqrt{3}) + (\sqrt{2} - 1) = 1$."),
# 8
(r"Arifmetik progressiyada $S_4 = S_7$ bo‘lsa, $S_{11}$ ni toping.",
 ["$11$", "$22$", "$1$", "$0$"], "D", None,
 r"$S_7 - S_4 = a_5 + a_6 + a_7 = 3a_6 = 0$, demak $a_6 = 0$."
 r"$$S_{11} = \frac{a_1 + a_{11}}{2} \cdot 11 = \frac{2a_6}{2} \cdot 11 = 11a_6 = 0.$$"),
# 9
(r"Maxraji $q < 1$ bo‘lgan geometrik progressiyada $b_1 + b_3 = 15$ va $b_1 + b_7 = 195$. $S_7$ ni toping.",
 ["$129$", "$381$", "$-129$", "$127$"], "A", None,
 r"<b>1.</b> $b_1(1 + q^2) = 15$, $b_1(1 + q^6) = 195$. Bo‘lamiz ($1 + q^6 = (1 + q^2)(1 - q^2 + q^4)$):"
 r"$$1 - q^2 + q^4 = 13 \ \Rightarrow\ q^4 - q^2 - 12 = 0 \ \Rightarrow\ q^2 = 4.$$"
 r"$q < 1$ bo‘lgani uchun $q = -2$, $b_1 = \dfrac{15}{5} = 3$." "\n"
 r"<b>2.</b>"
 r"$$S_7 = \frac{b_1(1 - q^7)}{1 - q} = \frac{3\,(1 + 128)}{3} = 129.$$"
 r"($381$ — $q = 2$ olgan o‘quvchining javobi.)"),
# 10
(r"Agar $a + b = 6$ va $a \cdot b = 4$ bo‘lsa, $\sqrt{\dfrac{a}{b}} + \sqrt{\dfrac{b}{a}}$ ifodaning qiymatini toping.",
 [r"$\sqrt{6}$", "$2$", "$9$", "$3$"], "D", None,
 r"$a + b > 0$ va $ab > 0$, demak $a > 0$, $b > 0$. Umumiy maxrajga keltiramiz:"
 r"$$\sqrt{\frac{a}{b}} + \sqrt{\frac{b}{a}} = \frac{a + b}{\sqrt{ab}} = \frac{6}{\sqrt{4}} = 3.$$"),
# 11
(r"Agar $a = \dfrac{\sqrt{5} - 1}{2}$ bo‘lsa, $a^5 + a^4 - a^3 - a^2 + a + 2$ ifodaning qiymatini toping.",
 [r"$\sqrt{5} - 1$", r"$\sqrt{5}$", "$1$", r"$\sqrt{5} + 1$"], "B", None,
 r"<b>1.</b> $2a + 1 = \sqrt{5} \Rightarrow 4a^2 + 4a + 1 = 5 \Rightarrow a^2 + a - 1 = 0$." "\n"
 r"<b>2.</b> Ifodani guruhlaymiz:"
 r"$$a^5 + a^4 - a^3 - a^2 + a + 2 = a^3(a^2 + a - 1) - (a^2 + a - 1) + 2a + 1 = 2a + 1 = \sqrt{5}.$$"),
# 12
(r"Sonlarni o‘sish tartibida joylashtiring: $a = \cos\dfrac{\pi}{7}$, $b = \cos^2\dfrac{\pi}{7}$, $c = \cos\dfrac{\pi}{11}$.",
 ["$a < b < c$", "$c < b < a$", "$b < a < c$", "$c < a < b$"], "C", None,
 r"<b>1.</b> $0 < \cos\dfrac{\pi}{7} < 1$, shuning uchun $b = \cos^2\dfrac{\pi}{7} < \cos\dfrac{\pi}{7} = a$." "\n"
 r"<b>2.</b> $0 < \dfrac{\pi}{11} < \dfrac{\pi}{7} < \dfrac{\pi}{2}$ va kosinus bu oraliqda kamayuvchi: $c = \cos\dfrac{\pi}{11} > \cos\dfrac{\pi}{7} = a$." "\n"
 r"Demak, $b < a < c$."),
# 13
(r"$\alpha$ va $\beta$ qo‘shni burchaklar bo‘lib, $\alpha > \beta > 0$. Agar $\sin\alpha + \sin\beta = \dfrac{2\sqrt{3}}{3} \cdot \sin(\alpha - \beta)$ tenglik o‘rinli bo‘lsa, $\alpha - \beta$ ning qiymatini toping.",
 [r"$60^\circ$", r"$150^\circ$", r"$45^\circ$", r"$120^\circ$"], "D", None,
 r"<b>1.</b> Qo‘shni burchaklar: $\alpha + \beta = 180^\circ$, demak $\sin\beta = \sin\alpha$ va"
 r"$$\sin(\alpha - \beta) = \sin(2\alpha - 180^\circ) = -\sin 2\alpha = -2\sin\alpha\cos\alpha.$$"
 r"<b>2.</b> Tenglik: $2\sin\alpha = \dfrac{2\sqrt{3}}{3} \cdot (-2\sin\alpha\cos\alpha)$. $\sin\alpha \ne 0$ ga bo‘lamiz:"
 r"$$\cos\alpha = -\frac{3}{2\sqrt{3}} = -\frac{\sqrt{3}}{2} \ \Rightarrow\ \alpha = 150^\circ, \quad \beta = 30^\circ.$$"
 r"<b>3.</b> $\alpha - \beta = 120^\circ$."),
# 14
(r"Tenglamaning haqiqiy ildizlari yig‘indisini toping (agar ildiz yagona bo‘lsa, o‘sha ildizni toping): $2^{x+1} + \dfrac{15}{2^x + 1} = 11$.",
 ["$1$", "$3$", "$0$", "$9$"], "A", None,
 r"$2^x = t > 0$ belgilaymiz:"
 r"$$2t + \frac{15}{t + 1} = 11 \ \Rightarrow\ 2t^2 + 2t + 15 = 11t + 11 \ \Rightarrow\ 2t^2 - 9t + 4 = 0 \ \Rightarrow\ t_1 = 4,\ t_2 = \frac{1}{2}.$$"
 r"$2^x = 4 \Rightarrow x = 2$; $2^x = \tfrac{1}{2} \Rightarrow x = -1$. Yig‘indi: $2 + (-1) = 1$."),
# 15
(r"Tenglamaning haqiqiy ildizlari yig‘indisini toping (agar ildiz yagona bo‘lsa, o‘sha ildizni toping): $(x - 3)(x - 4)(x - 6)(x - 8) = 2x^2$.",
 ["$-12$", "$12$", "$21$", "$-21$"], "B", None,
 r"<b>1.</b> Ko‘paytuvchilarni juftlaymiz ($3 \cdot 8 = 4 \cdot 6 = 24$):"
 r"$$(x^2 - 11x + 24)(x^2 - 10x + 24) = 2x^2.$$"
 r"$x = 0$ ildiz emas, $x^2$ ga bo‘lamiz va $u = x + \dfrac{24}{x}$ belgilaymiz:"
 r"$$(u - 11)(u - 10) = 2 \ \Rightarrow\ u^2 - 21u + 108 = 0 \ \Rightarrow\ u = 9 \text{ yoki } u = 12.$$"
 r"<b>2.</b> $x + \dfrac{24}{x} = 9$: $x^2 - 9x + 24 = 0$, $D = 81 - 96 < 0$ — haqiqiy ildiz yo‘q." "\n"
 r"$x + \dfrac{24}{x} = 12$: $x^2 - 12x + 24 = 0$, $D = 144 - 96 > 0$ — ikki ildiz, yig‘indisi $12$ (Viyet)." "\n"
 r"($21$ — $u = 9$ holni tekshirmagan o‘quvchining javobi.)"),
# 16
(r"$|2x + 3| = 15$ tenglamaning ildizlari yig‘indisini toping.",
 ["$-1{,}5$", "$3$", "$-3$", "$-15$"], "C", None,
 r"$2x + 3 = 15 \Rightarrow x = 6$; $2x + 3 = -15 \Rightarrow x = -9$. Yig‘indi: $6 + (-9) = -3$."),
# 17
(r"Tenglamaning haqiqiy yechimlari yig‘indisini toping (agar u bitta bo‘lsa, shu ildizini toping): $\dfrac{2 - 4\log_{12} 2}{\log_{12}(x + 2)} - \dfrac{\log_6(8 - x)}{\log_6(x + 2)} = 1$.",
 ["$9$", "Haqiqiy yechimga ega emas", "$6$", "$7$"], "D", None,
 r"<b>1.</b> Aniqlanish sohasi: $x + 2 > 0$, $x + 2 \ne 1$, $8 - x > 0$, ya’ni $-2 < x < 8$, $x \ne -1$." "\n"
 r"<b>2.</b> $2 - 4\log_{12} 2 = 2\bigl(1 - \log_{12} 4\bigr) = 2\log_{12} 3 = \log_{12} 9$. Yangi asosga o‘tish formulasi bilan:"
 r"$$\log_{x+2} 9 - \log_{x+2}(8 - x) = 1 \ \Rightarrow\ \frac{9}{8 - x} = x + 2.$$"
 r"<b>3.</b> $9 = (8 - x)(x + 2) \Rightarrow x^2 - 6x - 7 = 0 \Rightarrow x = 7$ yoki $x = -1$. $x = -1$ da asos $x + 2 = 1$ — mos emas."),
# 18
(r"Tengsizlikni yeching: $\dfrac{(x - 4)^2}{(x + 3)(x - 2)} \le 0$.",
 [r"$(-3;\ 2) \cup \{4\}$", r"$(-3;\ 2)$", r"$(-\infty;\ -3) \cup (2;\ +\infty)$", r"$(-3;\ 2] \cup \{4\}$"], "A", None,
 r"<b>1.</b> $x = 4$ da surat $0$ — tengsizlik bajariladi ($0 \le 0$)." "\n"
 r"<b>2.</b> $x \ne 4$ da $(x - 4)^2 > 0$, demak $(x + 3)(x - 2) < 0 \Leftrightarrow -3 < x < 2$ ($x = -3$, $x = 2$ da maxraj nolga aylanadi)."),
# 19
(r"Tengsizlikning butun yechimlari sonini toping: $\dfrac{x^2 + 3x - 3}{(x + 2)^2 - 36} \le \dfrac{x + 3}{2x + 16}$.",
 ["$5$ ta", "$7$ ta", "$6$ ta", "$8$ ta"], "B", None,
 r"<b>1.</b> $(x + 2)^2 - 36 = (x - 4)(x + 8)$, $2x + 16 = 2(x + 8)$. Umumiy maxrajga keltiramiz:"
 r"$$\frac{2(x^2 + 3x - 3) - (x + 3)(x - 4)}{2(x - 4)(x + 8)} \le 0 \ \Leftrightarrow\ \frac{x^2 + 7x + 6}{(x - 4)(x + 8)} \le 0 \ \Leftrightarrow\ \frac{(x + 1)(x + 6)}{(x - 4)(x + 8)} \le 0.$$"
 r"<b>2.</b> Intervallar usuli (nuqtalar $-8$, $-6$, $-1$, $4$): $x \in (-8;\ -6] \cup [-1;\ 4)$." "\n"
 r"<b>3.</b> Butun yechimlar: $-7, -6, -1, 0, 1, 2, 3$ — jami $7$ ta."),
# 20
(r"Agar $f(x + 1) = f(x) + 2x + 1$ va $f(1) = 1$ berilgan bo‘lsa, $f(12)$ ni toping.",
 ["$169$", "$121$", "$144$", "$143$"], "C", None,
 r"$f(2) = 1 + 3 = 4$, $f(3) = 4 + 5 = 9$, $\dots$ — har qadamda navbatdagi toq son qo‘shiladi:"
 r"$$f(12) = 1 + 3 + 5 + \dots + 23 = 12^2 = 144.$$"
 r"(Umuman, $f(n) = n^2$: $(n + 1)^2 = n^2 + 2n + 1$.)"),
# 21
(r"Barcha haqiqiy sonlar to‘plamida aniqlangan $y = f(x)$ funksiyaning eng kichik musbat davri $8$ ga teng. Rasmda ushbu funksiyaning $[-3;\ 5]$ oraliqdagi grafigi tasvirlangan. $\dfrac{f(21) \cdot f(17)}{f(-9)}$ ifodaning qiymatini toping.",
 ["$3$", "$2$", "$-2$", "$-3$"], "D", "q21.png",
 r"Davr $8$ bo‘lgani uchun argumentni $[-3;\ 5]$ ga keltiramiz:"
 r"$$f(21) = f(21 - 16) = f(5) = 2, \qquad f(17) = f(17 - 16) = f(1) = 3, \qquad f(-9) = f(-9 + 8) = f(-1) = -2.$$"
 r"$$\frac{f(21) \cdot f(17)}{f(-9)} = \frac{2 \cdot 3}{-2} = -3.$$"),
# 22
(r"$f(x) = \dfrac{\sin x + \cos x}{\sin x - \cos x}$ bo‘lsa, $f'\left(\dfrac{\pi}{12}\right)$ ni toping.",
 ["$-4$", "$2$", "$4$", "$1$"], "A", None,
 r"<b>1.</b> Bo‘linmaning hosilasi:"
 r"$$f'(x) = \frac{(\cos x - \sin x)(\sin x - \cos x) - (\sin x + \cos x)(\cos x + \sin x)}{(\sin x - \cos x)^2} = \frac{-(\sin x - \cos x)^2 - (\sin x + \cos x)^2}{(\sin x - \cos x)^2}.$$"
 r"Suratda $-(1 - \sin 2x) - (1 + \sin 2x) = -2$, maxrajda $1 - \sin 2x$:"
 r"$$f'(x) = -\frac{2}{1 - \sin 2x}.$$"
 r"<b>2.</b> $\sin\dfrac{\pi}{6} = \dfrac{1}{2}$: $f'\left(\dfrac{\pi}{12}\right) = -\dfrac{2}{1 - \frac{1}{2}} = -4$."),
# 23
(r"Integralni hisoblang: $\displaystyle\int \frac{dx}{\sin^6 x + \cos^6 x}$.",
 [r"$\dfrac{1}{2}\operatorname{arctg}\left(\dfrac{\operatorname{tg} 2x}{2}\right) + C$", r"$\operatorname{arctg}\left(\dfrac{\operatorname{tg} 2x}{2}\right) + C$",
  r"$\operatorname{arctg}(2\operatorname{tg} 2x) + C$", r"$2\operatorname{arctg}\left(\dfrac{\operatorname{tg} 2x}{2}\right) + C$"], "B", None,
 r"<b>1.</b> $\sin^6 x + \cos^6 x = (\sin^2 x + \cos^2 x)^3 - 3\sin^2 x\cos^2 x = 1 - \dfrac{3}{4}\sin^2 2x$." "\n"
 r"<b>2.</b> $t = \operatorname{tg} 2x$: $\sin^2 2x = \dfrac{t^2}{1 + t^2}$, $dx = \dfrac{dt}{2(1 + t^2)}$. U holda"
 r"$$1 - \frac{3}{4} \cdot \frac{t^2}{1 + t^2} = \frac{4 + t^2}{4(1 + t^2)}, \qquad \int \frac{4(1 + t^2)}{4 + t^2} \cdot \frac{dt}{2(1 + t^2)} = \int \frac{2\,dt}{4 + t^2} = \operatorname{arctg}\frac{t}{2} + C.$$"),
# 24
(r"Radiuslari $3$ va $1$ ga teng bo‘lgan ikki aylana o‘zaro tashqi urinadi va ikkalasi ham bitta to‘g‘ri chiziqqa urinadi (rasmga qarang). Shtrixlangan soha yuzini toping.",
 [r"$4\sqrt{3} - \dfrac{5\pi}{3}$", r"$8\sqrt{3} - \dfrac{11\pi}{6}$", r"$4\sqrt{3} - \dfrac{11\pi}{6}$", r"$4\sqrt{3} - 2\pi$"], "C", "q24.png",
 r"<b>1.</b> Markazlar $O_1$, $O_2$, urinish nuqtalari $T_1$, $T_2$. $O_1O_2 = 3 + 1 = 4$, $O_1T_1 - O_2T_2 = 2$, demak"
 r"$$T_1T_2 = \sqrt{4^2 - 2^2} = 2\sqrt{3}, \qquad S_{O_1T_1T_2O_2} = \frac{3 + 1}{2} \cdot 2\sqrt{3} = 4\sqrt{3}.$$"
 r"<b>2.</b> $\cos\angle T_1O_1O_2 = \dfrac{2}{4} = \dfrac{1}{2}$, demak $\angle O_1 = 60^\circ$, $\angle O_2 = 180^\circ - 60^\circ = 120^\circ$. Sektorlar:"
 r"$$S_1 = \frac{60}{360} \cdot 9\pi = \frac{3\pi}{2}, \qquad S_2 = \frac{120}{360} \cdot \pi = \frac{\pi}{3}.$$"
 r"<b>3.</b> $$S = 4\sqrt{3} - \frac{3\pi}{2} - \frac{\pi}{3} = 4\sqrt{3} - \frac{11\pi}{6}.$$"),
# 25
(r"$ABC$ uchburchakda $AB = 6$, $AC = 10$, $AD$ — mediana. $AD$ mediana nechta butun qiymat qabul qilishi mumkin?",
 ["$11$ ta", "$7$ ta", "$6$ ta", "$5$ ta"], "D", "q25.png",
 r"Medianani o‘zining uzunligicha davom ettiramiz: $AD = DE$. $ABEC$ — parallelogramm, $BE = AC = 10$. $ABE$ uchburchakda $AE = 2AD$ va uchburchak tengsizligi:"
 r"$$10 - 6 < 2AD < 10 + 6 \ \Rightarrow\ 2 < AD < 8.$$"
 r"Butun qiymatlar: $3, 4, 5, 6, 7$ — jami $5$ ta."),
# 26
(r"$ABC$ uchburchakning $AB$ tomonidan $D$ nuqta, $BC$ tomonidan esa $E$ nuqta olingan. $AE$ va $CD$ kesmalar $F$ nuqtada kesishadi. Agar $\dfrac{AD}{DB} = \dfrac{1}{3}$, $\dfrac{BE}{EC} = \dfrac{3}{5}$ va $AF = 8$ bo‘lsa, $FE$ kesmaning uzunligini toping.",
 ["$15$", "$12$", "$10$", "$16$"], "A", "q26.png",
 r"$ABE$ uchburchak va $D$, $F$, $C$ nuqtalardan o‘tuvchi to‘g‘ri chiziq uchun Menelay teoremasi:"
 r"$$\frac{AD}{DB} \cdot \frac{BC}{CE} \cdot \frac{EF}{FA} = 1.$$"
 r"$\dfrac{BE}{EC} = \dfrac{3}{5}$ dan $\dfrac{BC}{CE} = \dfrac{8}{5}$:"
 r"$$\frac{1}{3} \cdot \frac{8}{5} \cdot \frac{EF}{8} = 1 \ \Rightarrow\ EF = 15.$$"),
# 27
(r"Tomoni $1$ ga teng bo‘lgan $ABCD$ kvadrat berilgan. Markazlari kvadratning uchlarida, radiuslari esa $1$ ga teng bo‘lgan to‘rtta aylana chizilgan. Shtrixlangan sohaning yuzini toping.",
 [r"$\dfrac{2\pi}{3} - \sqrt{3} + 1$", r"$\dfrac{\pi}{3} + \sqrt{3} - 2$", r"$\dfrac{2\pi}{3} + \sqrt{3} - 3$", r"$\pi - \sqrt{3} - 1$"], "C", "q27.png",
 r"<b>1.</b> Shtrixlangan soha — ikkita “linza” ($AC$ va $BD$ diagonallar bo‘ylab) birlashmasi. Har bir linza ikkita segmentdan iborat:"
 r"$$S_{\text{linza}} = 2\left(\frac{\pi}{4} - \frac{1}{2}\right) = \frac{\pi}{2} - 1.$$"
 r"<b>2.</b> Linzalarning umumiy qismi — to‘rtala doiraga tegishli markaziy soha. Uning yuzi (ma’lum natija): $S_0 = \dfrac{\pi}{3} + 1 - \sqrt{3}$." "\n"
 r"(Hisob: kvadrat ichida $A$ markazli doiradan tashqaridagi qism $1 - \frac{\pi}{4}$; $A$ va $B$ markazli doiralardan tashqaridagi qism $1 - \frac{\sqrt{3}}{4} - \frac{\pi}{6}$; ichma-ich chiqarish formulasi bilan $S_0 = 1 - 4\left(1 - \frac{\pi}{4}\right) + 4\left(1 - \frac{\sqrt{3}}{4} - \frac{\pi}{6}\right) = \frac{\pi}{3} + 1 - \sqrt{3}$.)" "\n"
 r"<b>3.</b> $$S = 2\left(\frac{\pi}{2} - 1\right) - \left(\frac{\pi}{3} + 1 - \sqrt{3}\right) = \frac{2\pi}{3} + \sqrt{3} - 3.$$"),
# 28
(r"Tomoni $4$ ga teng muntazam oltiburchak ichida ixtiyoriy $P$ nuqta olingan. $P$ nuqtadan oltiburchak tomonlarigacha bo‘lgan masofalar yig‘indisini toping: $h_1 + h_2 + \dots + h_6$.",
 [r"$24\sqrt{3}$", r"$12\sqrt{3}$", "$24$", r"$6\sqrt{3}$"], "B", "q28.png",
 r"<b>1.</b> Oltiburchakning qarama-qarshi tomonlari parallel. $P$ nuqta ikkita parallel tomon orasida yotadi, shuning uchun bu tomonlargacha masofalar yig‘indisi ular orasidagi masofaga teng — $2r$, bunda $r = \dfrac{4\sqrt{3}}{2} = 2\sqrt{3}$ — apofema." "\n"
 r"<b>2.</b> Uchta juft parallel tomon:"
 r"$$h_1 + \dots + h_6 = 3 \cdot 2r = 3 \cdot 4\sqrt{3} = 12\sqrt{3}.$$"),
# 29
(r"$x^2 + y^2 = 85$ aylana va $y = 2x - 5$ to‘g‘ri chiziq $A$ va $B$ nuqtalarda kesishadi. $AB$ vatar uzunligini toping.",
 [r"$8\sqrt{5}$", "$16$", r"$2\sqrt{85}$", r"$4\sqrt{5}$"], "A", "q29.png",
 r"<b>1.</b> Markazdan to‘g‘ri chiziqqacha masofa ($2x - y - 5 = 0$):"
 r"$$d = \frac{|-5|}{\sqrt{2^2 + 1^2}} = \sqrt{5}.$$"
 r"<b>2.</b> $R^2 = 85$:"
 r"$$AB = 2\sqrt{R^2 - d^2} = 2\sqrt{85 - 5} = 2\sqrt{80} = 8\sqrt{5}.$$"
 r"(Tekshiruv: kesishish nuqtalari $A(-2;\ -9)$, $B(6;\ 7)$, $AB = \sqrt{64 + 256} = 8\sqrt{5}$.)"),
# 30
(r"Konusning yon sirti yuzi asosining yuzidan $3$ marta katta, balandligi esa $12$ ga teng. Konusning hajmini toping.",
 [r"$144\pi$", r"$72\pi$", r"$36\pi$", r"$216\pi$"], "B", None,
 r"<b>1.</b> $\pi rl = 3\pi r^2 \Rightarrow l = 3r$." "\n"
 r"<b>2.</b> $l^2 = r^2 + h^2 \Rightarrow 9r^2 = r^2 + 144 \Rightarrow r^2 = 18$." "\n"
 r"<b>3.</b> $$V = \frac{1}{3}\pi r^2 h = \frac{1}{3}\pi \cdot 18 \cdot 12 = 72\pi.$$"),
# 31
(r"Rasmda $A$, $B$ va $C$ to‘plamlarning elementlari Eyler–Venn diagrammasida berilgan. $(A \cup C) \cap B'$ to‘plamning elementlari sonini toping.",
 ["$4$", "$8$", "$10$", "$6$"], "D", "q31.png",
 r"$B'$ — $B$ ga tegishli bo‘lmagan elementlar. $(A \cup C) \cap B'$ — $A$ yoki $C$ ga tegishli, lekin $B$ ga tegishli bo‘lmagan elementlar:" "\n"
 r"• faqat $A$: $7$, $9$;" "\n"
 r"• $A \cap C$, lekin $B$ da emas: $10$;" "\n"
 r"• faqat $C$: $12$, $13$, $14$." "\n"
 r"Jami $6$ ta element: $\{7;\ 9;\ 10;\ 12;\ 13;\ 14\}$."),
# 32
(r"$0, 1, 2, 4, 8, 9$ raqamlaridan raqamlari takrorlanmaydigan uch xonali son tasodifiy ravishda tuzildi. Bu sonning toq son bo‘lish ehtimolligini toping.",
 [r"$\dfrac{3}{10}$", r"$\dfrac{1}{3}$", r"$\dfrac{8}{25}$", r"$\dfrac{2}{5}$"], "C", None,
 r"<b>1.</b> Barcha sonlar: birinchi raqam $0$ dan farqli — $5$ usul, ikkinchisi — $5$ usul, uchinchisi — $4$ usul: $5 \cdot 5 \cdot 4 = 100$." "\n"
 r"<b>2.</b> Toq sonlar: oxirgi raqam $1$ yoki $9$ — $2$ usul; birinchi raqam $0$ dan va oxirgisidan farqli — $4$ usul; o‘rtadagisi — $4$ usul: $2 \cdot 4 \cdot 4 = 32$." "\n"
 r"<b>3.</b> $$P = \frac{32}{100} = \frac{8}{25}.$$"),
]

_HEX = r"Oltiburchak markazi $O$, uchlari $O$ dan $4$ masofada (muntazam oltiburchakda $R = a = 4$). Kichik sferalar markazlari — oltiburchak uchlari, radiuslari $2$." "\n"
MATCH = {
    "stem": r"Topshiriqlar (33–35) va javob variantlarini (A–F) o‘zaro moslashtiring. Tomoni $4$ ga teng bo‘lgan muntazam oltiburchakning har bir uchida markazi yotuvchi, radiuslari $2$ ga teng bo‘lgan oltita sfera chizilgan. Markazi oltiburchakning katta diagonallari kesishgan nuqtada yotuvchi $S$ sfera ichki tomondan barcha oltita sferaga urinadi. $Q$ sfera esa ushbu oltita sferaga tashqi tomondan, $S$ sferaga esa ichki tomondan urinadi.",
    "options": ["$3$", r"$2\sqrt{13}$", "$6$", "$2$", "$4$", "$5$"],
    "image": "q33.png",
    "items": [
        # 33
        (r"<b>$S$ sferaning radiusini toping.</b>", "C",
         _HEX + r"$S$ sfera markazi $O$, u kichik sferalarga ichki tomondan urinadi, shuning uchun uning radiusi markazlar orasidagi masofa va kichik sfera radiusi yig‘indisiga teng:"
         r"$$R_S = 4 + 2 = 6.$$"),
        # 34
        (r"<b>$Q$ sferaning radiusini toping.</b>", "A",
         _HEX + r"Simmetriya bo‘yicha $Q$ markazi oltiburchak tekisligiga $O$ nuqtada o‘tkazilgan perpendikulyarda, $OQ = h$. $Q$ ning radiusi $r$ bo‘lsin." "\n"
         r"• $Q$ sfera $S$ ga ichki urinadi: $h = 6 - r$;" "\n"
         r"• $Q$ kichik sferalarga tashqi urinadi: $\sqrt{4^2 + h^2} = r + 2$."
         r"$$16 + (6 - r)^2 = (r + 2)^2 \ \Rightarrow\ 52 - 12r = 4r + 4 \ \Rightarrow\ r = 3.$$"),
        # 35
        (r"<b>$S$ va $Q$ sferalar urinish nuqtasidan oltiburchakning uchigacha bo‘lgan masofani toping.</b>", "B",
         _HEX + r"$R_S = 6$, $Q$ ning radiusi $3$, $OQ = 6 - 3 = 3$. $S$ va $Q$ ning urinish nuqtasi $T$ — $O$ va $Q$ markazlardan o‘tuvchi to‘g‘ri chiziqda, $OT = 6$, ya’ni $T$ oltiburchak tekisligidan $6$ balandlikda, $O$ ning ustida. Oltiburchak uchi $V$ uchun $OV = 4$, $OT \perp OV$:"
         r"$$TV = \sqrt{OT^2 + OV^2} = \sqrt{36 + 16} = \sqrt{52} = 2\sqrt{13}.$$"),
    ],
}

OPEN = [
# 36
(r"$2\left(x^2 + 1\right)^2 + ax\left(x^2 + 1\right) + 2x^2 = 0$ tenglama berilgan.",
 [r"$a = -5$ bo‘lganda tenglamaning haqiqiy ildizlari yig‘indisini toping (agar ildiz yagona bo‘lsa, o‘sha ildizni toping).",
  r"Tenglama haqiqiy ildizga ega bo‘lmaydigan $a$ ning barcha natural qiymatlari yig‘indisini toping."],
 [("1", "1"), ("10", "10")], None,
 r"$x = 0$ ildiz emas ($2 \ne 0$). Tenglamani $x^2$ ga bo‘lamiz va $t = \dfrac{x^2 + 1}{x} = x + \dfrac{1}{x}$ belgilaymiz. Har qanday $x \ne 0$ da $|t| \ge 2$, va har bir $|t| \ge 2$ uchun $x$ mavjud:"
 r"$$2t^2 + at + 2 = 0.$$"
 r"<b>a)</b> $a = -5$: $2t^2 - 5t + 2 = 0 \Rightarrow t = 2$ yoki $t = \dfrac{1}{2}$. $t = \frac{1}{2}$ — $|t| < 2$, mos emas. $x + \dfrac{1}{x} = 2 \Rightarrow (x - 1)^2 = 0 \Rightarrow x = 1$. Ildiz yagona: $1$." "\n"
 r"<b>b)</b> $2t^2 + at + 2 = 0$ ning ildizlari ko‘paytmasi $t_1t_2 = 1$. Haqiqiy ildizlar uchun $a^2 \ge 16$, ya’ni $a \ge 4$ ($a$ natural). Ildizlar $t$ va $\frac{1}{t}$ (bir xil ishorali), $|t_1| + |t_2| = \dfrac{a}{2}$. Ulardan biri $|t| \ge 2$ bo‘lishi uchun $|t_1| + |t_2| \ge 2 + \frac{1}{2}$, ya’ni $a \ge 5$ kerak. Demak, $a = 1, 2, 3, 4$ da tenglama haqiqiy ildizga ega emas ($a = 4$ da $t = -1$, $|t| < 2$). $a = 5$ da $t = -2$, $x = -1$ — ildiz bor." "\n"
 r"Yig‘indi: $1 + 2 + 3 + 4 = 10$."),
# 37
(r"Tenglama berilgan: $\sin^{10} x + \cos^{10} x = 1$.",
 [r"Tenglamaning $[0;\ 2\pi]$ oraliqda nechta haqiqiy ildizi bor?",
  r"Tenglamaning $[0;\ \pi]$ oraliqdagi ildizlari yig‘indisini toping."],
 [("5", "5"), ("3*pi/2", r"\dfrac{3\pi}{2}")], None,
 r"$0 \le \sin^2 x \le 1$ bo‘lgani uchun $\sin^{10} x \le \sin^2 x$, xuddi shunday $\cos^{10} x \le \cos^2 x$. Demak"
 r"$$\sin^{10} x + \cos^{10} x \le \sin^2 x + \cos^2 x = 1,$$"
 r"tenglik faqat $\sin^2 x \in \{0;\ 1\}$ da bajariladi, ya’ni $x = \dfrac{\pi k}{2}$, $k \in \mathbb{Z}$." "\n"
 r"<b>a)</b> $[0;\ 2\pi]$ da: $0,\ \frac{\pi}{2},\ \pi,\ \frac{3\pi}{2},\ 2\pi$ — <b>$5$ ta</b>." "\n"
 r"<b>b)</b> $[0;\ \pi]$ da: $0 + \dfrac{\pi}{2} + \pi = \dfrac{3\pi}{2}$."),
# 38
(r"$g(x) = 2\cos 6x - 4\cos 3x + 1$ va $f(x) = \sqrt{49 - g^2(x)}$ funksiyalar berilgan.",
 [r"$g(x)$ funksiyaning qiymatlar sohasiga tegishli butun sonlar nechta?",
  r"$f(x)$ funksiyaning qiymatlar sohasidagi butun qiymatlari yig‘indisini toping."],
 [("10", "10"), ("28", "28")], None,
 r"<b>1.</b> $\cos 6x = 2\cos^2 3x - 1$, $c = \cos 3x \in [-1;\ 1]$:"
 r"$$g = 4c^2 - 4c - 1 = (2c - 1)^2 - 2.$$"
 r"$c = \frac{1}{2}$ da eng kichik qiymat $-2$, $c = -1$ da eng katta qiymat $9 - 2 = 7$. $E(g) = [-2;\ 7]$." "\n"
 r"<b>a)</b> Butun sonlar: $-2, -1, 0, \dots, 7$ — <b>$10$ ta</b>." "\n"
 r"<b>b)</b> $g \in [-2;\ 7] \Rightarrow g^2 \in [0;\ 49] \Rightarrow 49 - g^2 \in [0;\ 49] \Rightarrow f \in [0;\ 7]$. Butun qiymatlar yig‘indisi:"
 r"$$0 + 1 + 2 + \dots + 7 = 28.$$"),
# 39
(r"$ABCD$ to‘g‘ri to‘rtburchak shaklidagi yerning $A$ nuqtasida suv ombori va $C$ nuqtasida issiqxona joylashgan. Suv omboridan issiqxonaga $A$ dan $E$ orqali $C$ nuqtaga suv olib borish uchun $AE$ yo‘l bo‘yicha soatiga $3$ m, $EC$ yo‘l bo‘yicha esa soatiga $5$ m tezlikda ariq qazilmoqda ($E \in BC$). Bunda $AB = 30$ m, $BC = 80$ m.",
 [r"Agar ariq qazish uchun eng kam vaqt sarflangan bo‘lsa, suv omboridan issiqxonagacha bo‘lgan ariqni qazish uchun necha soat vaqt sarflangan?",
  r"Ariq qazish minimal vaqtda bajarilgan bo‘lsa, $EC$ ariq uzunligini toping."],
 [("24", "24"), ("57.5", "57{,}5")], "q39.png",
 r"$BE = x$ ($0 \le x \le 80$). $AE = \sqrt{900 + x^2}$, $EC = 80 - x$. Sarflangan vaqt:"
 r"$$t(x) = \frac{\sqrt{900 + x^2}}{3} + \frac{80 - x}{5}.$$"
 r"$t'(x) = \dfrac{x}{3\sqrt{900 + x^2}} - \dfrac{1}{5} = 0 \Rightarrow 5x = 3\sqrt{900 + x^2} \Rightarrow 16x^2 = 8100 \Rightarrow x = 22{,}5$. Bu nuqtada $t'$ ishorasi “$-$” dan “$+$” ga o‘zgaradi — minimum." "\n"
 r"$AE = \sqrt{900 + 506{,}25} = 37{,}5$ m, $EC = 80 - 22{,}5 = 57{,}5$ m." "\n"
 r"<b>a)</b> $t = \dfrac{37{,}5}{3} + \dfrac{57{,}5}{5} = 12{,}5 + 11{,}5 = 24$ soat." "\n"
 r"<b>b)</b> $EC = 57{,}5$ m."),
# 40
(r"$y = ax^2 + 1$ ($a < 0$) parabola va $Ox$ o‘qi bilan chegaralangan soha $Ox$ o‘qi atrofida aylantirilganda hosil bo‘lgan jismning hajmi $\dfrac{8\pi}{15}$ ga teng.",
 [r"$a$ ning qiymatini toping.", r"Shu sohaning yuzini toping."],
 [("-4", "-4"), ("2/3", r"\dfrac{2}{3}")], None,
 r"$a = -b$ ($b > 0$) bo‘lsin. Parabola $Ox$ ni $x = \pm k$, $k = \dfrac{1}{\sqrt{b}}$ nuqtalarda kesadi ($bk^2 = 1$)." "\n"
 r"<b>a)</b> $$V = \pi\int_{-k}^{k}(1 - bx^2)^2\,dx = 2\pi\left(k - \frac{2bk^3}{3} + \frac{b^2k^5}{5}\right) = 2\pi k\left(1 - \frac{2}{3} + \frac{1}{5}\right) = \frac{16\pi k}{15}.$$"
 r"$\dfrac{16\pi k}{15} = \dfrac{8\pi}{15} \Rightarrow k = \dfrac{1}{2} \Rightarrow b = 4$, ya’ni $a = -4$." "\n"
 r"<b>b)</b> $$S = \int_{-1/2}^{1/2}(1 - 4x^2)\,dx = 2\left(\frac{1}{2} - \frac{4}{3} \cdot \frac{1}{8}\right) = 2\left(\frac{1}{2} - \frac{1}{6}\right) = \frac{2}{3}.$$"),
# 41
(r"$ABC$ uchburchakda $AB = 13$, $AC = 20$ va $BC$ tomonida $BD = 14$, $DC = 7$ bo‘ladigan $D$ nuqta olingan. $ABD$ va $ACD$ uchburchaklarga ichki chizilgan aylanalarning markazlari mos ravishda $O_1$ va $O_2$ bo‘lib, $ABD$ uchburchakka ichki chizilgan aylana $AD$ kesmaga $P$ nuqtada urinadi (rasmga qarang).",
 [r"$AP$ kesmaning uzunligini toping.", r"Shtrixlangan $O_1PO_2$ uchburchakning yuzini toping."],
 [("7", "7"), ("14", "14")], "q41.png",
 r"<b>1.</b> $BC = 21$. Styuart teoremasi:"
 r"$$AB^2 \cdot DC + AC^2 \cdot BD = BC\,(AD^2 + BD \cdot DC) \ \Rightarrow\ 169 \cdot 7 + 400 \cdot 14 = 21(AD^2 + 98) \ \Rightarrow\ AD^2 = 225,\ AD = 15.$$"
 r"<b>a)</b> Urinmalar xossasi ($ABD$ uchburchak, tomonlari $13, 14, 15$):"
 r"$$AP = \frac{AB + AD - BD}{2} = \frac{13 + 15 - 14}{2} = 7.$$"
 r"<b>b)</b> $ACD$ uchburchakka ichki chizilgan aylana $AD$ ga $Q$ nuqtada urinsin: $AQ = \dfrac{AC + AD - CD}{2} = \dfrac{20 + 15 - 7}{2} = 14$, $PQ = 7$. $ABD$ uchburchak yuzi (Geron): $S = \sqrt{21 \cdot 8 \cdot 7 \cdot 6} = 84$, $r_1 = \dfrac{S}{p} = \dfrac{84}{21} = 4$." "\n"
 r"$O_1P \perp AD$, $O_2Q \perp AD$, $O_1$ va $O_2$ — $AD$ ning turli tomonlarida. $O_1PO_2$ uchburchakda $O_1P = 4$ asos, $O_2$ dan $O_1P$ to‘g‘ri chizig‘igacha masofa $PQ = 7$:"
 r"$$S_{O_1PO_2} = \frac{1}{2} \cdot O_1P \cdot PQ = \frac{1}{2} \cdot 4 \cdot 7 = 14.$$"),
# 42
(r"$ABCD$ to‘rtburchakda $\angle B = \angle C = 90^\circ$, $\angle BAD = 120^\circ$, $AB = 13$ va $AD = 70$ berilgan.",
 [r"$ABCD$ to‘rtburchakning yuzini toping.", r"$AC$ kesmaning uzunligini toping."],
 [("2135*sqrt(3)/2", r"\dfrac{2135\sqrt{3}}{2}"), ("62", "62")], None,
 r"$AB \perp BC$ va $DC \perp BC$, demak $AB \parallel DC$ — $ABCD$ to‘g‘ri burchakli trapetsiya, $\angle D = 180^\circ - 120^\circ = 60^\circ$." "\n"
 r"$A$ dan $DC$ ga $AH$ perpendikulyar tushiramiz: $AH = BC$, $HC = AB = 13$. $AHD$ uchburchakda $\angle D = 60^\circ$, $AD = 70$:"
 r"$$AH = 70\sin 60^\circ = 35\sqrt{3}, \qquad HD = 70\cos 60^\circ = 35, \qquad DC = 13 + 35 = 48.$$"
 r"<b>a)</b> $$S = \frac{AB + DC}{2} \cdot BC = \frac{13 + 48}{2} \cdot 35\sqrt{3} = \frac{2135\sqrt{3}}{2}.$$"
 r"<b>b)</b> $ABC$ to‘g‘ri burchakli uchburchak:"
 r"$$AC = \sqrt{AB^2 + BC^2} = \sqrt{169 + 3675} = \sqrt{3844} = 62.$$"),
# 43
(r"Aylanaga tomoni $a$ ga teng bo‘lgan muntazam sakkizburchak tashqi chizilgan, tomoni $b$ ga teng bo‘lgan muntazam oltiburchak esa ichki chizilgan (rasmga qarang).",
 [r"$\dfrac{a}{b}$ nisbatni toping.", r"Agar oltiburchakning yuzi $3\sqrt{6} + 3\sqrt{3}$ ga teng bo‘lsa, sakkizburchakning yuzini toping."],
 [("2*sqrt(2) - 2", r"2\sqrt{2} - 2"), ("16", "16")], "q43.png",
 r"Aylana radiusi $R$ bo‘lsin." "\n"
 r"<b>a)</b> Ichki chizilgan muntazam oltiburchak: $b = R$. Tashqi chizilgan muntazam sakkizburchak: $a = 2R\operatorname{tg} 22{,}5^\circ = 2R(\sqrt{2} - 1)$, chunki $\operatorname{tg} 22{,}5^\circ = \dfrac{1 - \cos 45^\circ}{\sin 45^\circ} = \sqrt{2} - 1$."
 r"$$\frac{a}{b} = 2(\sqrt{2} - 1) = 2\sqrt{2} - 2.$$"
 r"<b>b)</b> $S_6 = \dfrac{3\sqrt{3}}{2}R^2 = 3\sqrt{6} + 3\sqrt{3} \Rightarrow R^2 = \dfrac{2(3\sqrt{6} + 3\sqrt{3})}{3\sqrt{3}} = 2\sqrt{2} + 2$." "\n"
 r"Tashqi chizilgan sakkizburchak yuzi ($8$ ta uchburchak, balandligi $R$, asosi $a$):"
 r"$$S_8 = 8 \cdot \frac{1}{2} \cdot a \cdot R = 8R^2(\sqrt{2} - 1) = 8(2\sqrt{2} + 2)(\sqrt{2} - 1) = 16(\sqrt{2} + 1)(\sqrt{2} - 1) = 16.$$"),
# 44
(r"Uchburchakli piramidaning bir uchidan chiqqan uchta qirrasi o‘zaro perpendikulyar va ularning uzunliklari $5$, $4$ va $3$ ga teng.",
 [r"Piramidaga tashqi chizilgan shar radiusini toping.", r"Piramidaga ichki chizilgan shar radiusini toping."],
 [("5*sqrt(2)/2", r"\dfrac{5\sqrt{2}}{2}"), ("(47 - sqrt(769))/24", r"\dfrac{47 - \sqrt{769}}{24}")], None,
 r"<b>a)</b> Piramidani qirralari $5, 4, 3$ bo‘lgan to‘g‘ri burchakli parallelepipedgacha to‘ldirish mumkin; tashqi shar ham shu parallelepipedga tashqi chizilgan, uning diametri — parallelepiped diagonali:"
 r"$$R = \frac{1}{2}\sqrt{5^2 + 4^2 + 3^2} = \frac{\sqrt{50}}{2} = \frac{5\sqrt{2}}{2}.$$"
 r"<b>b)</b> $V = \dfrac{1}{6} \cdot 5 \cdot 4 \cdot 3 = 10$. Uchta yon yoq — to‘g‘ri burchakli uchburchaklar: $10$, $\dfrac{15}{2}$, $6$. To‘rtinchi yoq yuzi ($S_4^2 = S_1^2 + S_2^2 + S_3^2$ — fazoviy Pifagor teoremasi):"
 r"$$S_4 = \sqrt{100 + \frac{225}{4} + 36} = \frac{\sqrt{769}}{2}.$$"
 r"To‘la sirt $S = \dfrac{47 + \sqrt{769}}{2}$, ichki shar radiusi:"
 r"$$r = \frac{3V}{S} = \frac{60}{47 + \sqrt{769}} = \frac{60(47 - \sqrt{769})}{2209 - 769} = \frac{47 - \sqrt{769}}{24}.$$"),
# 45
(r"Diametri $\sqrt[4]{192}$ ga teng bo‘lgan yarim doiraga $ABCD$ teng yonli trapetsiya ichki chizilgan. Trapetsiyaning katta asosi $AD$ yarim doiraning diametri bilan ustma-ust tushadi, $B$ va $C$ uchlari esa yarim doira yoyida yotadi. Trapetsiyaning $AD$ asosi bilan $AB$ yon tomoni orasidagi $\angle DAB$ burchak $\alpha$ bilan belgilangan.",
 [r"Trapetsiyaning asosidagi $\alpha$ burchakning qanday qiymatida eng katta yuzali trapetsiya hosil bo‘ladi?",
  r"Shu yarim doiradan qirqib olish mumkin bo‘lgan eng katta yuzali trapetsiyaning yuzini toping."],
 [("60", r"60^\circ"), ("9/2", r"\dfrac{9}{2}")], None,
 r"Radius $R$, markaz $O$. $\angle DAB = \alpha$ bo‘lsa, $\angle BOA = 180^\circ - 2\alpha$ va $\angle BOC = 4\alpha - 180^\circ$ ($45^\circ < \alpha < 90^\circ$). Trapetsiya $3$ ta uchburchakdan iborat ($OAB$, $OBC$, $OCD$):"
 r"$$S(\alpha) = R^2\sin 2\alpha - \frac{R^2}{2}\sin 4\alpha.$$"
 r"<b>a)</b> $S'(\alpha) = 2R^2(\cos 2\alpha - \cos 4\alpha) = 0 \Rightarrow \cos 4\alpha = \cos 2\alpha$. $45^\circ < \alpha < 90^\circ$ oraliqda $4\alpha = 360^\circ - 2\alpha$, ya’ni $\alpha = 60^\circ$ (maksimum). Bunda $AB = BC = CD = R$ — muntazam oltiburchakning yarmi." "\n"
 r"<b>b)</b> $S_{\max} = 3 \cdot \dfrac{\sqrt{3}}{4}R^2$. $R = \dfrac{\sqrt[4]{192}}{2}$, $R^2 = \dfrac{\sqrt{192}}{4} = \dfrac{8\sqrt{3}}{4} = 2\sqrt{3}$:"
 r"$$S_{\max} = \frac{3\sqrt{3}}{4} \cdot 2\sqrt{3} = \frac{9}{2}.$$"),
]
