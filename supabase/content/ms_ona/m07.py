from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Tuz — oq oltin", """
Bugun tuz har bir oshxonada arzon va oddiy masalliq. Ammo tarixda u shunchalik qadrli bo'lganki, uni "oq oltin" deb atashgan. Muzlatgich bo'lmagan zamonlarda go'sht, baliq va sabzavotni uzoq saqlashning eng ishonchli usuli ularni tuzlash edi. Shu sababli tuz konlari atrofida shaharlar paydo bo'lgan, tuz tashiladigan yo'llar esa savdo karvonlarining muhim yo'nalishlariga aylangan.

Tuzning organizm uchun ahamiyati ham katta. Uning tarkibidagi natriy nerv tolalari orqali signal uzatilishida va suv almashinuvida ishtirok etadi. Ammo me'yor muhim: tuzni ortiqcha iste'mol qilish qon bosimining oshishiga sabab bo'lishi mumkin. Jahon sog'liqni saqlash tashkiloti kattalarga kuniga taxminan bir choy qoshiqdan oshmaydigan miqdorni tavsiya qiladi.

Qizig'i shundaki, tuzning katta qismini biz idishdagi tuzdondan emas, tayyor mahsulotlardan olamiz. Non, kolbasa, chips, konserva va tayyor souslarda tuz ko'p bo'ladi, lekin ta'mda bu har doim sezilmaydi. Shuning uchun mutaxassislar mahsulot yorlig'ini o'qishni odat qilishni maslahat berishadi.

Ta'm sezish ham o'rganishga bog'liq. Tuzni asta-sekin kamaytirgan odam bir necha haftadan keyin avvalgi taomlarni haddan tashqari sho'r deb his qila boshlaydi. Demak, sog'lom odat kuchli iroda emas, balki kichik va izchil qadamlar natijasidir.
"""),
 "p2": passage("badiiy", "Velosiped", """
Rustam o'n yoshga to'lgan kuni otasi unga velosiped sovg'a qilmadi. Buning o'rniga uni ustaxonaga olib borib, chang bosgan eski ramani ko'rsatdi.

— Mana, — dedi otasi. — G'ildiragi, zanjiri, o'rindig'i — hammasini o'zing topasan. Yoz oxirigacha yig'sang, seniki.

Rustam avvaliga xafa bo'ldi. Do'sti Bekzodga yangi, yaltiroq velosiped olib berishgan edi. Bekzod har kuni ko'cha bo'ylab qo'ng'iroqchasini jiringlatib o'tar, Rustam esa ustaxonada qo'li moy bo'lib o'tirardi.

Yoz o'rtalarida Bekzodning velosipedi buzildi. Zanjiri tushib, g'ildiragi qiyshayib qoldi. U ota-onasi ishdan qaytishini kutib, uch kun hovlida zerikib o'tirdi. To'rtinchi kuni Rustam uning darvozasini taqillatdi. Qo'lida kalitlar bor edi.

— Zanjirni men qo'ya olaman, — dedi u biroz uyalib. — Bunisini o'zimnikida o'rgandim.

Yarim soatdan keyin velosiped yana yurib ketdi. Bekzod uni minib, ko'cha boshigacha borib qaytdi-da, birdan to'xtadi.

— Seniki qachon bitadi? — deb so'radi u.

— Faqat g'ildiragi qoldi, — dedi Rustam.

Avgust oxirida ko'chada ikki velosiped yonma-yon yurardi. Birining bo'yog'i ko'chgan, o'rindig'i boshqa velosipeddan olingan edi. Lekin uning egasi har bir murvatini qaysi kuni, qanday qilib burab qo'yganini eslardi.
"""),
 "p3": passage("gazal", "G'azal", """
Ilm izla, ey ko'ngil, umring kechar bir dam bilan,
Har kun o'tgan qaytmagay, yig'lab tursang g'am bilan.

Qalb dalasin shudgor et, ilm urug'in sep anga,
Hosil ol, bo'lgay oning bargi doim nam bilan.

Johil ersa boy ham, qadri yo'qdir mahfilda,
Olim ersa yolchi ham, tengdir ul olam bilan.

Kitobni do'st tut, unda topgaysan hamdardni,
Har varaqi so'zlashur jon bilan, olam bilan.

Kamol, bu so'zni yodlag'il, tilingdin qo'yma hech:
Ilm-u odob birla kishi topgay kamolin dam bilan.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Kamol)."),
}

