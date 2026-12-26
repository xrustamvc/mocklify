// Onboarding variantlari uchun chiziqli belgilar (emoji o'rniga). Hammasi 24×24, chiziq qalinligi 1.8.
const P = {
  cap: "M2 9.5 12 4.5l10 5-10 5z M6 11.5V16c0 1.5 2.7 3 6 3s6-1.5 6-3v-4.5",
  plane: "M21.5 2.5 10.5 13.5 M21.5 2.5l-7 19-4-8-8-4z",
  briefcase: "M3.5 7.5h17v12h-17z M8.5 7.5v-2a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v2 M3.5 12.5h17",
  globe: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M3 12h18 M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9 M12 3C9.5 5.6 8.2 8.6 8.2 12s1.3 6.4 3.8 9",
  doc: "M14 3H6.5v18h11V6.5z M14 3v3.5h3.5 M9 14l2 2 4-4",
  spark: "M12 3.5l1.9 5.1 5.1 1.9-5.1 1.9L12 17.5l-1.9-5.1L5 10.5l5.1-1.9z M18.5 16.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z",
  seed: "M12 21v-8 M12 13c0-4.2-3-6.5-7.5-6.5 0 4.2 3 6.5 7.5 6.5z M12 11c0-3.3 2.6-5.5 6.5-5.5 0 3.5-2.6 5.5-6.5 5.5z",
  repeat: "M4 11.5a8 8 0 0 1 13.7-5.6L20 8 M20 3.5V8h-4.5 M20 12.5a8 8 0 0 1-13.7 5.6L4 16 M4 20.5V16h4.5",
  trophy: "M8 21h8 M12 16.5V21 M7 3.5h10V9a5 5 0 0 1-10 0z M7 5.5H4a3.5 3.5 0 0 0 3.2 3.9 M17 5.5h3a3.5 3.5 0 0 1-3.2 3.9",
  headphones: "M4 15.5V12a8 8 0 0 1 16 0v3.5 M4 14.5h3.5v6H4z M16.5 14.5H20v6h-3.5z",
  book: "M4 5.5A2 2 0 0 1 6 3.5h14v14H6a2 2 0 0 0-2 2z M4 19.5a2 2 0 0 0 2 2h14v-4",
  pen: "M4 20h4.5L19.5 9 15 4.5 4 15.5z M13.5 6l4.5 4.5",
  mic: "M12 3a3 3 0 0 1 3 3v6a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3z M5.5 11a6.5 6.5 0 0 0 13 0 M12 17.5V21",
  calc: "M5.5 3h13v18h-13z M8.5 7h7 M8.5 11.5h1.5 M14 11.5h1.5 M8.5 15.5h1.5 M14 15.5h1.5",
  clock: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M12 7.5V12l3 2",
  pulse: "M3 12h4l2.5-6.5 5 13 2.5-6.5h4",
  blocks: "M4 4h7v7H4z M13 4h7v7h-7z M4 13h7v7H4z M13 16.5h7 M16.5 13v7",
  meh: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M9 15.5h6 M9 10h.01 M15 10h.01",
  users: "M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z M2.5 20.5a6.5 6.5 0 0 1 13 0 M16 4.3a3.5 3.5 0 0 1 0 6.4 M18 14.2a6.5 6.5 0 0 1 3.5 6.3",
  calendar: "M4 5.5h16v15H4z M4 10h16 M8.5 3v4.5 M15.5 3v4.5",
  building: "M4 21V8.5L12 3.5l8 5V21 M9.5 21v-6h5v6 M3 21h18",
  home: "M3.5 11 12 4l8.5 7 M5.5 9.5V20h13V9.5 M10 20v-5.5h4V20",
  trend: "M3 17l6-6 4 4 8-8 M15 7h6v6",
  chart: "M5 20v-8 M11 20V5 M17 20v-6 M3 20h18",
  cross: "M9.5 3.5h5v6h6v5h-6v6h-5v-6h-6v-5h6z",
  laptop: "M4.5 5h15v10.5h-15z M2.5 19h19",
  scale: "M12 3.5v17 M6 20.5h12 M4.5 7h15 M5.5 7l-3 6.5a3 3 0 0 0 6 0z M18.5 7l-3 6.5a3 3 0 0 0 6 0z",
  board: "M3 4h18 M4.5 4v10.5h15V4 M12 14.5V18 M8.5 21l3.5-3 3.5 3",
  wrench: "M14.5 6.2a4 4 0 0 0-5.3 5.3L3.5 17.2l3.3 3.3 5.7-5.7a4 4 0 0 0 5.3-5.3l-2.5 2.5-2.6-.7-.7-2.6z",
  check: "M5 12.5l4.5 4.5L19 7",
};

const MAP = {
  study: "cap", travel: "plane", work: "briefcase", move: "globe", exam: "doc", fun: "spark",
  never: "seed", once: "repeat", many: "trophy",
  listening: "headphones", reading: "book", writing: "pen", speaking: "mic", rw: "book", math: "calc",
  literacy: "book", comprehension: "headphones", conversation: "mic", production: "pen",
  theory: "book", problems: "calc", timing: "clock", nerves: "pulse",
  speak: "mic", grammar: "blocks", listen: "headphones", shy: "meh", partner: "users", habit: "calendar",
  g5: "book", g8: "pen", g10: "calc", college: "building", student: "cap", adult: "briefcase",
  marks: "trend", olympiad: "trophy", cert: "doc", dtm: "building", interest: "spark",
  med: "cross", it: "laptop", eco: "chart", ped: "board", law: "scale", lang: "globe", eng: "wrench", other: "spark",
  school: "building", center: "building", private: "home", uni: "cap",
  homework: "doc", mocks: "doc", progress: "chart", lessons: "book", groups: "users",
};

export function ObIcon({ name, size = 22 }) {
  const d = P[MAP[name] || name] || P.spark;
  return (
    <svg viewBox="0 0 24 24" width={size} height={size} fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d={d} />
    </svg>
  );
}

export const OptIcon = ({ k }) => <span className="os-ico" aria-hidden="true"><ObIcon name={k} /></span>;
