# 9-bob. Matnli masalalar. Mavzular tartibi kitob mundarijasi bo'yicha; matn va misollar Mocklify uchun yozilgan.
CH = {
"n": 9, "title": "Matnli masalalar",
"topics": [
{"code": "9.1", "title": "Sonlarga oid masalalar",
 "theory": [
  ("p", "Matnli masalani yechish tartibi: noma'lumni harf bilan belgilang, shartni tenglama ko'rinishida yozing, tenglamani yeching va javobni shart bo'yicha tekshiring."),
  ("ul", ["Ketma-ket butun sonlar: $n, n + 1, n + 2$; ketma-ket juft (toq) sonlar: $n, n + 2, n + 4$.", "Ikki xonali son: $\\overline{ab} = 10a + b$; raqamlari o'rni almashsa $10b + a$.", "\"$a$ dan $k$ marta katta\" — $ka$; \"$a$ dan $k$ ta ko'p\" — $a + k$."]),
  ("rule", "Javobni masala shartiga qo'yib tekshiring: son natural bo'lishi kerakmi, raqam $0$ dan $9$ gachami — shu shartlarni hisobga oling."),
 ],
 "examples": [
  ("Uchta ketma-ket natural son yig'indisi $57$. Eng kattasini toping.", ["$n + (n + 1) + (n + 2) = 57$, $3n + 3 = 57$.", "$n = 18$; eng kattasi $20$."], "$20$"),
  ("Ikki xonali sonning raqamlari yig'indisi $9$. Raqamlari o'rnini almashtirsak, son $27$ ga ortadi. Sonni toping.", ["$a + b = 9$, $(10b + a) - (10a + b) = 27$, ya'ni $b - a = 3$.", "$b = 6$, $a = 3$."], "$36$"),
 ],
 "practice": [
  ("Ikki sonning yig'indisi $64$, biri ikkinchisidan $3$ marta katta. Kichigini toping.", ["$14$", "$16$", "$21$", "$48$"], "B", "$x + 3x = 64$, $x = 16$.", "solve(x + 3*x - 64, x) == [16]"),
  ("Uchta ketma-ket juft sonning yig'indisi $78$. O'rtadagisini toping.", ["$24$", "$26$", "$28$", "$22$"], "B", "$3(n + 2) = 78$, $n + 2 = 26$.", "solve(x + (x + 2) + (x + 4) - 78, x) == [24]"),
  ("Sonning $\\dfrac{2}{3}$ qismi uning yarmidan $5$ ga ko'p. Sonni toping.", ["$15$", "$30$", "$20$", "$45$"], "B", "$\\dfrac{2x}{3} - \\dfrac{x}{2} = 5$, $\\dfrac{x}{6} = 5$.", "solve(Rational(2,3)*x - x/2 - 5, x) == [30]"),
  ("Ikki xonali sonning o'nlar raqami birlar raqamidan $2$ ta katta, raqamlar yig'indisi $12$. Sonni toping.", ["$57$", "$75$", "$84$", "$66$"], "B", "$a - b = 2$, $a + b = 12$: $a = 7$, $b = 5$.", "[10*p + q for p in range(1, 10) for q in range(10) if p - q == 2 and p + q == 12] == [75]"),
  ("Ota $40$ yoshda, o'g'li $10$ yoshda. Necha yildan keyin ota o'g'lidan $2$ marta katta bo'ladi?", ["$10$", "$15$", "$20$", "$30$"], "C", "$40 + t = 2(10 + t)$, $t = 20$.", "solve(40 + x - 2*(10 + x), x) == [20]"),
  ("Ikki sonning ayirmasi $8$, ko'paytmasi $105$. Bu musbat sonlarning yig'indisini toping.", ["$18$", "$22$", "$26$", "$15$"], "B", "$x(x + 8) = 105$, $x = 7$; sonlar $7$ va $15$.", "[p + p + 8 for p in range(1, 50) if p*(p + 8) == 105] == [22]"),
 ]},
{"code": "9.2", "title": "Foizga oid masalalar",
 "theory": [
  ("ul", ["$a$ ning $p\\%$ i: $\\dfrac{ap}{100}$.", "$p\\%$ ga oshirish: $a\\left(1 + \\dfrac{p}{100}\\right)$; kamaytirish: $a\\left(1 - \\dfrac{p}{100}\\right)$.", "Murakkab foiz ($n$ marta $p\\%$ ga o'sish): $a\\left(1 + \\dfrac{p}{100}\\right)^n$."]),
  ("p", "Aralashma va qotishmalarda: modda miqdori = umumiy massa × foiz. Aralashtirilganda moddaning umumiy miqdori qo'shiladi."),
  ("rule", "Foiz har doim qaysi miqdordan hisoblanayotganiga e'tibor bering. Narx $20\\%$ oshib, keyin $20\\%$ kamaysa, dastlabkisiga qaytmaydi: $1{,}2 \\cdot 0{,}8 = 0{,}96$."),
 ],
 "examples": [
  ("$20\\%$ li $300$ g eritmaga $200$ g suv qo'shildi. Yangi eritma necha foizli?", ["Modda: $300 \\cdot 0{,}2 = 60$ g.", "Yangi massa $500$ g; $\\dfrac{60}{500} = 12\\%$."], "$12\\%$"),
  ("Narx ikki marta ketma-ket $10\\%$ dan oshirildi. Umumiy o'sish necha foiz?", ["$1{,}1^2 = 1{,}21$.", "$21\\%$."], "$21\\%$"),
 ],
 "practice": [
  ("Mahsulot $25\\%$ arzonlashgandan keyin $120$ ming so'm bo'ldi. Dastlabki narxi qancha edi?", ["$150$", "$160$", "$145$", "$180$"], "B", "$0{,}75x = 120$, $x = 160$.", "F(120) / F(3,4) == 160"),
  ("$10\\%$ li $200$ g eritma va $30\\%$ li $300$ g eritma aralashtirildi. Aralashma necha foizli?", ["$20\\%$", "$22\\%$", "$24\\%$", "$25\\%$"], "B", "$\\dfrac{20 + 90}{500} = 22\\%$.", "F(20 + 90, 500)*100 == 22"),
  ("Omonatga $2$ mln so'm yiliga $20\\%$ dan qo'yildi (murakkab foiz). $2$ yildan keyin qancha bo'ladi (mln so'm)?", ["$2{,}8$", "$2{,}88$", "$2{,}4$", "$3$"], "B", "$2 \\cdot 1{,}2^2 = 2{,}88$.", "2*F(6,5)**2 == F(288,100)"),
  ("Sonni $30\\%$ ga oshirib, keyin $30\\%$ ga kamaytirdik. Natija dastlabki sondan necha foiz kam?", ["$0\\%$", "$9\\%$", "$3\\%$", "$6\\%$"], "B", "$1{,}3 \\cdot 0{,}7 = 0{,}91$.", "1 - F(13,10)*F(7,10) == F(9,100)"),
  ("Sinfda $30$ o'quvchi bor, ulardan $12$ tasi qiz. Qizlar necha foizni tashkil qiladi?", ["$36\\%$", "$40\\%$", "$45\\%$", "$60\\%$"], "B", "$\\dfrac{12}{30} = 40\\%$.", "F(12,30)*100 == 40"),
  ("$40\\%$ li $5$ kg eritmani $25\\%$ li qilish uchun necha kg suv qo'shish kerak?", ["$2$", "$3$", "$4$", "$1{,}5$"], "B", "Modda $2$ kg; $\\dfrac{2}{5 + w} = 0{,}25$, $w = 3$.", "solve(2/(5 + x) - Rational(1, 4), x) == [3]"),
 ]},
{"code": "9.3", "title": "Harakatga oid masalalar",
 "theory": [
  ("f", "s = v \\cdot t"),
  ("ul", ["Qarama-qarshi harakat: yaqinlashish tezligi $v_1 + v_2$.", "Bir tomonga harakat: quvib yetish tezligi $v_1 - v_2$.", "Daryoda: oqim bo'ylab $v + v_{\\text{oq}}$, oqimga qarshi $v - v_{\\text{oq}}$."]),
  ("rule", "O'rtacha tezlik — umumiy yo'lni umumiy vaqtga bo'lish, tezliklarning o'rta arifmetigi emas: $v_{\\text{o'rt}} = \\dfrac{s_1 + s_2}{t_1 + t_2}$."),
 ],
 "examples": [
  ("Ikki shahar orasi $360$ km. Ikki mashina bir vaqtda qarama-qarshi yo'lga chiqdi: $70$ va $50$ km/soat. Necha soatda uchrashadi?", ["Yaqinlashish tezligi $120$ km/soat.", "$360 : 120 = 3$ soat."], "$3$ soat"),
  ("Mashina yo'lning yarmini $60$, ikkinchi yarmini $40$ km/soat tezlikda bosdi. O'rtacha tezlikni toping.", ["Yarim yo'l $s$ bo'lsin: vaqt $\\dfrac{s}{60} + \\dfrac{s}{40} = \\dfrac{s}{24}$.", "$v = \\dfrac{2s}{s/24} = 48$ km/soat."], "$48$ km/soat"),
 ],
 "practice": [
  ("Velosipedchi $15$ km/soat tezlikda $2{,}4$ soat yurdi. U qancha masofa bosdi?", ["$30$ km", "$36$ km", "$32$ km", "$40$ km"], "B", "$15 \\cdot 2{,}4 = 36$.", "15*F('2.4') == 36"),
  ("Ikki piyoda bir-biriga qarab $5$ va $4$ km/soat tezlikda yo'lga chiqdi, oradagi masofa $27$ km. Necha soatda uchrashadi?", ["$2$", "$3$", "$4$", "$5$"], "B", "$27 : 9 = 3$.", "F(27, 5 + 4) == 3"),
  ("Qayiqning turg'un suvdagi tezligi $12$ km/soat, oqim tezligi $3$ km/soat. Oqimga qarshi $27$ km ni necha soatda bosadi?", ["$1{,}8$", "$2$", "$3$", "$2{,}25$"], "C", "$12 - 3 = 9$; $27 : 9 = 3$.", "F(27, 12 - 3) == 3"),
  ("Mashina $A$ dan $B$ ga $60$ km/soat, qaytishda $90$ km/soat tezlikda yurdi. O'rtacha tezlikni toping.", ["$72$", "$75$", "$70$", "$80$"], "A", "$\\dfrac{2 \\cdot 60 \\cdot 90}{60 + 90} = 72$.", "F(2*60*90, 60 + 90) == 72"),
  ("Piyoda $5$ km/soat tezlikda yo'lga chiqdi. $2$ soatdan keyin uning ortidan velosipedchi $15$ km/soat tezlikda chiqdi. Velosipedchi necha soatda yetib oladi?", ["$1$", "$1{,}5$", "$2$", "$0{,}5$"], "A", "Masofa $10$ km, quvish tezligi $10$ km/soat.", "F(5*2, 15 - 5) == 1"),
  ("Poyezd $120$ km masofani mo'ljaldagidan $10$ km/soat tezroq yurib, $1$ soat oldin bosdi. Poyezdning haqiqiy tezligini toping.", ["$30$", "$40$", "$50$", "$60$"], "B", "$\\dfrac{120}{v - 10} - \\dfrac{120}{v} = 1$: $v^2 - 10v - 1200 = 0$, $v = 40$.", "[r for r in solve(120/(x - 10) - 120/x - 1, x) if r > 0] == [40]"),
 ]},
{"code": "9.4", "title": "Ishga oid masalalar",
 "theory": [
  ("p", "Ishga oid masalalarda butun ish $1$ deb olinadi. Ishni $t$ soatda bajaradigan ishchining unumdorligi (1 soatdagi ishi) $\\dfrac{1}{t}$."),
  ("f", "\\text{ish} = \\text{unumdorlik} \\times \\text{vaqt}, \\qquad \\frac{1}{t_1} + \\frac{1}{t_2} = \\frac{1}{T}"),
  ("rule", "Birga ishlaganda unumdorliklar qo'shiladi. Quvurlar masalasida to'ldiruvchi quvur unumdorligi musbat, bo'shatuvchisi manfiy olinadi."),
 ],
 "examples": [
  ("Birinchi ishchi ishni $6$ soatda, ikkinchisi $3$ soatda bajaradi. Birga necha soatda bajaradi?", ["$\\dfrac{1}{6} + \\dfrac{1}{3} = \\dfrac{1}{2}$.", "$T = 2$ soat."], "$2$ soat"),
  ("Hovuzni bir quvur $4$ soatda to'ldiradi, boshqasi $12$ soatda bo'shatadi. Ikkalasi ochiq bo'lsa, hovuz necha soatda to'ladi?", ["$\\dfrac{1}{4} - \\dfrac{1}{12} = \\dfrac{1}{6}$.", "$6$ soat."], "$6$ soat"),
 ],
 "practice": [
  ("Bir ishchi ishni $10$ kunda, ikkinchisi $15$ kunda bajaradi. Birga necha kunda bajaradi?", ["$5$", "$6$", "$12{,}5$", "$25$"], "B", "$\\dfrac{1}{10} + \\dfrac{1}{15} = \\dfrac{1}{6}$.", "1/(F(1,10) + F(1,15)) == 6"),
  ("Ikki quvur birga hovuzni $4$ soatda to'ldiradi. Birinchisi yolg'iz $6$ soatda to'ldiradi. Ikkinchisi yolg'iz necha soatda to'ldiradi?", ["$10$", "$12$", "$8$", "$2$"], "B", "$\\dfrac{1}{4} - \\dfrac{1}{6} = \\dfrac{1}{12}$.", "1/(F(1,4) - F(1,6)) == 12"),
  ("Usta ishni $8$ soatda, shogirdi $24$ soatda bajaradi. Birga $3$ soat ishlashsa, ishning qancha qismi bajariladi?", ["$\\dfrac{1}{3}$", "$\\dfrac{1}{2}$", "$\\dfrac{2}{3}$", "$\\dfrac{3}{8}$"], "B", "$3\\left(\\dfrac{1}{8} + \\dfrac{1}{24}\\right) = 3 \\cdot \\dfrac{1}{6} = \\dfrac{1}{2}$.", "3*(F(1,8) + F(1,24)) == F(1,2)"),
  ("Hovuzni birinchi quvur $3$ soatda to'ldiradi, ikkinchisi $6$ soatda bo'shatadi. Ikkalasi ochilsa, necha soatda to'ladi?", ["$2$", "$4$", "$6$", "$9$"], "C", "$\\dfrac{1}{3} - \\dfrac{1}{6} = \\dfrac{1}{6}$.", "1/(F(1,3) - F(1,6)) == 6"),
  ("$4$ ishchi ishni $9$ kunda bajaradi. $6$ ishchi (unumdorligi bir xil) necha kunda bajaradi?", ["$4$", "$6$", "$13{,}5$", "$5$"], "B", "Ish $4 \\cdot 9 = 36$ kishi-kun; $36 : 6 = 6$.", "F(4*9, 6) == 6"),
  ("Ikki ishchi birga ishni $12$ kunda bajaradi. Birinchisi ikkinchisidan $10$ kun tezroq bajaradi. Birinchisi yolg'iz necha kunda bajaradi?", ["$15$", "$20$", "$25$", "$30$"], "B", "$\\dfrac{1}{t} + \\dfrac{1}{t + 10} = \\dfrac{1}{12}$: $t^2 - 14t - 120 = 0$, $t = 20$.", "[r for r in solve(1/x + 1/(x + 10) - Rational(1, 12), x) if r > 0] == [20]"),
 ]},
]}
