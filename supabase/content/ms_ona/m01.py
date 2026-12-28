from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Uyqu — xotiraning ustaxonasi", """
Uzoq vaqt uyqu miyaning dam olish holati, ya'ni deyarli ishlamaydigan payti deb hisoblangan. Bugungi tadqiqotlar esa buning aksini ko'rsatmoqda: uxlayotgan miya kunduzgi taassurotlarni saralaydi, keraklisini mustahkamlaydi, keraksizini esa go'yo "o'chirib" tashlaydi. Olimlar bu jarayonni xotira konsolidatsiyasi, ya'ni xotiraning mustahkamlanishi deb atashadi.

Uyqu bir xil kechmaydi. Tun davomida chuqur uyqu bosqichi va tez ko'z harakatlari bilan kechadigan bosqich bir necha marta almashinadi. Chuqur uyquda kun davomida o'rganilgan faktlar, so'zlar, sanalar — bir so'z bilan aytganda, bilim mustahkamlanadi. Tez ko'z harakatlari bosqichida esa ko'proq ko'nikmalar, masalan, cholg'u chalish yoki yangi harakatni bajarish bilan bog'liq xotira ishlanadi. Tush ko'rish ham asosan shu bosqichga to'g'ri keladi.

Tajribalardan birida ikki guruh talabaga bir xil so'zlar ro'yxati yodlatilgan. Birinchi guruh shundan so'ng tunni uyqusiz o'tkazgan, ikkinchi guruh esa odatdagidek uxlagan. Ertasi kuni ikkinchi guruh so'zlarning ancha ko'p qismini eslab qolgani ma'lum bo'lgan. Eng qizig'i, keyingi kunlarda uyqusiz guruh qancha uxlamasin, yo'qotilgan farq to'liq tiklanmagan.

Mutaxassislar o'smirlarga sutkasiga sakkiz-o'n soat uxlashni tavsiya etadi. Imtihon oldidan tunni kitob ustida o'tkazish odati shuning uchun ham kutilgan natijani bermaydi: uyquga vaqt qolmasa, o'qilgan narsa xotirada uzoq saqlanmaydi. Demak, yaxshi uyqu o'qishning raqibi emas, balki uning ajralmas qismidir.
"""),
 "p2": passage("badiiy", "Eski soat", """
Bobomning soati har doim besh daqiqa oldinda yurardi. Uyda hamma buni bilar, shuning uchun hech kim unga qarab vaqtni aniqlamasdi. Faqat bobomning o'zi soatni tuzatishga hech ruxsat bermas edi.

— Besh daqiqa — odamning zahirasi, — derdi u kumush qopqoqni chertib. — Kim boshqalardan besh daqiqa oldin yo'lga chiqsa, hech qachon uyalib qolmaydi.

Men u paytlar o'n ikki yoshda edim va bobomning bu gapini quruq odat deb o'ylardim. Maktabga har kuni oxirgi bo'lib yetib borardim, o'qituvchimiz Hamida opa esa har gal ko'zoynagi ustidan menga jim qarab qo'yardi. O'sha nigoh har qanday tanbehdan og'irroq edi.

Kuzning boshida bobom kasal bo'lib qoldi. Bir kuni kechqurun u meni yoniga chaqirdi va yostig'i ostidan soatni chiqarib qo'limga tutqazdi.

— Endi bu seniki, — dedi u sekin. — Faqat bir shartim bor: uni hech qachon to'g'rilama.

Ertasi tong men soatga qaradim-u, birinchi marta besh daqiqa oldin uydan chiqdim. Ko'cha boshqacha ko'rindi: terak barglari shoshilmay to'kilar, non do'konidan issiq non hidi kelardi. Sinfga kirganimda Hamida opa doskaga sana yozayotgan edi. U o'girilib, menga uzoq qarab turdi-da, birinchi marta jilmaydi.

O'shandan beri ko'p yillar o'tdi. Soat allaqachon to'xtagan, uni tuzatib berishni taklif qilgan ustalar ham bo'ldi. Lekin men rad etaman. Chunki u menga vaqtni emas, odamning o'z-o'ziga beradigan va'dasini eslatib turadi.
"""),
 "p3": passage("gazal", "G'azal", """
Yuzing oy, qoshlaring yoydek, qading sarvi xiromon erur,
Visoling ko'ngluma marham, firoqing qasdi jon erur.

Kecha-kunduz yo'lingga termulib to'kdim ko'zim yoshin,
Ki har bir qatrasi daryo kabi dashtda ravon erur.

