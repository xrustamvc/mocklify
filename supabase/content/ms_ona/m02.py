from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Asalarilar tili", """
Asalari bir qarashda oddiy hasharot. Ammo uning uyasida murakkab aloqa tizimi ishlaydi. Gulzor topgan ari uyaga qaytgach, boshqalarga yo'l ko'rsatish uchun o'ziga xos raqs ijro etadi. Bu hodisani XX asrda avstriyalik olim Karl fon Frish chuqur o'rgangan va tadqiqotlari uchun 1973-yilda Nobel mukofotiga sazovor bo'lgan.

Agar ozuqa uyaga yaqin bo'lsa, ari aylanma raqs tushadi: u bir joyda gir aylanadi. Bu «yaqin atrofni qidiring» degan ma'noni bildiradi. Ozuqa uzoqda bo'lsa, ari tanasini silkitib, sakkiz raqamiga o'xshash yo'l chizadi. Raqsning to'g'ri chiziqli qismi ozuqa qaysi tomonda ekanini ko'rsatadi: uning yo'nalishi quyoshga nisbatan qanday burchak hosil qilsa, gulzor ham uyadan shunday burchakda joylashgan bo'ladi. Silkinish qancha uzoq davom etsa, masofa ham shuncha olis bo'ladi.

Eng ajablanarlisi, uya ichi qorong'i. Shuning uchun boshqa arilar raqsni ko'zi bilan emas, tanasi orqali — havodagi tebranishni sezib va raqqosaga tegib turib «o'qiydi». Bundan tashqari, raqqosa ari olib kelgan gul changi va nektar hidi ham yo'l ko'rsatkich bo'lib xizmat qiladi.

Olimlarning fikricha, bu tizim arilar oilasiga eng qisqa vaqtda eng serhosil gulzorlarni topishga yordam beradi. Kuchli oila esa ko'proq asal to'playdi va qishdan bemalol chiqadi. Demak, raqs ari uchun shunchaki harakat emas, balki butun oilaning hayot-mamoti bilan bog'liq xabardir.
"""),
 "p2": passage("badiiy", "Ko'prik", """
Qishloq chetidagi soy bahorda to'lib oqardi. Har yili shu payt bolalar maktabga borish uchun uch chaqirim aylanib o'tishga majbur bo'lardi. Soyning ustida qachonlardir yog'och ko'prik bo'lgan, ammo uni sel olib ketganiga ham o'n yil bo'lgan edi.

Bir kuni ertalab qishloq ahli soy bo'yida Usmon otani ko'rdi. Yetmishdan oshgan chol tol yog'ochlarini birma-bir sudrab kelib, qirg'oqqa terardi.

— Ota, bu yoshingizda nima qilyapsiz? — so'radi qo'shni yigit.
— Ko'prik, — dedi chol qisqa qilib.
— Uni tugatishga umringiz yetadimi?

Chol bir zum to'xtadi, peshonasidagi terni artdi.
— Men o'tish uchun qurmayapman, bolam. Nevaralarim o'tsin deb quryapman.

Yigit indamay ketdi. Ammo ertasi kuni u bolta ko'tarib keldi. Indiniga yana ikki kishi qo'shildi. Hafta oxirida esa soy bo'yiga butun mahalla to'plandi: kimdir mix olib keldi, kimdir arqon, ayollar esa qozon osib, ishchilarga osh damlashdi.

Ko'prik yozning boshida bitdi. Ochilish kuni uning ustidan birinchi bo'lib maktab bolalari yugurib o'tishdi. Usmon ota esa qirg'oqda, tol soyasida o'tirib, ularni jimgina kuzatdi. Kimdir ko'prikka uning nomini qo'yishni taklif qilganida, chol bosh chayqadi:

— Nom kerak emas. Ustidan o'tgan har kim bir kun o'zi ham kimgadir ko'prik qursa, bas.
"""),
 "p3": passage("gazal", "G'azal", """
Sening ishqingda, ey dilbar, bo'lib qoldi giriftor ko'ngul,
Yo'lingga termulib tunlar bo'lur to tong bedor ko'ngul.

