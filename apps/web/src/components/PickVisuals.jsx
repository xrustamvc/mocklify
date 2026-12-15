// Onboarding tanlovlari uchun rasmlar: til bayroqlari, fan belgilari va sertifikat namunalari.
// Hammasi SVG: Windows'da bayroq emojilari chiqmaydi, shuning uchun bayroqlarni o'zimiz chizamiz.

const star = (cx, cy, r, rot = -90) => {
  const p = [];
  for (let i = 0; i < 10; i++) {
    const a = ((rot + i * 36) * Math.PI) / 180, rr = i % 2 ? r * 0.4 : r;
    p.push(`${(cx + rr * Math.cos(a)).toFixed(2)},${(cy + rr * Math.sin(a)).toFixed(2)}`);
  }
  return p.join(" ");
};
const bands = (cols, vertical = false) => cols.map((c, i) => vertical
  ? <rect key={i} x={(30 / cols.length) * i} y="0" width={30 / cols.length + 0.1} height="20" fill={c} />
  : <rect key={i} x="0" y={(20 / cols.length) * i} width="30" height={20 / cols.length + 0.1} fill={c} />);

const FLAGS = {
  en: (<>
    <rect width="30" height="20" fill="#012169" />
    <path d="M0 0 30 20M30 0 0 20" stroke="#fff" strokeWidth="4" /><path d="M0 0 30 20M30 0 0 20" stroke="#C8102E" strokeWidth="1.5" />
    <path d="M15 0v20M0 10h30" stroke="#fff" strokeWidth="6" /><path d="M15 0v20M0 10h30" stroke="#C8102E" strokeWidth="3.4" />
  </>),
  ru: bands(["#fff", "#0039A6", "#D52B1E"]),
  ko: (<>
    <rect width="30" height="20" fill="#fff" />
    <path d="M10 10a5 5 0 0 1 10 0 2.5 2.5 0 0 1-5 0 2.5 2.5 0 0 0-5 0z" fill="#CD2E3A" transform="rotate(34 15 10)" />
    <path d="M20 10a5 5 0 0 1-10 0 2.5 2.5 0 0 1 5 0 2.5 2.5 0 0 0 5 0z" fill="#0047A0" transform="rotate(34 15 10)" />
    {[[5, 4.5, 34], [25, 15.5, 34], [25, 4.5, -34], [5, 15.5, -34]].map(([x, y, r], i) => (
      <g key={i} transform={`rotate(${r} ${x} ${y})`} fill="#111">{[-1.6, 0, 1.6].map((d) => <rect key={d} x={x - 2.2} y={y + d - 0.45} width="4.4" height="0.9" />)}</g>
    ))}
  </>),
  zh: (<>
    <rect width="30" height="20" fill="#DE2910" />
    <polygon points={star(5, 5, 3)} fill="#FFDE00" />
    {[[10, 2], [12, 4], [12, 7], [10, 9]].map(([x, y], i) => <polygon key={i} points={star(x, y, 1, -90 + i * 20)} fill="#FFDE00" />)}
  </>),
  tr: (<>
    <rect width="30" height="20" fill="#E30A17" />
    <circle cx="11" cy="10" r="5" fill="#fff" /><circle cx="12.3" cy="10" r="4" fill="#E30A17" />
    <polygon points={star(17.5, 10, 2.2, 0)} fill="#fff" />
  </>),
  de: bands(["#000", "#DD0000", "#FFCE00"]),
  ar: (<>
    <rect width="30" height="20" fill="#0F7A3E" />
    <text x="15" y="15" textAnchor="middle" fontSize="13" fontWeight="700" fill="#fff" fontFamily="serif">ع</text>
  </>),
  ja: (<><rect width="30" height="20" fill="#fff" /><circle cx="15" cy="10" r="6" fill="#BC002D" /></>),
  fr: bands(["#0055A4", "#fff", "#EF4135"], true),
  es: (<><rect width="30" height="20" fill="#AA151B" /><rect y="5" width="30" height="10" fill="#F1BF00" /></>),
};

export function Flag({ code, className = "" }) {
  const f = FLAGS[code];
  if (!f) return null;
  return (
    <svg className={`pk-flag ${className}`} viewBox="0 0 30 20" aria-hidden="true" preserveAspectRatio="xMidYMid slice">
      <defs><clipPath id={`fl-${code}`}><rect width="30" height="20" rx="3" /></clipPath></defs>
      <g clipPath={`url(#fl-${code})`}>{f}</g>
    </svg>
  );
}