Sabo, yetkur salomimni u gulga, ayla bir xabar:
Chamanda bulbuling hajr ichra g'amgin, bag'ri qon erur.

Agar Farhod Shirin deb tog'ni qazdi tesha birla,
Manga ham ishq yo'lida har qadam bir imtihon erur.

Ko'ngil shishasini asra, Shodiyo, toshdin jafo kelsa,
Vafo ahliga sabr-u qanoat yaxshi qalqon erur.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Shodiy)."),
}

Q = [
 # 1–2 Imlo
 mc("Imloviy jihatdan to'g'ri yozilgan so'zlar qatorini aniqlang.",
    ["taassurot, mutaassir, muassasa", "taasurot, mutaassir, muasasa", "taassurot, mutasir, muassasa", "tasurot, mutaassir, muassasa"],
    "Arab tilidan o'zlashgan taassurot, mutaassir, muassasa so'zlarida unli tovush ikki harf bilan yoziladi."),
 mc("Qaysi qatordagi so'zlarning barchasi imloviy jihatdan to'g'ri yozilgan?",
    ["qo'ziquloq, toshbaqa, ota-ona, olib keldi", "qo'zi quloq, toshbaqa, ota-ona, olib keldi", "qo'ziquloq, tosh baqa, ota ona, olibkeldi", "qo'ziquloq, toshbaqa, otaona, olib keldi"],
    "O'simlik va hayvon nomini bildiruvchi qo'shma so'zlar qo'shib yoziladi (qo'ziquloq, toshbaqa), juft so'zlar chiziqcha bilan (ota-ona), yetakchi va ko'makchi fe'l ajratib yoziladi (olib keldi)."),
 # 3–4 Lug'at boyligi
 mc("Qaysi gapda «ko'tarmoq» so'zi ko'chma ma'noda qo'llangan?",
    ["Bu xabar hammaning kayfiyatini ko'tardi.", "U og'ir yukni yelkasiga ko'tardi.", "Bola qo'lini ko'tarib javob berdi.", "Ishchilar g'ishtni ikkinchi qavatga ko'tardi."],
    "Kayfiyatni ko'tarmoq — jismoniy harakat emas, ruhiy holatning yaxshilanishi, ya'ni ko'chma ma'no."),
 mc("Qaysi qatorda faqat ma'nodosh (sinonim) so'zlar berilgan?",
    ["jasur, botir, mard, dovyurak", "jasur, qo'rqoq, mard, botir", "chiroyli, go'zal, katta, ko'rkam", "tez, chaqqon, sekin, ildam"],
    "Jasur, botir, mard, dovyurak — bir ma'noni bildiruvchi sinonimlar. Boshqa qatorlarda zid ma'noli (qo'rqoq, sekin) yoki boshqa ma'noli (katta) so'z bor."),
 # 5–6 Uslubiyat
 mc("Rasmiy-idoraviy uslubga xos gapni aniqlang.",
    ["Ushbu buyruq imzolangan kundan boshlab kuchga kiradi.", "Voy, bugun havo zo'r-ku!", "Oftob mayin nur sochib, dalalarni erkalardi.", "Ertaga kinoga boramizmi, a?"],
    "Hujjatlarga xos qolip ifodalar (ushbu buyruq, kuchga kiradi) rasmiy uslub belgisidir. Qolganlari so'zlashuv va badiiy uslubga mansub."),
 mc("Qaysi gapda ortiqcha so'z qo'llanishi bilan bog'liq uslubiy xato bor?",
    ["Majlisda bo'lajak kelgusi rejalar muhokama qilindi.", "Majlisda kelgusi yil rejalari muhokama qilindi.", "Talabalar yozgi amaliyotdan qaytishdi.", "Do'stim menga foydali maslahat berdi."],
    "«Bo'lajak» va «kelgusi» bir xil ma'noni beradi — bittasi ortiqcha (pleonazm)."),
 # 7–11 Grammatika
 mc("Qaysi gapda sifatdosh qatnashgan?",
    ["O'qigan kitobimni do'stimga berdim.", "U kitobni o'qib bo'ldi.", "Kitob o'qish foydali.", "Men har kuni kitob o'qiyman."],
    "O'qigan — -gan qo'shimchali sifatdosh, «kitob» otini aniqlaydi. O'qib — ravishdosh, o'qish — harakat nomi."),
 mc("Qaysi so'zda o'zlik nisbati qo'shimchasi bor?",
    ["yuvindi", "yozildi", "kuldirdi", "ko'rishdi"],
    "Yuv-in-di: -in o'zlik nisbati (harakat bajaruvchining o'ziga qaytadi). Yozildi — majhul, kuldirdi — orttirma, ko'rishdi — birgalik nisbati."),
 mc("Jo'nalish kelishigidagi so'zni toping.",
    ["maktabga", "maktabda", "maktabdan", "maktabning"],
    "Jo'nalish kelishigi -ga (-ka, -qa) qo'shimchasi bilan shakllanadi."),
 mc("«Bahorda dalalar yam-yashil tusga kiradi» gapidagi «bahorda» so'zi qaysi gap bo'lagi?",
    ["payt holi", "o'rin holi", "vositali to'ldiruvchi", "aniqlovchi"],
    "«Qachon?» so'rog'iga javob bo'ladi — payt holi."),
 mc("Ergash gapli qo'shma gapni aniqlang.",
    ["Kim mehnat qilsa, u murodiga yetadi.", "Quyosh botdi, osmonda yulduzlar ko'rindi.", "Men kitob o'qidim, ukam esa rasm chizdi.", "Shamol esdi va daraxtlar chayqaldi."],
    "«Kim mehnat qilsa» — bosh gapdagi «u» olmoshini izohlovchi ega ergash gap. Qolganlari bog'langan yoki bog'lovchisiz qo'shma gaplar."),
 # 12 Punktuatsiya
 mc("Qaysi gapda tinish belgilari to'g'ri qo'yilgan?",
    ["Afsuski, bugungi uchrashuv qoldirildi.", "Afsuski bugungi uchrashuv, qoldirildi.", "Toshkent, O'zbekistonning poytaxti.", "Biz bozordan: olma, nok va uzum oldik."],
    "Kirish so'z (afsuski) vergul bilan ajratiladi. Ega va kesim ot bilan ifodalanganda tire qo'yiladi; umumlashtiruvchi so'z bo'lmasa, uyushiq bo'laklar oldidan ikki nuqta qo'yilmaydi."),
 # 13–17 Adabiyot nazariyasi va tarixi
 mc("Alisher Navoiyning «Xamsa»siga kirmaydigan asarni aniqlang.",
    ["«Lison ut-tayr»", "«Farhod va Shirin»", "«Sab'ai sayyor»", "«Saddi Iskandariy»"],
    "«Xamsa»: «Hayrat ul-abror», «Farhod va Shirin», «Layli va Majnun», «Sab'ai sayyor», «Saddi Iskandariy». «Lison ut-tayr» — alohida doston."),
 mc("To'rt misradan iborat, odatda a-a-b-a tarzida qofiyalanadigan she'riy shakl qaysi?",
    ["ruboiy", "masnaviy", "muxammas", "g'azal"],
    "Ruboiy — to'rt misrali, a-a-b-a (ba'zan a-a-a-a) qofiyalanadigan janr."),
 mc("«O'tkan kunlar» romanining muallifi kim?",
    ["Abdulla Qodiriy", "Cho'lpon", "Oybek", "Abdulla Qahhor"],
    "«O'tkan kunlar» — Abdulla Qodiriyning o'zbek adabiyotidagi birinchi romani."),
 mc("Jonsiz narsalarga jonli mavjudotlarga xos xususiyat ko'chirilishiga asoslangan badiiy san'at qaysi?",
    ["tashxis (jonlantirish)", "tazod", "talmeh", "mubolag'a"],
    "Tashxis — jonsiz narsa yoki tabiat hodisasini inson kabi tasvirlash."),
 mc("Zahiriddin Muhammad Boburga tegishli asarlar qatorini aniqlang.",
    ["«Boburnoma», «Mubayyin», «Muxtasar»", "«Boburnoma», «Mahbub ul-qulub», «Mezon ul-avzon»", "«Shajarai turk», «Boburnoma», «Mubayyin»", "«Majolis un-nafois», «Mubayyin», «Muxtasar»"],
    "«Mubayyin» (fiqhga oid) va «Muxtasar» (aruz haqida) Boburniki. «Mahbub ul-qulub», «Mezon ul-avzon», «Majolis un-nafois» — Navoiyniki, «Shajarai turk» — Abulg'oziyniki."),
 # 18–22 Ilmiy-ommabop matn
 mc("Matnga ko'ra, uxlayotgan miya nima qiladi?",
    ["Kunduzgi taassurotlarni saralab, keraklisini mustahkamlaydi", "To'liq dam olib, deyarli ishlamaydi", "Faqat tush ko'rish bilan band bo'ladi", "Yangi bilimlarni mustaqil yaratadi"],
    "Birinchi xatboshida aytilgan.", p="p1"),
 mc("Matnda «konsolidatsiya» atamasi qanday ma'noda qo'llangan?",
    ["xotiraning mustahkamlanishi", "uyquning bosqichlarga bo'linishi", "tush ko'rish jarayoni", "ma'lumotning unutilishi"],
    "Matnda atamaning o'zi izohlangan: «ya'ni xotiraning mustahkamlanishi».", p="p1"),
 mc("Tez ko'z harakatlari bosqichi haqida matnda nima deyilgan?",
    ["Bu bosqichda ko'nikmalar bilan bog'liq xotira ishlanadi, tush ko'rish ham asosan shunga to'g'ri keladi", "Faktlar va sanalar asosan shu bosqichda mustahkamlanadi", "Bu bosqich tunda faqat bir marta keladi", "Bu bosqichda miya to'liq dam oladi"],
    "Ikkinchi xatboshi: faktlar chuqur uyquda, ko'nikmalar va tushlar tez ko'z harakatlari bosqichida.", p="p1"),
 mc("Tajriba natijasidan qanday xulosa chiqadi?",
    ["Yodlashdan keyingi uyqusizlik tufayli yo'qotilgan xotirani keyin uxlab to'liq tiklab bo'lmaydi", "Uyqusiz guruh keyingi kunlarda farqni to'liq qopladi", "Ikki guruhning natijasi deyarli bir xil chiqdi", "So'zlarni yodlashda uyqu ahamiyatsiz"],
    "«Keyingi kunlarda uyqusiz guruh qancha uxlamasin, yo'qotilgan farq to'liq tiklanmagan».", p="p1"),
 mc("Matnning asosiy g'oyasini to'g'ri ifodalagan javobni toping.",
    ["Sifatli uyqu bilimni mustahkamlaydi, shuning uchun u o'qishning ajralmas qismidir", "O'smirlar imtihon oldidan tunni kitob ustida o'tkazishi kerak", "Tush ko'rish xotirani zaiflashtiradi", "Uyqu bosqichlarini o'rganish hali ochiq masala"],
    "Xulosa gapi: «yaxshi uyqu o'qishning raqibi emas, balki uning ajralmas qismidir».", p="p1"),
 # 23–27 Badiiy matn
 mc("Bobomning soati haqida qaysi ma'lumot to'g'ri?",
    ["U har doim besh daqiqa oldinda yurardi", "U har doim besh daqiqa orqada qolardi", "Uni oiladagilar tez-tez tuzatib turardi", "Uning qopqog'i oltindan edi"],
    "Hikoyaning birinchi gapi; qopqoq kumush ekani ham aytilgan.", p="p2"),
 mc("Bobo «besh daqiqa»ni nima deb ataydi?",
    ["odamning zahirasi", "keraksiz odat", "soatning nuqsoni", "kechikish uchun bahona"],
    "«Besh daqiqa — odamning zahirasi».", p="p2"),
 mc("«O'sha nigoh har qanday tanbehdan og'irroq edi» gapida qahramonning qanday holati ifodalangan?",
    ["U o'qituvchining jim qarashidan qattiq uyalar edi", "U o'qituvchidan qo'rqib, maktabga bormay qo'ydi", "U o'qituvchining tanbehlariga e'tibor bermasdi", "U o'qituvchini yoqtirmasdi"],
    "So'zsiz nigoh tanbehdan ham ko'proq ta'sir qilgan — qahramon uyalgan.", p="p2"),
 mc("Hamida opaning birinchi marta jilmayishi nimani bildiradi?",
    ["U qahramonning o'zgarib, o'z vaqtida kelganini payqab, mamnun bo'lganini", "U qahramonning kechikkanidan kulganini", "Doskadagi sana noto'g'ri yozilganini", "Boboning kasal ekanini eshitganini"],
    "Qahramon birinchi marta erta kelgan; o'qituvchi uzoq qarab, jilmaygan — buni sezgan.", p="p2"),
 mc("Hikoyaning g'oyasini eng to'g'ri ifodalagan javobni aniqlang.",
    ["Kichik odat ortida mas'uliyat va o'zingga bergan so'zga sodiqlik turadi", "Eski buyumlarni o'z vaqtida tuzattirish kerak", "Bolalar kattalarning gapiga quloq solmaydi", "Kuz fasli insonga xotirjamlik bag'ishlaydi"],
    "Yakuniy gap: soat «odamning o'z-o'ziga beradigan va'dasini eslatib turadi».", p="p2"),
 # 28–32 G'azal
 mc("G'azalning radifini aniqlang.",
    ["erur", "jon", "ravon", "qalqon"],
    "Har baytning oxirida takrorlanadigan «erur» — radif; undan oldingi xiromon, jon, ravon, qon... — qofiya.", p="p3"),
 mc("Matla'ning birinchi misrasida qo'llangan asosiy badiiy san'at qaysi?",
    ["tashbeh (o'xshatish)", "talmeh", "tajohuli orif", "husni ta'lil"],
    "Yuz oyga, qosh yoyga, qad sarvga o'xshatilgan.", p="p3"),
 mc("Ikkinchi baytda qaysi san'at yetakchi?",
    ["mubolag'a", "talmeh", "tashxis", "ruju'"],
    "Har bir ko'z yoshi tomchisi daryodek oqishi — haddan oshirib tasvirlash, mubolag'a.", p="p3"),
 mc("To'rtinchi baytda qaysi san'at qo'llangan?",
    ["talmeh — Farhod va Shirin qissasiga ishora", "talmeh — Layli va Majnun qissasiga ishora", "tashxis — tog' jonlantirilgan", "tazod — Farhod va Shirin qarama-qarshi qo'yilgan"],
    "Mashhur qissaga ishora qilish — talmeh.", p="p3"),
 mc("Maqta'dagi «ko'ngil shishasi» birikmasi va maqta' mazmuni qaysi javobda to'g'ri izohlangan?",
    ["tashbeh: ko'ngil shishaga o'xshatilgan; jafoga sabr va qanoat bilan bardosh berish kerak", "tashxis: ko'ngil toshdek qattiq bo'lishi kerak", "mubolag'a: vafo ahli jafodan qochishi kerak", "talmeh: shoir yoridan voz kechmoqda"],
    "Ko'ngil shisha kabi nozik, jafo — tosh; vafo ahlini sabr va qanoat himoya qiladi.", p="p3"),
 # 33–35 Moslashtirish
 match("Asarlarni mualliflari bilan moslashtiring.",
    ["«Kecha va kunduz»", "«Shum bola»", "«Sarob»", "«Navoiy» romani"],
    ["Cho'lpon", "G'afur G'ulom", "Abdulla Qahhor", "Oybek"], ["Hamid Olimjon", "Erkin Vohidov"],
    "«Kecha va kunduz» — Cho'lpon, «Shum bola» — G'afur G'ulom, «Sarob» — Abdulla Qahhor, «Navoiy» — Oybek."),
 match("Atamalarni ta'riflari bilan moslashtiring.",
    ["radif", "matla'", "maqta'", "tuyuq"],
    ["qofiyadan keyin takrorlanadigan so'z yoki so'zlar", "g'azalning birinchi bayti", "g'azalning oxirgi bayti, ko'pincha taxallus keladi", "qofiyasi shakldosh (tajnisli) so'zlardan tuzilgan to'rtlik"],
    ["besh misrali bandlardan iborat she'r", "har bayti o'zaro qofiyalanadigan uzun she'riy asar"],
    "Ortiqcha javoblar: muxammas va masnaviy ta'riflari."),
 match("Gaplarda ajratib ko'rsatilgan so'zlar qaysi gap bo'lagi ekanini aniqlang.",
    ["__Toshkentda__ yangi bog' barpo etildi.", "Ukam __qiziqarli__ kitob o'qidi.", "Biz __do'stimizga__ sovg'a oldik.", "__Qor__ yog'a boshladi."],
    ["o'rin holi", "aniqlovchi", "vositali to'ldiruvchi", "ega"], ["kesim", "payt holi"],
    "Toshkentda — qayerda? (o'rin holi); qiziqarli — qanday? (aniqlovchi); do'stimizga — kimga? (vositali to'ldiruvchi); qor — nima? (ega)."),
 # 36–44 Ochiq topshiriqlar
 op("Gapni tahlil qiling.", "Gapda nima uchun tire qo'yilgan?",
    "Ega (mehnat) va kesim (baxt kaliti) ot bilan ifodalangan va bog'lama yo'q, shuning uchun ular orasiga tire qo'yiladi.",
    "Gapning kesimini aniqlang.", "baxt kaliti", ctx="Mehnat — baxt kaliti.", accb=["baxt kaliti"]),
 op("Gapni tahlil qiling.", "Gapdagi sifatdoshni toping.", "olingan",
    "Sifatdosh qaysi nisbatda?", "majhul nisbatda (ol-in-gan)", ctx="Talabalar kutubxonadan olingan kitoblarni o'z vaqtida qaytarishdi.",
    acca=["olingan"], accb=["majhul", "majhul nisbat", "majhul nisbatda"]),
 op("So'zni tarkibiga ko'ra tahlil qiling.", "So'zni o'zak va qo'shimchalarga ajrating.", "kitob-xon-lar-imiz-ga",
    "So'z yasovchi qo'shimchani ko'rsating.", "-xon", ctx="kitobxonlarimizga", acca=["kitob-xon-lar-imiz-ga", "kitob+xon+lar+imiz+ga"], accb=["-xon", "xon"]),
 op("Iborani izohlang.", "Ajratilgan iboraning ma'nosini yozing.", "juda xursand bo'ldi, quvonchi ichiga sig'madi",
    "Shu iboraga ma'nodosh bo'lgan boshqa ibora yozing.", "boshi osmonga yetdi; do'ppisini osmonga otdi; terisiga sig'madi",
    ctx="U bu xabarni eshitib, «og'zi qulog'iga yetdi»."),
 op("Ruboiyni tahlil qiling.", "Ruboiyda qanday tuyg'u ifodalangan?",
    "G'urbat, ya'ni vatandan uzoqlikdagi g'ariblik, tanholik va vatan sog'inchi; g'urbatda inson shod bo'lolmasligi.",
    "Ruboiyning qofiyalanish tartibi va radifini aniqlang.", "a-a-b-a tartibida qofiyalangan; radif — «kishi».",
    ctx="Yod etmas emish kishini g'urbatda kishi,\nShod etmas emish ko'ngulni mehnatda kishi,\nKo'nglum bu g'ariblig'da shod o'lmadi, oh,\nG'urbatda sevunmas emish, albatta, kishi.\n\n(Zahiriddin Muhammad Bobur)"),
 op("Maqolni tahlil qiling.", "Maqolda qaysi badiiy tasvir vositasi qo'llangan?", "tashbeh: bilim chiroqqa o'xshatilgan",
    "Maqol mazmunini bir gap bilan izohlang.", "Bilim insonning aqlini yoritib, unga to'g'ri yo'lni ko'rsatadi.",
    ctx="Bilim — aql chirog'i.", acca=["tashbeh", "o'xshatish"]),
 op("Gapni tahlil qiling.", "Gapni tinish belgilari bilan to'g'ri yozing.", "Ustoz shogirdiga dedi: «Hech qachon o'z so'zingdan qaytma!»",
    "Ko'chirma gap maqsadga ko'ra qanday gap?", "buyruq gap", ctx="Ustoz shogirdiga dedi Hech qachon o'z so'zingdan qaytma",
    accb=["buyruq", "buyruq gap"]),
 op("So'zlarni tahlil qiling.", "Bu so'zlar o'zaro qanday ma'no munosabatida?", "antonim (zid ma'noli) so'zlar",
    "«Sahiy» so'ziga ma'nodosh so'z yozing.", "saxovatli; qo'li ochiq", ctx="sahiy — baxil",
    acca=["antonim", "antonimlar", "zid ma'noli"], accb=["saxovatli", "qo'li ochiq"]),
 op("Navoiy ijodiga oid savollarga javob bering.", "«Xamsa» tarkibidagi birinchi doston nomini yozing.", "«Hayrat ul-abror»",
    "Bu doston qaysi turdagi dostonlarga mansub?", "falsafiy-ta'limiy (didaktik) doston",
    acca=["hayrat ul-abror", "hayratul abror", "hayrat ul abror", "hayratul-abror"]),
 # 45 Esse
 essay("Ba'zi ota-onalar farzandining maktabga mobil telefon olib borishi xavfsizlik uchun zarur, deb hisoblaydi. Boshqalar esa telefon dars paytida chalg'itadi va o'quvchining diqqatini susaytiradi, deydi.\n\nSizningcha, maktabda mobil telefondan foydalanishga ruxsat berish kerakmi? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(1, "Uyqu va xotira", P, Q)
