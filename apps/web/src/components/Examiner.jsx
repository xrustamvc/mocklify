// AI imtihonchi "Book buddy": Mocklify logosidagi ochiq kitob, ramkasiz.
// state: idle | speaking | listening | thinking. level: 0..1 (ovoz balandligi)
export default function Examiner({ state = "idle", level = 0, size = 200 }) {
  const lv = Math.max(0, Math.min(1, level));
  const speaking = state === "speaking", listening = state === "listening";
  const flap = speaking ? lv * 2.5 : 0;
  const lift = speaking ? -lv * 3 : listening ? -lv * 4 : 0;
  const h = 3 + lv * 16;
  return (
    <svg className={`ex ex-${state}`} viewBox="0 0 200 200" width={size} height={size} role="img"
         aria-label={speaking ? "Examiner is speaking" : listening ? "Examiner is listening" : "Examiner"}>
      <ellipse className="ex-shadow" cx="100" cy="166" ry="7"
               rx={state === "thinking" ? 48 : 50 + lv * (listening ? 18 : 8)}
               fill={listening ? "#1D9E75" : "#2F5BEA"} opacity={listening ? 0.25 + lv * 0.35 : 0.18} />
      <g className="ex-body" transform={`translate(0 ${lift})`}>
        <path d="M24 62c26-12 52-12 74 4v92c-22-14-48-14-74-4z" fill="#2F5BEA" transform={`rotate(${-flap} 98 158)`} />
        <path d="M176 62c-26-12-52-12-74 4v92c22-14 48-14 74-4z" fill="#5B80F0" transform={`rotate(${flap} 102 158)`} />
        <path d="M30 70c22-8 44-8 62 3" stroke="#fff" strokeOpacity=".25" strokeWidth="4" strokeLinecap="round" fill="none" />
        <g transform={listening || state === "thinking" ? "translate(0 -3)" : undefined}>
          <g className="ex-eyes" fill="#fff">
            <rect x="54" y="88" width="16" height="24" rx="8" />
            <rect x="130" y="88" width="16" height="24" rx="8" />
          </g>
        </g>
        {speaking ? (
          <path d={`M86 128q14 ${h} 28 0q-14 ${-h / 3} -28 0`} fill="#fff" stroke="#fff" strokeWidth="5" strokeLinejoin="round" />
        ) : state === "thinking" ? (
          <path d="M90 130h20" stroke="#fff" strokeWidth="5" strokeLinecap="round" />
        ) : (
          <path d="M86 128q14 10 28 0" stroke="#fff" strokeWidth="5" strokeLinecap="round" fill="none" />
        )}
      </g>
    </svg>
  );
}
