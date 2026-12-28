# Daily English A1: har darsga qo'shimcha 5 ta gap (tugunning 2- va 3-darslari uchun).
# Tartib daily_course.py dagi bo'lim va darslar tartibiga mos.
MORE_A1 = [
  [  # Salomlashish
    [("Hello, Tom!", "Salom, Tom!"), ("Yes, thank you.", "Ha, rahmat."), ("Goodbye, Anna!", "Xayr, Anna!"), ("No, please.", "Yo'q, iltimos."), ("Hi! Yes, I am Ali.", "Salom! Ha, men Aliman.")],
    [("Good morning, Tom.", "Xayrli tong, Tom."), ("Sorry, my friend.", "Kechir, do'stim."), ("Thank you, Anna!", "Rahmat, Anna!"), ("Good night!", "Xayrli tun!"), ("Good evening, my friend.", "Xayrli kech, do'stim.")],
    [("What is my name?", "Mening ismim nima?"), ("Your name is Ali.", "Sizning ismingiz Ali."), ("My name is Tom.", "Mening ismim Tom."), ("Nice to meet you, Anna.", "Tanishganimdan xursandman, Anna."), ("Hello, what is your name?", "Salom, ismingiz nima?")],
    [("How are you, Tom?", "Qalaysiz, Tom?"), ("I am fine.", "Men yaxshiman."), ("I am good, and you?", "Men yaxshiman, sizchi?"), ("Good morning, how are you?", "Xayrli tong, qalaysiz?"), ("You are good.", "Siz yaxshisiz.")],
  ],
  [  # Men haqimda
    [("They are students.", "Ular talabalar."), ("He is my friend.", "U mening do'stim."), ("We are students.", "Biz talabamiz."), ("She is a student.", "U talaba."), ("I am Ali, and he is Tom.", "Men Aliman, u esa Tom.")],
    [("Where is Tashkent?", "Toshkent qayerda?"), ("He is from Uzbekistan.", "U O'zbekistondan."), ("Uzbekistan is a big country.", "O'zbekiston katta mamlakat."), ("They are from Tashkent.", "Ular Toshkentdan."), ("Where is your city?", "Shahringiz qayerda?")],
    [("I am a teacher.", "Men o'qituvchiman."), ("He is a cook.", "U oshpaz."), ("Is she a doctor?", "U shifokormi?"), ("My job is good.", "Mening ishim yaxshi."), ("He is not a driver.", "U haydovchi emas.")],
    [("I have three friends.", "Mening uchta do'stim bor."), ("He is five.", "U besh yoshda."), ("Two, five, seven!", "Ikki, besh, yetti!"), ("She has two brothers.", "Uning ikkita akasi bor."), ("I am seven.", "Men yetti yoshdaman.")],
  ],
  [  # Oila
    [("This is my family.", "Bu mening oilam."), ("My father is a doctor.", "Otam shifokor."), ("My mother is a teacher.", "Onam o'qituvchi."), ("I love my parents.", "Men ota-onamni yaxshi ko'raman."), ("This family is big.", "Bu oila katta.")],
    [("I have a sister.", "Mening opam bor."), ("My brother is small.", "Ukam kichkina."), ("This is my daughter.", "Bu mening qizim."), ("The baby is my son.", "Chaqaloq mening o'g'lim."), ("Her brother is a student.", "Uning akasi talaba.")],
    [("My grandmother is old.", "Buvim keksa."), ("His father is young.", "Uning otasi yosh."), ("I love my grandfather.", "Men bobomni yaxshi ko'raman."), ("This is his grandmother.", "Bu uning buvisi."), ("Her grandfather is a driver.", "Uning bobosi haydovchi.")],
    [("He has a dog.", "Uning iti bor."), ("The cat is small.", "Mushuk kichkina."), ("I have a fish.", "Mening baliqim bor."), ("Do you have a cat?", "Mushukingiz bormi?"), ("The bird is blue.", "Qush ko'k.")],
  ],
  [  # Ovqat
    [("I like apples.", "Men olmani yoqtiraman."), ("This is a banana.", "Bu banan."), ("She eats an orange.", "U apelsin yeydi."), ("The grapes are good.", "Uzum yaxshi."), ("I eat a melon.", "Men qovun yeyman.")],
    [("She drinks water.", "U suv ichadi."), ("Tea, please.", "Choy, iltimos."), ("I do not drink coffee.", "Men qahva ichmayman."), ("He wants milk.", "U sut xohlaydi."), ("Do you want juice?", "Sharbat xohlaysizmi?")],
    [("I like rice.", "Men guruchni yoqtiraman."), ("He wants an egg.", "U tuxum xohlaydi."), ("We like meat.", "Biz go'shtni yoqtiramiz."), ("Do you want bread?", "Non xohlaysizmi?"), ("She does not like eggs.", "U tuxumni yoqtirmaydi.")],
    [("We eat breakfast.", "Biz nonushta qilamiz."), ("Dinner is delicious.", "Kechki ovqat mazali."), ("Are you hungry?", "Ochmisiz?"), ("I eat lunch at school.", "Men maktabda tushlik qilaman."), ("The bread is delicious.", "Non mazali.")],
  ],
  [  # Vaqt
    [("I have twelve books.", "Mening o'n ikkita kitobim bor."), ("How many students?", "Nechta talaba?"), ("He is fifteen.", "U o'n besh yoshda."), ("Twenty apples, please.", "Yigirmata olma, iltimos."), ("What is your number?", "Raqamingiz nechchi?")],
    [("It is late now.", "Hozir kech."), ("It is ten o'clock.", "Soat o'n."), ("One hour, please.", "Bir soat, iltimos."), ("What time is it now?", "Hozir soat necha?"), ("He is late.", "U kechikdi.")],
    [("Today is Sunday.", "Bugun yakshanba."), ("Tomorrow is Monday.", "Ertaga dushanba."), ("I like Friday.", "Men jumani yoqtiraman."), ("See you on Monday.", "Dushanbada ko'rishamiz."), ("This week is good.", "Bu hafta yaxshi.")],
    [("It is cold today.", "Bugun sovuq."), ("Summer is hot.", "Yoz issiq."), ("I like winter.", "Men qishni yoqtiraman."), ("The rain is cold.", "Yomg'ir sovuq."), ("Is it hot today?", "Bugun issiqmi?")],
  ],
  [  # Uy
    [("This is my house.", "Bu mening uyim."), ("The kitchen is small.", "Oshxona kichkina."), ("He is in the bathroom.", "U hammomda."), ("My room is big.", "Mening xonam katta."), ("Where is the kitchen?", "Oshxona qayerda?")],
    [("The car is black.", "Mashina qora."), ("I like blue.", "Men ko'kni yoqtiraman."), ("The bird is green.", "Qush yashil."), ("My phone is white.", "Telefonim oq."), ("Red is my colour.", "Qizil mening rangim.")],
    [("The cat is on the bed.", "Mushuk karavot ustida."), ("Open the door, please.", "Eshikni oching, iltimos."), ("There is a table in the kitchen.", "Oshxonada stol bor."), ("Close the window.", "Derazani yoping."), ("There is a chair in my room.", "Xonamda stul bor.")],
    [("There is a book on the bed.", "Karavot ustida kitob bor."), ("The cat is under the table.", "Mushuk stol tagida."), ("There are two lamps.", "Ikkita chiroq bor."), ("Is there a phone?", "Telefon bormi?"), ("There is no bread.", "Non yo'q.")],
  ],
  [  # Kun tartibi
    [("I wash my face.", "Men yuzimni yuvaman."), ("She gets up at six.", "U oltida turadi."), ("We go to school.", "Biz maktabga boramiz."), ("I get up every day at seven.", "Men har kuni yettida turaman."), ("He goes to school at eight.", "U sakkizda maktabga boradi.")],
    [("I learn English.", "Men ingliz tilini o'rganaman."), ("He reads every day.", "U har kuni o'qiydi."), ("We study at school.", "Biz maktabda o'qiymiz."), ("She writes a book.", "U kitob yozadi."), ("Do you work?", "Siz ishlaysizmi?")],
    [("We play football.", "Biz futbol o'ynaymiz."), ("I often watch films.", "Men tez-tez film ko'raman."), ("She likes music.", "U musiqani yoqtiradi."), ("He watches football.", "U futbol tomosha qiladi."), ("Do you often play football?", "Siz tez-tez futbol o'ynaysizmi?")],
    [("I cook dinner.", "Men kechki ovqat pishiraman."), ("She comes home at five.", "U beshda uyga keladi."), ("We are tired.", "Biz charchadik."), ("I never cook.", "Men hech qachon ovqat pishirmayman."), ("I sleep in the evening.", "Men kechqurun uxlayman.")],
  ],
  [  # Shaharda
    [("The park is near the bank.", "Bog' bankka yaqin."), ("Where is the hospital?", "Kasalxona qayerda?"), ("I go to the park.", "Men bog'ga boraman."), ("The shop is on this street.", "Do'kon shu ko'chada."), ("Is the bank near?", "Bank yaqinmi?")],
    [("I go by car.", "Men mashinada boraman."), ("The bus is late.", "Avtobus kechikdi."), ("We go to school by metro.", "Biz maktabga metroda boramiz."), ("The train is fast.", "Poyezd tez."), ("Is this your taxi?", "Bu sizning taksingizmi?")],
    [("Turn right.", "O'ngga buriling."), ("Excuse me, where is the park?", "Kechirasiz, bog' qayerda?"), ("It is on the left.", "U chap tomonda."), ("The bank is next to the shop.", "Bank do'kon yonida."), ("Go straight and turn left.", "To'g'ri boring va chapga buriling.")],
    [("The price is good.", "Narxi yaxshi."), ("I want to buy a phone.", "Men telefon sotib olmoqchiman."), ("How much is the bread?", "Non qancha turadi?"), ("This car is cheap.", "Bu mashina arzon."), ("I have no money.", "Pulim yo'q.")],
  ],
]
