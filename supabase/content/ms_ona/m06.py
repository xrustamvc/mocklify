from kit import mc, match, op, essay, passage, build

P = {
 "p1": passage("ilmiy", "Shahar daraxtlari", """
Yozning jazirama kunlarida asfalt yo'l yuzasi oltmish darajagacha qiziydi, uning yonidagi daraxt soyasida esa havo sezilarli darajada salqin bo'ladi. Buning sababi oddiy: daraxt barglari quyosh nurining katta qismini to'sib qoladi, ildiz orqali tortilgan suvni esa barg yuzasidan bug'latadi. Bug'lanish uchun issiqlik sarflanadi va atrofdagi havo soviydi. Mutaxassislar bu jarayonni shaharning "tabiiy konditsioneri" deb atashadi.

Daraxtlarning foydasi faqat salqinlik bilan cheklanmaydi. Ular havodagi chang zarralarini barglari yuzasida ushlab qoladi, yomg'ir esa bu changni yerga yuvib tushiradi. Shahar ko'chalari bo'ylab ekilgan qalin daraxtzorlar transport shovqinini ham ma'lum darajada pasaytiradi.

Biroq har qanday daraxt ham shahar sharoitiga mos kelavermaydi. Ildizi yuzada tarqaladigan turlar yo'lak plitalarini ko'tarib yuboradi, mo'rt shoxli daraxtlar esa kuchli shamolda sinib, xavf tug'diradi. Shuning uchun ko'kalamzorlashtirishda mahalliy iqlimga chidamli, suvni tejab sarflaydigan va uzoq yashaydigan turlarni tanlash muhim.

Yana bir muammo — parvarish. Yosh ko'chat ekilgandan keyingi dastlabki uch-to'rt yilda muntazam sug'orishga muhtoj bo'ladi. Ko'chat ekish aksiyalari ko'p o'tkazilsa-yu, keyingi parvarish unutilsa, ekilganlarning katta qismi qurib qoladi. Demak, shahar yashilligini bir kunlik tadbir emas, yillar davomida davom etadigan g'amxo'rlik belgilaydi.
"""),
 "p2": passage("badiiy", "Qo'shnining tandiri", """
Mahallamizda faqat Qumri xolaning tandiri qolgan edi. Boshqalar allaqachon nonni do'kondan olishga o'tgan, tandirlarini buzib, o'rniga gulzor qilishgan. Qumri xola esa har payshanba saharda tandirini qizdirar, tutuni ko'chamiz uzra ingichka ip kabi cho'zilardi.

Bir payshanba tutun ko'rinmadi. Onam xavotirlanib, meni xolanikiga yubordi. Darvoza ochiq ekan. Xola hovli o'rtasida, xamir tog'orasi yonida o'tirar, qo'llari tizzasida bo'shashib yotardi.

— Qo'lim ko'tarilmay qoldi, bolam, — dedi u kulimsirashga urinib. — Xamir bor-u, kuch yo'q.

Men nima qilishni bilmay turdim. Keyin yugurib uyga borib, onamni, opamni boshlab keldim. Ko'p o'tmay qo'shni Salim aka o'tin yorib berdi, uning o'g'li tandir og'zini tozaladi. Kimdir xamir zuvala qildi, kimdir non bezaydigan cho'pni topib keldi. Qumri xola esa o'rnidan turmay, faqat ko'rsatib turdi: "Olovni sekinroq...", "Endi yopsa bo'ladi..."

O'sha kuni non har galgidan kech pishdi. Lekin uning hidi butun ko'chaga, hatto katta yo'lgacha tarqaldi. Xola issiq nonlarni dasturxonga yoyib, har bir uyga bittadan ulashdi.

— Ko'rdingmi, — dedi u menga, — tandirni olov emas, odamlar qizdiradi.

Ertasi hafta saharda ko'chamiz uzra yana tutun ko'rindi. Faqat endi u ingichka ip emas, bir necha qo'l birga chizgan qalin chiziqdek edi.
"""),
 "p3": passage("gazal", "G'azal", """
Bahor keldi, ochildi gul, chamanga intizor ko'nglim,
Bu ne holki, guli yo'qdir, bo'lur doim figor ko'nglim.

Shamol har tong eshik qoqar, yoru do'stdin xabar keltur,
Xabar kelmas, o'zi kelmas, qolur bir intizor ko'nglim.

Ko'zim — bulut, yoshim — yomg'ir, oqar tun-kun yuzim uzra,
Xazon bo'lgan bog'dek bo'ldi, tilar fasli bahor ko'nglim.

Kelur oy ham, ketur oy ham, bu dunyo bir karvonsaroy,
Vafo topmas o'tar xalqdan, topar faqat g'ubor ko'nglim.

Orif, sabr et, kelur bir kun quyosh yanglig' visol tongi,
O'shal tongda bo'lur, albatta, sururdin bahor ko'nglim.
""", "Mashq uchun mumtoz uslubda yozilgan g'azal (taxallus — Orif)."),
}