Q = [
 mc("Imloviy jihatdan to'g'ri yozilgan so'zlar qatorini aniqlang.",
    ["tog'ga, qishloqqa, yo'lakka, bog'ga", "toqqa, qishloqga, yo'lakga, boqqa", "tog'ga, qishloqga, yo'lakka, bog'ga", "tog'qa, qishloqqa, yo'lakga, bog'ga"],
    "-ga qo'shimchasi k, q bilan tugagan so'zlarda -ka, -qa bo'ladi (yo'lakka, qishloqqa); g' bilan tugaganda -ga yoziladi (tog'ga, bog'ga)."),
 mc("Qaysi qatordagi juft va takroriy so'zlar to'g'ri yozilgan?",
    ["asta-sekin, oldi-berdi, katta-katta", "asta sekin, oldi-berdi, katta-katta", "asta-sekin, oldiberdi, katta katta", "astasekin, oldi berdi, katta-katta"],
    "Juft va takroriy so'zlar chiziqcha bilan yoziladi."),
 mc("Qaysi gapda «yumshoq» so'zi ko'chma ma'noda qo'llangan?",
    ["U yumshoq ovozda gapirib, bolani tinchlantirdi.", "Yumshoq yostiqda tez uxlab qoldim.", "Bu non hali ham yumshoq.", "Mushukning juni yumshoq ekan."],
    "Ovozning yumshoqligi — mayinlik, muloyimlik: ko'chma ma'no."),
 mc("Qaysi qatorda faqat zid ma'noli (antonim) juftliklar berilgan?",
    ["issiq — sovuq, kirmoq — chiqmoq, keng — tor", "issiq — iliq, kirmoq — chiqmoq, keng — tor", "issiq — sovuq, katta — ulkan, keng — tor", "issiq — sovuq, kirmoq — chiqmoq, keng — kenglik"],
    "Iliq — issiqqa yaqin, ulkan — kattaning sinonimi, kenglik — boshqa turkum."),
 mc("Publitsistik uslubga xos xususiyatni aniqlang.",
    ["ommaga murojaat, ta'sirchanlik va dolzarb mavzu", "faqat atamalardan foydalanish", "qat'iy qolip va rasmiy iboralar", "erkin, norasmiy suhbat ohangi"],
    "Publitsistik uslub ommaviy axborot vositalarida, nutqlarda qo'llanadi, ta'sir qilishga qaratilgan."),
 mc("Qaysi gapda so'z tartibi buzilgani sababli ma'no noaniq?",
    ["Mehmonlar uchun pishirilgan katta tovoqda palov olib kelindi.", "Mehmonlar uchun pishirilgan palov katta tovoqda olib kelindi.", "Palov katta tovoqda mehmonlarga tortildi.", "Oshpaz mehmonlar uchun palov pishirdi."],
    "Birinchi gapda «pishirilgan» so'zi tovoqqa tegishlidek bo'lib qolgan."),
 mc("Qaysi so'z harakat nomi?",
    ["o'qish", "o'qigan", "o'qib", "o'quvchi"],
    "-sh qo'shimchasi harakat nomini hosil qiladi. O'quvchi — -uvchi qo'shimchali sifatdosh/ot."),
 mc("Birgalik nisbatidagi fe'lni toping.",
    ["yozishdi", "yozildi", "yozdirdi", "yozindi"],
    "-sh qo'shimchasi birgalik nisbatini bildiradi."),
 mc("Qaysi so'z tushum kelishigida?",
    ["kitobni", "kitobning", "kitobda", "kitobga"],
    "Tushum kelishigi -ni qo'shimchasi bilan shakllanadi."),
 mc("«Ukam har kuni ertalab sport bilan shug'ullanadi» gapidagi «sport bilan» birikmasi qaysi gap bo'lagi?",
    ["vositali to'ldiruvchi", "aniqlovchi", "payt holi", "ega"],
    "«Nima bilan?» so'rog'iga javob bo'ladi — vositali to'ldiruvchi."),
 mc("Payt ergash gapli qo'shma gapni aniqlang.",
    ["Qo'ng'iroq chalinganda, o'quvchilar sinfga kirishdi.", "Qo'ng'iroq chalindi, o'quvchilar sinfga kirishdi.", "Kim o'qisa, o'sha biladi.", "O'quvchilar sinfga kirishdi, chunki qo'ng'iroq chalingan edi."],
    "«Qachon?» so'rog'iga javob bo'luvchi ergash gap: «Qo'ng'iroq chalinganda». Oxirgisi — sabab ergash gap."),
 mc("Ko'chirma gapli qo'shma gapning to'g'ri yozilgan variantini toping.",
    ["«Ertaga ertaroq kel», — dedi ustoz.", "«Ertaga ertaroq kel» — dedi ustoz.", "«Ertaga ertaroq kel», dedi — ustoz.", "Ertaga ertaroq kel, — dedi ustoz»."],
    "Ko'chirma gapdan keyin muallif gapi kelsa, qo'shtirnoqdan keyin vergul va tire qo'yiladi."),
 mc("«Qutlug' qon» romanining muallifi kim?",
    ["Oybek", "Abdulla Qodiriy", "Cho'lpon", "G'afur G'ulom"],
    "«Qutlug' qon» — Oybek romani."),
 mc("Har bir bayti o'zaro qofiyalanadigan (aa, bb, vv...) yirik she'riy shakl qaysi?",
    ["masnaviy", "g'azal", "ruboiy", "tuyuq"],
    "Dostonlar odatda masnaviy shaklida yoziladi."),
 mc("XI asrda yaratilgan «Qutadg'u bilig» asarining muallifi kim?",
    ["Yusuf Xos Hojib", "Mahmud Koshg'ariy", "Ahmad Yugnakiy", "Ahmad Yassaviy"],
    "«Devonu lug'otit turk» — Koshg'ariy, «Hibat ul-haqoyiq» — Yugnakiy, «Devoni hikmat» — Yassaviy."),
 mc("Mashhur tarixiy voqea, afsona yoki asarga ishora qilishga asoslangan san'at qaysi?",
    ["talmeh", "tashbeh", "iyhom", "tajnis"],
    "Talmeh — ishora san'ati."),
 mc("Qaysi qatordagi asarlarning barchasi Alisher Navoiy qalamiga mansub?",
    ["«Mahbub ul-qulub», «Muhokamat ul-lug'atayn», «Majolis un-nafois»", "«Mahbub ul-qulub», «Boburnoma», «Majolis un-nafois»", "«Shajarai turk», «Muhokamat ul-lug'atayn», «Xamsa»", "«Qutadg'u bilig», «Lison ut-tayr», «Xamsa»"],
    "«Boburnoma» — Bobur, «Shajarai turk» — Abulg'oziy, «Qutadg'u bilig» — Yusuf Xos Hojib."),
 mc("Matnga ko'ra, nima uchun tuz «oq oltin» deb atalgan?",
    ["muzlatgich bo'lmagan davrda oziq-ovqatni saqlashning ishonchli vositasi bo'lgani uchun", "oltin bilan birga qazib olingani uchun", "faqat shohlar iste'mol qilgani uchun", "oq rangli qimmatbaho tosh bo'lgani uchun"],
    "Birinchi xatboshi.", p="p1"),
 mc("Tuz konlari va tuz yo'llari haqida matnda nima deyilgan?",
    ["konlar atrofida shaharlar paydo bo'lgan, tuz yo'llari muhim savdo yo'nalishlariga aylangan", "tuz yo'llari keyinchalik yopilgan", "tuz faqat dengiz bo'yida qazib olingan", "tuz konlari shaharlardan uzoqda bo'lgan"],
    "Birinchi xatboshi.", p="p1"),
 mc("Matnga ko'ra, tuzning katta qismini qayerdan olamiz?",
    ["tayyor mahsulotlardan", "tuzdondagi tuzdan", "mevalardan", "ichimlik suvidan"],
    "Uchinchi xatboshi.", p="p1"),
 mc("To'rtinchi xatboshidagi fikrni to'g'ri ifodalagan javobni toping.",
    ["tuzni asta kamaytirgan odamning ta'm sezishi moslashadi", "tuzni birdan to'xtatish kerak", "ta'm sezish tug'ma va o'zgarmaydi", "sho'r taomlar sog'liq uchun foydali"],
    "«Ta'm sezish ham o'rganishga bog'liq».", p="p1"),
 mc("Matnning xulosasini toping.",
    ["sog'lom odat kichik va izchil qadamlar natijasida shakllanadi", "tuzsiz yashash mumkin emas", "mahsulot yorlig'ini o'qish shart emas", "tuzning tarixi uning foydasidan muhimroq"],
    "So'nggi gap.", p="p1"),
 mc("Otasi Rustamga velosiped o'rniga nima berdi?",
    ["eski ramani va uni o'zi yig'ish shartini", "pul", "yangi velosiped", "qo'ng'iroqcha"],
    "Hikoya boshida.", p="p2"),
 mc("Rustam nima uchun avvaliga xafa bo'ldi?",
    ["do'stiga yangi velosiped olib berishgan, o'zi esa ustaxonada ishlashi kerak edi", "otasi unga umuman sovg'a bermagan edi", "ramasi sinib qolgan edi", "Bekzod u bilan do'stlashishni istamadi"],
    "Uchinchi xatboshi.", p="p2"),
 mc("Rustam Bekzodga qanday yordam berdi va buni qayerda o'rgangan edi?",
    ["zanjirni qo'yib berdi; o'z velosipedini yig'ayotganda o'rgangan", "yangi velosiped sotib olib berdi", "ota-onasini chaqirib keldi", "velosipedni ustaxonaga olib bordi"],
    "«Bunisini o'zimnikida o'rgandim».", p="p2"),
 mc("Oxirgi xatboshida velosiped egasining «har bir murvatni eslashi» nimani anglatadi?",
    ["o'z mehnati bilan qilingan narsaning qadri va unga bog'liq xotiralar", "velosipedning sifati pastligini", "uning eslash qobiliyati yaxshiligini", "velosiped yana buzilishini"],
    "Mehnat bilan erishilgan narsa qadrli.", p="p2"),
 mc("Hikoyaning g'oyasini aniqlang.",
    ["O'z qo'li bilan mehnat qilib erishgan narsa insonga mahorat va qadr beradi", "Do'stlar o'zaro raqobat qilmasligi kerak", "Eski buyumlar yangisidan yaxshiroq", "Yozda bolalar ko'proq dam olishi kerak"],
    "Rustam mehnat orqali ham mahorat, ham qadrli buyumga ega bo'ldi.", p="p2"),
 mc("G'azalning qofiyadosh so'zlarini aniqlang.",
    ["dam, g'am, nam, olam", "bilan, ey, kechar, kun", "ilm, kitob, odob, kamol", "johil, olim, yolchi, boy"],
    "Radif «bilan» oldidan kelgan dam, g'am, nam, olam — qofiya.", p="p3"),
 mc("Ikkinchi baytda qalb nimaga, ilm nimaga o'xshatilgan?",
    ["qalb — dalaga, ilm — urug'ga", "qalb — daryoga, ilm — kemaga", "qalb — bog'ga, ilm — gulga", "qalb — kitobga, ilm — varaqqa"],
    "«Qalb dalasin shudgor et, ilm urug'in sep anga».", p="p3"),
 mc("Uchinchi baytda qaysi san'at yetakchi?",
    ["tazod: johil va olim, boy va yolchi qarshilantirilgan", "talmeh", "tashxis", "husni ta'lil"],
    "Zid tushunchalar qarama-qarshi qo'yilgan.", p="p3"),
 mc("To'rtinchi baytda kitob varaqlari «so'zlashishi» qaysi san'atga misol?",
    ["tashxis (jonlantirish)", "mubolag'a", "tazod", "tajnis"],
    "Jonsiz narsa — varaq so'zlashadi.", p="p3"),
 mc("Maqta'dagi «Kamol» so'zida qanday san'at bor?",
    ["iyhom: taxallus va «komillik, yetuklik» ma'nosi birga anglashiladi", "tazod: ikki zid ma'no", "tashbeh: o'xshatish", "talmeh: tarixiy shaxsga ishora"],
    "Taxallus va «kamolin» so'zi ikki ma'noni uyg'otadi.", p="p3"),
 match("Asarlarni janrlari bilan moslashtiring.",
    ["«O'tkan kunlar»", "«Padarkush»", "«Farhod va Shirin»", "«O'g'ri»"],
    ["roman", "drama", "doston", "hikoya"], ["ruboiy", "qissa"], ""),
 match("Fe'l mayllarini misollar bilan moslashtiring.",
    ["buyruq-istak mayli", "shart mayli", "maqsad mayli", "xabar mayli"],
    ["o'qing", "o'qisa", "o'qimoqchi", "o'qidi"], ["o'qish", "o'qigan"], "O'qish — harakat nomi, o'qigan — sifatdosh."),
 match("Atamalarni ta'riflari bilan moslashtiring.",
    ["taxallus", "aruz", "barmoq vazni", "sarbast"],
    ["shoirning adabiy nomi", "hijolarning cho'ziq-qisqaligiga asoslangan vazn", "bo'g'inlar soniga asoslangan vazn", "qat'iy vazn va qofiyaga bo'ysunmaydigan erkin she'r"],
    ["g'azalning birinchi bayti", "to'rt misrali she'r"], ""),
 op("Gapni tahlil qiling.", "Gapdagi uyushiq bo'laklarni toping.", "olma, o'rik, shaftoli",
    "Uyushiq bo'laklar qaysi gap bo'lagi vazifasida?", "vositasiz to'ldiruvchi", ctx="Bog'imizda olma, o'rik, shaftoli ekdik.",
    acca=["olma, o'rik, shaftoli"], accb=["to'ldiruvchi", "vositasiz to'ldiruvchi"]),
 op("Gapni tahlil qiling.", "Gap qo'shma gapning qaysi turiga kiradi?", "bog'langan qo'shma gap",
    "Qismlarni bog'lagan vositani yozing.", "«lekin» zidlov bog'lovchisi", ctx="Havo bulut edi, lekin yomg'ir yog'madi.",
    acca=["bog'langan", "bog'langan qo'shma gap"], accb=["lekin"]),
 op("So'zni tarkibiga ko'ra tahlil qiling.", "So'zni morfemalarga ajrating.", "bil-im-don-lik",
    "So'zdagi so'z yasovchi qo'shimchalarni yozing.", "-im, -don, -lik", ctx="bilimdonlik", acca=["bil-im-don-lik", "bil+im+don+lik"]),
 op("Iborani izohlang.", "Iboraning ma'nosini yozing.", "juda qattiq qo'rqdi",
    "Shu ma'noga yaqin boshqa ibora yozing.", "yuragi orqasiga tortib ketdi; tili tanglayiga yopishdi", ctx="Kutilmagan ovozdan uning «yuragi tars yorildi»."),
 op("To'rtlikni tahlil qiling.", "To'rtlikda qanday holat tasvirlangan?", "kuz kelishi bilan bog'dagi so'lish va shu bilan uyg'ongan ma'yus kayfiyat",
    "To'rtlikdagi jonlantirish (tashxis) misolini yozing.", "«Daraxtlar barg to'kib, ohista yig'lar» — daraxtlar yig'lashi",
    ctx="Kuz keldi, bog'larni bosdi sarg'ishlik,\nDaraxtlar barg to'kib, ohista yig'lar.\nShamol ham ko'chada adashgan kabi\nHar eshik oldida to'xtab, so'roqlar.\n\n(mashq uchun yozilgan to'rtlik)"),
 op("Maqolni tahlil qiling.", "Maqolning mazmunini izohlang.", "Birlashgan, hamjihat odamlar maqsadiga yetadi, ahil bo'lmaganlar tarqab ketadi.",
    "Maqoldagi badiiy san'atni aniqlang.", "tazod (birlashgan — birlashmagan) va qofiya (o'zar — to'zar)",
    ctx="Birlashgan o'zar, birlashmagan to'zar."),
 op("Gapni tinish belgilari bilan to'g'ri yozing.", "Gapni tinish belgilari bilan ko'chiring.", "Toshkent — O'zbekistonning poytaxti.",
    "Tire qo'yilishining sababini izohlang.", "ega va kesim ot bilan ifodalangan, bog'lama yo'q", ctx="Toshkent O'zbekistonning poytaxti"),
 op("So'zlarni tahlil qiling.", "So'zlar qanday munosabatda?", "omonimlar",
    "Har birining ma'nosini qisqa yozing.", "yoz — yil fasli; yoz — yozmoq fe'li (qog'ozga yozish)", ctx="yoz (fasl) — yoz (fe'l: xat yoz)",
    acca=["omonim", "omonimlar"]),
 op("Adabiyot tarixiga oid savollarga javob bering.", "«Devonu lug'otit turk» asarining muallifini yozing.", "Mahmud Koshg'ariy",
    "Bu asar qaysi asrda yaratilgan?", "XI asrda", acca=["mahmud koshg'ariy", "koshg'ariy"], accb=["xi", "xi asr", "11", "11-asr", "xi asrda"]),
 essay("Ba'zilar o'quvchilarga uyga vazifa berishni butunlay bekor qilish kerak, chunki bolalar charchaydi va oilasi bilan vaqt o'tkazolmaydi, deb hisoblaydi. Boshqalar esa uyga vazifa bilimni mustahkamlash va mustaqil ishlashga o'rgatish uchun zarur, deydi.\n\nSizningcha, uyga vazifa kerakmi? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(7, "Tuz — oq oltin", P, Q)
