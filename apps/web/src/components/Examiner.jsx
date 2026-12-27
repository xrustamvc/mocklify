// AI imtihonchi "Book buddy": Mocklify logosidagi ochiq kitob, ramkasiz.
// state: idle | speaking | listening | thinking. level: 0..1 (ovoz balandligi)
// mood: calm | happy | curious | sad | angry | surprised | correcting — yuz ifodasi va rangi
const PAL = {
  calm: ["#2F5BEA", "#5B80F0"],
  happy: ["#F59E0B", "#FBBF24"],
  curious: ["#7C3AED", "#9B6BF7"],
  sad: ["#0F766E", "#14B8A6"],
  angry: ["#DC2626", "#F05252"],
  surprised: ["#DB2777", "#F472B6"],
  correcting: ["#EA580C", "#FB923C"],
};

// Qoshlar: [chap, o'ng] yo'llari (bo'sh = yo'q)
const BROWS = {
  angry: ["M50 78l24 9", "M150 78l-24 9"],
  sad: ["M50 86l22-8", "M150 86l-22-8"],
  curious: ["M52 80q10-6 20 0", "M128 74q10-7 20-1"],
  surprised: ["M52 74q10-7 20 0", "M128 74q10-7 20 0"],
  correcting: ["M52 82h20", "M128 76q10-6 20 0"],
};

export default function Examiner({ state = "idle", level = 0, size = 200, mood = "calm" }) {
  const lv = Math.max(0, Math.min(1, level));
  const speaking = state === "speaking", listening = state === "listening";
  const m = PAL[mood] ? mood : "calm";
  const [c1, c2] = PAL[m];
  const flap = speaking ? lv * 2.5 : m === "angry" ? 3 : m === "sad" ? -2 : 0;
  const lift = speaking ? -lv * 3 : listening ? -lv * 4 : m === "sad" ? 4 : m === "happy" || m === "surprised" ? -3 : 0;
  const h = 3 + lv * 16;
  const brows = BROWS[m];
  const fill = (c) => ({ fill: c, transition: "fill .8s ease" });
  const fire = m === "angry";

  // Ko'zlar: kayfiyatga qarab shakli
  let eyes;
  if (m === "happy" && !speaking) {
    eyes = <g fill="none" stroke="#fff" strokeWidth="6" strokeLinecap="round"><path d="M53 104q9-12 18 0" /><path d="M129 104q9-12 18 0" /></g>;
  } else if (m === "angry") {
    eyes = <g fill="#fff"><rect x="54" y="94" width="16" height="16" rx="7" /><rect x="130" y="94" width="16" height="16" rx="7" /></g>;
  } else if (m === "surprised") {
    eyes = <g fill="#fff"><circle cx="62" cy="99" r="11" /><circle cx="138" cy="99" r="11" /></g>;
  } else if (m === "sad") {
    eyes = <g fill="#fff"><rect x="55" y="94" width="14" height="20" rx="7" /><rect x="131" y="94" width="14" height="20" rx="7" /></g>;
  } else if (m === "curious") {
    eyes = <g fill="#fff"><rect x="55" y="90" width="14" height="20" rx="7" /><rect x="129" y="85" width="18" height="27" rx="9" /></g>;
  } else {
    eyes = <g fill="#fff"><rect x="54" y="88" width="16" height="24" rx="8" /><rect x="130" y="88" width="16" height="24" rx="8" /></g>;
  }

  // Og'iz
  let mouth;
  if (speaking) {
    mouth = <path d={`M86 128q14 ${h} 28 0q-14 ${-h / 3} -28 0`} fill="#fff" stroke="#fff" strokeWidth="5" strokeLinejoin="round" />;
  } else if (state === "thinking") {
    mouth = <path d="M90 130h20" stroke="#fff" strokeWidth="5" strokeLinecap="round" />;
  } else if (m === "happy") {
    mouth = <path d="M82 124q18 20 36 0z" fill="#fff" stroke="#fff" strokeWidth="4" strokeLinejoin="round" />;
  } else if (m === "angry") {
    mouth = <path d="M86 136q14-12 28 0" stroke="#fff" strokeWidth="5" strokeLinecap="round" fill="none" />;
  } else if (m === "sad") {
    mouth = <path d="M89 136q11-8 22 0" stroke="#fff" strokeWidth="5" strokeLinecap="round" fill="none" />;
  } else if (m === "surprised") {
    mouth = <ellipse cx="100" cy="131" rx="8" ry="10" fill="#fff" />;
  } else if (m === "curious" || m === "correcting") {
    mouth = <path d="M88 130q12 5 24-4" stroke="#fff" strokeWidth="5" strokeLinecap="round" fill="none" />;
  } else {
    mouth = <path d="M86 128q14 10 28 0" stroke="#fff" strokeWidth="5" strokeLinecap="round" fill="none" />;
  }

  return (
    <svg className={`ex ex-${state} ex-m-${m}`} viewBox="0 0 200 200" width={size} height={size} role="img"
         aria-label={speaking ? "Examiner is speaking" : listening ? "Examiner is listening" : "Examiner"}>
      <ellipse className="ex-shadow" cx="100" cy="166" ry="7"
               rx={state === "thinking" ? 48 : 50 + lv * (listening ? 18 : 8)}
               style={fill(listening ? "#1D9E75" : c1)} opacity={listening ? 0.25 + lv * 0.35 : 0.18} />
      {fire && (
        <defs>
          <linearGradient id="exFireL" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0" stopColor="#7F1D1D" /><stop offset=".55" stopColor="#DC2626" /><stop offset="1" stopColor="#F97316" />
          </linearGradient>
          <linearGradient id="exFireR" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0" stopColor="#991B1B" /><stop offset=".5" stopColor="#EF4444" /><stop offset="1" stopColor="#FB923C" />
          </linearGradient>
        </defs>
      )}
      <g className="ex-body" transform={`translate(0 ${lift})`} style={speaking || listening ? undefined : { transition: "transform .5s cubic-bezier(.34,1.4,.64,1)" }}>
        <path d="M24 62c26-12 52-12 74 4v92c-22-14-48-14-74-4z" style={fire ? { fill: "url(#exFireL)" } : fill(c1)} transform={`rotate(${-flap} 98 158)`} />
        <path d="M176 62c-26-12-52-12-74 4v92c22-14 48-14 74-4z" style={fire ? { fill: "url(#exFireR)" } : fill(c2)} transform={`rotate(${flap} 102 158)`} />
        <path d="M30 70c22-8 44-8 62 3" stroke="#fff" strokeOpacity=".25" strokeWidth="4" strokeLinecap="round" fill="none" />
        <g transform={listening || state === "thinking" ? "translate(0 -3)" : undefined}>
          {brows && (
            <g key={m} className="ex-brows" stroke="#fff" strokeWidth="5" strokeLinecap="round" fill="none">
              <path d={brows[0]} /><path d={brows[1]} />
            </g>
          )}
          <g className="ex-eyes" key={`e${m}${speaking ? 1 : 0}`}>{eyes}</g>
        </g>
        {mouth}
      </g>
    </svg>
  );
}