// Fan belgilari: rangli kvadrat ichida oq chiziqli rasm
const SUBJ = {
  math: ["#2F5BEA", <path key="p" d="M6 8h12M6 16h5M8.5 13.5v5M14 14l4 4M18 14l-4 4M9 4v8" />],
  physics: ["#7C4DDB", <g key="p"><circle cx="12" cy="12" r="1.6" fill="currentColor" /><ellipse cx="12" cy="12" rx="9" ry="3.6" /><ellipse cx="12" cy="12" rx="9" ry="3.6" transform="rotate(60 12 12)" /><ellipse cx="12" cy="12" rx="9" ry="3.6" transform="rotate(120 12 12)" /></g>],
  chemistry: ["#0E9384", <path key="p" d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3M7.5 15h9" />],
  biology: ["#12A150", <path key="p" d="M7 3c0 6 10 6 10 12s-10 3-10 6M17 3c0 6-10 6-10 12M8 7h8M8 17h8" />],
  history: ["#B45309", <path key="p" d="M4 20h16M5 20V10M9.5 20V10M14.5 20V10M19 20V10M3 10h18L12 4z" />],
  "mother-tongue": ["#E5484D", <path key="p" d="M4 19 9 6l5 13M5.8 14.5h6.4M15 13.5c0-2 1.3-3 3-3s3 1 3 3V19M21 15.5c-1.5-.6-6-.8-6 1.7 0 1.2.9 1.8 2 1.8 2 0 4-1.3 4-3.5" />],
  geography: ["#0284C7", <g key="p"><circle cx="12" cy="12" r="9" /><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18" /></g>],
  law: ["#475467", <path key="p" d="M12 3v18M7 21h10M4 7h16M6 7l-3 7a3 3 0 0 0 6 0zM18 7l-3 7a3 3 0 0 0 6 0z" />],
  informatics: ["#1F2937", <path key="p" d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16" />],
  english: ["#012169", null],
  russian: ["#0039A6", null],
};

export function SubjectIcon({ id }) {
  const key = id.replace(/^ms-/, "");
  const s = SUBJ[key];
  if (!s) return null;
  const [bg, path] = s;
  if (!path) return <span className="pk-sicon flag"><Flag code={key === "english" ? "en" : "ru"} /></span>;
  return (
    <span className="pk-sicon" style={{ "--bg": bg }}>
      <svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{path}</svg>
    </span>
  );
}

// Sertifikatlar: rang, shkala va namuna natija
export const CERTS = {
  ielts: { c: "#C8102E", scale: "0–9", big: "7.5", label: "Overall band", rows: [["L", "8.0"], ["R", "7.5"], ["W", "6.5"], ["S", "7.0"]] },
  sat: { c: "#1D4ED8", scale: "400–1600", big: "1480", label: "Total score", rows: [["R&W", "720"], ["Math", "760"]] },
  cefr: { c: "#0E9384", scale: "A1–C2", big: "B2", label: "Level", rows: [["L", "B2"], ["R", "C1"], ["W", "B2"], ["S", "B2"]] },
  toefl: { c: "#0369A1", scale: "0–120", big: "105", label: "Total score", rows: [["R", "28"], ["L", "27"], ["S", "24"], ["W", "26"]] },
  duolingo: { c: "#58A700", scale: "10–160", big: "125", label: "Overall", rows: [["Literacy", "130"], ["Conversation", "120"]] },
  topik: { c: "#0047A0", scale: "1–6 급", big: "5급", label: "TOPIK II", rows: [["듣기", "82"], ["읽기", "78"], ["쓰기", "64"]] },
  hsk: { c: "#DE2910", scale: "1–9 级", big: "4级", label: "HSK", rows: [["听力", "88"], ["阅读", "91"], ["书写", "79"]] },
  jlpt: { c: "#BC002D", scale: "N5–N1", big: "N3", label: "Level", rows: [["言語知識", "41"], ["読解", "38"], ["聴解", "44"]] },
  goethe: { c: "#7A9A01", scale: "A1–C2", big: "B1", label: "Niveau", rows: [["Lesen", "86"], ["Hören", "80"], ["Schreiben", "72"]] },
  ms: { c: "#1E3A8A", scale: "C – A+", big: "A+", label: "Daraja", rows: [["Ball", "71.2"]] },
};
export const certOf = (id) => (id.startsWith("ms-") ? "ms" : id);

// Sertifikat namunasi: rasmiy hujjat emas, faqat qanday natija berilishini ko'rsatuvchi chizma
export function CertSample({ id, name }) {
  const k = certOf(id), d = CERTS[k];
  if (!d) return null;
  return (
    <svg className="pk-cert" viewBox="0 0 200 128" aria-hidden="true">
      <rect x="6" y="6" width="188" height="116" rx="8" fill="#fff" stroke="#E4E7EC" />
      <rect x="6" y="6" width="188" height="26" rx="8" fill={d.c} /><rect x="6" y="24" width="188" height="8" fill={d.c} />
      <text x="16" y="24" fill="#fff" fontSize="12" fontWeight="800" fontFamily="Onest, sans-serif">{name}</text>
      <rect x="16" y="42" width="34" height="40" rx="4" fill="#EEF0F4" />
      <circle cx="33" cy="56" r="6" fill="#CBD2DC" /><path d="M23 78c2-7 6-10 10-10s8 3 10 10" fill="#CBD2DC" />
      <rect x="58" y="44" width="56" height="5" rx="2.5" fill="#D9DEE6" /><rect x="58" y="54" width="40" height="5" rx="2.5" fill="#E8EBF0" />
      <text x="58" y="72" fill="#8A93A3" fontSize="7" fontFamily="Onest, sans-serif">{d.label}</text>
      <text x="186" y="80" textAnchor="end" fill={d.c} fontSize="30" fontWeight="800" fontFamily="Onest, sans-serif">{d.big}</text>
      {d.rows.map(([a, b], i) => {
        const w = 172 / d.rows.length, x = 14 + i * w;
        return (
          <g key={a}>
            <rect x={x} y="90" width={w - 4} height="22" rx="4" fill="#F4F6F9" />
            <text x={x + 6} y="104" fill="#6B7280" fontSize="7" fontFamily="Onest, sans-serif">{a}</text>
            <text x={x + w - 10} y="105" textAnchor="end" fill="#17181C" fontSize="9" fontWeight="700" fontFamily="Onest, sans-serif">{b}</text>
          </g>
        );
      })}
      <text x="100" y="74" textAnchor="middle" fill={d.c} fillOpacity=".05" fontSize="34" fontWeight="900" fontFamily="Onest, sans-serif" transform="rotate(-14 100 70)">SAMPLE</text>
    </svg>
  );
}
