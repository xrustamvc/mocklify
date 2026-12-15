// Onboarding savollari: har bir yo'nalish (til, sertifikat, fan, DTM, o'qituvchi) o'z savollari bilan.
// Har bir qadamning maqsadi bor: rejani moslash (daraja, maqsad, muddat, vaqt), qiziqtirish (namoyish, grafik)
// va odat hosil qilish (va'da). Matnlar i18n-ob.js da.

export const LEVELS = ["a1", "a2", "b1", "b2", "c1", "c2"];

// Sertifikat shkalalari: joriy va maqsad ball shu ro'yxatdan tanlanadi
const range = (a, b, s) => { const r = []; for (let x = a; x <= b + 1e-9; x += s) r.push(+x.toFixed(1)); return r; };
export const SCALES = {
  ielts: { values: range(3.5, 9, 0.5).map((x) => x.toFixed(1)), max: "9.0" },
  sat: { values: range(700, 1600, 100).map(String), max: "1600" },
  cefr: { values: ["A1", "A2", "B1", "B2", "C1"], max: "C1" },
  toefl: { values: range(30, 120, 10).map(String), max: "120" },
  duolingo: { values: range(60, 160, 10).map(String), max: "160" },
  topik: { values: ["1", "2", "3", "4", "5", "6"], max: "6" },
  goethe: { values: ["A1", "A2", "B1", "B2", "C1", "C2"], max: "C2" },
  ms: { values: ["C", "C+", "B", "B+", "A", "A+"], max: "A+" },
  dtm: { values: ["lt60", "60", "90", "120", "150", "170"], max: "170" },
};

export const SECTIONS = {
  ielts: [["listening", "🎧"], ["reading", "📖"], ["writing", "✍️"], ["speaking", "🗣️"]],
  cefr: [["listening", "🎧"], ["reading", "📖"], ["writing", "✍️"], ["speaking", "🗣️"]],
  toefl: [["reading", "📖"], ["listening", "🎧"], ["speaking", "🗣️"], ["writing", "✍️"]],
  goethe: [["listening", "🎧"], ["reading", "📖"], ["writing", "✍️"], ["speaking", "🗣️"]],
  topik: [["listening", "🎧"], ["reading", "📖"], ["writing", "✍️"]],
  sat: [["rw", "📖"], ["math", "📐"]],
  duolingo: [["literacy", "📖"], ["comprehension", "🎧"], ["conversation", "🗣️"], ["production", "✍️"]],
  ms: [["theory", "📚"], ["problems", "🧮"], ["timing", "⏱️"], ["nerves", "😰"]],
};

export const TOPICS = {
  math: ["arithmetic", "algebra", "equations", "functions", "geometry", "trigonometry", "probability", "wordproblems"],
  physics: ["mechanics", "thermo", "electricity", "optics", "atomic", "physproblems"],
  chemistry: ["inorganic", "organic", "reactions", "solutions", "chemcalc", "periodic"],
  biology: ["cells", "genetics", "botany", "zoology", "human", "ecology"],
  history: ["ancient", "medieval", "uzhistory", "worldhistory", "modern", "dates"],
  "mother-tongue": ["phonetics", "morphology", "syntax", "spelling", "literature", "essays"],
  geography: ["physgeo", "econgeo", "uzgeo", "maps", "climate", "countries"],
  law: ["constitution", "civil", "criminal", "labour", "admin", "rights"],
  informatics: ["algorithms", "programming", "office", "networks", "logic", "databases"],
  english: ["grammar", "vocab", "reading", "listening", "writing", "speaking"],
  russian: ["grammar", "vocab", "cases", "verbs", "reading", "speaking"],
};

const opts = (keys, icons) => keys.map((k, i) => ({ k, icon: icons?.[i] }));

const TIME = { type: "time", key: "time", options: [5, 15, 30, 60] };
const COMMIT = { type: "commit", key: "commit" };
const PROFILE = { type: "profile", key: "profile" };

