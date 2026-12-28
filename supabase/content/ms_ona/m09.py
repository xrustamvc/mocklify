from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Lola — cho'l chiroyi", """
Bahorning ilk kunlarida adirlar va tog' etaklari qip-qizil gilamga burkanadi. Bu manzarani yaratuvchi asosiy o'simlik — lola. Ko'pchilik lolaning vatani Niderlandiya deb o'ylaydi, chunki bugun u yerda lola ishlab chiqarish butun bir sanoatga aylangan. Aslida esa yovvoyi lolalarning eng ko'p turi O'rta Osiyo tog'lari va cho'llarida o'sadi. O'zbekiston hududida ham o'nlab yovvoyi lola turlari uchraydi.

Lola efemeroid o'simliklar guruhiga kiradi. Bu shuni bildiradiki, u qisqa bahor davomida tez o'sib, gullab, urug' beradi, keyin yer ustki qismi qurib qoladi. Jazirama yoz va sovuq qishni esa yer ostidagi piyozboshi ichida, go'yo uyquda o'tkazadi. Piyozbosh o'simlikning "omborxonasi": unda keyingi bahorgacha yetadigan ozuqa to'planadi.

Yovvoyi lolalarning ko'pchiligi urug'dan gullagungacha bir necha yil o'sadi. Shu bois lolani ildizi bilan qazib olish yoki ko'plab uzib, guldasta qilish uning tabiiy populyatsiyasiga jiddiy zarar yetkazadi. Ba'zi turlar O'zbekiston Qizil kitobiga kiritilgan.

Yovvoyi lolalarni saqlashning eng to'g'ri yo'li — ularni tabiatda qoldirish. Gulni uzish o'rniga suratga olish mumkin: bu go'zallikni keyingi bahorga ham, keyingi avlodlarga ham asraydi.
"""),
 "p2": passage("badiiy", "Xat", """
Pochtachi Rahim aka mahallaga o'ttiz yildan beri xat tashirdi. Endi esa uning sumkasi yengil: xatlar o'rnini telefon xabarlari egallagan, sumkada asosan hisob-kitob qog'ozlari va gazetalar qolgan.

Bir kuni u sumkasi tubidan eski konvert topdi. Ustida tanish yozuv: "Komila Yusupovaga". Konvert sarg'aygan, markasi allaqachon muomaladan chiqib ketgan edi. Rahim aka uni qachon, qanday qilib yo'qotib qo'yganini eslay olmadi.

Komila opa hamon o'sha uyda yashardi. Rahim aka eshikni qoqqanida, sochlari oqargan ayol chiqdi. Konvertni ko'rib, u bir muddat qimirlamay turdi.

— Bu akamning yozuvi, — dedi u sekin. — U uzoq shaharda ishlardi. Keyin... qaytmadi.

Rahim aka uzr so'ramoqchi bo'ldi, lekin so'z topolmadi. Komila opa konvertni ehtiyotlab ochdi, bir varaqni o'qib chiqdi-da, birdan jilmaydi.

— Yozibdi: "Bahorda bog'dagi o'rikni payvand qil, men qaytgunimcha hosilga kiradi."

U hovlining burchagini ko'rsatdi. U yerda katta o'rik daraxti gullab turardi.

— O'shanda o'zimcha payvand qilgan edim, — dedi u. — Akam yozganini bilmay turib.

Rahim aka o'sha kuni xat tashish kasbi tugamaganini angladi. Ba'zi xatlar o'z egasiga kech yetib boradi, lekin baribir yetib boradi.
"""),
 "p3": passage("gazal", "G'azal", """
Ko'ngul uyini ochgil, do'stga eshik ayla vafo,
Ki do'st yuzi bilan topgay bu ko'ngul nur-u safo.

Do'st erur ul kishikim, mushkul ishda yor bo'lur,
Yo'qsa xush kunda nadim ko'p, lek ularda yo'q baqo.

Til uchida do'st ko'p, ko'ngil tubida oz,
Tilda bol, ko'ngilda zahar — bu erur katta jafo.

Do'stni oyna bil, aybingni ko'rsatur senga,
Kim seni maqtar faqat, bil, unda yo'qtur shifo.

Vafo, do'stlikni asra, ganj erur, topilmagay,
Do'sti yo'q kishi bo'lur cho'lda qolgan bir gado.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Vafo)."),
}

