import { createContext, useContext, useState } from "react";

// Matnlar. Asosiy til — ingliz, ikkinchisi — o'zbek. Yangi til qo'shish: shu obyektga yangi kalit.
const DICT = {
  en: {
    "lang.name": "English",
    "auth.signin.title": "Welcome back",
    "auth.signin.sub": "Sign in to pick up where you left off.",
    "auth.signin.cta": "Sign in",
    "auth.signup.title": "Create your account",
    "auth.signup.sub": "It's free and takes about a minute.",
    "auth.signup.cta": "Create account",
    "auth.reset.title": "Reset your password",
    "auth.reset.sub": "Enter your email and we'll send you a link to set a new one.",
    "auth.reset.cta": "Send link",
    "auth.google": "Continue with Google",
    "auth.or": "or with email",
    "auth.role": "I'm joining as",
    "auth.student": "Student",
    "auth.student.text": "Learn and prepare for exams",
    "auth.teacher": "Teacher",
    "auth.teacher.text": "Run groups and give assignments",
    "auth.name": "Full name",
    "auth.email": "Email",
    "auth.password": "Password",
    "auth.password.ph": "At least 6 characters",
    "auth.forgot": "Forgot password?",
    "auth.wait": "Please wait…",
    "auth.toSignup": "New to Mocklify?",
    "auth.toSignup.link": "Create an account",
    "auth.toSignin": "Already have an account?",
    "auth.toSignin.link": "Sign in",
    "auth.back": "Back to sign in",
    "auth.legal": "By continuing, you agree to our Terms and Privacy Policy.",
    "auth.sent.reset": "Check your inbox. We've sent you a reset link.",
    "auth.sent.confirm": "We've sent a confirmation link to {email}. Open it to finish signing up.",
    "auth.resend": "Resend email",
    "auth.resent": "Email sent again.",
    "err.credentials": "That email and password don't match. Check them and try again.",
    "err.unconfirmed": "Your email isn't confirmed yet. Open the link we sent you.",
    "err.exists": "There's already an account with this email. Sign in instead.",
    "side.title": "Languages, school subjects and exam prep in one app",
    "side.text": "Short daily lessons and full mock exams for IELTS, CEFR, SAT, DTM and more.",
    "pv.lang": "English, A1",
    "pv.lang.q": "How do you say \"Salom\"?",
    "pv.math": "Maths, grade 9",
    "pv.exam": "IELTS mock",
    "pv.exam.score": "Band 6.5",
    "pv.correct": "Correct",
    "tracks": ["IELTS", "CEFR", "SAT", "DTM", "English", "Russian", "Maths", "Physics", "Chemistry"],
    "ob.hi": "Hi, {name}",
    "ob.hi.anon": "Hi there",
    "ob.sub": "Two quick questions and you're in.",
    "ob.goals": "What brings you here?",
    "ob.goals.hint": "Pick one or more",
    "ob.exam": "Prepare for an exam",
    "ob.exam.text": "IELTS, CEFR, SAT, national certificate, DTM",
    "ob.language": "Learn a language",
    "ob.language.text": "English, Russian, Korean",
    "ob.subject": "Study school subjects",
    "ob.subject.text": "Maths, physics, chemistry and more",
    "ob.teacher.note": "Teacher accounts are activated after an admin review. Until then you can use Mocklify as a student.",
    "ob.cta": "Start learning",
    "ob.saving": "Saving…",
    "rp.title": "Set a new password",
    "rp.sub": "Choose a new password, then you'll be signed in.",
    "rp.new": "New password",
    "rp.save": "Save password",
    "rp.expired": "This link has expired or isn't valid.",
    "rp.again": "Request a new link",
  },
  uz: {
    "lang.name": "O'zbekcha",
    "auth.signin.title": "Xush kelibsiz",
    "auth.signin.sub": "Kiring va to'xtagan joyingizdan davom eting.",
    "auth.signin.cta": "Kirish",
    "auth.signup.title": "Hisob yaratish",
    "auth.signup.sub": "Bepul, bir daqiqa vaqt oladi.",
    "auth.signup.cta": "Hisob yaratish",
    "auth.reset.title": "Parolni tiklash",
    "auth.reset.sub": "Emailingizni yozing, yangi parol o'rnatish havolasini yuboramiz.",
    "auth.reset.cta": "Havolani yuborish",
    "auth.google": "Google bilan davom etish",
    "auth.or": "yoki email orqali",
    "auth.role": "Men kimman",
    "auth.student": "O'quvchi",
    "auth.student.text": "O'rganaman va imtihonga tayyorlanaman",
    "auth.teacher": "O'qituvchi",
    "auth.teacher.text": "Guruh ochaman va vazifa beraman",
    "auth.name": "Ism va familiya",
    "auth.email": "Email",
    "auth.password": "Parol",
    "auth.password.ph": "Kamida 6 ta belgi",
    "auth.forgot": "Parolni unutdingizmi?",
    "auth.wait": "Kuting…",
    "auth.toSignup": "Mocklify'da yangimisiz?",
    "auth.toSignup.link": "Hisob yarating",
    "auth.toSignin": "Hisobingiz bormi?",
    "auth.toSignin.link": "Kiring",
    "auth.back": "Kirish sahifasiga qaytish",
    "auth.legal": "Davom etish orqali Foydalanish shartlari va Maxfiylik siyosatiga rozilik bildirasiz.",
    "auth.sent.reset": "Pochtangizni tekshiring, havola yuborildi.",
    "auth.sent.confirm": "Tasdiqlash havolasi {email} manziliga yuborildi. Ro'yxatdan o'tishni yakunlash uchun uni oching.",
    "auth.resend": "Xatni qayta yuborish",
    "auth.resent": "Xat qayta yuborildi.",
    "err.credentials": "Email yoki parol noto'g'ri. Tekshirib, qayta urinib ko'ring.",
    "err.unconfirmed": "Email hali tasdiqlanmagan. Biz yuborgan havolani oching.",
    "err.exists": "Bu email bilan hisob bor. Kirish orqali davom eting.",
    "side.title": "Tillar, maktab fanlari va imtihonga tayyorlov bitta ilovada",
    "side.text": "Har kungi qisqa darslar va IELTS, CEFR, SAT, DTM kabi imtihonlar uchun to'liq mock testlar.",
    "pv.lang": "Ingliz tili, A1",
    "pv.lang.q": "\"Salom\" inglizcha qanday bo'ladi?",
    "pv.math": "Matematika, 9-sinf",
    "pv.exam": "IELTS mock",
    "pv.exam.score": "Band 6.5",
    "pv.correct": "To'g'ri",
    "tracks": ["IELTS", "CEFR", "SAT", "DTM", "Ingliz tili", "Rus tili", "Matematika", "Fizika", "Kimyo"],
    "ob.hi": "Salom, {name}",
    "ob.hi.anon": "Salom",
    "ob.sub": "Ikki qisqa savol, keyin boshlaysiz.",
    "ob.goals": "Nima uchun keldingiz?",
    "ob.goals.hint": "Bir nechtasini tanlash mumkin",
    "ob.exam": "Imtihonga tayyorlanish",
    "ob.exam.text": "IELTS, CEFR, SAT, Milliy sertifikat, DTM",
    "ob.language": "Til o'rganish",
    "ob.language.text": "Ingliz, rus, koreys tillari",
    "ob.subject": "Maktab fanlari",
    "ob.subject.text": "Matematika, fizika, kimyo va boshqalar",
    "ob.teacher.note": "O'qituvchi hisobi admin tekshirgach faollashadi. Ungacha Mocklify'dan o'quvchi sifatida foydalanasiz.",
    "ob.cta": "O'rganishni boshlash",
    "ob.saving": "Saqlanmoqda…",
    "rp.title": "Yangi parol",
    "rp.sub": "Yangi parolni kiriting, keyin hisobingizga kirasiz.",
    "rp.new": "Yangi parol",
    "rp.save": "Parolni saqlash",
    "rp.expired": "Havola eskirgan yoki noto'g'ri.",
    "rp.again": "Yangi havola so'rash",
  },
};

