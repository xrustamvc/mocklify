// Onboarding tanlovlari. id'lar bazadagi public.interest_items() bilan bir xil bo'lishi shart.
export const GOALS = ["language", "certificate", "subject", "dtm", "teacher"];

const L = (id, en, uz, native) => ({ id, en, uz, native });

export const LANGUAGES = [
  L("en", "English", "Ingliz tili", "English"),
  L("ru", "Russian", "Rus tili", "Русский"),
  L("ko", "Korean", "Koreys tili", "한국어"),
  L("zh", "Chinese", "Xitoy tili", "中文"),
  L("tr", "Turkish", "Turk tili", "Türkçe"),
  L("de", "German", "Nemis tili", "Deutsch"),
  L("ar", "Arabic", "Arab tili", "العربية"),
  L("ja", "Japanese", "Yapon tili", "日本語"),
  L("fr", "French", "Fransuz tili", "Français"),
  L("es", "Spanish", "Ispan tili", "Español"),
];

export const CERT_GROUPS = [
  { key: "intl", items: [
    L("ielts", "IELTS", "IELTS"), L("sat", "SAT", "SAT"), L("cefr", "CEFR", "CEFR"),
    L("toefl", "TOEFL iBT", "TOEFL iBT"), L("duolingo", "Duolingo English Test", "Duolingo English Test"),
    L("topik", "TOPIK (Korean)", "TOPIK (koreys)"), L("hsk", "HSK (Chinese)", "HSK (xitoy)"),
    L("jlpt", "JLPT (Japanese)", "JLPT (yapon)"), L("goethe", "Goethe-Zertifikat (German)", "Goethe-Zertifikat (nemis)"),
  ] },
  { key: "ms", items: [
    L("ms-math", "Mathematics", "Matematika"), L("ms-history", "History", "Tarix"),
    L("ms-mother-tongue", "Uzbek language & literature", "Ona tili va adabiyot"),
    L("ms-biology", "Biology", "Biologiya"), L("ms-chemistry", "Chemistry", "Kimyo"),
    L("ms-law", "Law", "Huquq"), L("ms-physics", "Physics", "Fizika"), L("ms-english", "English", "Ingliz tili"),
  ] },
];

const SUBJECT_ALL = {
  math: L("math", "Mathematics", "Matematika"),
  physics: L("physics", "Physics", "Fizika"),
  chemistry: L("chemistry", "Chemistry", "Kimyo"),
  biology: L("biology", "Biology", "Biologiya"),
  history: L("history", "History", "Tarix"),
  "mother-tongue": L("mother-tongue", "Uzbek language & literature", "Ona tili va adabiyot"),
  geography: L("geography", "Geography", "Geografiya"),
  law: L("law", "Law", "Huquq"),
  informatics: L("informatics", "Computer science", "Informatika"),
  english: L("english", "English", "Ingliz tili"),
  russian: L("russian", "Russian", "Rus tili"),
};

export const SUBJECTS = ["math", "physics", "chemistry", "biology", "history", "mother-tongue", "geography", "law", "informatics", "english"].map((k) => SUBJECT_ALL[k]);
export const DTM_SUBJECTS = ["math", "physics", "chemistry", "biology", "history", "mother-tongue", "english", "geography", "law", "russian"].map((k) => SUBJECT_ALL[k]);

export const TEACHER_GROUPS = [
  { key: "langs", items: LANGUAGES.slice(0, 6) },
  { key: "subjects", items: ["math", "physics", "chemistry", "biology", "history", "mother-tongue", "geography", "law", "informatics"].map((k) => SUBJECT_ALL[k]) },
  { key: "exams", items: [L("ielts", "IELTS", "IELTS"), L("sat", "SAT", "SAT"), L("cefr", "CEFR", "CEFR")] },
];

// Har bir yo'nalish uchun tanlov guruhlari
export function groupsFor(goal) {
  if (goal === "language") return [{ key: null, items: LANGUAGES }];
  if (goal === "certificate") return CERT_GROUPS;
  if (goal === "subject") return [{ key: null, items: SUBJECTS }];
  if (goal === "dtm") return [{ key: null, items: DTM_SUBJECTS }];
  return TEACHER_GROUPS;
}

export const maxFor = (goal) => (goal === "dtm" ? 2 : Infinity);

// "Ali Valiyev" -> ["ali.valiyev", "alivaliyev", "ali_v", ...]
export function usernameIdeas(first, last) {
  const clean = (s) => (s || "").toLowerCase().normalize("NFKD").replace(/[^a-z0-9]/g, "");
  const f = clean(first), l = clean(last);
  if (!f) return [];
  const n = String(new Date().getFullYear()).slice(2);
  return [...new Set([l && `${f}.${l}`, l && `${f}${l}`, l && `${f}_${l[0]}`, `${f}${n}`, l && `${f}.${l}${n}`]
    .filter((x) => x && x.length >= 3 && x.length <= 20))].slice(0, 3);
}
