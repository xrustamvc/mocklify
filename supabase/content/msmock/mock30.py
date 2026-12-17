# Milliy sertifikat · Matematika — Full Mock 30.
# Manba: "30-MOCK uzb Jamshid Saidxonov.pdf" (REPETITSION MOCK EXAM TEST, 13.12.2026) va "javoblar 1.jpg" (javoblar kaliti).
# Testni tuzuvchilar: Jamshid Saidxonov Academy jamoasi. Savollar va javoblar manbadagidek, o'zgartirilmagan.
# Matematik yozuv $...$ ichida (KaTeX). <b>...</b> — manbadagi qalin matn.
#
# CLOSED: (savol, [A, B, C, D], javob harfi, rasm yoki None)            — 1–32
# MATCH:  {"stem", "options": [A..F], "image" (ixtiyoriy), "items": [(savol, javob harfi[, yechim])]}   — 33–35
# OPEN:   (savol, [a) qism, b) qism], [a) javob, b) javob], rasm yoki None) — 36–45
#         javob — (sympy ifodasi, kalitdagi LaTeX ko'rinishi); build_msmock.py qiymatini hisoblaydi.

META = {
    "n": 30,
    "title": "Repetitsion mock exam test (13.12.2026)",
    "source": "Jamshid Saidxonov Academy",
    "date": "2026-12-13",
    "duration": 150,
}