// Tanlangan yo'nalish va birinchi tanlovga qarab qadamlar ro'yxati
export function buildSteps(goal, picks) {
  const first = picks[0];
  const head = [{ type: "goal", key: "goal" }, { type: "pick", key: "picks" }];
  if (!goal) return head;

  if (goal === "language") return [...head,
    { type: "choice", key: "why", title: "ob.q.why", grid: true, options: opts(["study", "travel", "work", "move", "exam", "fun"], ["🎓", "✈️", "💼", "🌍", "📝", "🎬"]) },
    { type: "level", key: "level", title: "ob.q.level" },
    { type: "level", key: "target", title: "ob.q.target", above: "level" },
    { type: "deadline", key: "deadline", title: "ob.q.deadline", options: ["m1", "m3", "m6", "m12", "none"] },
    { type: "projection", key: "proj", variant: "language" },
    { type: "multi", key: "blockers", title: "ob.q.blockers", options: opts(["speak", "grammar", "listen", "shy", "partner", "habit"], ["🤐", "🧩", "👂", "😳", "👥", "📅"]) },
    { type: "chips", key: "interests", title: "ob.q.interests", options: ["movies", "music", "travel", "business", "tech", "sport", "games", "food", "fashion", "science", "books", "relations", "psychology", "finance"] },
    { type: "showcase", key: "demo", variant: "talk" },
    TIME, COMMIT, PROFILE];

  if (goal === "certificate") {
    const cert = first?.startsWith("ms-") ? "ms" : first;
    return [...head,
      { type: "choice", key: "tried", title: "ob.q.tried", options: opts(["never", "once", "many"], ["🌱", "🔁", "🏆"]) },
      { type: "score", key: "current", title: "ob.q.current", scale: cert, allowUnknown: true },
      { type: "score", key: "target", title: "ob.q.targetScore", scale: cert, above: "current" },
      { type: "deadline", key: "deadline", title: "ob.q.examDate", options: ["m1", "m3", "m6", "unbooked"] },
      { type: "choice", key: "hardest", title: "ob.q.hardest", grid: true, sections: cert, options: opts((SECTIONS[cert] || []).map((x) => x[0]), (SECTIONS[cert] || []).map((x) => x[1])) },
      { type: "projection", key: "proj", variant: "score" },
      { type: "showcase", key: "demo", variant: "mock" },
      TIME, COMMIT, PROFILE];
  }

  if (goal === "subject") return [...head,
    { type: "choice", key: "grade", title: "ob.q.grade", grid: true, options: opts(["g5", "g8", "g10", "college", "student", "adult"], ["🧒", "🧑", "🎒", "🏫", "🎓", "💼"]) },
    { type: "feeling", key: "feeling", title: "ob.q.feeling" },
    { type: "choice", key: "aim", title: "ob.q.aim", options: opts(["marks", "olympiad", "cert", "dtm", "interest"], ["📈", "🥇", "📜", "🏛️", "✨"]) },
    { type: "chips", key: "weak", title: "ob.q.weak", topics: first },
    { type: "showcase", key: "demo", variant: "solve" },
    TIME, COMMIT, PROFILE];

  if (goal === "dtm") return [...head,
    { type: "choice", key: "direction", title: "ob.q.direction", grid: true, options: opts(["med", "it", "eco", "ped", "law", "lang", "eng", "other"], ["🩺", "💻", "📊", "👩‍🏫", "⚖️", "🗣️", "🏗️", "✨"]) },
    { type: "score", key: "current", title: "ob.q.dtmNow", scale: "dtm", allowUnknown: true },
    { type: "score", key: "target", title: "ob.q.dtmTarget", scale: "dtm", above: "current" },
    { type: "deadline", key: "deadline", title: "ob.q.dtmWhen", options: ["m1", "m3", "m6", "m12"] },
    { type: "choice", key: "hardest", title: "ob.q.weakSubject", grid: true, subjects: true },
    { type: "projection", key: "proj", variant: "score" },
    { type: "showcase", key: "demo", variant: "solve" },
    TIME, COMMIT, PROFILE];

  // o'qituvchi
  return [...head,
    { type: "choice", key: "where", title: "ob.q.where", grid: true, options: opts(["school", "center", "private", "uni"], ["🏫", "🏢", "🏠", "🎓"]) },
    { type: "count", key: "students", title: "ob.q.students" },
    { type: "multi", key: "wants", title: "ob.q.wants", options: opts(["homework", "mocks", "progress", "lessons", "groups"], ["✅", "📝", "📊", "📚", "👥"]) },
    { type: "showcase", key: "demo", variant: "teacher" },
    PROFILE];
}
