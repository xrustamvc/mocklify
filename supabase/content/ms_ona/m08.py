from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Kulgi nega yuqumli?", """
Kimdir yoningizda chin dildan kulsa, sababini bilmasangiz ham jilmayib qo'yasiz. Olimlar buni kulgining "yuqumliligi" deb atashadi. Tadqiqotlar ko'rsatishicha, odam boshqalar bilan birga bo'lganda yolg'iz qolgandagiga qaraganda bir necha barobar ko'p kuladi. Demak, kulgi avvalo hazilga emas, muloqotga javobdir.

Kulgining kelib chiqishi haqida turli qarashlar bor. Ko'plab tadqiqotchilar uni guruhda xavf yo'qligini, "hammasi joyida" ekanini bildiruvchi qadimiy ishora deb hisoblaydi. Shuning uchun ham notanish davrada qilingan birinchi hazil va undan keyingi kulgi odamlar orasidagi taranglikni yumshatadi.

Kulgi organizmga ham ta'sir qiladi. Chin dildan kulganda nafas chuqurlashadi, ko'plab mushaklar qisqarib, so'ng bo'shashadi. Ba'zi tadqiqotlar kulgi og'riqqa chidamlilikni vaqtincha oshirishini ko'rsatgan. Biroq kulgining "dori" sifatidagi kuchini bo'rttirib yubormaslik kerak: u davolanish o'rnini bosmaydi, faqat yaxshi kayfiyat va muloqotga yordam beradi.

Shunday bo'lsa-da, bir narsa aniq: hazil qadrlanadigan jamoada odamlar fikrini ochiqroq aytadi, xatosini tan olishdan kamroq qo'rqadi. Kulgi — ishonchning kichik, ammo sezilarli belgisi.
"""),
 "p2": passage("badiiy", "Oxirgi qo'ng'iroq", """
Nodira opa qirq yil dars bergan maktabda oxirgi marta qo'ng'iroq chalinishini kutib turardi. Ertaga u nafaqaga chiqadi. Sinf xonasi bo'm-bo'sh, faqat doskada kechagi darsdan qolgan bir qator yozuv ko'rinardi: "Har bir so'zning o'z vazni bor."

U bu gapni har yili birinchi darsda yozardi. O'quvchilar avvaliga kulishar, keyin unutishar edi. Nodira opa ham ularning yodida qolishini kutmasdi.

Eshik sekin ochildi. Ostonada o'rta yoshli, kostyum kiygan bir erkak turardi.

— Meni tanimadingizmi, ustoz? Men Sardorman. Sakkizinchi "B"dan.

Nodira opa ko'zoynagini to'g'riladi. Sardor... Doim oxirgi partada o'tiradigan, insho yozishni yomon ko'radigan bola.

— Men hozir gazetada muharrirman, — dedi Sardor jilmayib. — Har kuni muxbirlarning maqolalarini o'qiyman. Va har gal ortiqcha so'zni o'chirayotganda sizning gapingiz esimga tushadi.

U doskaga yaqinlashib, bo'r bilan yozuv ostiga yana bir qator qo'shdi: "Ustozning so'zi esa — eng og'iri."

Shu payt qo'ng'iroq chalindi. Nodira opa uni qirq yildan beri birinchi marta dars tugagani uchun emas, nimadir boshlangani uchun chalinayotgandek his qildi.
"""),
 "p3": passage("gazal", "G'azal", """
Vatan tuprog'ida har zarra menga oltin-u gavhardur,
Uning har bir giyohi ko'zga to'tiyo-yu anbardur.

Agar ming yil yurib, ko'rsam jahonning barcha bog'ini,
Ona yurtimdagi bir tup chinor ul barchadan tardur.

Kezib g'urbatda, ko'nglim sayrar erdi bulbul o'rnida,
Vatanni yod etib ko'zdin oqar yosh durri axgardur.

Qaro tun ham Vatan uzra bo'lur oydin, munavvar, pok,
Begona yurtda kunduz ham ko'ngulga bir qaro dardur.

Hamdam, Vatanni asra jondin aziz bilib doim,
Ki Vatansiz kishi — mevasiz, shoxi qurigan tardur.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Hamdam)."),
}