CLOSED = [
# 1
(r"$720 \cdot a^2 = b^3$ tenglikni qanoatlantiruvchi $a$ va $b$ natural sonlar uchun $a + b$ <b>yig‘indining eng kichik qiymatini toping</b>.",
 ["$300$", "$280$", "$270$", "$180$"], "C", None),
# 2
(r"<b>Hisoblang:</b> $12\dfrac{4}{5} \cdot \dfrac{1}{4} \cdot \left(\dfrac{3}{4} - 0{,}125\right)$",
 [r"$\dfrac{1}{2}$", "$2$", "$4$", r"$\dfrac{3}{2}$"], "B", None),
# 3
(r"Mahsulot narxi dastlab $20\%$ ga oshirildi. Bir muddatdan so‘ng oshirilgan narx $25\%$ ga kamaytirildi. Natijada mahsulotning narxi dastlabki narxidan $6000$ so‘mga kam bo‘ldi." "\n" r"<b>Mahsulotning dastlabki narxini toping</b>.",
 ["$50\\,000$", "$60\\,000$", "$65\\,000$", "$75\\,000$"], "B", None),
# 4
(r"Idishda $60$ l $20\%$ li tuz eritmasi bor. Unga $40$ l toza suv qo‘shildi." "\n" r"<b>Hosil bo‘lgan eritmaga $25\%$ li tuz eritmasidan necha litr qo‘shilsa, yakuniy konsentratsiya $15\%$ bo‘ladi</b>?",
 ["$20$", "$25$", "$30$", "$40$"], "C", None),
# 5
(r"<b>Hisoblang:</b> $(-0{,}5)^{-4} - 625^{0{,}25} - \left(2\dfrac{1}{4}\right)^{-1\frac{1}{2}}$",
 [r"$10\dfrac{19}{27}$", r"$11\dfrac{15}{19}$", r"$10\dfrac{12}{23}$", r"$11\dfrac{11}{19}$"], "A", None),
# 6
(r"$a = \dfrac{2029}{2026}$, $b = \dfrac{2027}{2024}$, $c = \dfrac{2028}{2025}$ <b>sonlarni kamayish tartibida joylashtiring</b>.",
 ["$a > b > c$", "$a > c > b$", "$b > a > c$", "$b > c > a$"], "D", None),
# 7
(r"<b>Hisoblang:</b> $\sqrt[3]{7 + 5\sqrt{2}} + \sqrt[3]{7 - 5\sqrt{2}}$",
 ["$2$", "$3$", "$4$", "$5$"], "A", None),
# 8
(r"$\{a_n\}$ arifmetik progressiyada $a_2 + a_6 + a_{10} = 36$ va $a_3 a_9 = 80$ tengliklar o‘rinli. Agar $a_3 < a_9$ bo‘lsa, $a_{15}$ <b>ni toping</b>.",
 ["$30$", "$32$", "$34$", "$36$"], "D", None),
# 9
(r"Musbat hadli $\{b_n\}$ geometrik progressiyada $b_1 + b_2 + b_3 + b_4 = 80$, $\dfrac{1}{b_1} + \dfrac{1}{b_2} + \dfrac{1}{b_3} + \dfrac{1}{b_4} = 5$ va $q > 1$ bo‘lsa, $b_1 b_4$ <b>ni toping</b>.",
 ["$12$", "$15$", "$16$", "$20$"], "C", None),
# 10
(r"<b>Ifodani soddalashtiring:</b> $\dfrac{x^4 - (x-1)^2}{(x^2+1)^2 - x^2} + \dfrac{x^2 - (x^2-1)^2}{x^2(x+1)^2 - 1} + \dfrac{x^2(x-1)^2 - 1}{x^4 - (x+1)^2}$",
 ["$1$", "$-1$", "$x$", "$x^2$"], "A", None),
# 11
(r"Agar $b = 4$ bo‘lsa, $\dfrac{\sqrt{a} - a^{-\frac{1}{2}}b}{1 - \sqrt{a^{-1}b}} - \dfrac{\sqrt[3]{a^2} - a^{-\frac{1}{3}}b}{\sqrt[6]{a} + a^{-\frac{1}{3}}\sqrt{b}}$ <b>ifodani soddalashtiring</b>.",
 ["$2$", "$a + 2$", "$4$", "$0$"], "C", None),
# 12
(r"Agar $\cos\alpha = -\dfrac{3}{5}$ $\left(\dfrac{\pi}{2} < \alpha < \pi\right)$ bo‘lsa, $\operatorname{tg}\alpha$ <b>ni toping</b>.",
 [r"$\dfrac{4}{3}$", r"$-\dfrac{4}{3}$", r"$\dfrac{3}{4}$", r"$-\dfrac{3}{4}$"], "B", None),
# 13
(r"$\sqrt{6}\cos x + \sqrt{2}\,|\sin x| = 2$ tenglama $\left[-\pi; \dfrac{5\pi}{2}\right]$ oraliqda <b>nechta ildizga ega</b>?",
 ["$2$ ta", "$3$ ta", "$6$ ta", "$4$ ta"], "D", None),
# 14
(r"$3^{1+3x^2} + 3^{1-x^2} < 10 \cdot 3^{x^2}$ <b>tengsizlikni yeching</b>.",
 [r"$\left(-2; 2\sqrt{2}\right)$", r"$\left(-\dfrac{1}{\sqrt{2}}; \dfrac{1}{\sqrt{2}}\right)$", r"$\left(-\sqrt{3}; \sqrt{3}\right)$", r"$\left(-1; \sqrt{3}\right)$"], "B", None),
# 15
(r"$\log_{\sqrt{2+\sqrt{3}}}\left(x^2 - 2x - 3\right) = \log_{2+\sqrt{3}}\left(x^2 - 2x - 2\right)$ tenglamaning <b>haqiqiy ildizlari yig‘indisini toping</b>.",
 ["$-3$", "$0$", "$2$", "$4$"], "C", None),
# 16
(r"$x_1$ va $x_2$ sonlari $2x^2 - \left(\sqrt{3} + 5\right)x - \sqrt{4 + 2\sqrt{3}} = 0$ tenglamaning ildizlari va $A = x_1 + x_1x_2 + x_2$ bo‘lsa, $A$ <b>ni toping</b>.",
 [r"$\sqrt{3}$", "$2$", r"$2\sqrt{3}$", "$3$"], "B", None),
# 17
(r"$|x^2 - 5x + 3| = x - 3$ tenglama <b>nechta haqiqiy ildizga ega</b>?",
 ["$1$ ta", "$2$ ta", "$3$ ta", "$4$ ta"], "B", None),
# 18
(r"$\dfrac{x^2 + 3x + 7}{x - 3} \ge -1$ <b>tengsizlikni yeching</b>.",
 [r"$\{-2\} \cup (3; +\infty)$", r"$(-\infty; -2] \cup (1; +\infty)$", r"$[-2; 0) \cup (2; 6)$", r"$(1; +\infty)$"], "A", None),
# 19
(r"$\sqrt{4x^3 - 9x^2 + 2} - \sqrt{x - x^2} > 0$ tengsizlikni qanoatlantiruvchi <b>butun sonlar yig‘indisini toping</b>.",
 ["$0$", "$-2$", "$1$", "$-1$"], "A", None),
# 20
(r"$f(1) = 2$ va $f(x) = \dfrac{1 + f(x-1)}{1 - f(x-1)}$ bo‘lsa, $f(2026)$ <b>ning qiymatini toping</b>.",
 ["$3$", "$-3$", "$2$", "$-1$"], "B", None),
# 21
(r"$y(x) = x^2 + 2(c - d)x + 3c - d$ funksiya $y(1) \cdot y(-1) \le 0$ va $|c - d| \ge 1$ shartlarni qanoatlantiradi. $f(x) = |y(x)|$ funksiyaning $[-1; 1]$ kesmadagi qiymatlar sohasi eng kichik bo‘ladigan $c$ va $d$ <b>ning barcha qiymatlari yig‘indisini toping</b>.",
 ["$-1$", "$1$", "$-2$", "$2$"], "C", None),
# 22
(r"$y = \sqrt[3]{x^2}$ funksiya grafigiga abssissasi $c \in \left[\dfrac{1}{2}; 1\right]$ bo‘lgan nuqtada urinma o‘tkazilgan." "\n" r"<b>$c$ ning qaysi qiymatida shu urinma, $Ox$ o‘qi va $x = 2$ to‘g‘ri chiziq bilan chegaralangan uchburchakning yuzi eng kichik bo‘ladi</b>?",
 [r"$\dfrac{4}{5}$", r"$\dfrac{3}{4}$", r"$\dfrac{5}{6}$", r"$\dfrac{1}{2}$"], "A", None),
# 23
(r"$\displaystyle\int_1^4 \frac{x^3 + x^2 - x + 3}{x^2}\,dx$ <b>aniq integralni hisoblang</b>.",
 [r"$\dfrac{43}{3}$", r"$12 - \ln 4$", r"$\dfrac{51}{4} - \ln 4$", r"$15 - \ln 3$"], "C", None),
# 24
(r"Shakldagi aylana $ABCD$ kvadratning $C$ va $D$ uchlaridan o‘tadi va $AB$ tomoniga $E$ nuqtada urinadi. Agar $AB = 8$ cm bo‘lsa, <b>aylana radiusini (cm) toping</b>.",
 ["$3$", r"$\dfrac{7}{2}$", "$4$", "$5$"], "D", "q24.png"),
# 25
(r"$ABC$ muntazam uchburchakda $AB$ tomonning o‘rtasi $D$ nuqtadan $BC$ tomonga $DE$ perpendikulyar, $E$ nuqtadan $AC$ tomonga $EH$ perpendikulyar tushirilgan. Agar $AH = 15$ cm bo‘lsa, $HC$ <b>kesma uzunligini (cm) toping</b>.",
 ["$5$", "$6$", "$9$", "$10$"], "C", "q25.png"),
# 26
(r"$ABCD$ parallelogrammda $EH \perp AB$, $DB \perp BC$, $AH = HB$, $EF = \sqrt{3}$ cm, $FH = 2\sqrt{3}$ cm bo‘lsa, $ABCD$ <b>parallelogrammning yuzini</b> $(\text{cm}^2)$ <b>toping</b>.",
 [r"$18\sqrt{3}$", r"$24\sqrt{3}$", r"$30\sqrt{3}$", r"$36\sqrt{3}$"], "D", "q26.png"),
# 27
(r"$ABCD$ $(BC \parallel AD)$ teng yonli trapetsiyada $BN$ — balandlik, $O$ — $BD$ va $AC$ diagonallarning kesishish nuqtasi bo‘lib, $BO : OD = 1 : 3$. $BN$ balandlik $AC$ diagonalni $K$ nuqtada kesib o‘tsa, $AKN$ <b>uchburchak yuzining</b> $ABCD$ <b>trapetsiya yuziga nisbatini toping</b>.",
 [r"$\dfrac{1}{6}$", r"$\dfrac{2}{5}$", r"$\dfrac{3}{4}$", r"$\dfrac{1}{8}$"], "D", None),
# 28
(r"Qavariq beshburchakning uchta teng burchaklari yig‘indisi $300^\circ$ ga, qolgan ikkita burchagining ayirmasi esa $10^\circ$ ga teng. <b>Beshburchakning eng katta ichki burchagini toping</b>.",
 [r"$110^\circ$", r"$130^\circ$", r"$125^\circ$", r"$132^\circ$"], "C", None),
# 29
(r"$ABC$ to‘g‘ri burchakli uchburchakning katetlari $AB = 8$ va $BC = 6$. $BC$ katetni $BD : DC = 4 : 5$ nisbatda bo‘luvchi $AD$ kesma o‘tkazilgan. $\overrightarrow{AB}$ <b>va</b> $\overrightarrow{AD}$ <b>vektorlar orasidagi burchakni toping</b>.",
 [r"$30^\circ$", r"$45^\circ$", r"$\operatorname{arctg} 3$", r"$\operatorname{arctg}\dfrac{1}{3}$"], "D", None),
# 30
(r"$ABCD$ muntazam tetraedrning $A$, $B$, $C$ uchlaridan teng uzoqlikda joylashgan $M$ nuqta berilgan va $MA = MB = MC = 2\sqrt{\dfrac{3}{2}}$ o‘rinli. Agar $MA$ kesma $BDC$ uchburchakning $B$ uchidan tushirilgan balandligiga perpendikulyar bo‘lsa, $ABCD$ <b>tetraedrning hajmini toping</b>.",
 [r"$\dfrac{16\sqrt{2}}{3}$", r"$\dfrac{64\sqrt{3}}{27}$", r"$\dfrac{5\sqrt{5}}{2}$", r"$\dfrac{21\sqrt{3}}{5}$"], "A", None),
# 31
(r"Biror to‘plamning qism to‘plamlari ichidan elementlari soni $2$ tadan ko‘p bo‘lmaganlari sanaldi va ular $46$ ta ekanligi aniqlandi. <b>Bu to‘plam nechta elementdan iborat</b>?",
 ["$9$", "$12$", "$10$", "$11$"], "A", None),
# 32
(r"$1, 2, 3, 4, 5, 6, 7, 8$ raqamlari yordamida raqamlari takrorlanmaydigan <b>nechta</b> $600$ <b>dan katta uch xonali son tuzish mumkin</b>?",
 ["$42$", "$84$", "$106$", "$126$"], "D", None),
]

