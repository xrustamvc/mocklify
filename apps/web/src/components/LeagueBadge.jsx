// 7 ta divizion: chess.com va Duolingo'dagidek qalqon belgilari
export const DIVISIONS = [
  { n: 1, key: "bronze", name: "Bronze", c1: "#D08A4E", c2: "#8E5426" },
  { n: 2, key: "silver", name: "Silver", c1: "#C9D1DC", c2: "#7D8796" },
  { n: 3, key: "gold", name: "Gold", c1: "#FFD34D", c2: "#D99A00" },
  { n: 4, key: "sapphire", name: "Sapphire", c1: "#5B8CFF", c2: "#1D47C9" },
  { n: 5, key: "ruby", name: "Ruby", c1: "#FF6B81", c2: "#C2183A" },
  { n: 6, key: "emerald", name: "Emerald", c1: "#3DDC97", c2: "#0B8A57" },
  { n: 7, key: "diamond", name: "Diamond", c1: "#B9F3FF", c2: "#3AA7D9" },
];
export const division = (n) => DIVISIONS[Math.min(7, Math.max(1, n || 1)) - 1];

export default function LeagueBadge({ n = 1, size = 40, locked = false, title }) {
  const d = division(n);
  const id = `lg${d.n}${locked ? "l" : ""}`;
  return (
    <svg className="lg-badge" width={size} height={size} viewBox="0 0 48 48" role="img" aria-label={title || d.name}>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={locked ? "#D5D8DF" : d.c1} />
          <stop offset="1" stopColor={locked ? "#A9AEB9" : d.c2} />
        </linearGradient>
      </defs>
      <path d="M24 3 41 9v14c0 11-7.4 18.6-17 22C14.4 41.6 7 34 7 23V9z" fill={`url(#${id})`} />
      <path d="M24 7.5 37 12v11c0 8.6-5.6 14.6-13 17.4C16.6 37.6 11 31.6 11 23V12z" fill="#fff" opacity=".22" />
      {locked
        ? <path d="M19 23v-3a5 5 0 0 1 10 0v3M17.5 23h13v9h-13z" fill="none" stroke="#fff" strokeWidth="2.2" strokeLinejoin="round" />
        : <text x="24" y="30" textAnchor="middle" fontSize="15" fontWeight="800" fill="#fff" fontFamily="Onest, system-ui">{d.n}</text>}
    </svg>
  );
}