Q = [
 mc("Imloviy jihatdan to'g'ri yozilgan so'zlar qatorini aniqlang.",
    ["muallim, mutaxassis, muammo, taqqoslash", "mualim, mutaxasis, muammo, taqoslash", "muallim, mutaxasis, muamo, taqqoslash", "muallim, mutaxassis, muamo, taqoslash"],
    "Bu so'zlarda qo'sh undosh saqlanadi: muallim, mutaxassis, muammo, taqqoslash."),
 mc("Qaysi qatordagi so'zlar bosh harf bilan to'g'ri yozilgan?",
    ["O'zbekiston Respublikasi, Sirdaryo, Mustaqillik kuni", "o'zbekiston respublikasi, Sirdaryo, mustaqillik kuni", "O'zbekiston respublikasi, sirdaryo, Mustaqillik Kuni", "O'zbekiston Respublikasi, Sir daryo, mustaqillik kuni"],
    "Davlat nomi, joy nomi va bayram nomining birinchi so'zi bosh harf bilan yoziladi."),
 mc("Qaysi gapda «oltin» so'zi ko'chma ma'noda qo'llangan?",
    ["Bobomning oltin qo'llari bilan yasalgan bu sandiq yuz yil xizmat qildi.", "Muzeyda oltin tangalar saqlanadi.", "Uzukning ko'zi oltindan ekan.", "Bu konda oltin qazib olinadi."],
    "Oltin qo'llar — mohir, usta qo'llar: ko'chma ma'no."),
 mc("Qaysi qatorda o'z qatlamga oid (turkiy) so'zlar berilgan?",
    ["tog', suv, ko'z, yo'l", "kitob, maktab, ilm, adabiyot", "telefon, avtobus, kompyuter, televizor", "daftar, shahar, bog', do'st"],
    "Kitob, maktab, ilm — arabcha; telefon va boshqalar — rus tili orqali kirgan; daftar, shahar, do'st — forscha."),
 mc("So'zlashuv uslubiga xos gapni aniqlang.",
    ["Ha, keldingmi? Yur, choy ichamiz!", "Majlis kun tartibi tasdiqlandi.", "Moddalar uch xil agregat holatda bo'ladi.", "Tong otdi, ufqni qizg'ish nur qopladi."],
    "Qisqa, erkin, his-hayajonli gaplar — so'zlashuv uslubi belgisi."),
 mc("Qaysi gapda nutq madaniyati nuqtai nazaridan xato bor?",
    ["Biz bilan birga bizning maktabimiz o'qituvchilari ham bordi, o'qituvchilar juda mamnun bo'ldi, o'qituvchilar bizni maqtadi.", "Biz bilan maktabimiz o'qituvchilari ham bordi va bizni maqtadi.", "O'qituvchilar safardan mamnun qaytishdi.", "Safarda o'qituvchilar bizga yo'l-yo'riq ko'rsatdi."],
    "«O'qituvchilar» so'zi asossiz takrorlangan — uslubiy xato."),
 mc("Qaysi so'z sifatdosh?",
    ["kelayotgan", "kelib", "kelish", "kelmoqda"],
    "-(a)yotgan qo'shimchali shakl — hozirgi zamon sifatdoshi."),
 mc("Orttirma nisbatdagi fe'lni toping.",
    ["yugurtirdi", "yugurdi", "yugurishdi", "yugurildi"],
    "-tir qo'shimchasi orttirma nisbat yasaydi."),
 mc("Qaratqich kelishigidagi so'zni aniqlang.",
    ["daraxtning", "daraxtni", "daraxtda", "daraxtdan"],
    "Qaratqich kelishigi -ning qo'shimchasi bilan shakllanadi."),
 mc("«Tong otishi bilan dehqonlar dalaga chiqishdi» gapining egasini aniqlang.",
    ["dehqonlar", "tong", "dalaga", "chiqishdi"],
    "Harakatni bajaruvchi — dehqonlar. «Tong otishi bilan» — payt holi vazifasidagi birikma."),
 mc("Sabab ergash gapli qo'shma gapni toping.",
    ["Kuchli shamol esgani uchun mashg'ulot ochiq havoda o'tkazilmadi.", "Shamol esdi, daraxtlar shovulladi.", "Agar shamol tinsa, mashg'ulot boshlanadi.", "Shamol esayotgan bo'lsa ham, mashg'ulot davom etdi."],
    "«Nima uchun?» so'rog'iga javob beruvchi ergash gap: «shamol esgani uchun». Oxirgisi — to'siqsiz ergash gap."),
 mc("Qaysi gapda ajratilgan bo'lak to'g'ri belgilangan?",
    ["Do'stim Akmal, chaqqon va dovyurak yigit, musobaqada g'olib bo'ldi.", "Do'stim Akmal chaqqon, va dovyurak yigit musobaqada g'olib bo'ldi.", "Do'stim, Akmal chaqqon va dovyurak yigit musobaqada, g'olib bo'ldi.", "Do'stim Akmal chaqqon va dovyurak yigit musobaqada g'olib, bo'ldi."],
    "«Chaqqon va dovyurak yigit» — izohlovchi ajratilgan bo'lak, ikki tomondan vergul bilan ajratiladi."),
 mc("«Kecha va kunduz» romani muallifi kim?",
    ["Abdulhamid Cho'lpon", "Abdulla Qodiriy", "Oybek", "Abdulla Qahhor"],
    "«Kecha va kunduz» — Cho'lpon romani."),
 mc("Qofiyasi shakldosh (tajnisli) so'zlardan tuzilgan to'rtlik qanday ataladi?",
    ["tuyuq", "ruboiy", "qit'a", "fard"],
    "Tuyuq — turkiy adabiyotga xos, tajnisli qofiyaga asoslangan to'rtlik."),
 mc("«Abulfayzxon» dramasining muallifi kim?",
    ["Abdurauf Fitrat", "Mahmudxo'ja Behbudiy", "Hamza Hakimzoda Niyoziy", "Maqsud Shayxzoda"],
    "«Abulfayzxon» — Fitrat dramasi."),
 mc("Biror hodisaning asl sababini yashirib, uni go'zal, xayoliy sabab bilan izohlash san'ati qaysi?",
    ["husni ta'lil", "tajohuli orif", "talmeh", "laff va nashr"],
    "Husni ta'lil — «chiroyli dalillash» san'ati."),
 mc("Qaysi qatorda faqat O'tkir Hoshimov asarlari berilgan?",
    ["«Dunyoning ishlari», «Ikki eshik orasi», «Bahor qaytmaydi»", "«Dunyoning ishlari», «Ufq», «Bahor qaytmaydi»", "«Ikki eshik orasi», «Sarob», «Dunyoning ishlari»", "«Otamdan qolgan dalalar», «Ikki eshik orasi», «Ufq»"],
    "«Ufq» — Said Ahmad, «Sarob» — Abdulla Qahhor, «Otamdan qolgan dalalar» — Tog'ay Murod."),
 mc("Matnga ko'ra, kulgi avvalo nimaga javob?",
    ["muloqotga", "faqat hazilga", "og'riqqa", "yolg'izlikka"],
    "«Kulgi avvalo hazilga emas, muloqotga javobdir».", p="p1"),
 mc("Tadqiqotchilar kulgining kelib chiqishini qanday izohlaydi?",
    ["guruhda xavf yo'qligini bildiruvchi qadimiy ishora sifatida", "faqat madaniyat mahsuli sifatida", "og'riqqa qarshi himoya sifatida", "ovqatlanish bilan bog'liq odat sifatida"],
    "Ikkinchi xatboshi.", p="p1"),
 mc("Matnda kulgining organizmga ta'siri haqida qanday ogohlantirish bor?",
    ["kulgining «dori» sifatidagi kuchini bo'rttirmaslik, u davolanish o'rnini bosmasligi", "kulgi nafasni qiyinlashtirishi", "ko'p kulish og'riqni kuchaytirishi", "kulgi faqat bolalar uchun foydali ekani"],
    "Uchinchi xatboshi.", p="p1"),
 mc("Matnda «taranglik» so'zi qaysi ma'noda qo'llangan?",
    ["odamlar orasidagi noqulaylik, siqilish", "ipning tortilib turishi", "mushaklarning og'rig'i", "ovozning baland chiqishi"],
    "Notanish davradagi ruhiy noqulaylik nazarda tutilgan — ko'chma ma'no.", p="p1"),
 mc("Matnning yakuniy fikrini aniqlang.",
    ["hazil qadrlanadigan muhitda ishonch kuchli bo'ladi", "kulgi har qanday kasallikni davolaydi", "yolg'iz odam ko'proq kuladi", "jamoada hazil qilish noo'rin"],
    "«Kulgi — ishonchning kichik, ammo sezilarli belgisi».", p="p1"),
 mc("Nodira opa doskaga har yili qanday gapni yozardi?",
    ["«Har bir so'zning o'z vazni bor»", "«Ustozning so'zi — eng og'iri»", "«Bilim — kuch»", "«Vaqt — oltin»"],
    "Ikkinchi gap Sardor tomonidan qo'shilgan.", p="p2"),
 mc("Sardor maktabda qanday o'quvchi bo'lgan?",
    ["oxirgi partada o'tiradigan, insho yozishni yomon ko'radigan bola", "eng a'lochi o'quvchi", "sinf sardori", "she'r yozishni yaxshi ko'radigan bola"],
    "Matnda aniq aytilgan.", p="p2"),
 mc("Sardorning hozirgi kasbi va ustozining gapi qanday bog'langan?",
    ["muharrir sifatida ortiqcha so'zni o'chirayotganda ustoz gapini eslaydi", "u o'qituvchi bo'lib, shu gapni o'quvchilarga yozadi", "u yozuvchi bo'lib, gapni kitobiga sarlavha qilgan", "u bu gapni unutgan"],
    "«Har gal ortiqcha so'zni o'chirayotganda sizning gapingiz esimga tushadi».", p="p2"),
 mc("«Ustozning so'zi esa — eng og'iri» gapida «og'ir» so'zi qanday ma'noda?",
    ["eng qimmatli, ta'sirli, salmoqli", "eng qiyin tushuniladigan", "eng zerikarli", "vazni katta"],
    "Ko'chma ma'no: salmoqli, qadrli.", p="p2"),
 mc("Hikoya oxiridagi qo'ng'iroq Nodira opaga nima uchun «nimadir boshlangandek» tuyuldi?",
    ["mehnati samarasini ko'rib, ishi o'quvchilarida davom etishini angladi", "u yangi maktabda ishlashni boshlaydi", "qo'ng'iroq noto'g'ri vaqtda chalindi", "u nafaqaga chiqishdan voz kechdi"],
    "Sardor misolida ustozning so'zi yashab qolgani ko'rsatilgan.", p="p2"),
 mc("G'azalning qofiyasini va radifini aniqlang.",
    ["qofiya: gavhar, anbar, tar, axgar...; radif: «-dur»", "qofiya: Vatan; radif: tuprog'ida", "qofiya: ko'nglim; radif: yod", "qofiyasi yo'q, radifi «Vatan»"],
    "Baytlar oxiridagi -dur radif vazifasini bajaradi, undan oldingi qism qofiya.", p="p3"),
 mc("Birinchi baytda qaysi san'at yetakchi?",
    ["tashbeh va mubolag'a: Vatan tuprog'i oltin-gavharga o'xshatilgan", "talmeh", "tazod", "ruju'"],
    "Har zarra oltin va gavhar deb ulug'langan.", p="p3"),
 mc("To'rtinchi baytda qaysi san'at qo'llangan?",
    ["tazod: Vatandagi tun — begona yurtdagi kunduz", "talmeh", "tashxis", "iyhom"],
    "Qarama-qarshi tushunchalar to'qnashtirilgan.", p="p3"),
 mc("Uchinchi baytda lirik qahramonning qanday holati tasvirlangan?",
    ["g'urbatda Vatanni sog'inib ko'z yosh to'kishi", "Vatanga qaytganidan quvonishi", "safarga otlanishi", "bulbul ovozidan zavqlanishi"],
    "«Vatanni yod etib ko'zdin oqar yosh».", p="p3"),
 mc("Maqta'dagi asosiy g'oya nima?",
    ["Vatanni jondan aziz bilib asrash; Vatansiz inson qurigan daraxtdek", "Vatandan uzoqda yashash afzal", "Har bir kishi boshqa yurtni ham sevishi kerak", "Daraxt ekish savob"],
    "Maqta'da g'azalning xulosasi berilgan.", p="p3"),
 match("Asarlarni mualliflari bilan moslashtiring.",
    ["«Otamdan qolgan dalalar»", "«Zaynab va Omon»", "«Mirzo Ulug'bek» (tragediya)", "«Sariq devni minib»"],
    ["Tog'ay Murod", "Hamid Olimjon", "Maqsud Shayxzoda", "Xudoyberdi To'xtaboyev"], ["Odil Yoqubov", "Erkin Vohidov"], ""),
 match("Nisbat shakllarini misollar bilan moslashtiring.",
    ["majhul nisbat", "o'zlik nisbati", "birgalik nisbati", "orttirma nisbat"],
    ["yozildi", "yuvindi", "kulishdi", "o'qitdi"], ["o'qidi", "yozuvchi"], "O'qidi — aniq nisbat, yozuvchi — fe'l emas."),
 match("She'riy shakllarni ta'riflari bilan moslashtiring.",
    ["fard", "qit'a", "murabba'", "musaddas"],
    ["bir baytdan iborat mustaqil she'r", "matla'siz, juft misralari qofiyalanadigan she'r", "to'rt misrali bandlardan tuzilgan she'r", "olti misrali bandlardan tuzilgan she'r"],
    ["besh misrali bandlardan tuzilgan she'r", "o'n ikki baytli g'azal"], ""),
 op("Gapni tahlil qiling.", "Gapdagi undalmani toping.", "aziz o'quvchilar",
    "Undalma gapning qaysi qismida kelgan va qanday ajratilgan?", "gap o'rtasida; ikki tomondan vergul bilan ajratilgan",
    ctx="Bilingki, aziz o'quvchilar, kitob eng yaxshi do'stdir.", acca=["aziz o'quvchilar"]),
 op("Gapni tahlil qiling.", "Gapdagi ergash gapni yozing.", "Qayerda bilim bo'lsa",
    "Ergash gapning turini aniqlang.", "o'rin ergash gap", ctx="Qayerda bilim bo'lsa, o'sha yerda taraqqiyot bo'ladi.",
    accb=["o'rin", "o'rin ergash gap"]),
 op("So'zni tarkibiga ko'ra tahlil qiling.", "So'zni morfemalarga ajrating.", "yoz-uv-chi-lar-ning",
    "So'zdagi shakl yasovchi qo'shimchalarni yozing.", "-lar (ko'plik), -ning (qaratqich kelishigi)", ctx="yozuvchilarning",
    acca=["yoz-uv-chi-lar-ning", "yoz+uv+chi+lar+ning"]),
 op("Iborani izohlang.", "Iboraning ma'nosini yozing.", "juda tez, bir zumda",
    "Iboraga zid ma'noli so'z yoki ibora yozing.", "sekin; toshbaqa qadami bilan", ctx="U topshiriqni «ko'z ochib yumguncha» bajardi."),
 op("To'rtlikni tahlil qiling.", "To'rtlikda qanday fikr ilgari surilgan?", "Umr kuz yaprog'idek o'tkinchi, shuning uchun har bir kunni qadrlab, ezgu ish bilan o'tkazish kerak.",
    "To'rtlikdagi asosiy badiiy san'atni ko'rsating.", "tashbeh — umr xazon yaprog'iga o'xshatilgan",
    ctx="Umr o'tar xazon yaprog'i kabi,\nShamol olib ketar uni bir zumda.\nQadrla har tongni, har kun shomini,\nEzgu ish qoldirgin har bir qadamda.\n\n(mashq uchun yozilgan to'rtlik)", accb=["tashbeh", "o'xshatish"]),
 op("Maqolni tahlil qiling.", "Maqol mazmunini izohlang.", "Insonning kuchi do'stlarida; do'sti ko'p odam mustahkam turadi.",
    "Maqolda qanday badiiy usul qo'llangan?", "o'xshatish/qiyos: odam ildizli daraxtga qiyoslangan",
    ctx="Daraxt ildizi bilan, odam do'sti bilan."),
 op("Gapni tinish belgilari bilan to'g'ri yozing.", "Gapni tinish belgilari bilan ko'chiring.", "Afsuski, poyezd kechikdi; biz uchrashuvga ulgurmadik.",
    "Gapdagi kirish so'zni yozing.", "afsuski", ctx="Afsuski poyezd kechikdi biz uchrashuvga ulgurmadik", accb=["afsuski"]),
 op("So'z ma'nolarini izohlang.", "«Ko'z» so'zining ikki xil ko'chma ma'nosini yozing.", "buloq ko'zi (manba); uzuk ko'zi (qimmatbaho tosh); deraza ko'zi",
    "«Ko'z» so'zi ishtirokida bitta ibora yozing.", "ko'z tikmoq; ko'zi to'rt bo'lmoq; ko'z yummoq"),
 op("Adabiyot tarixiga oid savollarga javob bering.", "«Hibat ul-haqoyiq» asarining muallifini yozing.", "Ahmad Yugnakiy",
    "Bu asar qanday mavzuga bag'ishlangan?", "axloqiy-ta'limiy: ilm, odob, saxovat kabi fazilatlarni targ'ib qiladi", acca=["ahmad yugnakiy", "yugnakiy"]),
 essay("Ba'zilar zamonaviy texnologiyalar odamlarni bir-biriga yaqinlashtirdi, deb hisoblaydi: endi istalgan masofadagi kishi bilan bir zumda bog'lanish mumkin. Boshqalar esa texnologiyalar jonli muloqotni kamaytirib, odamlarni yolg'izlantirdi, deydi.\n\nSizningcha, zamonaviy texnologiyalar odamlarni yaqinlashtirdimi yoki uzoqlashtirdimi? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(8, "Kulgi nega yuqumli?", P, Q)
