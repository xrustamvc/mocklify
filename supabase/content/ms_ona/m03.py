from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Buyuk ipak yo'li", """
Miloddan avvalgi II asrda Xitoyning Xan sulolasi hukmdori g'arbdagi yurtlarga elchi Chjan Szyanni yuboradi. Uning safari keyinchalik Sharq va G'arbni bog'lagan ulkan savdo tarmog'ining boshlanishiga sabab bo'ladi. Bu yo'l bitta yo'nalishdan iborat emas edi: karvonlar tog'lar, cho'llar va vohalar orqali o'tadigan ko'plab tarmoqlardan foydalangan. XIX asrda nemis olimi Ferdinand fon Rixtgofen ularni umumiy nom bilan «Ipak yo'li» deb atagan.

Yo'lning nomi ipakdan olingan bo'lsa-da, karvonlar ziravor, qimmatbaho toshlar, chinni, shisha, otlar va boshqa ko'plab mollarni tashigan. O'rta Osiyo shaharlari — Samarqand, Buxoro, Marv, Termiz — bu tarmoqning eng muhim bekatlari edi. Bu yerda savdogarlar dam olar, mollarini almashtirar, yangi karvonlarga qo'shilardi.

Lekin Ipak yo'li orqali faqat mol emas, bilim ham ko'chgan. Rivoyatlarga ko'ra, VIII asrda Samarqandda qog'oz ishlab chiqarish yo'lga qo'yiladi va «Samarqand qog'ozi» uzoq yillar dong taratadi. Dinlar, tillar, musiqa asboblari, hatto taomlar ham shu yo'l bo'ylab xalqdan xalqqa o'tgan.

XV–XVI asrlarga kelib dengiz yo'llari ochilgach, quruqlikdagi karvon savdosi asta-sekin o'z ahamiyatini yo'qota boshlaydi. Biroq Ipak yo'lining merosi bugun ham yashab kelmoqda: u turli madaniyatlar uchrashib, bir-birini boyitishi mumkinligining jonli isboti bo'lib qolgan.
"""),
 "p2": passage("badiiy", "Buvimning sandig'i", """
Buvimning xonasida eski, ustiga mis gullar qoqilgan sandiq turardi. Bolaligimda uni ochishga hech kimga ruxsat yo'q edi. Faqat har yili Navro'z arafasida buvim kalitni beliga bog'lab yuradigan ro'molchasidan yechar, sandiqni ochib, ichidagi so'zanalarni bir-bir havoga yoyib qo'yardi.

— Buni onam tikkan, — derdi u qizil anorlar bilan bezalgan so'zanani silab. — Mana bunisini o'zim, sen tug'ilgan yili.

Men so'zanalardagi naqshlarga qarab hayron qolardim: har bir gul, har bir barg mitti chok bilan, sabr bilan tikilgan edi. Bir kuni so'radim:
— Buvi, shuncha mehnat nimaga? Do'kondan tayyorini olsa bo'ladi-ku.

Buvim jilmaydi-da, ignani qo'limga tutqazdi.
— Mana, bitta chok tikib ko'r.

Chokim egri chiqdi, ipim chuvalashdi. Bir soatda zo'rg'a kaftdek gul tikdim. Barmog'imga igna sanchilib, ko'zimga yosh keldi.
— Endi bilding-a, — dedi buvim mehr bilan, — do'kondagi so'zana chiroyli bo'lishi mumkin. Lekin unda hech kimning yuragi yo'q.

Buvim bu dunyodan o'tganiga ham ancha bo'ldi. Sandiq endi mening xonamda turadi. Har Navro'zda men ham so'zanalarni yoyaman. Ularning orasida egri-bugri chokli, kaftdek bir gul ham bor. Uni hammasidan ko'proq asrayman.
"""),
 "p3": passage("gazal", "G'azal", """
Ochilib gul, chaman aro bulbulga xush nazar ayladi,
Sabo tong chog'i yorimdin menga bir xabar ayladi.