export const LANGS = [{ code: "en", label: "EN" }, { code: "uz", label: "UZ" }];

function initialLang() {
  try {
    const saved = localStorage.getItem("mocklify.lang");
    if (saved && DICT[saved]) return saved;
  } catch { /* brauzer xotirasi yopiq bo'lishi mumkin */ }
  return "en";
}

const I18nContext = createContext(null);

export function I18nProvider({ children }) {
  const [lang, setLangState] = useState(initialLang);
  const setLang = (l) => {
    setLangState(l);
    try { localStorage.setItem("mocklify.lang", l); } catch { /* e'tiborsiz */ }
    document.documentElement.lang = l;
  };
  const t = (key, vars) => {
    let s = DICT[lang][key] ?? DICT.en[key] ?? key;
    if (vars && typeof s === "string") Object.entries(vars).forEach(([k, v]) => { s = s.replace(`{${k}}`, v); });
    return s;
  };
  return <I18nContext.Provider value={{ lang, setLang, t }}>{children}</I18nContext.Provider>;
}

export const useI18n = () => useContext(I18nContext);

export function LangSwitch() {
  const { lang, setLang } = useI18n();
  return (
    <div className="lang-switch" role="group" aria-label="Language">
      {LANGS.map((l) => (
        <button key={l.code} type="button" aria-pressed={lang === l.code} onClick={() => setLang(l.code)}>{l.label}</button>
      ))}
    </div>
  );
}
