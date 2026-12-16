// Testdan oldingi tekshiruv va to'liq ekran matnlari (inglizcha asos va o'zbekcha).
const EN = {
  "ec.title": "Let's check you're ready", "ec.sub": "A quick check so nothing gets in the way during the test.",
  "ec.ok": "Ready", "ec.warn": "Note", "ec.fail": "Problem", "ec.todo": "To check", "ec.optional": "Info",
  "ec.left": "Checks left: {n}", "ec.retry": "Try again",
  "ec.fsNote": "The test opens in full screen. Use the Exit button to leave.", "ec.fsNoteNo": "The test fills the whole window. Use the Exit button to leave.",
  "ec.net": "Internet", "ec.netRun": "Checking your connection…", "ec.netOk": "Connection is good ({ms} ms).",
  "ec.netSlow": "Connection is slow ({ms} ms). You can start, but audio may take longer to load.", "ec.netFail": "You're offline. Connect to the internet and try again.",
  "ec.sound": "Sound", "ec.soundHint": "Put on headphones, play the sound and set a comfortable volume.", "ec.soundOk": "Sound works. This volume is used in the test.",
  "ec.play": "Play sound", "ec.lr": "Left and right", "ec.volume": "Volume", "ec.heard": "Did you hear it clearly?", "ec.yes": "Yes", "ec.no": "No",
  "ec.soundTip": "Turn the volume up, check your headphones are connected and not muted, then play it again.",
  "ec.mic": "Microphone", "ec.micHint": "Allow access to your microphone.", "ec.micSay": "Say out loud: “Hello, my name is…”", "ec.micOk": "We can hear you clearly.",
  "ec.keys": "Keyboard", "ec.keysHint": "Type “{s}” to check your keyboard.", "ec.keysOk": "Keyboard works.",
  "ec.keysCyr": "Your keyboard is set to Cyrillic. Switch it to English (Latin).",
  "ec.screen": "Screen", "ec.screenOk": "Your screen is big enough for the test.", "ec.screenSmall": "Small screen. A computer or tablet is more comfortable for this test.",
  "ec.lostTitle": "You left full screen", "ec.lostText": "The timer is still running. Go back to full screen to continue the test.", "ec.lostBack": "Back to full screen",
};
const UZ = {
  "ec.title": "Tayyorligingizni tekshiramiz", "ec.sub": "Test vaqtida hech narsa xalaqit bermasligi uchun qisqa tekshiruv.",
  "ec.ok": "Tayyor", "ec.warn": "Diqqat", "ec.fail": "Muammo", "ec.todo": "Tekshiring", "ec.optional": "Ma'lumot",
  "ec.left": "Yana {n} ta tekshiruv qoldi", "ec.retry": "Qayta urinish",
  "ec.fsNote": "Test to'liq ekranda ochiladi. Chiqish uchun \"Chiqish\" tugmasini bosing.", "ec.fsNoteNo": "Test butun oynani egallaydi. Chiqish uchun \"Chiqish\" tugmasini bosing.",
  "ec.net": "Internet", "ec.netRun": "Ulanish tekshirilmoqda…", "ec.netOk": "Ulanish yaxshi ({ms} ms).",
  "ec.netSlow": "Ulanish sekin ({ms} ms). Boshlash mumkin, lekin audio sekinroq yuklanishi mumkin.", "ec.netFail": "Internet yo'q. Internetga ulanib, qayta urinib ko'ring.",
  "ec.sound": "Ovoz", "ec.soundHint": "Quloqchin taqing, ovozni eshitib ko'ring va qulay balandlikni tanlang.", "ec.soundOk": "Ovoz ishlayapti. Testda shu balandlik ishlatiladi.",
  "ec.play": "Ovozni eshitish", "ec.lr": "Chap va o'ng", "ec.volume": "Ovoz balandligi", "ec.heard": "Aniq eshitdingizmi?", "ec.yes": "Ha", "ec.no": "Yo'q",
  "ec.soundTip": "Ovozni balandlating, quloqchin ulangani va ovozi o'chirilmaganini tekshiring, keyin qayta eshitib ko'ring.",
  "ec.mic": "Mikrofon", "ec.micHint": "Mikrofonga ruxsat bering.", "ec.micSay": "Ovoz chiqarib ayting: “Hello, my name is…”", "ec.micOk": "Sizni aniq eshityapmiz.",
  "ec.keys": "Klaviatura", "ec.keysHint": "Klaviaturani tekshirish uchun “{s}” deb yozing.", "ec.keysOk": "Klaviatura ishlayapti.",
  "ec.keysCyr": "Klaviaturangiz kirillchada. Uni inglizcha (lotin) ga o'tkazing.",
  "ec.screen": "Ekran", "ec.screenOk": "Ekraningiz test uchun yetarli.", "ec.screenSmall": "Ekran kichik. Bu test uchun kompyuter yoki planshet qulayroq.",
  "ec.lostTitle": "To'liq ekrandan chiqdingiz", "ec.lostText": "Vaqt to'xtamaydi. Testni davom ettirish uchun to'liq ekranga qayting.", "ec.lostBack": "To'liq ekranga qaytish",
};
export const EC = { en: EN, uz: UZ };