Q = [
 mc("Imloviy jihatdan to'g'ri yozilgan so'zlar qatorini aniqlang.",
    ["mo'jiza, mo'tabar, e'tibor, e'lon", "mojiza, mo'tabar, etibor, e'lon", "mo'jiza, motabar, e'tibor, elon", "mo'jiza, mo'tabar, etibor, elon"],
    "O'zlashma so'zlarda tutuq belgisi va o' harfi to'g'ri yozilgan: mo'jiza, mo'tabar, e'tibor, e'lon."),
 mc("Qaysi qatorda yuklamalar imloviy jihatdan to'g'ri yozilgan?",
    ["keldi-yu ketdi, bor-ku, keldingmi", "keldiyu ketdi, borku, keldingmi", "keldi-yu ketdi, bor ku, keldingmi", "keldi yu ketdi, bor-ku, kelding mi"],
    "-u (-yu), -ku yuklamalari chiziqcha bilan, -mi yuklamasi qo'shib yoziladi."),
 mc("Qaysi gapda «shirin» so'zi ko'chma ma'noda qo'llangan?",
    ["Bolaning shirin so'zlari hammaning ko'nglini ko'tardi.", "Bu yil qovun juda shirin bo'ldi.", "Choyga shirin murabbo qo'ydik.", "Shirin ta'mli mevalarni yaxshi ko'raman."],
    "Shirin so'z — yoqimli, mehrli so'z: ko'chma ma'no."),
 mc("Qaysi qatorda eskirgan so'zlar (arxaizm va istorizmlar) berilgan?",
    ["qo'rboshi, mirshab, yasovul", "kompyuter, internet, smartfon", "kitob, daftar, qalam", "o'qituvchi, shifokor, muhandis"],
    "Qo'rboshi, mirshab, yasovul — o'tmishdagi lavozimlarni bildiruvchi eskirgan so'zlar."),
 mc("Badiiy uslubga xos gapni aniqlang.",
    ["Kumush rang tumandan tog'lar bosh ko'tarib, tongni kutib olardi.", "Majlis bayonnomasi tuzildi.", "Suvning qaynash harorati 100 daraja.", "Sen ertaga kelasanmi?"],
    "Obrazlilik va tasviriy vositalar (tashxis) badiiy uslub belgisi."),
 mc("Qaysi gapda so'zning shakli noto'g'ri tanlangan?",
    ["Ikkita olmalar stol ustida turardi.", "Ikkita olma stol ustida turardi.", "Stol ustida olmalar turardi.", "Stol ustida ikkita olma bor edi."],
    "Son bilan kelgan otga odatda ko'plik qo'shimchasi qo'shilmaydi: «ikkita olma»."),
 mc("Qaysi gapda harakat nomi ega vazifasida kelgan?",
    ["Kitob o'qish odamni dono qiladi.", "U kitob o'qishni yaxshi ko'radi.", "Kitob o'qib charchadim.", "O'qigan kitobim qiziqarli edi."],
    "«O'qish» — harakat nomi, «nima dono qiladi?» savoliga javob — ega."),
 mc("Buyruq-istak maylidagi fe'lni toping.",
    ["boraylik", "borsak", "bormoqchi", "bordik"],
    "-aylik — buyruq-istak maylining I shaxs ko'plik shakli."),
 mc("O'rin-payt kelishigidagi so'zni aniqlang.",
    ["kutubxonada", "kutubxonaga", "kutubxonani", "kutubxonaning"],
    "O'rin-payt kelishigi -da qo'shimchasi bilan shakllanadi."),
 mc("«Kechqurun bog'da bulbullar sayradi» gapida nechta hol bor?",
    ["ikkita: kechqurun (payt), bog'da (o'rin)", "bitta: kechqurun", "bitta: bog'da", "hol yo'q"],
    "Kechqurun — qachon? Bog'da — qayerda?"),
 mc("Shart ergash gapli qo'shma gapni aniqlang.",
    ["Agar qunt bilan o'qisang, maqsadingga erishasan.", "Qunt bilan o'qidi, maqsadiga erishdi.", "Qunt bilan o'qigani uchun maqsadiga erishdi.", "Kim qunt bilan o'qisa, u maqsadiga erishadi."],
    "«Agar...-sa» — shart ergash gap. Oxirgisi — ega ergash gap."),
 mc("Qaysi gapda tinish belgilari to'g'ri qo'yilgan?",
    ["Bahor keldi: daraxtlar gulladi, qushlar sayradi.", "Bahor keldi, daraxtlar: gulladi, qushlar sayradi.", "Bahor keldi daraxtlar gulladi: qushlar sayradi.", "Bahor: keldi daraxtlar gulladi, qushlar sayradi."],
    "Keyingi qismlar birinchi qism mazmunini izohlagani uchun ikki nuqta qo'yiladi."),
 mc("«Navoiy» romani kimning qalamiga mansub?",
    ["Oybek", "Abdulla Qodiriy", "Pirimqul Qodirov", "Odil Yoqubov"],
    "«Navoiy» — Oybek romani."),
 mc("Ikki ma'noni anglatuvchi so'zni qo'llab, o'quvchini ikkala ma'noni ham his qilishga undovchi san'at qaysi?",
    ["iyhom", "tazod", "tashbeh", "talmeh"],
    "Iyhom — ikki ma'noli so'z san'ati."),
 mc("«Devoni hikmat» asarining muallifi kim?",
    ["Ahmad Yassaviy", "Ahmad Yugnakiy", "Yusuf Xos Hojib", "Rabg'uziy"],
    "«Devoni hikmat» — Ahmad Yassaviy hikmatlari to'plami."),
 mc("Shoir o'zi bilib turgan narsani bilmaganga olib, savol tarzida ifodalashi qanday san'at?",
    ["tajohuli orif", "husni ta'lil", "ruju'", "intoq"],
    "Tajohuli orif — «bilib turib bilmaslikka olish»."),
 mc("Qaysi qatorda faqat Said Ahmad asarlari berilgan?",
    ["«Ufq», «Kelinlar qo'zg'oloni», «Jimjitlik»", "«Ufq», «Sarob», «Jimjitlik»", "«Kelinlar qo'zg'oloni», «Diyonat», «Ufq»", "«Ikki eshik orasi», «Ufq», «Jimjitlik»"],
    "«Sarob» — A. Qahhor, «Diyonat» — O. Yoqubov, «Ikki eshik orasi» — O'. Hoshimov."),
 mc("Matnga ko'ra, yovvoyi lolalarning eng ko'p turi qayerda o'sadi?",
    ["O'rta Osiyo tog'lari va cho'llarida", "Niderlandiyada", "Yevropa o'rmonlarida", "faqat O'zbekiston shaharlarida"],
    "Birinchi xatboshi.", p="p1"),
 mc("Matnda «efemeroid» atamasi qanday izohlangan?",
    ["qisqa bahorda tez o'sib, gullab, urug' beradigan, so'ng yer ustki qismi quriydigan o'simlik", "yil bo'yi gullaydigan o'simlik", "faqat suvda o'sadigan o'simlik", "piyozboshi bo'lmagan o'simlik"],
    "Ikkinchi xatboshi.", p="p1"),
 mc("Matnda piyozbosh nimaga o'xshatilgan?",
    ["omborxonaga", "gilamga", "uyquga", "sanoatga"],
    "«Piyozbosh o'simlikning omborxonasi».", p="p1"),
 mc("Nima uchun lolani ko'plab uzish zararli deb ko'rsatilgan?",
    ["yovvoyi lola urug'dan gullagungacha bir necha yil o'sadi, populyatsiya tez tiklanmaydi", "uzilgan lola zaharli bo'lib qoladi", "lola faqat bir kun gullaydi", "lola uzilsa, adirlar quriydi"],
    "Uchinchi xatboshi.", p="p1"),
 mc("Muallif qanday taklif bilan matnni yakunlaydi?",
    ["gulni uzmasdan, tabiatda qoldirib, suratga olishni", "lolani uyda o'stirishni", "lola eksport qilishni", "lolani Qizil kitobdan chiqarishni"],
    "So'nggi xatboshi.", p="p1"),
 mc("Rahim akaning sumkasi nima uchun yengillashgan edi?",
    ["xatlar o'rnini telefon xabarlari egallagani uchun", "u nafaqaga chiqqani uchun", "mahalla aholisi kamaygani uchun", "pochta yopilgani uchun"],
    "Hikoya boshida.", p="p2"),
 mc("Eski konvert kimdan kelgan edi?",
    ["Komila opaning uzoq shaharda ishlagan akasidan", "Rahim akaning o'zidan", "Komila opaning o'g'lidan", "pochta bo'limidan"],
    "«Bu akamning yozuvi».", p="p2"),
 mc("Xatdagi iltimos va hovlidagi o'rik qanday bog'langan?",
    ["Komila opa xatni o'qimay turib ham akasi so'raganidek o'rikni payvand qilgan edi", "o'rik xat kelgandan keyin ekilgan", "o'rik qurib qolgan edi", "aka o'rikni o'zi payvand qilgan edi"],
    "Opa-ukaning ruhiy yaqinligi ko'rsatilgan.", p="p2"),
 mc("«Ba'zi xatlar o'z egasiga kech yetib boradi, lekin baribir yetib boradi» gapining ma'nosi nima?",
    ["mehr va yaqinlarning so'zi vaqt o'tsa ham o'z qadrini yo'qotmaydi", "pochta xizmati yomon ishlaydi", "xat yozish keraksiz", "eski xatlarni tashlab yuborish kerak"],
    "Xat kech yetsa ham, unda ifodalangan mehr va bog'liqlik saqlanib qolgan.", p="p2"),
 mc("Hikoyaning g'oyasini aniqlang.",
    ["Yaqinlar orasidagi mehr masofa va vaqtdan ustun", "Kasbni vaqtida o'zgartirish kerak", "Eski buyumlarni saqlash befoyda", "O'rik daraxti uzoq yashaydi"],
    "", p="p2"),
 mc("G'azalning radifi bormi? Qofiyadosh so'zlarni aniqlang.",
    ["radifsiz; qofiya: vafo, safo, baqo, jafo, shifo, gado", "radif: «ko'ngul»; qofiya: do'st, yor", "radif: «erur»; qofiya: til, ko'ngil", "radif: «vafo»; qofiyasi yo'q"],
    "Bayt oxirida takrorlanuvchi so'z yo'q — g'azal radifsiz.", p="p3"),
 mc("Uchinchi baytda qaysi san'at yetakchi?",
    ["tazod: til uchi — ko'ngil tubi, bol — zahar", "talmeh", "tashxis", "iyhom"],
    "Zid tushunchalar qarshilantirilgan.", p="p3"),
 mc("To'rtinchi baytda do'st nimaga o'xshatilgan?",
    ["oynaga — aybingni ko'rsatgani uchun", "ganjga — topilmagani uchun", "gadoga — cho'lda qolgani uchun", "nurga — yuzni yoritgani uchun"],
    "«Do'stni oyna bil, aybingni ko'rsatur senga».", p="p3"),
 mc("Ikkinchi baytdagi fikrni aniqlang.",
    ["haqiqiy do'st qiyin kunda yordam beradi, xush kundagi hamsuhbatlar ko'p bo'ladi", "do'stlar faqat bayramda kerak", "qiyinchilikda yolg'iz qolish yaxshi", "do'stdan yordam so'rash uyat"],
    "", p="p3"),
 mc("Maqta'da do'sti yo'q kishi nimaga o'xshatilgan?",
    ["cho'lda qolgan gadoga", "oynaga", "ganjga", "bolga"],
    "«Do'sti yo'q kishi bo'lur cho'lda qolgan bir gado».", p="p3"),
 match("Asarlarni mualliflari bilan moslashtiring.",
    ["«Tanobchilar»", "«Ilm xosiyati»", "«Zaharli hayot»", "«Turkiy guliston yoxud axloq»"],
    ["Muqimiy", "Furqat", "Hamza Hakimzoda Niyoziy", "Abdulla Avloniy"], ["Ogahiy", "Mashrab"], ""),
 match("So'z turkumlarini misollar bilan moslashtiring.",
    ["sifat", "ravish", "olmosh", "son"],
    ["chiroyli", "tez-tez", "kimdir", "uchinchi"], ["va", "voy"], "«Va» — bog'lovchi, «voy» — undov."),
 match("Badiiy san'atlarni ta'riflari bilan moslashtiring.",
    ["ruju'", "intoq", "laff va nashr", "tanosub"],
    ["aytilgan fikrdan qaytib, uni kuchliroq ifoda bilan almashtirish", "jonsiz narsa yoki hayvonni so'zlatish", "avval bir necha narsani sanab, keyin ularga oid belgilarni tartib bilan keltirish", "ma'nodosh, bir-biriga yaqin tushunchalarni bir joyda qo'llash"],
    ["o'xshatish", "zidlash"], ""),
 op("Gapni tahlil qiling.", "Gapdagi ajratilgan bo'lakni toping.", "bobomning eng yaqin do'sti",
    "Ajratilgan bo'lakning turini aniqlang.", "ajratilgan izohlovchi", ctx="Hasan buva, bobomning eng yaqin do'sti, bizga ertak aytib berdi.",
    acca=["bobomning eng yaqin do'sti"], accb=["izohlovchi", "ajratilgan izohlovchi"]),
 op("Gapni tahlil qiling.", "Gapning turini maqsadga ko'ra aniqlang.", "so'roq gap",
    "Gapdagi so'roq yuklamasini yozing.", "-mi", ctx="Siz ertangi uchrashuvga kelasizmi?", acca=["so'roq", "so'roq gap"], accb=["-mi", "mi"]),
 op("So'zni tarkibiga ko'ra tahlil qiling.", "So'zni morfemalarga ajrating.", "gul-zor-lar-imiz",
    "So'zdagi so'z yasovchi qo'shimcha qanday ma'no hosil qilgan?", "-zor: biror narsa ko'p bo'lgan joy ma'nosini", ctx="gulzorlarimiz",
    acca=["gul-zor-lar-imiz", "gul+zor+lar+imiz"]),
 op("Iborani izohlang.", "Iboraning ma'nosini yozing.", "e'tibor bermadi, eshitmaganga oldi",
    "Shu iboraga ma'nodosh ibora yozing.", "bir qulog'idan kirib, ikkinchisidan chiqdi; parvo qilmadi", ctx="U onasining nasihatiga «quloq solmadi»."),
 op("She'riy parchani tahlil qiling.", "Parchada qanday tuyg'u ifodalangan?", "ona yurtga muhabbat va uning har bir go'shasidan faxrlanish",
    "Parchada qo'llangan bitta badiiy san'atni misoli bilan yozing.", "tashxis: «tog'lar menga qo'l cho'zar»; yoki tashbeh: «daryolari kumush kamar»",
    ctx="Tog'lar menga qo'l cho'zar,\nDaryolari kumush kamar.\nHar qarichi oltin yurtim,\nSensan menga jon-u tanim.\n\n(mashq uchun yozilgan parcha)"),
 op("Maqolni tahlil qiling.", "Maqol mazmunini izohlang.", "Mehnat qilgan inson oxir-oqibat farovonlik va rohatga erishadi.",
    "Maqolda qaysi so'zlar zid ma'noda kelgan?", "mehnat — rohat", ctx="Mehnatning tagi — rohat.", accb=["mehnat — rohat", "mehnat va rohat", "mehnat-rohat"]),
 op("Gapni tinish belgilari bilan to'g'ri yozing.", "Gapni tinish belgilari bilan ko'chiring.", "Ona, men keldim!",
    "Gapdagi undalmani yozing.", "ona", ctx="Ona men keldim", accb=["ona"]),
 op("So'zlarni tahlil qiling.", "Berilgan so'zlar qanday munosabatda?", "paronimlar (talaffuzi yaqin, ma'nosi har xil so'zlar)",
    "Har biriga ma'nosini ko'rsatib gap tuzing.", "Asl — haqiqiy, sof: Bu asl ipak. Asil — zotli, olijanob: U asil yigit.", ctx="asl — asil",
    acca=["paronim", "paronimlar"]),
 op("Adabiyot tarixiga oid savollarga javob bering.", "Abulg'oziy Bahodirxonning tarixiy asarlaridan birini yozing.", "«Shajarai turk» (yoki «Shajarai tarokima»)",
    "Abulg'oziy qaysi xonlikning hukmdori bo'lgan?", "Xiva xonligi", acca=["shajarai turk", "shajarai tarokima"], accb=["xiva", "xiva xonligi"]),
 essay("Ba'zilar maktab formasi o'quvchilar orasidagi tengsizlikni yo'qotadi va tartib-intizomga o'rgatadi, deb hisoblaydi. Boshqalar esa forma o'quvchining o'zini ifodalash erkinligini cheklaydi, deydi.\n\nSizningcha, maktab formasi zarurmi? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(9, "Lola — cho'l chiroyi", P, Q)
