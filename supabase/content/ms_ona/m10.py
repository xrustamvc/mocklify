from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Kutubxona kelajagi", """
Internet paydo bo'lganda ko'pchilik kutubxonalar yaqin orada yopilib ketadi, deb bashorat qilgan edi. Axir, istalgan ma'lumotni uydan chiqmay topish mumkin bo'lsa, kitob javonlari nimaga kerak? Biroq bugun dunyoning ko'plab shaharlarida kutubxonalar yopilish o'rniga yangicha qiyofa kasb etmoqda.

Zamonaviy kutubxona faqat kitob saqlanadigan joy emas. Unda bepul internet, kompyuter xonalari, guruh bo'lib ishlash uchun xonalar, bolalar uchun o'qish burchaklari bor. Ko'plab kutubxonalarda til kurslari, ma'ruzalar va tanlovlar o'tkaziladi. Shu ma'noda kutubxona shaharning "umumiy mehmonxonasi"ga aylanmoqda: u yerga har kim, daromadi va yoshidan qat'i nazar, kela oladi.

Kutubxonachining vazifasi ham o'zgarmoqda. Avval u asosan kitob berib-olgan bo'lsa, endi ma'lumotlar oqimida adashib qolmaslikka yordam beradi: ishonchli manbani shubhali manbadan ajratishni, kerakli ma'lumotni tez topishni o'rgatadi. Axborot ko'paygan sari uni saralash ko'nikmasi qadrliroq bo'lib boradi.

Albatta, bosma kitob ham o'z o'rnini yo'qotgani yo'q. Tadqiqotlarga ko'ra, ko'pchilik uzun va murakkab matnni qog'ozda o'qiganda yaxshiroq tushunadi. Demak, kelajak kutubxonasi qog'oz va ekranni bir-biriga qarshi qo'ymaydi, balki ularni birlashtiradi.
"""),
 "p2": passage("badiiy", "Qorbobo", """
Har yili yangi yil arafasida Zarina oynadan ko'chaga tikilib o'tirardi. Qishlog'imizda qor kam yog'ardi, yog'sa ham tezda erib ketardi. Zarina esa bir marta bo'lsa ham haqiqiy qorbobo yasashni orzu qilardi.

O'sha yili qor erta tushdi va to'xtamay yog'di. Ertalab hovli oppoq edi. Zarina qo'lqopini ham kiymay, tashqariga yugurib chiqdi. Lekin qor yumshoq, sochiluvchan edi: dumalatgan sari to'p bo'lish o'rniga parchalanib ketardi. U uch marta boshladi, uch marta to'xtadi. Barmoqlari qizarib, ko'zlarida yosh paydo bo'ldi.

Bobosi ayvondan uzoq kuzatib turdi, keyin indamay ichkariga kirib, bir chelak iliq suv olib chiqdi.

— Qorga ham sabr kerak, — dedi u. — Ozroq suv sepsang, qor bir-biriga yopishadi. Keyin uni shoshmasdan dumalat.

Ular birga ishlashdi. Bobo katta to'pni, Zarina kichigini dumalatdi. Ko'zlariga ikki dona ko'mir, burniga sabzi qo'ydilar. Bobosi eski do'ppisini qorboboning boshiga kiydirib qo'ydi.

— Endi u bizning qorbobo, — deb kuldi Zarina.

Ertasi kuni quyosh chiqdi, qorbobo esa asta-sekin kichraya boshladi. Zarina xafa bo'lmadi. U sabr va yordam bilan qilingan ish hatto erib ketsa ham, xotirada qolishini endi bilardi.
"""),
 "p3": passage("gazal", "G'azal", """
Tong otdi, ey ko'ngil, uyg'on, quyosh ham chiqdi xandon bo'lib,
Kecha ketdi, qorong'u tun, ketar tun ham parishon bo'lib.

Ko'z ochgil, ko'r jahonni, har giyohdin nur yog'ilmoqda,
Shudring tomchisi yaproqda turar dur-u marjon bo'lib.

Qushlar tongda tasbeh aytur, chashma kuylar bir navo,
Bu sado ko'nglim ichra kirdi dardga darmon bo'lib.

G'aflat uyqusida qolma, umring o'tar bir nafas,
Har kuning ketsa bekor, qaytmagay pushaymon bo'lib.