Q = [
 mc("Imloviy jihatdan to'g'ri yozilgan so'zlar qatorini aniqlang.",
    ["ma'no, ta'lim, san'at, mas'uliyat", "mano, ta'lim, san'at, masuliyat", "ma'no, talim, sanat, mas'uliyat", "ma'no, ta'lim, sana't, ma'suliyat"],
    "Tutuq belgisi o'zlashma so'zlarda o'z o'rnida yoziladi: ma'no, ta'lim, san'at, mas'uliyat."),
 mc("Qaysi qatorda egalik qo'shimchasi qo'shilganda unli tushib qolishi to'g'ri aks etgan?",
    ["o'g'li, ko'ngli, burni, singlisi", "o'g'ili, ko'ngli, burni, singlisi", "o'g'li, ko'ngili, burini, singlisi", "o'g'li, ko'ngli, burni, singilisi"],
    "O'g'il, ko'ngil, burun, singil so'zlariga egalik qo'shimchasi qo'shilganda ikkinchi bo'g'indagi unli tushadi."),
 mc("Qaysi gapda «og'ir» so'zi ko'chma ma'noda qo'llangan?",
    ["Bu og'ir xabar uni qayg'uga soldi.", "Og'ir sumkani zinadan ko'tardik.", "Og'ir toshni ikki kishi siljitdi.", "Yuk mashinasi og'ir yuk ortib ketdi."],
    "Xabarning og'irligi — vazn emas, ruhiy ta'sir: ko'chma ma'no."),
 mc("Qaysi juftlik omonimlarga misol bo'ladi?",
    ["ot (hayvon) — ot (ism)", "katta — kichik", "chiroyli — go'zal", "kitob — kitobxon"],
    "Shakli bir xil, ma'nosi bog'liq bo'lmagan so'zlar — omonimlar."),
 mc("Ilmiy uslubga xos gapni aniqlang.",
    ["Fotosintez jarayonida yashil o'simliklar karbonat angidridni yutib, kislorod ajratadi.", "Voy-bo'y, bunaqasini ko'rmagan ekanman!", "Ko'klam o'zining yashil gilamini to'shadi.", "Ertaga barvaqt kelasanmi, a?"],
    "Atamalar (fotosintez, karbonat angidrid) va aniq bayon — ilmiy uslub belgisi."),
 mc("Qaysi gapda so'z noo'rin qo'llangani sababli uslubiy xato bor?",
    ["Yig'ilishda mehmonlar o'zaro bahslashib, iliq suhbat qurishdi.", "Yig'ilishda mehmonlar o'zaro iliq suhbat qurishdi.", "Mehmonlar yig'ilishdan so'ng tarqalishdi.", "Suhbat samimiy ruhda o'tdi."],
    "«Bahslashib» va «iliq suhbat» mazmunan bir-biriga zid: so'z noo'rin tanlangan."),
 mc("Qaysi gapda ravishdosh qatnashgan?",
    ["Bola yugurib kelib, onasini quchoqladi.", "Yugurgan bola yiqilib tushdi.", "Yugurish sog'liq uchun foydali.", "Men har kuni yuguraman."],
    "Yugurib, kelib — -(i)b qo'shimchali ravishdoshlar. Yugurgan — sifatdosh, yugurish — harakat nomi."),
 mc("Shart maylidagi fe'lni toping.",
    ["o'qisang", "o'qi", "o'qimoqchi", "o'qidi"],
    "-sa qo'shimchasi shart maylini hosil qiladi."),
 mc("Chiqish kelishigidagi so'zni aniqlang.",
    ["shahardan", "shaharga", "shaharda", "shaharni"],
    "Chiqish kelishigi -dan qo'shimchasi bilan shakllanadi."),
 mc("«Do'stim menga qiziqarli kitob sovg'a qildi» gapidagi «qiziqarli» so'zi qaysi gap bo'lagi?",
    ["aniqlovchi", "hol", "to'ldiruvchi", "kesim"],
    "«Qanday kitob?» so'rog'iga javob bo'ladi — aniqlovchi."),
 mc("Bog'lovchisiz qo'shma gapni aniqlang.",
    ["Qor yog'di, hamma yoq oppoq bo'ldi.", "Qor yog'di va hamma yoq oppoq bo'ldi.", "Qor yoqqani uchun hamma yoq oppoq bo'ldi.", "Qor yog'sa, hamma yoq oppoq bo'ladi."],
    "Qismlar faqat ohang va vergul bilan bog'langan — bog'lovchisiz qo'shma gap."),
 mc("Qaysi gapda undalma to'g'ri ajratilgan?",
    ["Aziz do'stlar, bugun sizlarni bayram bilan tabriklayman.", "Aziz do'stlar bugun, sizlarni bayram bilan tabriklayman.", "Aziz, do'stlar bugun sizlarni bayram bilan tabriklayman.", "Aziz do'stlar bugun sizlarni bayram, bilan tabriklayman."],
    "Undalma (aziz do'stlar) gapning boshqa qismidan vergul bilan ajratiladi."),
 mc("«Mehrobdan chayon» romanining muallifi kim?",
    ["Abdulla Qodiriy", "Oybek", "Cho'lpon", "Said Ahmad"],
    "«Mehrobdan chayon» — Abdulla Qodiriyning ikkinchi romani."),
 mc("Besh misrali bandlardan tashkil topgan she'riy shakl qanday ataladi?",
    ["muxammas", "musaddas", "murabba'", "ruboiy"],
    "Muxammas — beshlik; musaddas — oltilik; murabba' — to'rtlik bandlar."),
 mc("O'zbek adabiyotidagi birinchi drama hisoblangan «Padarkush» asarining muallifi kim?",
    ["Mahmudxo'ja Behbudiy", "Abdurauf Fitrat", "Hamza Hakimzoda Niyoziy", "Abdulla Avloniy"],
    "«Padarkush» — Behbudiy dramasi."),
 mc("Bir-biriga zid tushunchalarni qarama-qarshi qo'yishga asoslangan badiiy san'at qaysi?",
    ["tazod", "tashbeh", "talmeh", "tanosub"],
    "Tazod — zidlash san'ati."),
 mc("Qaysi qatorda faqat Abdulla Qahhor asarlari berilgan?",
    ["«Sarob», «Sinchalak», «O'g'ri»", "«Sarob», «Ufq», «O'g'ri»", "«Sinchalak», «Kecha va kunduz», «Bemor»", "«Dahshat», «Qutlug' qon», «Sarob»"],
    "«Ufq» — Said Ahmad, «Kecha va kunduz» — Cho'lpon, «Qutlug' qon» — Oybek."),
 mc("Matnga ko'ra, daraxt soyasi nima sababdan salqin bo'ladi?",
    ["barglar nurni to'sadi va suvni bug'latib, havoni sovitadi", "daraxt tanasi issiqlikni yerga o'tkazadi", "soyada shamol doim kuchli esadi", "daraxt ildizlari havoni sovitadi"],
    "Birinchi xatboshida ikki sabab ko'rsatilgan.", p="p1"),
 mc("Matnda «tabiiy konditsioner» deb nima nazarda tutilgan?",
    ["daraxtning bug'lanish orqali havoni sovitishi", "shahardagi favvoralar", "shamolning salqin oqimi", "yomg'irning changni yuvishi"],
    "Bug'lanish uchun issiqlik sarflanib, havo soviydi — shu jarayon shunday atalgan.", p="p1"),
 mc("Matnga ko'ra, qaysi daraxtlar shahar uchun noqulay?",
    ["ildizi yuzada tarqaladigan va shoxlari mo'rt turlar", "mahalliy iqlimga chidamli turlar", "suvni tejab sarflaydigan turlar", "uzoq yashaydigan turlar"],
    "Uchinchi xatboshi.", p="p1"),
 mc("Ko'chat ekish aksiyalari natija bermasligining sababi nima deb ko'rsatilgan?",
    ["ekilgandan keyingi parvarishning unutilishi", "ko'chatlarning qimmatligi", "aksiyalarning kam o'tkazilishi", "shahar havosining ifloslanishi"],
    "To'rtinchi xatboshi.", p="p1"),
 mc("Matnning asosiy fikrini aniqlang.",
    ["Shahar yashilligi to'g'ri tanlangan turlar va yillar davomidagi parvarishga bog'liq", "Shaharda daraxtlarni kamaytirish kerak", "Ko'chat ekish aksiyalari eng samarali yo'l", "Daraxtlar faqat shovqinni pasaytiradi"],
    "Yakuniy gap: shahar yashilligini «yillar davomida davom etadigan g'amxo'rlik belgilaydi».", p="p1"),
 mc("Mahallada nima uchun faqat Qumri xolaning tandiri qolgan edi?",
    ["boshqalar nonni do'kondan olishga o'tib, tandirlarini buzishgan", "boshqa tandirlar zilziladan buzilgan", "boshqalarga tandir qurish taqiqlangan", "Qumri xola boshqalarnikini sotib olgan"],
    "Hikoya boshida aytilgan.", p="p2"),
 mc("Tutun ko'rinmagan kuni Qumri xola qanday holatda edi?",
    ["qo'li ko'tarilmay, xamir yonida bo'shashib o'tirardi", "uyda yo'q edi", "qo'shnisi bilan janjallashgan edi", "nonni allaqachon yopib bo'lgan edi"],
    "«Qo'lim ko'tarilmay qoldi» degan.", p="p2"),
 mc("«Tandirni olov emas, odamlar qizdiradi» gapining ma'nosi nima?",
    ["an'anani odamlarning birdamligi va mehri yashatadi", "tandirni yoqish uchun ko'p o'tin kerak", "olov tandir uchun zararli", "nonni faqat ko'p kishi yopa oladi"],
    "Qo'shnilarning yordami tandirni qayta «tiriltirdi».", p="p2"),
 mc("Hikoya oxiridagi tutunning «qalin chiziq»qa o'xshatilishi nimani bildiradi?",
    ["endi tandir atrofida ko'pchilik birlashganini", "o'tin yomon yonganini", "Qumri xolaning kasali og'irlashganini", "tandir yangidan qurilganini"],
    "Avval ingichka ip — yolg'iz odam, endi bir necha qo'l chizgan chiziq — jamoa.", p="p2"),
 mc("Hikoyaning g'oyasini toping.",
    ["Qo'shnichilik va birdamlik an'analarni saqlab qoladi", "Do'kon noni uy nonidan afzal", "Keksalar og'ir ishni qilmasligi kerak", "Payshanba kuni non yopish odat emas"],
    "Butun hikoya mahalla ahlining bir-biriga yordami haqida.", p="p2"),
 mc("G'azalning radifini aniqlang.",
    ["ko'nglim", "intizor", "bahor", "figor"],
    "Har bayt oxirida takrorlanuvchi «ko'nglim» — radif.", p="p3"),
 mc("Uchinchi baytning birinchi misrasida qaysi san'at qo'llangan?",
    ["istiora/tashbeh: ko'z bulutga, yosh yomg'irga o'xshatilgan", "talmeh", "tajohuli orif", "ruju'"],
    "Ko'z — bulut, yosh — yomg'ir: o'xshatish asosidagi tasvir.", p="p3"),
 mc("Ikkinchi baytda shamolga murojaat qilinishi qaysi san'atga misol?",
    ["tashxis (jonlantirish)", "tazod", "mubolag'a", "tanosub"],
    "Shamol eshik qoqadi, xabar keltirishi so'raladi — jonlantirish.", p="p3"),
 mc("To'rtinchi baytda dunyo nimaga o'xshatilgan va bu bilan nima demoqchi?",
    ["karvonsaroyga: dunyo o'tkinchi, odamlar kelib-ketadi", "bog'ga: dunyo doim gullab turadi", "daryoga: dunyo cheksiz", "tog'ga: dunyo mustahkam"],
    "«Bu dunyo bir karvonsaroy» — dunyoning o'tkinchiligi.", p="p3"),
 mc("Maqta'ning mazmunini to'g'ri ifodalagan javobni toping.",
    ["shoir o'zini sabrga chorlab, visol tongi albatta kelishiga ishonadi", "shoir umidini butunlay uzadi", "shoir yorni unutishga qaror qiladi", "shoir bahor faslidan nolib, kuzni maqtaydi"],
    "«Sabr et, kelur bir kun... visol tongi».", p="p3"),
 match("Asarlarni mualliflari bilan moslashtiring.",
    ["«Ulug'bek xazinasi»", "«Ikki eshik orasi»", "«Yulduzli tunlar»", "«Ufq»"],
    ["Odil Yoqubov", "O'tkir Hoshimov", "Pirimqul Qodirov", "Said Ahmad"], ["Tog'ay Murod", "Hamid Olimjon"],
    "Ortiqcha: Tog'ay Murod, Hamid Olimjon."),
 match("Kelishiklarni ularning qo'shimchalari bilan moslashtiring.",
    ["qaratqich kelishigi", "tushum kelishigi", "o'rin-payt kelishigi", "jo'nalish kelishigi"],
    ["-ning", "-ni", "-da", "-ga"], ["-dan", "-lar"],
    "-dan — chiqish kelishigi, -lar — ko'plik qo'shimchasi."),
 match("Badiiy san'atlarni misollar bilan moslashtiring.",
    ["tashbeh", "tazod", "mubolag'a", "tashxis"],
    ["Qizning yuzi oydek nur sochardi.", "Do'st achitib gapirar, dushman — kuldirib.", "Ko'z yoshim daryo bo'lib oqdi.", "Daraxtlar shamolda bosh egib salom berdi."],
    ["Majlis soat o'nda boshlandi.", "Kitob — bilim manbai."], "Ortiqcha javoblarda badiiy san'at yo'q."),
 op("Gapni tahlil qiling.", "Gapdagi kirish so'zni toping.", "shubhasiz",
    "Kirish so'z qanday ma'noni ifodalaydi?", "ishonch, qat'iylikni", ctx="Shubhasiz, bu ish o'z vaqtida yakunlanadi.",
    acca=["shubhasiz"], accb=["ishonch", "qat'iylik", "ishonchni"]),
 op("Gapni tahlil qiling.", "Gapning kesimini aniqlang.", "o'qishga kirmoqchi",
    "Kesim qaysi fe'l shaklida? (mayl)", "maqsad mayli (-moqchi)", ctx="Akam kelgusi yil universitetda o'qishga kirmoqchi.",
    acca=["o'qishga kirmoqchi", "kirmoqchi"], accb=["maqsad mayli", "maqsad"]),
 op("So'zni tarkibiga ko'ra tahlil qiling.", "So'zni morfemalarga ajrating.", "ish-chi-lar-dan",
    "So'z yasovchi qo'shimchani va u yasagan so'zni yozing.", "-chi; ishchi", ctx="ishchilardan",
    acca=["ish-chi-lar-dan", "ish+chi+lar+dan"]),
 op("Frazeologizmni izohlang.", "Iboraning ma'nosini yozing.", "juda ko'p gapirdi, ko'p ezmalandi",
    "Iboraga zid ma'noli ibora yozing.", "og'ziga talqon solganday; tili kalimaga kelmadi", ctx="U majlisda «og'zi-og'ziga tegmay» gapirdi."),
 op("Baytni tahlil qiling.", "Baytda qanday g'oya ilgari surilgan?",
    "Haqiqiy inson xalq g'amini yeydigan kishidir; xalq dardi bilan yashamagan odamni odam deb bo'lmaydi.",
    "Baytda takrorlangan so'z va u yaratgan badiiy san'atni ko'rsating.", "«odami» so'zi — takrir (so'z takrori)",
    ctx="Odami ersang, demagil odami,\nOnikim yo'q xalq g'amidin g'ami.\n\n(Alisher Navoiy)"),
 op("Maqolni tahlil qiling.", "Maqolda qanday fikr ilgari surilgan?", "Kam-kamdan o'rganib borgan inson donoga aylanadi; oz-oz to'plangan narsa ko'payadi.",
    "Maqolda qo'llangan badiiy san'atni aniqlang.", "tashbeh/tanosub: ilm o'rganish qatralarning daryoga aylanishiga o'xshatilgan",
    ctx="Oz-oz o'rganib dono bo'lur, qatra-qatra yig'ilib daryo bo'lur."),
 op("Gapni tinish belgilari bilan to'g'ri yozing.", "Gapni tinish belgilari bilan ko'chiring.",
    "Bozordan meva-cheva: olma, uzum, anor sotib oldik.", "Ikki nuqta nima sababdan qo'yildi?", "uyushiq bo'laklardan oldin umumlashtiruvchi so'z (meva-cheva) kelgani uchun",
    ctx="Bozordan meva-cheva olma uzum anor sotib oldik"),
 op("So'zlarni tahlil qiling.", "So'zlar qanday munosabatda?", "sinonimlar (ma'nodosh so'zlar)",
    "Ulardan qaysi biri kitobiy uslubga xos?", "chehra", ctx="yuz — bet — chehra — aft",
    acca=["sinonim", "sinonimlar", "ma'nodosh"], accb=["chehra"]),
 op("Mumtoz adabiyotga oid savollarga javob bering.", "Nodiraning ikkinchi taxallusini yozing.", "Komila",
    "Nodira qaysi xonlikning hukmdori Umarxonning rafiqasi bo'lgan?", "Qo'qon xonligi", acca=["komila"], accb=["qo'qon", "qo'qon xonligi"]),
 essay("Ba'zilar maktab o'quvchilari uchun yozgi ta'til davomida ham majburiy darslar tashkil etish kerak, deb hisoblaydi. Boshqalar esa ta'til bolaning dam olishi va qiziqishlariga vaqt ajratishi uchun berilgan, deydi.\n\nSizningcha, yozgi ta'tilda o'quvchilar uchun majburiy mashg'ulotlar kerakmi? Ikki tomon fikrini dalillar bilan yoritib, o'z munosabatingizni bildiring."),
]

MOCK = build(6, "Shahar daraxtlari", P, Q)