Tun o'tmay tong otibdur — yor magar ochdi niqobini,
Yuzi nuri qorong'u kechani go'yo sahar ayladi.

Dedim: «Sabr tagi — sariq oltin», chidab hijron g'amig'a,
Ki sabr achchig'-u, oxir mevasini shakar ayladi.

Malohatda jamoling Yusufi Kan'ondin ortiqdur,
Ani ko'rgan ko'ngil o'zni Zulayhodek darbadar ayladi.

G'azal bitdi bu dard ichra qalam olg'och, Nodiro,
Ki har bir so'zida ishqing o'ti yuz ming asar ayladi.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Nodir)."),
}

Q = [
 mc("Qaysi qatordagi so'zlar imloviy jihatdan to'g'ri yozilgan?",
    ["she'riyat, san'atkor, mo'jiza", "sheriyat, san'atkor, mo'jiza", "she'riyat, sanatkor, mo'jiza", "she'riyat, san'atkor, mojiza"],
    "Tutuq belgisi so'z ma'nosini farqlaydi va tushirib qoldirilmaydi: she'r, san'at, mo'jiza."),
 mc("Qaysi qatorda so'zlar to'g'ri yozilgan?",
    ["bordi-keldi, katta-kichik, olib kelmoq, temir yo'l", "bordikeldi, katta-kichik, olib kelmoq, temir yo'l", "bordi-keldi, kattakichik, olibkelmoq, temir yo'l", "bordi-keldi, katta-kichik, olib kelmoq, temiryo'l"],
    "Juft so'zlar chiziqcha bilan, ko'makchi fe'lli birikma va «temir yo'l» ajratib yoziladi."),
 mc("Qaysi qatorda antonimlar berilgan?",
    ["do'st — dushman", "dovyurak — jasur", "ko'z (a'zo) — ko'z (buloq ko'zi)", "kitob — daftar"],
    "Antonim — zid ma'noli so'zlar. Dovyurak — jasur sinonim, ko'z — ko'z omonim (yoki ko'p ma'noli)."),
 mc("Qaysi ibora «juda tez» ma'nosini bildiradi?",
    ["ko'z ochib-yumguncha", "boshi qotdi", "qo'li gul", "og'zi qulog'ida"],
    "Boshi qotdi — nima qilishini bilmay qoldi, qo'li gul — mohir, og'zi qulog'ida — juda xursand."),
 mc("Badiiy uslubga xos gapni aniqlang.",
    ["Oy bulutlar orasidan mo'ralab, yerga kumush nur separdi.", "Ariza beruvchi so'ralgan hujjatlarni ilova qildi.", "Suv 100 daraja haroratda qaynaydi.", "Ertaga kelasanmi, yo'qmi?"],
    "Jonlantirish (oy mo'ralaydi) va obrazli birikma (kumush nur) badiiy uslub belgisi."),
 mc("Qaysi gapda bir so'zning keraksiz takrori bilan bog'liq uslubiy xato bor?",
    ["Ukam kitobni yaxshi ko'radi, u har kuni kitob o'qib, kitobdan ko'p narsa o'rganib, kitob haqida gapiradi.", "Ukam kitobni yaxshi ko'radi va har kuni o'qiydi.", "Ukam har kuni kitob o'qib, ko'p narsa o'rganadi.", "Ukam o'qigan kitoblari haqida qiziqarli gapiradi."],
    "Bitta gapda «kitob» so'zi to'rt marta ortiqcha takrorlangan."),
 mc("Harakat nomi qatnashgan gapni toping.",
    ["Sport bilan shug'ullanish sog'liq uchun foydali.", "Sport bilan shug'ullangan bola baquvvat bo'ladi.", "U har kuni sport bilan shug'ullanadi.", "Sport bilan shug'ullanib, kuchli bo'ldi."],
    "Shug'ullanish — -ish qo'shimchali harakat nomi. Shug'ullangan — sifatdosh, shug'ullanib — ravishdosh."),
 mc("Qaysi gapda fe'l shart maylida kelgan?",
    ["Vaqtida kelsang, poyezdga ulgurasan.", "Vaqtida kel, poyezdga ulgurasan.", "U vaqtida keldi.", "Men vaqtida kelmoqchiman."],
    "-sa qo'shimchasi shart maylini hosil qiladi. Kel — buyruq-istak, keldi — xabar, kelmoqchi — maqsad mayli."),
 mc("Chiqish kelishigidagi so'zni toping.",
    ["shahardan", "shaharga", "shaharda", "shaharni"],
    "Chiqish kelishigi -dan qo'shimchasi bilan shakllanadi."),
 mc("«Biz yangi kutubxonaga bordik» gapidagi «kutubxonaga» so'zi qaysi gap bo'lagi?",
    ["o'rin holi", "vositali to'ldiruvchi", "aniqlovchi", "ega"],
    "«Qayerga?» so'rog'iga javob bo'ladi — o'rin holi."),
 mc("Qaysi gapda uyushiq bo'laklar bor?",
    ["Bog'da olma, o'rik va gilos pishdi.", "Bog'da olma pishdi.", "Bog'dagi olmalar juda shirin.", "Olma pishdi, o'rik esa hali xom."],
    "Olma, o'rik, gilos — bir xil so'roqqa javob bo'lib, bir bo'lak (ega) vazifasida kelgan."),
 mc("Qaysi gapda vergul noto'g'ri qo'yilgan?",
    ["Men ertaga, ukam bilan bozorga boraman.", "Ertaga, albatta, bozorga boraman.", "Onajon, siz charchamang.", "Kitob, daftar va qalam sotib oldim."],
    "«Ertaga» hol bo'lib, ajratilmaydi. Boshqa gaplarda kirish so'z, undalma va uyushiq bo'laklar to'g'ri ajratilgan."),
 mc("G'azalning oxirgi bayti nima deb ataladi?",
    ["maqta'", "matla'", "radif", "husni matla'"],
    "Maqta' — g'azalning so'nggi bayti, ko'pincha unda shoir taxallusi keladi."),
 mc("Barmoq vazni nimaga asoslanadi?",
    ["Misralardagi bo'g'inlar sonining tengligiga", "Cho'ziq va qisqa hijolar almashinuviga", "Urg'uli va urg'usiz bo'g'inlar almashinuviga", "Faqat qofiyaga"],
    "Barmoq — bo'g'inlar soniga asoslangan milliy vazn. Hijolar almashinuvi — aruz belgisi."),
 mc("«Dunyoning ishlari» asarining muallifi kim?",
    ["O'tkir Hoshimov", "Said Ahmad", "Tohir Malik", "Xudoyberdi To'xtaboyev"],
    "«Dunyoning ishlari» — O'tkir Hoshimov qissasi."),
 mc("Lirik turga mansub janrlar qatorini aniqlang.",
    ["g'azal, ruboiy, tuyuq", "roman, qissa, hikoya", "komediya, tragediya, drama", "doston, g'azal, hikoya"],
    "Roman, qissa, hikoya — epik; komediya, tragediya, drama — dramatik tur janrlari."),
 mc("Alisher Navoiyning taxalluslari to'g'ri berilgan qatorni aniqlang.",
    ["Navoiy (turkiy she'rlarida), Foniy (forsiy she'rlarida)", "Navoiy va Nodira", "Foniy (turkiy she'rlarida), Navoiy (forsiy she'rlarida)", "Navoiy va Lutfiy"],
    "Navoiy turkiy she'rlarini «Navoiy», forsiy she'rlarini «Foniy» taxallusi bilan yozgan. Nodira va Lutfiy — boshqa shoirlar."),
 mc("Matnga ko'ra, Ipak yo'lining boshlanishiga kimning safari sabab bo'lgan?",
    ["Chjan Szyan", "Ferdinand fon Rixtgofen", "Marko Polo", "Iskandar Zulqarnayn"],
    "Birinchi xatboshi.", p="p1"),
 mc("«Ipak yo'li» nomini kim va qachon bergan?",
    ["XIX asrda nemis olimi Ferdinand fon Rixtgofen", "Miloddan avvalgi II asrda Chjan Szyan", "VIII asrda Samarqand savdogarlari", "XV asrda dengizchilar"],
    "Birinchi xatboshining oxirgi gapi.", p="p1"),
 mc("Matnga ko'ra, Ipak yo'li haqidagi qaysi fikr noto'g'ri?",
    ["Bu yo'l bitta to'g'ri yo'nalishdan iborat bo'lgan", "Karvonlar faqat ipak emas, boshqa ko'plab mollarni ham tashigan", "Samarqand va Buxoro muhim bekatlar bo'lgan", "Yo'l orqali bilim va madaniyat ham tarqalgan"],
    "Matnda yo'l ko'plab tarmoqlardan iborat ekani aytilgan.", p="p1"),
 mc("Karvon savdosining ahamiyati pasayishiga nima sabab bo'lgan?",
    ["Dengiz yo'llarining ochilishi", "Qog'ozning ixtiro qilinishi", "Samarqandning vayron bo'lishi", "Ipakka talabning yo'qolishi"],
    "To'rtinchi xatboshi.", p="p1"),
 mc("Matn muallifining asosiy fikri qaysi?",
    ["Ipak yo'li mol bilan birga bilim va madaniyat almashinuvi yo'li ham bo'lgan, uning merosi bugun ham qadrli", "Ipak yo'lida eng qimmatli mol qog'oz bo'lgan", "Ipak yo'li faqat Xitoyga foyda keltirgan", "Dengiz savdosi quruqlikdagi savdodan doim afzal bo'lgan"],
    "Uchinchi va to'rtinchi xatboshilar: bilim ham ko'chgan, meros madaniyatlar uchrashuvining isboti.", p="p1"),
 mc("Buvi sandiqni qachon ochardi?",
    ["Har yili Navro'z arafasida", "Har oyning oxirida", "Uyga mehmon kelganda", "Faqat to'ylarda"],
    "Birinchi xatboshi.", p="p2"),
 mc("Qizil anorlar bilan bezalgan so'zanani kim tikkan?",
    ["Buvining onasi", "Buvining o'zi", "Hikoyachi", "Uni do'kondan olishgan"],
    "«Buni onam tikkan» — buvining so'zi.", p="p2"),
 mc("Buvi nima uchun nabirasiga igna tutqazdi?",
    ["So'zana tikish qanchalik mehnat va sabr talab qilishini o'zi his qilsin deb", "Tikuvchilik bilan pul ishlashini istagani uchun", "So'zanani tezroq tugatish uchun", "Uni savoli uchun jazolash maqsadida"],
    "Nabira savol bergan, buvi esa javobni tajriba orqali ko'rsatgan.", p="p2"),
 mc("«Lekin unda hech kimning yuragi yo'q» gapi orqali buvi nimani nazarda tutadi?",
    ["Tayyor buyumda insonning mehri va mehnati aks etmaganini", "Do'kondagi so'zana sifatsiz ekanini", "So'zana rangsiz ekanini", "Do'kondorlarning bag'ritoshligini"],
    "«Yurak» bu yerda ko'chma ma'noda — mehr, qalb qo'rini bildiradi.", p="p2"),
 mc("Hikoyachi nima uchun kaftdek egri gulni «hammasidan ko'proq asraydi»?",
    ["U buvisining saboqini, mehr va mehnat qadrini eslatib turadi", "U eng qimmatbaho so'zana", "Uni sotib, ko'p pul olish mumkin", "U buvining eng mohir tikkan buyumi"],
    "Bu — hikoyachining o'zi tikkan gul, buvining saboqi esdaligi.", p="p2"),
 mc("G'azalning radifini aniqlang.",
    ["ayladi", "nazar", "erur", "ko'ngil"],
    "Har baytning oxirida takrorlanadigan so'z — «ayladi»; nazar, xabar, sahar, shakar… — qofiya.", p="p3"),
 mc("Matla'da qaysi san'at yetakchi?",
    ["tashxis", "talmeh", "tazod", "irsoli masal"],
    "Gul bulbulga nazar qiladi, sabo xabar keltiradi — jonlantirish.", p="p3"),
 mc("Ikkinchi baytda qaysi san'at qo'llangan?",
    ["husni ta'lil", "tajohuli orif", "talmeh", "ruju'"],
    "Tong otishining sababi yor niqobini ochgani deb chiroyli izohlangan — husni ta'lil.", p="p3"),
 mc("Uchinchi baytda qaysi san'atlar bor?",
    ["irsoli masal va tazod", "talmeh va tashbeh", "husni ta'lil va tashxis", "iyhom va ruju'"],
    "Maqol keltirilgan («Sabr tagi — sariq oltin»), achchiq — shakar zidlangan.", p="p3"),
 mc("To'rtinchi baytning mazmuni qaysi javobda to'g'ri izohlangan?",
    ["Yorning go'zalligi Yusufnikidan ham ortiq, uni ko'rgan oshiq Zulayhodek sarson bo'ladi", "Yusuf Zulayhoni ko'rib, sarson bo'ldi", "Oshiq Kan'on shahriga safarga ketdi", "Yorning husni Yusufnikidan kam, shuning uchun oshiq sovidi"],
    "Yusuf va Zulayho qissasiga ishora (talmeh) orqali yor husni ulug'langan.", p="p3"),
 match("Asarlarni mualliflari bilan moslashtiring.",
    ["«Qutlug' qon»", "«Yulduzli tunlar»", "«Ikki eshik orasi»", "«Kelinlar qo'zg'aloni»"],
    ["Oybek", "Pirimqul Qodirov", "O'tkir Hoshimov", "Said Ahmad"], ["Abdulla Oripov", "Erkin A'zam"],
    "«Qutlug' qon» — Oybek, «Yulduzli tunlar» — Pirimqul Qodirov, «Ikki eshik orasi» — O'tkir Hoshimov, «Kelinlar qo'zg'aloni» — Said Ahmad."),
 match("Gaplarni maqsadga ko'ra turlari bilan moslashtiring.",
    ["Kitobni stolga qo'y.", "Sen qachon kelding?", "Bugun havo ochiq.", "Voy, qanday go'zal manzara!"],
    ["buyruq gap", "so'roq gap", "darak gap", "his-hayajon (undov) gap"], ["ergash gap", "qo'shma gap"],
    "Ortiqcha javoblar gapning tuzilishiga oid tushunchalar."),
 match("Fe'llarni nisbatlari bilan moslashtiring.",
    ["kiyindi", "yozdirdi", "uchrashdi", "aytildi"],
    ["o'zlik nisbati", "orttirma nisbati", "birgalik nisbati", "majhul nisbati"], ["aniq nisbat", "shart mayli"],
    "Kiy-in-di (o'zlik), yoz-dir-di (orttirma), uchra-sh-di (birgalik), ayt-il-di (majhul)."),
 op("Maqolni tahlil qiling.", "Maqolda nimalar qarshi qo'yilgan?", "bilagi zo'r — bilimi zo'r; bir — ming",
    "Ikkinchi qismda qaysi so'z tushirib qoldirilgan va o'rniga qanday belgi qo'yilgan?", "«yiqar» kesimi tushirilgan, o'rniga tire qo'yilgan",
    ctx="Bilagi zo'r birni yiqar, bilimi zo'r — mingni."),
 op("Gapni tahlil qiling.", "Gapdagi ko'makchi fe'lli so'z qo'shilmasini toping.", "uchib ketishdi",
    "Yetakchi fe'l qaysi shaklda kelgan?", "-ib qo'shimchali ravishdosh shaklida (uchib)", ctx="Qushlar janubga uchib ketishdi.",
    acca=["uchib ketishdi"]),
 op("Gapni tahlil qiling.", "Gapning egasini toping va u qanday ifodalanganini ayting.", "«vatanni sevmoq» — harakat nomi (-moq) bilan ifodalangan",
    "Gapning kesimini aniqlang.", "iymondandir", ctx="Vatanni sevmoq iymondandir.", accb=["iymondandir"]),
 op("So'zlarni tahlil qiling.", "So'zlarga qo'shilgan qo'shimcha nima va nima uchun uning shakli o'zgargan?",
    "jo'nalish kelishigi qo'shimchasi: k bilan tugagan so'zga -ka, q bilan tugagan so'zga -qa, boshqa holatlarda -ga qo'shiladi",
    "«Tog'» so'ziga jo'nalish kelishigi qo'shimchasini qo'shib, imlo qoidasiga ko'ra yozing.", "tog'ga (g' bilan tugagan so'zga -ga qo'shiladi, «toqqa» deb talaffuz qilinadi)",
    ctx="tog'larga, ko'kka, qishloqqa", accb=["tog'ga"]),
 op("Baytni tahlil qiling.", "Baytdagi o'xshatishni (tashbehni) aniqlang.", "Hijrondan sarg'aygan yuz xazon yaprog'iga o'xshatilgan.",
    "«Lolarux» so'zining ma'nosini izohlang.", "Yuzi lola kabi qizil, go'zal (yor).",
    ctx="Xazon yaprog'i yanglig' gul yuzung hajrida sarg'ardim,\nKo'rub rahm aylagil, ey lolarux, bu chehrayi zardim.\n\n(Zahiriddin Muhammad Bobur)"),
 op("Gapni tahlil qiling.", "Gapdagi kirish so'zni aniqlang va u qanday ma'noni bildirishini ayting.", "afsuski — afsuslanish, achinish ma'nosi",
    "Kirish so'z gapda qanday tinish belgisi bilan ajratiladi?", "vergul", ctx="Afsuski, men u kitobni o'qimaganman.", accb=["vergul", "vergul bilan"]),
 op("So'z ma'nosini tahlil qiling.", "«Ko'k» so'zi gapda qanday ma'noda qo'llangan?", "osmon",
    "Shu so'zni boshqa ma'noda qo'llab gap tuzing.", "Ukam ko'k ko'ylak kiydi (rang). Bahorda ko'klar unib chiqdi (maysa).",
    ctx="Ko'kda turnalar uchib o'tdi.", acca=["osmon", "osmon ma'nosida"]),
 op("Qo'shma gapni tahlil qiling.", "Qo'shma gapning turini aniqlang.", "shart ergash gapli qo'shma gap",
    "Ergash gapni bosh gapga bog'lagan vositani ko'rsating.", "shart mayli qo'shimchasi -sa (qilsang)",
    ctx="Mehnat qilsang, rohat ko'rasan.", accb=["-sa", "sa", "shart mayli qo'shimchasi"]),
 op("«Mehrobdan chayon» romani haqidagi savollarga javob bering.", "Romanning bosh qahramonlari kimlar?", "Anvar va Ra'no",
    "Romanda qaysi davr voqealari tasvirlangan?", "XIX asr o'rtalari, Qo'qon xonligi (Xudoyorxon hukmronligi davri)",
    acca=["anvar va ra'no", "anvar, ra'no", "ra'no va anvar"]),
 essay("Ba'zilar yagona maktab formasi o'quvchilar orasida tartib va tenglikni ta'minlaydi, deydi. Boshqalar esa forma o'quvchining o'zini ifoda etish erkinligini cheklaydi, deb hisoblaydi.\n\nSizningcha, maktablarda yagona forma bo'lishi kerakmi? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(3, "Buyuk ipak yo'li", P, Q)
