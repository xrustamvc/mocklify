// AI imtihonchi yuzi. state: idle | speaking | listening | thinking. level: 0..1 (ovoz balandligi)
export default function Examiner({ state = "idle", level = 0, size = 200 }) {
  const lv = Math.max(0, Math.min(1, level));
  const bars = [0.55, 0.85, 1, 0.8, 0.5];
  const ring = state === "listening" ? 1 + lv * 0.08 : state === "speaking" ? 1 + lv * 0.04 : 1;
  return (
    <svg className={`ex ex-${state}`} viewBox="0 0 200 200" width={size} height={size} role="img"
         aria-label={state === "speaking" ? "Examiner is speaking" : state === "listening" ? "Examiner is listening" : "Examiner"}>
      <defs>
        <linearGradient id="exBody" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#4A76FF" />
          <stop offset="1" stopColor="#2343C8" />
        </linearGradient>
      </defs>
      <circle className="ex-ring" cx="100" cy="100" r="94" style={{ transform: `scale(${ring})`, opacity: state === "idle" || state === "thinking" ? 0 : 0.35 + lv * 0.65 }} />
      <rect x="22" y="22" width="156" height="156" rx="58" fill="url(#exBody)" />
      <path d="M48 56c10-14 26-22 44-22" stroke="#fff" strokeOpacity=".22" strokeWidth="8" strokeLinecap="round" fill="none" />
      <g className="ex-eyes">
        <rect x="66" y="76" width="22" height="34" rx="11" fill="#fff" />
        <rect x="112" y="76" width="22" height="34" rx="11" fill="#fff" />
      </g>
      {state === "speaking" ? (
        <g fill="#fff">
          {bars.map((m, i) => {
            const h = 6 + lv * 26 * m;
            return <rect key={i} x={83 + i * 7.5} y={136 - h / 2} width="5" height={h} rx="2.5" />;
          })}
        </g>
      ) : state === "thinking" ? (
        <g fill="#fff" className="ex-dots">
          <circle cx="88" cy="136" r="4" /><circle cx="100" cy="136" r="4" /><circle cx="112" cy="136" r="4" />
        </g>
      ) : (
        <path d="M88 132q12 10 24 0" stroke="#fff" strokeWidth="5" strokeLinecap="round" fill="none" />
      )}
    </svg>
  );
}