Ulfat, bu tong ne'matidin ol ulush, shukron ayt,
Har tong senga yangi umr kelur ehson bo'lib.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Ulfat)."),
}

Q = [
 mc("Imloviy jihatdan to'g'ri yozilgan so'zlar qatorini aniqlang.",
    ["shahri, qorni, ko'ngli, og'zi", "shahari, qorni, ko'ngli, og'izi", "shahri, qorini, ko'ngli, og'zi", "shahri, qorni, ko'ngili, og'izi"],
    "Shahar, qorin, ko'ngil, og'iz so'zlariga egalik qo'shilganda ikkinchi bo'g'in unlisi tushadi."),
 mc("Qaysi qatordagi qo'shma so'zlar to'g'ri yozilgan?",
    ["kungaboqar, belbog', ko'zoynak, beshbarmoq", "kunga boqar, belbog', ko'zoynak, besh barmoq", "kungaboqar, bel bog', ko'z oynak, beshbarmoq", "kungaboqar, belbog', ko'z-oynak, besh-barmoq"],
    "Narsa, o'simlik va taom nomini bildiruvchi qo'shma so'zlar qo'shib yoziladi."),
 mc("Qaysi gapda «qattiq» so'zi ko'chma ma'noda qo'llangan?",
    ["Uning qattiq so'zlari hammani ranjitdi.", "Bu yong'oqning po'chog'i qattiq ekan.", "Qattiq yerga chodir qoqish qiyin bo'ldi.", "Non qotib, qattiq bo'lib qolibdi."],
    "Qattiq so'z — dag'al, og'ir so'z: ko'chma ma'no."),
 mc("Qaysi qatordagi so'zlarning barchasi ko'p ma'noli?",
    ["bosh, ko'z, og'iz", "kitob, qalam, daftar", "tez, sekin, yaqin", "olma, nok, o'rik"],
    "Bosh (odam boshi, ish boshi), ko'z (buloq ko'zi), og'iz (g'or og'zi) — ko'p ma'noli so'zlar."),
 mc("Rasmiy-idoraviy uslubdagi hujjat turini aniqlang.",
    ["ariza", "hikoya", "maqola", "ertak"],
    "Ariza — rasmiy hujjat."),
 mc("Qaysi gapda mantiqiy xato bor?",
    ["U dunyoning eng baland tog'i — Everestga birinchi bo'lib chiqqan tog'chilardan biri edi.", "Everest — dunyodagi eng baland tog'.", "Ko'plab tog'chilar Everestga chiqishni orzu qiladi.", "Everestga chiqish katta tayyorgarlik talab qiladi."],
    "«Birinchi bo'lib chiqqanlardan biri» — mantiqan zid ifoda: birinchi bo'lgan bitta guruh bo'ladi."),
 mc("Qaysi gapda ravishdosh hol vazifasida kelgan?",
    ["U kulib javob berdi.", "Kulgan odam yoqimli ko'rinadi.", "Kulish sog'liqqa foydali.", "Bolalar kulishdi."],
    "Kulib — qanday javob berdi? Holat holi vazifasida."),
 mc("Qaysi fe'l majhul nisbatda?",
    ["qurildi", "qurdi", "qurishdi", "qurdirdi"],
    "-il qo'shimchasi majhul nisbat yasaydi: qur-il-di."),
 mc("Qaysi so'z bosh kelishikda?",
    ["bola", "bolaga", "bolani", "boladan"],
    "Bosh kelishikda qo'shimcha bo'lmaydi."),
 mc("«Talabalar ma'ruzani diqqat bilan tingladilar» gapidagi «diqqat bilan» qaysi gap bo'lagi?",
    ["holat holi", "vositali to'ldiruvchi", "aniqlovchi", "kesim"],
    "«Qanday tingladilar?» so'rog'iga javob — holat holi."),
 mc("To'siqsiz ergash gapli qo'shma gapni aniqlang.",
    ["Havo sovuq bo'lsa ham, bolalar hovlida o'ynashdi.", "Havo sovuq bo'lgani uchun bolalar uyda qolishdi.", "Havo sovuq edi, bolalar uyda qolishdi.", "Agar havo isisa, bolalar hovliga chiqishadi."],
    "«-sa ham» — to'siqsiz ergash gap belgisi."),
 mc("Qaysi gapda tire to'g'ri qo'yilgan?",
    ["Mening orzuim — shifokor bo'lish.", "Mening orzuim shifokor — bo'lish.", "Mening — orzuim shifokor bo'lish.", "Mening orzuim shifokor bo'lish —."],
    "Ega (orzuim) va kesim (shifokor bo'lish) orasiga tire qo'yiladi."),
 mc("«O'tkan kunlar» romanining bosh qahramonlari kimlar?",
    ["Otabek va Kumush", "Anvar va Ra'no", "Farhod va Shirin", "Zaynab va Omon"],
    "Anvar va Ra'no — «Mehrobdan chayon» qahramonlari."),
 mc("Har bir bandining oxirgi misrasi (yoki baytlari) o'zgarmay takrorlanadigan she'riy shakl qaysi?",
    ["tarje'band", "tarkibband", "masnaviy", "qit'a"],
    "Tarje'bandda bog'lovchi bayt takrorlanadi, tarkibbandda har gal yangilanadi."),
 mc("«Mahbub ul-qulub» asari qaysi janrga mansub?",
    ["nasriy-ta'limiy (axloqiy) asar", "she'riy doston", "tarixiy roman", "tazkira"],
    "Navoiyning so'nggi asari — axloqiy-ta'limiy nasriy asar. «Majolis un-nafois» — tazkira."),
 mc("Bir o'zakdan yasalgan so'zlarni bir misra yoki baytda qo'llash san'ati qaysi?",
    ["ishtiqoq", "tanosub", "tazod", "talmeh"],
    "Ishtiqoq — o'zakdosh so'zlar san'ati (masalan: ilm, olim, ta'lim)."),
 mc("Qaysi qatorda faqat Erkin Vohidov asarlari berilgan?",
    ["«Ruhlar isyoni», «Istanbul fojiasi», «Oltin devor»", "«Ruhlar isyoni», «O'zbekiston», «Oltin devor»", "«Sen yetim emassan», «Ruhlar isyoni», «Oltin devor»", "«Ruhlar isyoni», «Kecha va kunduz», «Istanbul fojiasi»"],
    "«O'zbekiston» qasidasi — A. Oripov, «Sen yetim emassan» — G'afur G'ulom, «Kecha va kunduz» — Cho'lpon."),
 mc("Matnga ko'ra, internet paydo bo'lganda kutubxonalar haqida qanday bashorat qilingan edi?",
    ["yaqin orada yopilib ketadi", "ular ko'payadi", "faqat bolalar uchun ishlaydi", "ular internet kafeye aylanadi"],
    "Birinchi xatboshi.", p="p1"),
 mc("Matnda kutubxona nima uchun «umumiy mehmonxona»ga o'xshatilgan?",
    ["u yerga har kim, daromadi va yoshidan qat'i nazar, kela olgani uchun", "u yerda tunash mumkinligi uchun", "u yerda ovqat beriladi", "u faqat mehmonlarni qabul qiladi"],
    "Ikkinchi xatboshi.", p="p1"),
 mc("Kutubxonachining yangi vazifasi nimadan iborat?",
    ["ishonchli manbani shubhalisidan ajratish va kerakli ma'lumotni topishni o'rgatish", "faqat kitob berib olish", "kompyuter ta'mirlash", "kitob yozish"],
    "Uchinchi xatboshi.", p="p1"),
 mc("Matnga ko'ra, bosma kitobning afzalligi nimada?",
    ["uzun va murakkab matn qog'ozda yaxshiroq tushuniladi", "u arzonroq", "u tezroq o'qiladi", "u ko'proq joy egallamaydi"],
    "To'rtinchi xatboshi.", p="p1"),
 mc("Matnning xulosasini toping.",
    ["kelajak kutubxonasi qog'oz va ekranni birlashtiradi", "kutubxonalar albatta yopiladi", "bosma kitob butunlay yo'qoladi", "internet kutubxonadan muhimroq"],
    "So'nggi gap.", p="p1"),
 mc("Zarina nimani orzu qilardi?",
    ["bir marta bo'lsa ham haqiqiy qorbobo yasashni", "shaharga ko'chishni", "yangi qo'lqop olishni", "qishda ko'p qor yog'masligini"],
    "Birinchi xatboshi.", p="p2"),
 mc("Zarinaning dastlabki urinishlari nima uchun muvaffaqiyatsiz bo'ldi?",
    ["qor yumshoq va sochiluvchan bo'lib, to'p bo'lmay parchalanardi", "qor tezda erib ketdi", "bobosi ruxsat bermadi", "hovlida joy yo'q edi"],
    "Ikkinchi xatboshi.", p="p2"),
 mc("Bobo qanday maslahat berdi?",
    ["qorga ozroq suv sepib, shoshmasdan dumalatishni", "qorbobo yasamaslikni", "qor qotguncha kutishni", "qo'lqop kiyishni"],
    "«Ozroq suv sepsang, qor bir-biriga yopishadi».", p="p2"),
 mc("«Qorga ham sabr kerak» gapida qanday ma'no bor?",
    ["har bir ishda shoshilmaslik va sabr muvaffaqiyat kalitidir", "qor sekin yog'adi", "qishda kutish zerikarli", "qor bilan o'ynash xavfli"],
    "Bobo hayotiy saboq beradi.", p="p2"),
 mc("Hikoya oxirida Zarina nima uchun xafa bo'lmadi?",
    ["sabr va yordam bilan qilingan ish erib ketsa ham xotirada qolishini anglagani uchun", "qorbobo erimagani uchun", "yangi qor yog'ishini bilgani uchun", "bobosi yangi qorbobo yasashni va'da qilgani uchun"],
    "So'nggi gap.", p="p2"),
 mc("G'azalning radifini aniqlang.",
    ["bo'lib", "xandon", "tong", "ko'ngil"],
    "Har bayt oxirida takrorlanadigan «bo'lib» — radif.", p="p3"),
 mc("Birinchi baytda quyoshning «xandon bo'lib» chiqishi qaysi san'atga misol?",
    ["tashxis (jonlantirish)", "talmeh", "tazod", "iyhom"],
    "Quyosh kulib chiqadi — jonlantirish.", p="p3"),
 mc("Ikkinchi baytda shudring tomchisi nimaga o'xshatilgan?",
    ["dur va marjonga", "ko'z yoshiga", "yulduzga", "oyga"],
    "«Shudring tomchisi... turar dur-u marjon bo'lib».", p="p3"),
 mc("To'rtinchi baytdagi asosiy fikr qaysi?",
    ["umr tez o'tadi, vaqtni befoyda o'tkazmaslik kerak", "uyqu sog'liq uchun foydali", "tun tongdan go'zal", "pushaymonlik foydali"],
    "«G'aflat uyqusida qolma, umring o'tar bir nafas».", p="p3"),
 mc("Maqta'dagi «Ulfat» taxallusi va baytning mazmuni qaysi javobda to'g'ri izohlangan?",
    ["shoir o'ziga murojaat qilib, har bir tongni ne'mat deb bilib shukr qilishga undaydi", "shoir do'stidan ayrilganini aytadi", "shoir tunni madh etadi", "shoir uyquni ulug'laydi"],
    "", p="p3"),
 match("Asarlarni mualliflari bilan moslashtiring.",
    ["«Sen yetim emassan»", "«O'zbekiston» qasidasi", "«Bahor keldi seni so'roqlab»", "«Kelinlar qo'zg'oloni»"],
    ["G'afur G'ulom", "Abdulla Oripov", "Zulfiya", "Said Ahmad"], ["Muhammad Yusuf", "Oybek"], ""),
 match("Qo'shma gap turlarini misollar bilan moslashtiring.",
    ["bog'langan qo'shma gap", "bog'lovchisiz qo'shma gap", "ega ergash gapli qo'shma gap", "maqsad ergash gapli qo'shma gap"],
    ["Quyosh chiqdi va qor eriy boshladi.", "Quyosh chiqdi, qor eriy boshladi.", "Kim mehnat qilsa, u rohat ko'radi.", "Imtihondan o'tish uchun u kun-u tun o'qidi."],
    ["Quyosh chiqqan sari qor eriydi.", "Qor erigani uchun yo'llar loy bo'ldi."], ""),
 match("Mumtoz adiblarni ularning taxalluslari yoki laqablari bilan moslashtiring.",
    ["Nodira", "Uvaysiy", "Mashrab", "Furqat"],
    ["Komila", "Jahon otin", "Boborahim", "Zokirjon"], ["Lutfiy", "Ogahiy"],
    "Uvaysiy — Jahon otin, Mashrabning ismi — Boborahim, Furqat — Zokirjon Xolmuhammad o'g'li."),
 op("Gapni tahlil qiling.", "Gapdagi ko'chirma gapni toping.", "Kitob — bilim bulog'i",
    "Muallif gapini yozing.", "dedi bobom", ctx="«Kitob — bilim bulog'i», — dedi bobom.", accb=["dedi bobom"]),
 op("Gapni tahlil qiling.", "Gapdagi bosh gapni yozing.", "biz yo'lga chiqdik",
    "Ergash gapni va uning turini yozing.", "Tong otishi bilan — payt ergash gap", ctx="Tong otishi bilan biz yo'lga chiqdik.",
    acca=["biz yo'lga chiqdik"]),
 op("So'zni tarkibiga ko'ra tahlil qiling.", "So'zni morfemalarga ajrating.", "do'st-lik-imiz-ni",
    "So'zning o'zagini va turkumini yozing.", "do'st — ot", ctx="do'stligimizni", acca=["do'st-lik-imiz-ni", "do'st+lik+imiz+ni"]),
 op("Iborani izohlang.", "Iboraning ma'nosini yozing.", "juda mehnat qildi, ko'p qiynaldi",
    "Bu ibora qaysi uslubga xos?", "so'zlashuv va badiiy uslubga", ctx="Bu uyni qurish uchun otam «peshona teri to'kdi»."),
 op("She'riy parchani tahlil qiling.", "Parchada ona qanday tasvirlangan?", "mehribon, hamisha farzandini kutuvchi, uning yo'liga ko'z tikuvchi",
    "Parchada qo'llangan badiiy san'atni yozing.", "tashbeh: onaning ko'zlari chiroqqa o'xshatilgan",
    ctx="Darvozada kutadi onam,\nKo'zlari — ikki chiroq.\nYo'limga tikilar har oqshom,\nQaytgunimcha uzoq-uzoq.\n\n(mashq uchun yozilgan parcha)", accb=["tashbeh", "o'xshatish"]),
 op("Maqolni tahlil qiling.", "Maqolning mazmunini izohlang.", "Yaxshi, shirin so'z insonga ruhiy quvvat beradi, ko'nglini ko'taradi.",
    "Maqolda qaysi badiiy san'at qo'llangan?", "tashbeh: yaxshi so'z jonga ozuqaga o'xshatilgan", ctx="Yaxshi so'z — jon ozig'i.",
    accb=["tashbeh", "o'xshatish"]),
 op("Gapni tinish belgilari bilan to'g'ri yozing.", "Gapni tinish belgilari bilan ko'chiring.", "Sinfimizda o'quvchilar, ya'ni Ali, Vali va Gulnora, tanlovda qatnashdi.",
    "Gapdagi izohlovchi bo'lakni yozing.", "ya'ni Ali, Vali va Gulnora", ctx="Sinfimizda o'quvchilar ya'ni Ali Vali va Gulnora tanlovda qatnashdi"),
 op("So'zlarni tahlil qiling.", "So'zlar qanday munosabatda?", "giponimlar: «meva» umumiy, qolganlari uning turlari",
    "Shu qatorga yana bitta so'z qo'shing.", "o'rik; nok; anor", ctx="meva — olma — uzum — shaftoli"),
 op("Adabiyot tarixiga oid savollarga javob bering.", "Alisher Navoiyning shoirlar haqidagi tazkirasi nomini yozing.", "«Majolis un-nafois»",
    "Tazkira qanday janr?", "shoirlar haqida ma'lumot va ularning she'rlaridan namunalar keltirilgan asar",
    acca=["majolis un-nafois", "majolisun nafois", "majolis un nafois"]),
 essay("Ba'zilar yoshlar kasb tanlashda ota-onasining maslahatiga to'liq amal qilishi kerak, chunki ular hayot tajribasiga ega, deb hisoblaydi. Boshqalar esa kasbni faqat o'zi qiziqqan sohaga qarab tanlash kerak, deydi.\n\nSizningcha, kasb tanlashda kimning fikri hal qiluvchi bo'lishi kerak? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(10, "Kutubxona kelajagi", P, Q)
