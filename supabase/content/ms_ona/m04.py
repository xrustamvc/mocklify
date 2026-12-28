from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Saksovul — cho'l posboni", """
Qizilqum va Qoraqum cho'llarida bo'yi bir necha metrga yetadigan, tanasi egri-bugri, bargsizdek ko'rinadigan daraxtni uchratish mumkin. Bu — saksovul. Uning barglari mayda tangachalarga aylangan: fotosintez vazifasini asosan yashil novdalar bajaradi. Barg yuzasi qanchalik kichik bo'lsa, issiq havoda suv shuncha kam bug'lanadi — bu cho'lda omon qolishning birinchi sharti.

Saksovulning ikkinchi siri — ildizida. Uning ildizlari yer ostiga chuqur kirib boradi va namlik bor qatlamlargacha yetadi. Ayni paytda yuza ildizlari ham keng yoyiladi va kamdan-kam yog'adigan yomg'ir suvini tezda yig'ib oladi.

Saksovul nafaqat o'zi omon qoladi, balki atrofini ham himoya qiladi. Uning ildizlari qumni mahkam tutib, shamol uchirib ketishiga yo'l qo'ymaydi. Shuning uchun quruqshab qolgan Orol dengizi tubida keng maydonlarga saksovul ko'chatlari ekilmoqda. Maqsad — tuz va qum bo'ronlarining yaqin hududlarga yetib borishini kamaytirish.

Bundan tashqari, saksovul cho'l hayvonlari va qushlari uchun boshpana, soya va ozuqa manbai hisoblanadi. Uning yog'ochi juda qattiq va og'ir bo'lib, qadimdan cho'lda yashovchilar uchun yoqilg'i vazifasini o'tagan. Ammo bugun saksovulni kesish qat'iy cheklangan: bir tup saksovulni o'stirish uchun yillar kerak, yo'q qilish uchun esa bir necha daqiqa yetarli.
"""),
 "p2": passage("badiiy", "Deraza", """
Shisha jaranglab singanda, futbol to'pi Rahim amakining hovlisiga tushib ketdi. Bolalar chumchuqdek har tomonga tarqaldi. Men esa joyimdan qimirlay olmay qoldim: to'pni men tepgan edim.

Kechgacha uyda o'zimga joy topolmadim. Har gal darvoza taraqlasa, Rahim amaki kelib qoldi, deb yuragim orqamga tortib ketardi. Ammo hech kim kelmadi. Ajablanarlisi shu ediki, bu jimlik baqiriqdan ham battar edi.

Kechqurun dadam ishdan qaytdi. Dasturxon atrofida jim o'tirganimni ko'rib, so'radi:
— Nima bo'ldi, tilingni mushuk yeb qo'ydimi?

Men birdan hammasini aytib berdim. Dadam meni tinglab bo'lgach, uzoq jim qoldi, keyin qisqa qilib dedi:
— Ertaga o'zing borasan.

Tong saharda Rahim amakining eshigini qoqdim. U eshikni ochganda, qo'limdagi sopol cho'chqachani — besh yildan beri yiqqan tangalarim solingan idishni uzatdim.
— Derazangiz uchun, — dedim ovozim titrab.

Rahim amaki cho'chqachaga, keyin menga qaradi. So'ng kulib yubordi.
— Derazani kecha o'zim almashtirdim. Lekin sen bunday qil: kel, menga yangi romni bo'yashga yordam ber. Pulingni esa o'zingga asra.

O'sha kuni biz ikkovlashib romni bo'yadik. Amaki menga bo'yoqni qanday surtish kerakligini o'rgatdi, men esa unga mahalla futbol jamoamiz haqida gapirib berdim. Kechqurun uyga qaytayotib, yengil tortganimni his qildim. Yo'q, gap pulda emas edi. Gap — birinchi marta o'z aybimni o'zim tan olganimda edi.
"""),
 "p3": passage("gazal", "G'azal", """