MATCH = {
    "stem": r"<b>Test topshiriqlariga mos keluvchi javoblarni (A–F) javob variantlaridan tanlang.</b>" "\n"
            r"Asosining radiusi $12$ va balandligi $16$ ga teng bo‘lgan konus berilgan. Konusning uchidan uning balandligini qoq ikkiga bo‘luvchi nuqtadan asos tekisligiga parallel qilib kesuvchi tekislik o‘tkazildi.",
    "options": [r"$216\pi$", r"$672\pi$", r"$360\pi$", r"$450\pi$", r"$576\pi$", r"$288\pi$"],
    "items": [
        # 33
        (r"<b>Berilgan boshlang‘ich konusga ichki chizilgan sharning hajmini toping.</b>", "F"),
        # 34
        (r"<b>Kesishish natijasida hosil bo‘lgan kesik konusning to‘la sirti yuzasini toping.</b>", "C"),
        # 35
        (r"<b>Kesik konusning hajmini toping.</b>", "B"),
    ],
}

OPEN = [
# 36
(r"$x^4 - 2\sqrt{2}\,x^2 = x + \sqrt{2} - 2$ tenglama berilgan.",
 [r"<b>Tenglama nechta haqiqiy ildizga ega?</b>", r"<b>Tenglamaning barcha haqiqiy ildizlari yig‘indisini toping.</b>"],
 [("4", "4"), ("0", "0")], None),
# 37
(r"$\cos^2 x - \cos x \sin\left(\dfrac{5x}{4} - \dfrac{5\pi}{12}\right) + \dfrac{1}{4} = 0$ tenglama berilgan.",
 [r"<b>Tenglama</b> $\left[-\dfrac{7\pi}{3}; \dfrac{5\pi}{2}\right]$ <b>oraliqda nechta ildizga ega?</b>", r"<b>Tenglamaning</b> $[-\pi; 4\pi]$ <b>oraliqqa tegishli barcha ildizlari yig‘indisini toping.</b>"],
 [("1", "1"), ("7*pi/3", r"\dfrac{7\pi}{3}")], None),
# 38
(r"$f(x) = \dfrac{9^x}{4^x - 6^x + 9^x}$ funksiya berilgan.",
 [r"<b>Funksiyaning eng katta qiymatini toping.</b>", r"<b>Funksiyaning qiymatlar sohasiga nechta butun son tegishli?</b>"],
 [("4/3", r"\dfrac{4}{3}"), ("1", "1")], None),
# 39
(r"$k$ va $n$ haqiqiy sonlar bo‘lib, $f(x) = (k - 3)x^4 + x^k + 6x^2 + nx + kn$ uchinchi darajali ko‘phad haqiqiy sonlar to‘plamida o‘suvchi.",
 [r"$n$ <b>ning eng kichik qiymatida</b> $f(1)$ <b>ni toping.</b>", r"$n$ <b>ning eng kichik qiymatida funksiya grafigiga</b> $x = -1$ <b>nuqtada o‘tkazilgan urinma va koordinata o‘qlari bilan chegaralangan soha yuzini toping.</b>"],
 [("55", "55"), ("170 + 2/3", r"170\dfrac{2}{3}")], None),
# 40
(r"Koordinatalar sistemasida $[-3; 4]$ kesmada aniqlangan va qiymatlar sohasi $[2; 7]$ bo‘lgan $y = f(x)$ funksiyaning grafigi tasvirlangan. $f^{-1}(x)$ funksiya $f(x)$ funksiyaning teskari funksiyasi.",
 [r"$\displaystyle\int_{-3}^{4} f(x)\,dx - \int_{2}^{7} f^{-1}(x)\,dx$ <b>ni hisoblang.</b>", r"<b>$y = f(x)$ funksiya grafigi, $Ox$ o‘qi, $x = -3$ va $x = 4$ to‘g‘ri chiziqlar bilan chegaralangan sohani $Ox$ o‘qi atrofida aylantirishdan hosil bo‘lgan jism hajmini toping.</b>"],
 [("29", "29"), ("391*pi/3", r"\dfrac{391\pi}{3}")], "q40.png"),
# 41
(r"$ABC$ muntazam uchburchakka ichki chizilgan aylana uning tomonlariga $F$, $E$, $D$ nuqtalarda urinadi. Bunda $AK = KP$, $BD = 3\sqrt{2}$.",
 [r"$PL$ <b>kesma uzunligini toping.</b>", r"<b>Ichki chizilgan aylananing</b> $O$ <b>markazidan</b> $L$ <b>nuqtagacha bo‘lgan masofani toping.</b>"],
 [("2", "2"), ("4", "4")], "q41.png"),
# 42
(r"Tomoni $36$ ga teng bo‘lgan $ABCD$ kvadratga chorak aylana, yarim aylana va aylana rasmdagidek o‘zaro va kvadrat tomonlariga urinadigan qilib chizilgan. Bu aylanalarning $D$, $M$, $O$ markazlari tutashtirilib $DMO$ uchburchak hosil qilindi.",
 [r"<b>Markazi</b> $O$ <b>nuqtada bo‘lgan aylananing radiusini toping.</b>", r"$DMO$ <b>uchburchak yuzini toping.</b>"],
 [("4", "4"), ("252", "252")], "q42.png"),
# 43
(r"Tomoni $2$ ga teng bo‘lgan $ABCDEF$ muntazam oltiburchakda $M$ va $N$ nuqtalar mos ravishda $EF$ va $BC$ tomonlarning o‘rtalari. Markazi $O$ nuqtada bo‘lgan aylana $MN$ kesmaga hamda $CD$ va $DE$ tomonlarga urinadi.",
 [r"<b>Aylananing radiusini toping.</b>", r"$AMN$ <b>uchburchak yuzining</b> $ABCDEF$ <b>oltiburchak yuziga nisbatini toping.</b>"],
 [("4*sqrt(3) - 6", r"4\sqrt{3} - 6"), ("1/3", r"\dfrac{1}{3}")], "q43.png"),
# 44
(r"$SABCD$ muntazam to‘rtburchakli piramidada yon qirra asos tomoniga teng. $K$ nuqta $SA$ qirraning o‘rtasi, $KBC$ tekislik $SD$ qirrani $L$ nuqtada kesadi. $M$ — $BC$ qirraning o‘rtasi, $N$ — $KL$ kesma o‘rtasining $ABC$ tekislikdagi proyeksiyasi.",
 [r"$KLCB$ <b>va</b> $ABCD$ <b>tekisliklar orasidagi burchakning tangensini toping.</b>", r"<b>Agar piramida asosining tomoni</b> $4$ <b>ga teng bo‘lsa,</b> $MN$ <b>kesma uzunligini toping.</b>"],
 [("sqrt(2)/3", r"\dfrac{\sqrt{2}}{3}"), ("3", "3")], "q44.png"),
# 45
(r"Ko‘rgazma uchun kvadrat asosli, to‘g‘ri burchakli parallelepiped shaklidagi shaffof quti tayyorlanadi. Qutining bir uchidan unga qarama-qarshi uchigacha ichkaridan o‘tuvchi diagonalining uzunligi $12$ cm bo‘lishi kerak. Asos tomoni va balandligini shu shartga mos ravishda tanlash mumkin. Qutining ichki hajmi eng katta bo‘lishi talab qilinadi. Devor qalinligi hisobga olinmaydi. Rasmda $a$ — asos tomoni, $h$ — balandlik; $AC$ kesma parallelepiped diagonali.",
 [r"<b>Qutining hajmi eng katta bo‘lganda uning balandligini (cm) toping.</b>", r"<b>Quti hajmining eng katta qiymatini</b> $(\text{cm}^3)$ <b>toping.</b>"],
 [("4*sqrt(3)", r"4\sqrt{3}"), ("192*sqrt(3)", r"192\sqrt{3}")], "q45.png"),
]