Quyoshmu ul, yo oy chiqdi, yo yuzing jilva qildi, bilmadim,
Yuzing ko'rgach, bahor ichra ochilgan bir gulzor ko'ngul.

Tun-u kun sham'dek kuydi, ado bo'ldi, vale so'nmas,
Firoqing o'tiga tushgan, chekar ming ohi zor ko'ngul.

Agar Majnun kabi sahroda kezsam, ayb etmang, yoronlar,
Ki Layli ishqidin ortiq bu ishqni etdi ixtiyor ko'ngul.

Jafo ko'rsang hamki, Ravshan, vafo yo'lidin qaytmag'il,
Ki sabr aylab topar oxir murodin, bil, vafodor ko'ngul.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Ravshan)."),
}

Q = [
 mc("Qaysi so'z imloviy jihatdan to'g'ri yozilgan?",
    ["mas'uliyat", "masuliyat", "mas'ulyat", "ma'suliyat"],
    "Arabcha «mas'ul» so'zidan yasalgan: tutuq belgisi «s» dan keyin keladi — mas'uliyat."),
 mc("Qo'shimcha qo'shilganda to'g'ri yozilgan so'zlar qatorini aniqlang.",
    ["qishlog'imiz, yuragi, burni, o'g'lim", "qishloqimiz, yuragi, burni, o'g'lim", "qishlog'imiz, yuraki, burni, o'g'lim", "qishlog'imiz, yuragi, buruni, o'g'ilim"],
    "Unli bilan boshlangan qo'shimchadan oldin q → g', k → g bo'ladi (qishlog'imiz, yuragi); burun, o'g'il so'zlarida ikkinchi bo'g'in unlisi tushadi (burni, o'g'lim)."),
 mc("Qaysi qatorda omonim so'zlar berilgan?",
    ["o't (olov) — o't (maysa)", "katta — kichik", "chiroyli — go'zal", "kitob — kitobxon"],
    "Omonimlar — shakli bir xil, ma'nosi boshqa-boshqa so'zlar."),
 mc("Qaysi qatorda tarixiy so'zlar (istorizmlar) berilgan?",
    ["qozi, mirzaboshi, sovut", "kompyuter, internet, sayt", "ona, ota, uy", "tez, sekin, baland"],
    "Qozi, mirzaboshi, sovut — o'zi bildirgan narsa yoki lavozim bilan birga iste'moldan chiqqan so'zlar. Kompyuter, internet — yangi so'zlar."),
 mc("Ilmiy uslubga xos gapni aniqlang.",
    ["Fotosintez jarayonida o'simlik karbonat angidridni yutib, kislorod ajratadi.", "Bog'lar oq gullarga burkanib, kelinchakdek yasandi.", "Qo'ysang-chi, ertaga gaplasharmiz.", "Har birimiz tabiatni asrashga mas'ulmiz!"],
    "Atama (fotosintez, karbonat angidrid) va aniq, hissiz bayon — ilmiy uslub belgisi."),
 mc("Qaysi gapda so'z noto'g'ri qo'llangan?",
    ["Shoirning yangi sherlari kitob holida chop etildi.", "Shoirning yangi she'rlari kitob holida chop etildi.", "Hayvonot bog'ida sher bolasi tug'ildi.", "Devorda kichik darz paydo bo'ldi."],
    "She'r (asar) va sher (hayvon) — talaffuzi yaqin, ma'nosi boshqa so'zlar (paronimlar). Birinchi gapda «she'rlari» bo'lishi kerak."),
 mc("Qaysi so'z ravishdosh?",
    ["yugurib", "yugurgan", "yugurish", "yugurdi"],
    "-ib qo'shimchali shakl — ravishdosh. Yugurgan — sifatdosh, yugurish — harakat nomi, yugurdi — tuslangan fe'l."),
 mc("Qaysi qatorda faqat olmoshlar berilgan?",
    ["men, kim, hamma, o'sha", "men, kim, hamma, tez", "u, bu, kitob, siz", "har kim, nima, yaxshi, biz"],
    "Tez — ravish, kitob — ot, yaxshi — sifat."),
 mc("Qaysi so'z birikmasida so'zlar bitishuv yo'li bilan bog'langan?",
    ["tez yugurmoq", "kitobning varag'i", "maktabga bormoq", "uning kitobi"],
    "Bitishuvda qo'shimchasiz, faqat tartib va ohang bilan bog'lanadi. Kitobning varag'i, uning kitobi — moslashuv, maktabga bormoq — boshqaruv."),
 mc("Qaysi gapda undalma bor?",
    ["Do'stim, ertaga albatta kel.", "Do'stim ertaga albatta keladi.", "Albatta, ertaga kelaman.", "Ertaga do'stimga qo'ng'iroq qilaman."],
    "Do'stim — nutq qaratilgan shaxs, undalma. Ikkinchi gapda «do'stim» — ega, uchinchida «albatta» — kirish so'z."),
 mc("Bog'lovchisiz qo'shma gapni aniqlang.",
    ["Yomg'ir tindi, osmonda kamalak paydo bo'ldi.", "Yomg'ir tindi va osmonda kamalak paydo bo'ldi.", "Agar yomg'ir tinsa, sayrga chiqamiz.", "Men bildimki, u rost gapirgan."],
    "Qismlar faqat ohang bilan bog'langan. Ikkinchi gap — bog'langan, qolganlari ergash gapli qo'shma gap."),
 mc("Qaysi gapda ikki nuqta to'g'ri qo'yilgan?",
    ["Bozorda hamma narsa bor edi: meva, sabzavot, non.", "Bozorda: meva, sabzavot, non bor edi.", "Bozorda meva, sabzavot, non: hamma narsa bor edi.", "Bozorda hamma narsa bor edi, meva: sabzavot, non."],
    "Umumlashtiruvchi so'z (hamma narsa) uyushiq bo'laklardan oldin kelsa, undan keyin ikki nuqta qo'yiladi; keyin kelsa — tire."),
 mc("Masnaviyning qofiyalanish tartibi qaysi?",
    ["aa, bb, vv, gg…", "aa, ba, va, ga…", "aaba", "abab"],
    "Masnaviyda har bayt o'z ichida qofiyalanadi: aa, bb, vv…"),
 mc("Alisher Navoiyning «Mahbub ul-qulub» asari qanday asar?",
    ["asosan nasrda yozilgan, she'riy parchalar ham bor ta'limiy-axloqiy asar", "«Xamsa» tarkibidagi doston", "faqat g'azallardan iborat devon", "tarixiy roman"],
    "«Mahbub ul-qulub» — Navoiyning so'nggi yillarda yozgan axloqiy-ta'limiy nasriy asari."),
 mc("«Ufq» trilogiyasining muallifi kim?",
    ["Said Ahmad", "O'tkir Hoshimov", "Pirimqul Qodirov", "Asqad Muxtor"],
    "«Ufq» — Said Ahmadning uch kitobdan iborat romani."),
 mc("Tazod san'atiga asoslangan misrani aniqlang.",
    ["Vasling — bahor, hajring — xazon ko'nglum aro", "Sarv qading ko'rib, gulshan ichra sarvlar egildi", "Layli kabi ishq dashtida Majnun yo'lin tutdim", "Sham' yig'lar tun bo'yi mening holimga boqib"],
    "Vasl — hajr, bahor — xazon zid qo'yilgan. Qolganlarida mubolag'a, talmeh, tashxis bor."),
 mc("Qaysi qatorda faqat jadid adiblari berilgan?",
    ["Mahmudxo'ja Behbudiy, Abdulla Avloniy, Munavvar qori", "Mahmudxo'ja Behbudiy, Abdulla Avloniy, Erkin Vohidov", "Furqat, Muqimiy, Abdulla Oripov", "Fitrat, Cho'lpon, Lutfiy"],
    "Erkin Vohidov, Abdulla Oripov — XX asr ikkinchi yarmi shoirlari; Furqat, Muqimiy — XIX asr; Lutfiy — XV asr."),
 mc("Asalarilar raqsini chuqur o'rgangan olim kim?",
    ["Karl fon Frish", "Charlz Darvin", "Karl Linney", "Ivan Pavlov"],
    "Birinchi xatboshida aytilgan.", p="p1"),
 mc("Aylanma raqs nimani bildiradi?",
    ["Ozuqani uyaning yaqin atrofidan qidirish kerakligini", "Ozuqa uzoqda ekanini", "Uyaga xavf yaqinlashayotganini", "Quyosh botayotganini"],
    "«Bu yaqin atrofni qidiring degan ma'noni bildiradi».", p="p1"),
 mc("Raqs yordamida ozuqa yo'nalishi qanday ko'rsatiladi?",
    ["Raqsning to'g'ri chiziqli qismi quyoshga nisbatan hosil qilgan burchak orqali", "Arining necha marta aylangani orqali", "Raqs tushiladigan joyning harorati orqali", "Silkinish qancha davom etgani orqali"],
    "Silkinish davomiyligi masofani, to'g'ri chiziq burchagi yo'nalishni bildiradi.", p="p1"),
 mc("Qorong'i uyada arilar raqsni qanday «o'qiydi»?",
    ["Havodagi tebranishni sezib va raqqosaga tegib turib", "Ko'zi bilan kuzatib", "Raqqosaning ovozini eshitib", "Qanotining rangidan bilib"],
    "Uchinchi xatboshi.", p="p1"),
 mc("Muallif raqsni nima uchun «hayot-mamot bilan bog'liq xabar» deb ataydi?",
    ["U oilaga tez serhosil gulzor topib, qishga yetarli asal to'plashga yordam beradi", "Raqs tushmagan ari uyadan haydaladi", "Raqs arilarni dushmandan himoya qiladi", "Raqs paytida arilar ko'pincha halok bo'ladi"],
    "Oxirgi xatboshi: kuchli oila ko'p asal to'playdi va qishdan chiqadi.", p="p1"),
 mc("Bolalar nima uchun maktabga aylanib borishga majbur edi?",
    ["Soy ustidagi ko'prikni sel olib ketgani uchun", "Maktab boshqa joyga ko'chgani uchun", "Yo'lda qurilish ketayotgani uchun", "Qishda soy muzlab qolgani uchun"],
    "Birinchi xatboshi.", p="p2"),
 mc("Usmon otaning «Men o'tish uchun qurmayapman» degan gapidan qanday xulosa chiqadi?",
    ["U o'zi uchun emas, kelajak avlod uchun mehnat qilmoqda", "U ko'prikni bitkaza olmasligini tan oldi", "U ko'prikdan pul ishlamoqchi", "U yigitdan yordam so'ramoqda"],
    "«Nevaralarim o'tsin deb quryapman».", p="p2"),
 mc("Yigitning ertasi kuni bolta ko'tarib kelishi nimani ko'rsatadi?",
    ["Cholning so'zlari unga ta'sir qilganini", "Unga haq to'lash va'da qilinganini", "Uni oqsoqol majburlaganini", "U cholning ustidan kulmoqchi bo'lganini"],
    "Yigit indamay ketgan, ertasi kuni esa o'zi kelib qo'shilgan.", p="p2"),
 mc("Cholning oxirgi gapida «ko'prik» so'zi qanday ma'noda qo'llangan?",
    ["Ko'chma ma'noda: boshqalarga qilinadigan yaxshilik, odamlarni bog'lovchi ezgu ish", "To'g'ri ma'noda: soy ustidagi inshoot", "Kinoya ma'nosida: befoyda ish", "Qishloqning nomi sifatida"],
    "«Kimgadir ko'prik qursa» — kimgadir yaxshilik qilsa.", p="p2"),
 mc("Hikoyaning asosiy g'oyasi qaysi javobda berilgan?",
    ["Ezgu ish o'rnak bo'lib, odamlarni birlashtiradi va avloddan avlodga o'tadi", "Keksalar og'ir ish qilmasligi kerak", "Har qanday qurilishga oldindan ruxsat olish zarur", "Bolalar maktabga piyoda borishi foydali"],
    "Bitta cholning ishi butun mahallani birlashtirdi, u esa bu yaxshilik davom etishini istaydi.", p="p2"),
 mc("G'azalning qofiyadosh so'zlari qaysi qatorda to'g'ri berilgan?",
    ["giriftor, bedor, gulzor, zor, ixtiyor, vafodor", "ko'ngul, ko'ngul, ko'ngul", "dilbar, yoronlar, Ravshan", "tunlar, bilmadim, qaytmag'il"],
    "«Ko'ngul» — radif, undan oldingi -or bilan tugagan so'zlar — qofiya.", p="p3"),
 mc("Ikkinchi baytning birinchi misrasida qaysi san'at qo'llangan?",
    ["tajohuli orif", "talmeh", "tazod", "irsoli masal"],
    "Shoir bilib turib bilmaslikka oladi: quyoshmi, oymi yoki yor yuzimi — tajohuli orif.", p="p3"),
 mc("Uchinchi baytda qaysi san'atlar bor?",
    ["tashbeh va tazod", "talmeh va tashxis", "tajohuli orif va iyhom", "irsoli masal va ruju'"],
    "Ko'ngil sham'ga o'xshatilgan (tashbeh), «tun-u kun» zid so'zlar (tazod).", p="p3"),
 mc("To'rtinchi baytda lirik qahramon o'z ishqini qaysi ishq bilan qiyoslaydi?",
    ["Majnunning Layliga ishqi", "Farhodning Shiringa ishqi", "Vomiqning Uzroga ishqi", "Yusufning Zulayhoga ishqi"],
    "Layli va Majnun qissasiga ishora — talmeh.", p="p3"),
 mc("Maqta'da shoir qanday fikrni ilgari suradi?",
    ["Jafoga qaramay vafodan qaytmaslik kerak, sabr bilan murodga yetiladi", "Jafo ko'rgan oshiq yoridan voz kechishi lozim", "Vafo faqat baxtli odamlarga xos", "Sabr qilish befoyda"],
    "«Sabr aylab topar oxir murodin… vafodor ko'ngul».", p="p3"),
 match("Asarlarni janrlari bilan moslashtiring.",
    ["«O'g'ri» (Abdulla Qahhor)", "«Mehrobdan chayon» (Abdulla Qodiriy)", "«Abulfayzxon» (Fitrat)", "«Ruhlar isyoni» (Erkin Vohidov)"],
    ["hikoya", "roman", "tragediya", "doston"], ["komediya", "ruboiy"],
    "«O'g'ri» — hikoya, «Mehrobdan chayon» — roman, «Abulfayzxon» — tarixiy tragediya, «Ruhlar isyoni» — doston."),
 match("Misollarni ulardagi badiiy san'at bilan moslashtiring.",
    ["Shamol daraxtlarga ertak so'zlardi.", "Bu dunyoda yaxshi ham bor, yomon ham.", "Ko'z yoshim daryo bo'lib, shaharni suv bosdi.", "Uning yuzi oydek nur sochardi."],
    ["tashxis", "tazod", "mubolag'a", "tashbeh"], ["talmeh", "iyhom"],
    "Shamol jonlantirilgan; yaxshi — yomon zid; ko'z yoshi haddan oshirilgan; yuz oyga o'xshatilgan."),
 match("So'zlarni so'z turkumlari bilan moslashtiring.",
    ["yashnamoq", "beshinchi", "yashil", "asta"],
    ["fe'l", "son", "sifat", "ravish"], ["olmosh", "ot"],
    "Yashnamoq — harakat (fe'l), beshinchi — tartib son, yashil — belgi (sifat), asta — harakat belgisi (ravish)."),
 op("Gapni tahlil qiling.", "Gapdagi sifatdoshli birikmani toping.", "erta turgan yigit (erta turgan yigitning)",
    "Gapning kesimi qaysi so'z turkumi bilan ifodalangan?", "sifat (ortiq)", ctx="Erta turgan yigitning rizqi ortiq.",
    acca=["erta turgan yigit", "erta turgan yigitning"], accb=["sifat"]),
 op("So'zlarni tahlil qiling.", "So'zlardagi so'z yasovchi qo'shimchalarni ko'rsating.", "go'zal-lik, ish-chan, tinch-lik: -lik, -chan, -lik",
    "Qaysi so'z boshqa turkumga mansub va u qaysi turkum?", "ishchan — sifat (go'zallik, tinchlik — ot)", ctx="go'zallik, ishchan, tinchlik"),
 op("Gapni tahlil qiling.", "Gapdagi to'ldiruvchilarni toping.", "ona tilini; qalbini",
    "«Ona tilini bilmagan» qismi gapda qanday vazifada keladi?", "aniqlovchi: sifatdoshli birikma «odam» so'zini aniqlaydi",
    ctx="Ona tilini bilmagan odam o'z xalqining qalbini tushunolmaydi."),
 op("Gapni tahlil qiling.", "Gapdagi otlashgan so'zni toping va qaysi bo'lak ekanini ayting.", "o'qigan (ko'p o'qigan) — ega",
    "Shu gap mazmuniga yaqin maqol yozing.", "O'qigan o'zar, o'qimagan to'zar; Bilim — aql chirog'i.", ctx="Ko'p o'qigan ko'p biladi."),
 op("Baytni tahlil qiling.", "Baytdagi radifni aniqlang.", "topmadim",
    "Baytda lirik qahramonning qanday holati ifodalangan?", "U o'z jonidan boshqa vafodor yor, ko'nglidan boshqa sirdosh topmagan — tanholik va vafosizlikdan iztirob.",
    ctx="Jonimdin o'zga yori vafodor topmadim,\nKo'nglumdin o'zga mahrami asror topmadim.\n\n(Zahiriddin Muhammad Bobur)", acca=["topmadim"]),
 op("Gapni tahlil qiling.", "Ko'chirma gapli qo'shma gapni tinish belgilari bilan to'g'ri yozing.", "U mendan so'radi: «Kitobni qachon qaytarasan?»",
    "Shu gapni o'zlashtirma gapga aylantiring.", "U mendan kitobni qachon qaytarishimni so'radi.", ctx="U mendan so'radi Kitobni qachon qaytarasan"),
 op("Iborani tahlil qiling.", "«Qo'li gul» iborasining ma'nosini izohlang.", "mohir, epchil, hunarmand",
    "Gapda ibora qaysi gap bo'lagi vazifasida kelgan?", "kesim", ctx="Uning qo'li gul.", accb=["kesim"]),
 op("Maqolni tahlil qiling.", "Maqolda qaysi badiiy san'at qo'llangan?", "tazod: yaxshi va yomon so'z zidlantirilgan (ozig'i — qozig'i qofiyalangan)",
    "Maqol mazmunini izohlang.", "Yaxshi so'z insonga kuch beradi, yomon so'z esa dilni og'ritib, boshga balo bo'ladi.",
    ctx="Yaxshi so'z — jon ozig'i, yomon so'z — bosh qozig'i.", acca=["tazod"]),
 op("Cho'lpon haqidagi savollarga javob bering.", "«Cho'lpon» taxallusi qanday ma'noni anglatadi?", "tong yulduzi (Zuhro)",
    "Cho'lponning asl ismi-sharifini yozing.", "Abdulhamid Sulaymon o'g'li Yunusov",
    accb=["abdulhamid sulaymon o'g'li yunusov", "abdulhamid yunusov", "abdulhamid sulaymon o'g'li"]),
 essay("Ba'zilar o'quvchilar yozgi ta'tilda ishlab, mehnat qilishni va pul topishni o'rganishi kerak, deydi. Boshqalar esa ta'til dam olish va qiziqishlar uchun berilgan, bolalik qaytib kelmaydi, deb hisoblaydi.\n\nSizningcha, o'quvchi yozgi ta'tilni qanday o'tkazgani ma'qul? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(2, "Asalarilar tili", P, Q)