Ko'rib ul sarvi ozodni, ko'ngul sarson-u g'am bo'ldi,
Ko'zimdin oqqan yosh har tongda gul uzra shabnam bo'ldi.

Yuzing oyga o'xshatdim — yo'q, xato qildim, kechir, ey yor,
Ki oy ham ko'rsa husningni, uyatdin ko'zi nam bo'ldi.

Visoling bir nafas bo'ldi, firoqing yillarga cho'zildi,
Biri asal kabi shirin, biri zahri sitam bo'ldi.

Dedilar: «Yaxshidan bog' qolur-u, yomondan dog'», ey do'stlar,
Vafo bog'ini ekdim, oxir ul ham bir olam bo'ldi.

Zafar, ishq ahlig'a ko'ngil yarasi dard emas, bilgil,
Yoring bir boqsa mehr ila, ul yaraga marham bo'ldi.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Zafar)."),
}

Q = [
 mc("Qaysi so'z imloviy jihatdan to'g'ri yozilgan?",
    ["muvaffaqiyat", "muvaffaqqiyat", "muvafaqiyat", "muvvaffaqiyat"],
    "Muvaffaqiyat so'zida faqat «f» undoshi qavat yoziladi."),
 mc("Bosh harf imlosi to'g'ri berilgan qatorni aniqlang.",
    ["O'zbekiston Respublikasi, Amudaryo, «Boburnoma»", "o'zbekiston Respublikasi, Amudaryo, «boburnoma»", "O'zbekiston respublikasi, amudaryo, «Boburnoma»", "O'zbekiston Respublikasi, Amu Daryo, «boburnoma»"],
    "Davlatning rasmiy nomidagi har bir so'z, joy nomi va asar nomining birinchi so'zi bosh harf bilan yoziladi; Amudaryo qo'shib yoziladi."),
 mc("Qaysi gapda «bosh» so'zi «rahbar, yetakchi» ma'nosida qo'llangan?",
    ["U guruhimizga bosh bo'lib saylandi.", "Boshim og'riyapti.", "Ko'cha boshida do'kon bor.", "Ishni boshidan boshlaymiz."],
    "Ko'p ma'noli «bosh» so'zining «yetakchi» ma'nosi."),
 mc("Qaysi qatorda faqat yangi paydo bo'lgan so'zlar (neologizmlar) berilgan?",
    ["bloger, smartfon, onlayn", "qozi, amir, sovut", "kitob, qalam, daftar", "ota, ona, uka"],
    "Qozi, amir, sovut — eskirgan so'zlar; qolganlari umumiste'mol so'zlar."),
 mc("Publitsistik uslubga xos gapni aniqlang.",
    ["Ekologiya muammosi bugun barchamizning dolzarb vazifamizga aylandi!", "Tuproq tarkibida azot, fosfor va kaliy mavjud.", "Arizaga pasport nusxasi ilova qilinadi.", "Ha, mayli, ertaga gaplasharmiz."],
    "Jamiyatga murojaat, ta'sirchanlik va dolzarb mavzu — publitsistik uslub belgilari."),
 mc("Qaysi gapda sheva so'zi qo'llangan?",
    ["Bugun bozordan bir kilo pamildori oldim.", "Bugun bozordan bir kilo pomidor oldim.", "Ertalab nonushtaga tuxum pishirdim.", "Opam olma murabbosi qildi."],
    "Pamildori — «pomidor» so'zining shevadagi shakli; adabiy til me'yoriga mos emas."),
 mc("Qaysi so'zda egalik qo'shimchasi bor?",
    ["kitobim", "kitobga", "kitobchi", "kitoblar"],
    "-im — I shaxs birlik egalik qo'shimchasi. -ga — kelishik, -chi — so'z yasovchi, -lar — ko'plik qo'shimchasi."),
 mc("Qaysi gapda ko'makchi qatnashgan?",
    ["Biz do'stlarimiz bilan sayrga chiqdik.", "Biz va do'stlarimiz sayrga chiqdik.", "Do'stlarimiz ham sayrga chiqdi.", "Do'stlarimiz sayrga chiqdi-yu, biz qoldik."],
    "«Bilan» — ko'makchi. «Va», «-yu» — bog'lovchi, «ham» — yuklama."),
 mc("Qaysi so'z tartib son?",
    ["uchinchi", "uchta", "uchov", "uchtacha"],
    "-inchi qo'shimchasi tartib son yasaydi; uchta — dona, uchov — jamlovchi, uchtacha — taqsim son."),
 mc("«Ukam menga chiroyli rasm chizib berdi» gapidagi «chiroyli» so'zi qaysi gap bo'lagi?",
    ["aniqlovchi", "hol", "to'ldiruvchi", "kesim"],
    "«Qanday rasm?» — aniqlovchi."),
 mc("Qaysi gapda ajratilgan bo'lak bor?",
    ["Ustozimiz, tajribali pedagog, bizga yangi mavzuni tushuntirdi.", "Tajribali ustozimiz bizga yangi mavzuni tushuntirdi.", "Ustozimiz bizga yangi mavzuni tushuntirdi.", "Ustozimiz — tajribali pedagog."],
    "«Tajribali pedagog» — ajratilgan izohlovchi, ikki tomondan vergul bilan ajratilgan."),
 mc("Qaysi gapda tire to'g'ri qo'yilgan?",
    ["Kitob — bilim manbai.", "Kitob — juda qiziqarli.", "Men — kitob o'qidim.", "Bu kitob — menga yoqdi."],
    "Ega va kesim ot bilan ifodalanganda tire qo'yiladi. Kesim sifat yoki fe'l bo'lsa, tire qo'yilmaydi."),
 mc("Abdulla Qahhorning qaysi asari hikoya?",
    ["«Bemor»", "«Sarob»", "«Shohi so'zana»", "«Sinchalak»"],
    "«Sarob» — roman, «Shohi so'zana» — komediya, «Sinchalak» — qissa."),
 mc("Tuyuq janrining o'ziga xos xususiyati qaysi?",
    ["Qofiyasi shakldosh (tajnisli) so'zlardan tuziladi", "Besh misrali bandlardan iborat bo'ladi", "G'azalning birinchi baytidir", "Faqat nasrda yoziladi"],
    "Tuyuq — to'rt misrali, qofiyasi tajnisli so'zlardan tuzilgan turkiy janr."),
 mc("«O'zbekiston» qasidasining muallifi kim?",
    ["Abdulla Oripov", "Erkin Vohidov", "Hamid Olimjon", "Muhammad Yusuf"],
    "«O'zbekiston» qasidasi — Abdulla Oripov qalamiga mansub."),
 mc("Qaysi asar Alisher Navoiy qalamiga mansub?",
    ["«Muhokamat ul-lug'atayn»", "«Boburnoma»", "«Shajarai tarokima»", "«Devonu lug'otit turk»"],
    "«Boburnoma» — Bobur, «Shajarai tarokima» — Abulg'oziy Bahodirxon, «Devonu lug'otit turk» — Mahmud Koshg'ariy asari."),
 mc("Qaysi qatordagi ma'lumotlar to'g'ri?",
    ["Mahmud Koshg'ariy — «Devonu lug'otit turk», Yusuf Xos Hojib — «Qutadg'u bilig»", "Mahmud Koshg'ariy — «Qutadg'u bilig», Yusuf Xos Hojib — «Devonu lug'otit turk»", "Ahmad Yugnakiy — «Devonu lug'otit turk», Mahmud Koshg'ariy — «Hibat ul-haqoyiq»", "Yusuf Xos Hojib — «Hibat ul-haqoyiq», Ahmad Yugnakiy — «Qutadg'u bilig»"],
    "«Hibat ul-haqoyiq» — Ahmad Yugnakiy asari."),
 mc("Saksovulda fotosintez vazifasini asosan nima bajaradi?",
    ["yashil novdalar", "keng barglar", "ildizlar", "gullar"],
    "Birinchi xatboshi.", p="p1"),
 mc("Barglarning tangachaga aylanishi saksovulga qanday foyda beradi?",
    ["Suvning kam bug'lanishiga yordam beradi", "Ko'proq quyosh nurini yutadi", "Hayvonlardan himoya qiladi", "Tez o'sishini ta'minlaydi"],
    "«Barg yuzasi qanchalik kichik bo'lsa, suv shuncha kam bug'lanadi».", p="p1"),
 mc("Saksovul ildizlari haqidagi qaysi fikr matnga mos?",
    ["Ildizlari ham chuqurga kiradi, ham yuzada keng yoyiladi", "Ildizlari faqat yuzada yoyiladi", "Ildizlari faqat chuqurga kiradi", "Ildizlari zaif bo'lib, qumni ushlay olmaydi"],
    "Ikkinchi xatboshi.", p="p1"),
 mc("Orol dengizi tubiga saksovul ekishdan maqsad nima?",
    ["Tuz va qum bo'ronlarini kamaytirish", "Yog'och tayyorlash", "Dengizni qayta to'ldirish", "Yangi yaylovlar yaratish"],
    "Uchinchi xatboshi.", p="p1"),
 mc("Matnning so'nggi gapida qanday fikr ilgari surilgan?",
    ["Saksovulni asrash kerak: uni tiklash uzoq, yo'qotish esa oson", "Saksovul yog'ochi eng yaxshi yoqilg'i", "Saksovul tez o'sadigan daraxt", "Saksovulni faqat cho'lda kesish mumkin"],
    "«O'stirish uchun yillar kerak, yo'q qilish uchun bir necha daqiqa yetarli».", p="p1"),
 mc("Derazani kim sindirgan edi?",
    ["Hikoyachining o'zi", "Rahim amaki", "Boshqa bolalar", "Hikoyachining dadasi"],
    "«To'pni men tepgan edim».", p="p2"),
 mc("«Bu jimlik baqiriqdan ham battar edi» gapi qahramonning qanday holatini bildiradi?",
    ["U jazoni kutib, vijdon azobida qiynalayotganini", "Uydagilar u bilan gaplashmay qo'yganini", "Ko'chada shovqin yo'qligini", "Rahim amaki uni kechirganini bilganini"],
    "Hech kim kelmagani uni yanada qiynagan — ichki iztirob.", p="p2"),
 mc("«Tilingni mushuk yeb qo'ydimi?» iborasi qanday ma'noda qo'llangan?",
    ["Nega gapirmay jim o'tiribsan?", "Nega yolg'on gapirding?", "Tilingga nima bo'ldi, og'riyaptimi?", "Nega mushukni uyga olib kelding?"],
    "Ibora — kimningdir jim, indamay qolganiga ishora.", p="p2"),
 mc("Dadasining «Ertaga o'zing borasan» degan gapi qanday tarbiyaviy maqsadni ko'zlaydi?",
    ["O'g'li o'z aybi uchun o'zi javob berishni o'rgansin", "Qo'shni bilan aloqani uzish", "Rahim amakidan pul so'rash", "O'g'lini futboldan chalg'itish"],
    "Ota o'g'liga mas'uliyatni o'zi zimmasiga olishni o'rgatmoqda.", p="p2"),
 mc("Hikoya so'nggida qahramon nima uchun yengil tortdi?",
    ["Birinchi marta o'z aybini o'zi tan olgani uchun", "Pulini qaytarib olgani uchun", "Deraza sinmaganini bilgani uchun", "Futbol jamoasiga qabul qilingani uchun"],
    "Yakuniy gap.", p="p2"),
 mc("G'azalning qofiyadosh so'zlari qatorini aniqlang.",
    ["g'am, shabnam, nam, sitam, olam, marham", "bo'ldi, bo'ldi, bo'ldi", "sarv, oy, bog'", "yor, do'stlar, Zafar"],
    "«Bo'ldi» — radif, undan oldingi -am bilan tugagan so'zlar — qofiya.", p="p3"),
 mc("Matla'dagi «sarvi ozod» birikmasi qaysi san'atga misol?",
    ["istiora: yor sarvga o'xshatilgan, ammo o'zi tilga olinmagan", "tashbeh: yor ham, sarv ham tilga olingan", "talmeh: tarixiy shaxsga ishora", "tashxis: sarv jonlantirilgan"],
    "Istiorada faqat o'xshatilgan narsa (sarv) aytiladi, yor nazarda tutiladi.", p="p3"),
 mc("Ikkinchi baytda qaysi san'at qo'llangan?",
    ["ruju'", "tajohuli orif", "talmeh", "irsoli masal"],
    "Shoir aytgan o'xshatishidan qaytib, kuchliroq fikr bildiradi — ruju'.", p="p3"),
 mc("Uchinchi baytning asosiy badiiy san'ati qaysi?",
    ["tazod", "talmeh", "ruju'", "iyhom"],
    "Visol — firoq, bir nafas — yillar, shirin — zahar zidlantirilgan.", p="p3"),
 mc("To'rtinchi baytdagi maqol va bayt mazmuni qaysi javobda to'g'ri ko'rsatilgan?",
    ["«Yaxshidan bog' qoladi, yomondan dog'» maqoli; lirik qahramon vafo ekib, uning samarasini ko'rgan", "«Sabr tagi — sariq oltin» maqoli; lirik qahramon sabr qilmagan", "«Yaxshidan bog' qoladi, yomondan dog'» maqoli; lirik qahramon vafo qilmaganidan afsuslanadi", "Baytda maqol yo'q, faqat tashbeh qo'llangan"],
    "Maqol keltirilgan (irsoli masal), «vafo bog'i... bir olam bo'ldi» — mehnati samara bergan.", p="p3"),
 match("Shoirlarni asarlari bilan moslashtiring.",
    ["Lutfiy", "Sayfi Saroyi", "Durbek", "Nosiruddin Rabg'uziy"],
    ["«Gul va Navro'z»", "«Suhayl va Guldursun»", "«Yusuf va Zulayho»", "«Qissasi Rabg'uziy»"], ["«Lison ut-tayr»", "«Boburnoma»"],
    "«Lison ut-tayr» — Navoiyniki, «Boburnoma» — Boburniki."),
 match("Tinish belgilarini qo'llanish o'rni bilan moslashtiring.",
    ["vergul", "ikki nuqta", "tire", "qo'shtirnoq"],
    ["kirish so'zdan keyin", "umumlashtiruvchi so'zdan keyin, uyushiq bo'laklardan oldin", "ot bilan ifodalangan ega va kesim orasida", "ko'chirma gapni ajratishda"],
    ["so'roq gapning oxirida", "darak gapning oxirida"],
    "Ortiqcha javoblar — so'roq belgisi va nuqtaning o'rni."),
 match("So'zlarni yasalish usuli bilan moslashtiring.",
    ["paxtakor", "toshbaqa", "ota-ona", "BMT"],
    ["qo'shimcha qo'shish orqali", "so'zlarni qo'shish orqali", "juftlash orqali", "qisqartirish orqali"], ["takrorlash orqali", "ma'no ko'chishi orqali"],
    "Paxta + -kor; tosh + baqa; ota + ona; Birlashgan Millatlar Tashkiloti."),
 op("Gapni tahlil qiling.", "Gapdagi ega guruhini aniqlang.", "kitob o'qigan bola",
    "Ega guruhidagi sifatdoshni toping va uning qo'shimchasini ko'rsating.", "o'qigan, -gan", ctx="Kitob o'qigan bola aqlli bo'ladi.",
    acca=["kitob o'qigan bola"]),
 op("So'zlarni tahlil qiling.", "Har bir so'zning o'zagi va yasovchi qo'shimchasini ko'rsating.", "uchra-sh-uv (-sh, -uv), yoz-uvchi (-uvchi), bil-im (-im)",
    "Bu so'zlar qaysi turkumdan qaysi turkumga yasalgan?", "fe'ldan ot yasalgan", ctx="uchrashuv, yozuvchi, bilim",
    accb=["fe'ldan ot", "fe'ldan ot yasalgan"]),
 op("Qo'shma gapni tahlil qiling.", "Ergash gapni toping.", "chunki kuchli qor yog'di",
    "Ergash gapning turini aniqlang.", "sabab ergash gap", ctx="Maktab yopildi, chunki kuchli qor yog'di.",
    acca=["chunki kuchli qor yog'di", "kuchli qor yog'di"], accb=["sabab", "sabab ergash gap"]),
 op("Maqolni tahlil qiling.", "Maqolda nimalar qarshi qo'yilgan?", "oltin — duo; olma — ol",
    "Maqol mazmunini izohlang.", "Boylikdan ko'ra odamlarning duosi va hurmati qimmatliroq.", ctx="Oltin olma, duo ol."),
 op("Baytni tahlil qiling.", "Baytning mazmunini izohlang.",
    "Xalq g'amini yemaydigan, boshqalar dardiga befarq odamni odam dema — haqiqiy inson el tashvishi bilan yashaydi.",
    "Baytdagi qofiyadosh so'zlarni aniqlang.", "odami — g'ami",
    ctx="Odami ersang, demagil odami,\nOniki yo'q xalq g'amidin g'ami.\n\n(Alisher Navoiy, «Hayrat ul-abror»)",
    accb=["odami - g'ami", "odami, g'ami", "odami va g'ami", "odami — g'ami"]),
 op("Qo'shma gapni tahlil qiling.", "Qo'shma gap nechta sodda gapdan tuzilgan?", "uchta",
    "Qo'shma gapning turini aniqlang.", "bog'lovchisiz qo'shma gap", ctx="Bahor keldi, daraxtlar gulladi, qushlar sayradi.",
    acca=["uchta", "3", "uch"], accb=["bog'lovchisiz", "bog'lovchisiz qo'shma gap"]),
 op("Gapni tahlil qiling.", "Gapdagi ko'chma ma'noda qo'llangan birikmalarni ko'rsating.", "ko'nglimni ko'tardi; ish oldinga siljimadi",
    "Qismlarni bog'lagan bog'lovchi va uning turini aniqlang.", "lekin — zidlov bog'lovchisi",
    ctx="Uning gaplari ko'nglimni ko'tardi, lekin ish oldinga siljimadi.", accb=["lekin, zidlov", "lekin — zidlov bog'lovchisi", "lekin zidlov bog'lovchisi"]),
 op("So'zni tahlil qiling.", "«Darvozabon» so'zi qanday yasalgan?", "darvoza + -bon: qo'shimcha orqali yasalgan ot",
    "Shu qo'shimcha bilan yasalgan yana ikkita so'z yozing.", "bog'bon, posbon (saroybon, darbon)", ctx="Darvozabon to'pni ushlab qoldi."),
 op("Hamid Olimjon ijodiga oid savollarga javob bering.", "«Oygul bilan Baxtiyor» asari qaysi janrda yozilgan?", "doston (ertak-doston)",
    "Asar qanday manbaga asoslangan?", "xalq ertaklari va afsonalariga", acca=["doston", "ertak-doston", "ertak doston"]),
 essay("Ba'zilar ijtimoiy tarmoqlar yoshlarning dunyoqarashini kengaytiradi va bilim olishga yordam beradi, deydi. Boshqalar esa ular vaqtni o'g'irlaydi va jonli muloqotni kamaytiradi, deb hisoblaydi.\n\nSizningcha, ijtimoiy tarmoqlar yoshlarga ko'proq foyda keltiradimi yoki zarar? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(4, "Saksovul — cho'l posboni", P, Q)
