from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Yo'qolayotgan tun", """
Bundan yuz yil avval shahar aholisining ko'pchiligi tunda Somon yo'lini bemalol ko'ra olardi. Bugun yirik shaharlarda yashovchilarning aksariyati uni umrida bir marta ham ko'rmagan. Buning sababi — yorug'lik ifloslanishi, ya'ni tungi osmonni yoritib yuboradigan ortiqcha sun'iy yorug'lik.

Ko'cha chiroqlari, reklama panellari, binolarning yoritilgan devorlari nurining bir qismi pastga emas, yuqoriga — osmonga yo'naladi. Havodagi chang va namlik zarralari bu nurni sochib yuboradi, natijada shahar ustida oqish-sarg'ish «gumbaz» paydo bo'ladi. U shahardan o'nlab kilometr naridan ham ko'rinadi.

Yorug'lik ifloslanishi faqat astronomlarni tashvishga solmaydi. Ko'plab qushlar tunda yulduzlarga qarab mo'ljal oladi; shahar chiroqlari ularni adashtirib qo'yadi. Dengiz qirg'og'ida tuxumdan chiqqan toshbaqa bolalari odatda ufqdagi yorug'roq tomonga — dengiz yuzasiga qarab yo'l oladi. Qirg'oq yaqinidagi yorqin chiroqlar esa ularni teskari tomonga, quruqlikka boshlaydi.

Inson ham bu ta'sirdan chetda emas. Tunda organizm qorong'ilikda uyqu gormoni — melatonin ishlab chiqaradi. Kechasi kuchli yorug'lik, ayniqsa, ekranlardan taraladigan ko'kimtir nur bu jarayonni sekinlashtiradi va uyquni buzadi.

Yaxshi xabar shundaki, bu muammoni hal qilish unchalik qiyin emas: chiroqlarni faqat pastga yo'naltirish, kerak bo'lmagan joyda o'chirish, iliqroq rangli lampalarni tanlash kifoya. Bir qator mamlakatlarda allaqachon «qorong'i osmon qo'riqxonalari» tashkil etilgan.
"""),
 "p2": passage("badiiy", "Qorli tun", """
Qor kechadan beri tinmay yog'ardi. Qishloq vrachi Salima opa endigina uxlashga yotgan ediki, kimdir darvozani taqillatdi. Ostonada sovuqdan ko'karib ketgan o'smir turardi.
— Opa, ukam isitmadan yonib ketyapti, nafas ololmayapti… Tog' etagidagi uydamiz.

U yerga yo'l qor bilan ko'milgan, mashina o'tishi amrimahol edi. Salima opa bir zum ikkilandi. Keyin indamay sumkasini oldi, eski po'stinini kiydi.

Ular qor kechib, bir soatdan ortiq yurishdi. Shamol yuzga igna kabi sanchilar, oyoq tizzagacha qorga botardi. Bir necha marta o'smir to'xtab, «Qaytamizmi, opa?» deb so'radi. Har safar Salima opa uni qo'lidan tutib, oldinga undardi.

Uydagi bola chindan og'ir ahvolda edi. Salima opa tun bo'yi uning yonidan jilmadi: dori berdi, peshonasiga ho'l latta bosdi, nafasini tinglab o'tirdi. Tong yorishganda bola ko'zini ochdi va kuchsiz ovozda suv so'radi. Onasi yig'lab yubordi.

Salima opa qaytishga chog'langanida, bolaning otasi unga bir tugun uzatdi:
— Bizda boshqa hech narsa yo'q, opa. Mana shu tuxumlar bilan bir siqim yong'oqni oling.

Salima opa tugunni ochib, ichidan bir dona yong'oqni oldi-da, qolganini qaytardi.
— Bolaga kuch kerak, — dedi u. — Men uchun eng katta haq — uning ko'zini ochgani.

U qishloqqa qaytganda quyosh qor ustida ko'zni qamashtirib yonardi. Charchaganiga qaramay, Salima opa yo'l bo'yi jilmayib bordi.
"""),
 "p3": passage("gazal", "G'azal", """
Ko'ngil har dam yuzing ko'rmoqni, ey mohi jamol, istar,
Kecha-kunduz ko'zim yo'lingga boqib, bir visol istar.

Gul-u bulbul, chaman, lola, sabo — barchasi har tong
Sening husningni vasf etmoqqa bir shirin maqol istar.

Labing Xizr suvidek — ichsa, o'lmas jon topar oshiq,
Shu sabab Xizr ham la'ling suyidin bir zilol istar.

Qadamingdan unar gullar, nafasingdan yashar bog'lar,
Ko'ngil ham har bahor andin yangi ming bir xayol istar.

Sabr birla yetar maqsadga, Sobir, ishq ahli oxir,
Kamolga yetmagan ko'ngil hamisha bir kamol istar.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Sobir)."),
}

Q = [
 mc("Qaysi qatorda oy nomlari to'g'ri yozilgan?",
    ["sentabr, oktabr, dekabr", "sentyabr, oktabr, dekabr", "sentabr, oktyabr, dekabr", "sentabr, oktabr, dekabir"],
    "O'zbek tilining amaldagi imlo qoidalariga ko'ra: sentabr, oktabr, dekabr."),
 mc("Qaysi qatorda jo'nalish kelishigi qo'shimchasining shakli to'g'ri yozilgan?",
    ["tilakka, qishloqqa, bog'ga", "tilakga, qishloqqa, bog'ga", "tilakka, qishloqga, bog'ga", "tilakka, qishloqqa, boqqa"],
    "k bilan tugagan so'zga -ka, q bilan tugagan so'zga -qa qo'shiladi; g' bilan tugagan so'zga -ga yoziladi (bog'ga)."),
 mc("Qaysi so'z «tez» so'ziga ma'nodosh?",
    ["chaqqon", "sekin", "baland", "og'ir"],
    "Chaqqon — tez, epchil."),
 mc("Qaysi gapda frazeologik birikma qo'llangan?",
    ["Bu gapni eshitib, uning tarvuzi qo'ltig'idan tushdi.", "Bozordan katta tarvuz olib keldim.", "U qo'ltig'ida kitob ko'tarib yurardi.", "Tarvuzlar polizda pishib yetildi."],
    "«Tarvuzi qo'ltig'idan tushdi» — umidi puchga chiqdi, hafsalasi pir bo'ldi."),
 mc("So'zlashuv uslubiga xos gapni aniqlang.",
    ["Hoy, qayoqqa shoshyapsan, bir pas to'xta-chi!", "Konferensiya ishtirokchilari ma'ruzalarni tingladi.", "Molekula atomlardan tashkil topgan.", "Kuz o'zining oltin gilamini yoydi."],
    "Undov, -chi yuklamasi va jonli nutq ohangi — so'zlashuv uslubi."),
 mc("Qaysi gapda so'z tartibi buzilgani sababli uslubiy g'alizlik bor?",
    ["Kitobni o'qidim men qiziqarli kecha.", "Kecha men qiziqarli kitobni o'qidim.", "Men kecha qiziqarli kitob o'qidim.", "Qiziqarli kitobni kecha o'qib chiqdim."],
    "O'zbek tilida aniqlovchi aniqlanmishdan oldin, kesim gap oxirida keladi."),
 mc("Qaysi so'z sifat?",
    ["mehribon", "mehr", "mehrlanmoq", "mehribonlik"],
    "Mehribon — belgini bildiradi. Mehr, mehribonlik — ot, mehrlanmoq — fe'l."),
 mc("Qaysi gapda yuklama qatnashgan?",
    ["Hatto bolalar ham bu masalani yechdi.", "Bolalar va kattalar masalani yechdi.", "Bolalar masalani tez yechdi.", "Bolalar masalani yechgach, uyga ketdi."],
    "«Hatto», «ham» — kuchaytiruv yuklamalari. «Va» — bog'lovchi."),
 mc("Qaysi so'z harakat nomi?",
    ["yozish", "yozuvchi", "yozgan", "yozib"],
    "-ish qo'shimchali shakl — harakat nomi. Yozuvchi — ot, yozgan — sifatdosh, yozib — ravishdosh."),
 mc("«Biz maktab hovlisiga daraxt ko'chatlari ektik» gapidagi «ko'chatlari» so'zi qaysi gap bo'lagi?",
    ["vositasiz to'ldiruvchi", "ega", "aniqlovchi", "o'rin holi"],
    "«Nimani ektik?» — belgisiz tushum kelishigidagi vositasiz to'ldiruvchi."),
 mc("Qaysi misolda to'liqsiz gap bor?",
    ["— Kim keldi? — Akam.", "Bahor keldi.", "Qor yog'yapti.", "Kitobni o'qib chiqdim."],
    "Javobdagi «Akam» gapida kesim tushirilgan, u matndan tiklanadi — to'liqsiz gap."),
 mc("Qaysi gapda tinish belgilari to'g'ri qo'yilgan?",
    ["«Ertaga kelaman», — dedi u.", "«Ertaga kelaman» — dedi u.", "«Ertaga kelaman». — dedi u.", "Ertaga kelaman — dedi u."],
    "Ko'chirma gap muallif gapidan oldin kelsa, qo'shtirnoqdan keyin vergul va tire qo'yiladi."),
 mc("Hikoya qaysi adabiy turga mansub?",
    ["epik tur", "lirik tur", "dramatik tur", "lirik-epik tur"],
    "Hikoya, qissa, roman — epik tur janrlari."),
 mc("Aruz vazni qaysi tamoyilga asoslanadi?",
    ["Cho'ziq va qisqa hijolarning muayyan tartibda almashinuviga", "Bo'g'inlar sonining tengligiga", "Faqat qofiya va radifga", "Urg'uli bo'g'inlar soniga"],
    "Bo'g'inlar soniga asoslangan vazn — barmoq."),
 mc("«Sinchalak» qissasining muallifi kim?",
    ["Abdulla Qahhor", "Abdulla Qodiriy", "Cho'lpon", "Said Ahmad"],
    "«Sinchalak» — Abdulla Qahhor qissasi."),
 mc("Qaysi asar dramatik turga mansub?",
    ["«Mirzo Ulug'bek» (Maqsud Shayxzoda)", "«O'tkan kunlar» (Abdulla Qodiriy)", "«Shum bola» (G'afur G'ulom)", "«Qutadg'u bilig» (Yusuf Xos Hojib)"],
    "«Mirzo Ulug'bek» — tarixiy tragediya."),
 mc("Ogahiy haqidagi qaysi ma'lumot to'g'ri?",
    ["Xorazmlik shoir, tarixchi va tarjimon; devoni «Ta'viz ul-oshiqin» deb ataladi", "Qo'qonlik shoira; devoni «Ta'viz ul-oshiqin» deb ataladi", "Xorazmlik shoir; «Boburnoma» muallifi", "Samarqandlik jadid; «Padarkush» dramasi muallifi"],
    "Muhammad Rizo Ogahiy (XIX asr) — Xiva shoiri, tarixchi va tarjimon. «Padarkush» — Behbudiy asari."),
 mc("Matnga ko'ra, yorug'lik ifloslanishi nima?",
    ["Tungi osmonni yoritib yuboradigan ortiqcha sun'iy yorug'lik", "Havodagi chang va tutun", "Quyosh nurining kuchayishi", "Yulduzlar sonining kamayishi"],
    "Birinchi xatboshida ta'rif berilgan.", p="p1"),
 mc("Shahar ustidagi «gumbaz» nima sababdan hosil bo'ladi?",
    ["Osmonga yo'nalgan nurni havodagi chang va namlik zarralari sochib yuborishidan", "Bulutlar shahar ustida to'planishidan", "Somon yo'li nuri qaytishidan", "Binolar quyoshni to'sib qo'yishidan"],
    "Ikkinchi xatboshi.", p="p1"),
 mc("Qirg'oqdagi yorqin chiroqlar toshbaqa bolalariga qanday ta'sir qiladi?",
    ["Ularni dengiz o'rniga quruqlik tomonga boshlaydi", "Ularning tuxumdan chiqishini tezlashtiradi", "Ularni dengizga tezroq yetkazadi", "Ularga hech qanday ta'sir qilmaydi"],
    "Uchinchi xatboshi.", p="p1"),
 mc("Matnga ko'ra, tungi kuchli yorug'lik inson organizmiga qanday ta'sir qiladi?",
    ["Melatonin ishlab chiqarilishini sekinlashtirib, uyquni buzadi", "Ko'rish qobiliyatini darhol yo'qotadi", "Melatonin miqdorini oshiradi", "Uyquni chuqurlashtiradi"],
    "To'rtinchi xatboshi.", p="p1"),
 mc("Muallif muammo yechimi haqida qanday fikrda?",
    ["Yechim oddiy: chiroqlarni to'g'ri yo'naltirish, ortiqchasini o'chirish va iliq rangli lampalarni tanlash", "Shaharlarda chiroqlarni butunlay taqiqlash zarur", "Muammoni hal qilib bo'lmaydi", "Bu muammo bilan faqat astronomlar shug'ullanishi kerak"],
    "Oxirgi xatboshi: «muammoni hal qilish unchalik qiyin emas».", p="p1"),
 mc("O'smir Salima opaning oldiga nima uchun keldi?",
    ["Ukasi og'ir kasal bo'lib qolgani uchun", "Onasi kasal bo'lgani uchun", "Yo'lda adashib qolgani uchun", "Dori sotib olish uchun"],
    "«Ukam isitmadan yonib ketyapti».", p="p2"),
 mc("«Shamol yuzga igna kabi sanchilar» gapida qaysi tasviriy vosita qo'llangan?",
    ["o'xshatish (tashbeh)", "jonlantirish (tashxis)", "kinoya", "takror"],
    "«Kabi» vositasi bilan shamol ignaga o'xshatilgan.", p="p2"),
 mc("Salima opaning bir zum ikkilanib, so'ng indamay sumkasini olishi uning qaysi fazilatini ko'rsatadi?",
    ["Qiyinchilikdan qo'rqmay, burchini bajaruvchi fidoyiligini", "Ehtiyotsizligi va shoshqaloqligini", "O'smirga ishonmaganini", "Pul ishlashga intilishini"],
    "U xavfni anglagan, ammo burchini tanlagan.", p="p2"),
 mc("Salima opa nima uchun tugundan faqat bir dona yong'oqni oldi?",
    ["Oilaning og'ir ahvolini tushunib, ularni ranjitmaslik va bolaga kuch qoldirish uchun", "Yong'oqni yaxshi ko'rgani uchun", "Tuxumlar buzilgan bo'lgani uchun", "Otaning sovg'asini mensimagani uchun"],
    "«Bolaga kuch kerak» — u sovg'ani rad etmay, oilani ranjitmagan.", p="p2"),
 mc("Hikoyaning g'oyasi qaysi javobda to'g'ri berilgan?",
    ["Kasbiy burch va mehr qiyinchilikdan ustun; eng katta mukofot — boshqaning hayotini saqlab qolish", "Qishda tog'li qishloqlarga borish xavfli", "Vrachlar faqat kasalxonada ishlashi kerak", "Kambag'al oilalar shifokorga haq to'lamasligi kerak"],
    "«Men uchun eng katta haq — uning ko'zini ochgani».", p="p2"),
 mc("G'azalning radifini aniqlang.",
    ["istar", "visol", "jamol", "ko'ngil"],
    "Har bayt oxirida takrorlanadigan «istar» — radif; jamol, visol, maqol, zilol… — qofiya.", p="p3"),
 mc("Ikkinchi baytda o'zaro aloqador so'zlarni (gul, bulbul, chaman, lola, sabo) birga qo'llashga asoslangan san'at qaysi?",
    ["tanosub", "tazod", "ruju'", "tajohuli orif"],
    "Bir sohaga oid, ma'nodosh yoki aloqador so'zlarni birga keltirish — tanosub.", p="p3"),
 mc("Uchinchi baytda qaysi rivoyatga ishora qilingan va bu qanday san'at?",
    ["Xizr va obi hayot rivoyatiga — talmeh", "Iskandar va uning oynasiga — talmeh", "Farhod va Shiringa — talmeh", "Xizrga — tashxis"],
    "Xizr — obi hayot (tiriklik suvi) bilan bog'liq siymo.", p="p3"),
 mc("To'rtinchi baytda qaysi san'at yetakchi?",
    ["mubolag'a", "ruju'", "irsoli masal", "tazod"],
    "Qadamidan gul unishi, nafasidan bog' yashnashi — haddan oshirib tasvirlash.", p="p3"),
 mc("Maqta'ning mazmuni qaysi javobda to'g'ri izohlangan?",
    ["Ishq ahli sabr bilan maqsadga yetadi, komillikka intilish esa hech qachon to'xtamaydi", "Sabr qilgan oshiq yoridan voz kechadi", "Komillikka yetgan inson boshqa hech narsa istamaydi", "Shoir yoridan visol emas, faqat xayol istaydi"],
    "«Sabr birla yetar maqsadga… kamolga yetmagan ko'ngil hamisha bir kamol istar».", p="p3"),
 match("Atamalarni misollari bilan moslashtiring.",
    ["sinonim", "antonim", "omonim", "paronim"],
    ["ulkan — bahaybat", "issiq — sovuq", "yoz (fasl) — yoz (fe'l)", "asr — asir"], ["qozi, amir", "smartfon, bloger"],
    "Ortiqcha javoblar: istorizm va neologizm misollari."),
 match("Asarlarni qahramonlari bilan moslashtiring.",
    ["«O'tkan kunlar»", "«Kecha va kunduz»", "«Shum bola»", "«Sarob»"],
    ["Otabek", "Zebi", "Qoravoy", "Saidiy"], ["Anvar", "Yo'lchi"],
    "Anvar — «Mehrobdan chayon», Yo'lchi — «Qutlug' qon» qahramoni."),
 match("Qo'shma gaplarni ergash gap turlari bilan moslashtiring.",
    ["Kim mehnat qilsa, u rohat ko'radi.", "Biz uyda qoldik, chunki havo sovuq edi.", "Agar vaqting bo'lsa, menga yordam ber.", "Shuni bilingki, vaqt hech kimni kutmaydi."],
    ["ega ergash gap", "sabab ergash gap", "shart ergash gap", "to'ldiruvchi ergash gap"], ["payt ergash gap", "o'rin ergash gap"],
    "Kim? — ega; nima uchun? — sabab; qanday shartda? — shart; nimani? — to'ldiruvchi."),
 op("Gapni tahlil qiling.", "Gapda tire nima uchun qo'yilgan?", "Ega (odam) va kesim (ko'rki) ot bilan ifodalangan, bog'lama yo'q.",
    "Gapdagi aniqlovchini toping.", "yaxshi", ctx="Yaxshi odam — elning ko'rki.", accb=["yaxshi"]),
 op("Gapni tahlil qiling.", "Gapdagi vositali to'ldiruvchini toping.", "o'qituvchimizdan",
    "Vositasiz to'ldiruvchini toping.", "kitob", ctx="Biz o'qituvchimizdan kitob so'radik.", acca=["o'qituvchimizdan"], accb=["kitob"]),
 op("So'zni tahlil qiling.", "So'zni tarkibiga ko'ra ajrating.", "sinf-dosh-lar-imiz-ning",
    "So'zdagi kelishik qo'shimchasini va kelishik nomini ayting.", "-ning, qaratqich kelishigi", ctx="sinfdoshlarimizning",
    acca=["sinf-dosh-lar-imiz-ning", "sinf+dosh+lar+imiz+ning"], accb=["-ning qaratqich", "ning, qaratqich kelishigi", "-ning, qaratqich kelishigi", "qaratqich kelishigi -ning"]),
 op("Gapni tahlil qiling.", "«Qo'l siltamoq» iborasining ma'nosini izohlang.", "voz kechmoq, e'tibor bermay qo'ymoq",
    "Gapdagi ravishdoshni toping.", "siltab", ctx="U qo'l siltab ketib qoldi.", accb=["siltab"]),
 op("Ruboiyni tahlil qiling.", "Ruboiyning asosiy g'oyasini izohlang.",
    "Har kim qilgan ishiga yarasha javob oladi: vafoga vafo, jafoga jafo, yomonlikka jazo; yaxshi odam yomonlik ko'rmaydi.",
    "Ruboiyning qofiyalanish tartibi va radifini aniqlang.", "a-a-b-a; radif — «topqusidir»",
    ctx="Har kimki vafo qilsa, vafo topqusidir,\nHar kimki jafo qilsa, jafo topqusidir,\nYaxshi kishi ko'rmagay yomonliq hargiz,\nHar kimki yomon bo'lsa, jazo topqusidir.\n\n(Alisher Navoiy)"),
 op("Gapni tahlil qiling.", "Gapni tinish belgilari bilan to'g'ri yozing.", "Bobom aytardi: «Yerni boqsang, yer ham seni boqadi».",
    "Ko'chirma gap ichidagi qo'shma gapning turini aniqlang.", "shart ergash gapli qo'shma gap",
    ctx="Bobom aytardi Yerni boqsang yer ham seni boqadi", accb=["shart ergash gapli qo'shma gap", "shart ergash gapli", "ergash gapli qo'shma gap"]),
 op("Qo'shma gapni tahlil qiling.", "Sodda gaplarning grammatik asoslarini ko'rsating.", "kuz keldi; bog'lar sarg'aydi",
    "Gapni «va» bog'lovchisi yordamida bog'langan qo'shma gapga aylantiring.", "Kuz keldi va bog'lar sarg'aydi.", ctx="Kuz keldi, bog'lar sarg'aydi.",
    accb=["kuz keldi va bog'lar sarg'aydi"]),
 op("Gapni tahlil qiling.", "Gapda qaysi badiiy tasviriy vosita qo'llangan?", "tashbeh: til ko'zguga o'xshatilgan",
    "Gap mazmunini izohlang.", "Til orqali xalqning madaniyati, ruhi va tarixi ko'rinadi.", ctx="Til — millatning ko'zgusi.", acca=["tashbeh", "o'xshatish"]),
 op("Alisher Navoiy ijodiga oid savollarga javob bering.", "Navoiy turkiy tilning forsiy tildan qolishmasligini qaysi asarida isbotlagan?", "«Muhokamat ul-lug'atayn»",
    "Bu asar qachon yozilgan?", "1499-yilda", acca=["muhokamat ul-lug'atayn", "muhokamatul lug'atayn", "muhokamat ul lug'atayn", "muhokamatul-lug'atayn"],
    accb=["1499", "1499-yil", "1499-yilda"]),
 essay("Ba'zilar shaharda yashash ta'lim, ish va madaniy hayot imkoniyatlari ko'pligi sababli afzal, deydi. Boshqalar esa qishloq hayoti sokin, sog'lom va tabiatga yaqin, deb hisoblaydi.\n\nSizningcha, qayerda yashash afzalroq: shahardami yoki qishloqdami? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(5, "Yo'qolayotgan tun", P, Q)
