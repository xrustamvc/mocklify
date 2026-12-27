// Do'kon mahsulotlarining "foto" ko'rinishlari: metall tangalar, a'zolik kartasi, sandiq, nishonlar.
// Hammasi SVG, rasm fayllarsiz; har bir narsa o'z rangidagi metall/emal bilan.
import { useId } from "react";

export const GLYPH = {
  freeze: <path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5M4 10.5l2.6 1.5L4 13.5M20 10.5l-2.6 1.5 2.6 1.5" />,
  repair: <><path d="M12 3c1.2 3-1.6 4.6-1.6 7.3 0 1.4 1 2.4 2.3 2.4 1.7 0 2.5-1.6 2.2-3.5 2 1.6 3.1 4 3.1 6.3A6 6 0 0 1 6 15.5C6 10.6 10.6 8.8 12 3z" /></>,
  amulet: <><path d="M15.5 4.5a8 8 0 1 0 4 11.6A6.5 6.5 0 1 1 15.5 4.5z" /><path d="M17.5 4l.6 1.6 1.6.6-1.6.6-.6 1.6-.6-1.6-1.6-.6 1.6-.6z" /></>,
  wager: <><rect x="3" y="7" width="10" height="10" rx="2.4" transform="rotate(-12 8 12)" /><rect x="11" y="7" width="10" height="10" rx="2.4" transform="rotate(10 16 12)" /><circle cx="7" cy="11" r=".9" /><circle cx="9" cy="13.4" r=".9" /><circle cx="16" cy="12" r=".9" /></>,
  bolt: <path d="M13 2L4.5 13.5H11l-1 8.5 8.5-11.5H12z" />,
  chest: <><path d="M3 10h18v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" /><path d="M3 10V8a5 5 0 0 1 5-5h8a5 5 0 0 1 5 5v2" /><path d="M10 10v4h4v-4M3 14h7M14 14h7" /></>,
  crown: <><path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 10H5z" /><path d="M5 21h14" /></>,
  book: <><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z" /><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5" /><path d="M9 8h7M9 11.5h5" /></>,
  pen: <><path d="M15 4l5 5L9 20H4v-5z" /><path d="M13 6l5 5" /></>,
  mic: <><rect x="9" y="2.5" width="6" height="12" rx="3" /><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21.5M8.5 21.5h7" /></>,
  headphones: <><path d="M4 15v-3a8 8 0 0 1 16 0v3" /><rect x="3" y="14" width="5" height="7" rx="2" /><rect x="16" y="14" width="5" height="7" rx="2" /></>,
  flame: <path d="M12 2.5c1.6 3.6-2.4 5.4-2.4 9 0 1.6 1.1 2.7 2.4 2.7 1.9 0 2.8-1.8 2.4-4 2.4 1.8 3.6 4.4 3.6 7A6 6 0 0 1 6 17.2C6 11.6 10.6 8.8 12 2.5z" />,
  star: <path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z" />,
  globe: <><circle cx="12" cy="12" r="9" /><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18" /></>,
  trophy: <><path d="M7 3h10v6a5 5 0 0 1-10 0z" /><path d="M7 5H4v2a3 3 0 0 0 3 3M17 5h3v2a3 3 0 0 1-3 3M12 14v4M8 21h8M9.5 18h5" /></>,
  diamond: <><path d="M7 3.5h10l4 5.5-9 11.5L3 9z" /><path d="M3 9h18M9.5 3.5L12 9l2.5-5.5M12 9v11.5" /></>,
  check: <path d="M5 12.5l4.5 4.5L19 7.5" />,
};

export const Icon = ({ k, size = 20, w = 1.8, className }) => (
  <svg className={className} viewBox="0 0 24 24" width={size} height={size} fill="none" stroke="currentColor" strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{GLYPH[k]}</svg>
);

export function Gem({ size = 18 }) {
  return (
    <svg className="sh-gem" viewBox="0 0 24 24" width={size} height={size} aria-hidden="true">
      <path d="M7 3h10l5 6-10 12L2 9z" fill="#5AB8F0" />
      <path d="M7 3h10l5 6H2z" fill="#9BD6F7" />
      <path d="M2 9h20L12 21z" fill="#2C93D6" />
      <path d="M7 3l5 6 5-6M2 9l10 12L22 9" fill="none" stroke="#E6F5FE" strokeWidth=".8" strokeLinejoin="round" opacity=".7" />
    </svg>
  );
}

// Metall ranglari: [yorug', o'rta, to'q]
export const METAL = {
  ice: ["#E0F4FF", "#5DB5E8", "#1D5E8C"], ember: ["#FFE1C2", "#EE7A3A", "#8C2F10"], jade: ["#D4F7E8", "#3DB98A", "#0F5C44"],
  violet: ["#EDE4FF", "#8E6CE6", "#3E2793"], amber: ["#FFF1C7", "#E2A93B", "#7D5110"], silver: ["#FFFFFF", "#AEB6C2", "#4B5563"],
  ruby: ["#FFD9DE", "#E0485F", "#7A1326"], sapphire: ["#DCE7FF", "#4F7BEA", "#1B3478"], gold: ["#FFF4CF", "#D9A93F", "#74500F"],
};

// Tanga: metall chekka, ichki yuz, bo'rtma belgi
export function Token({ metal = "ice", glyph, text, size = 120, sub }) {
  const id = useId().replace(/:/g, "");
  const [l, m, d] = METAL[metal];
  return (
    <svg className="pa-token" viewBox="0 0 120 120" width={size} height={size} aria-hidden="true">
      <defs>
        <linearGradient id={`r${id}`} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={l} /><stop offset=".45" stopColor={m} /><stop offset="1" stopColor={d} /></linearGradient>
        <radialGradient id={`f${id}`} cx=".35" cy=".3" r=".9"><stop offset="0" stopColor={m} /><stop offset=".7" stopColor={d} /><stop offset="1" stopColor={d} /></radialGradient>
        <linearGradient id={`s${id}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff" stopOpacity=".55" /><stop offset=".5" stopColor="#fff" stopOpacity="0" /></linearGradient>
      </defs>
      <circle cx="60" cy="60" r="56" fill={`url(#r${id})`} />
      <circle cx="60" cy="60" r="46" fill={`url(#f${id})`} />
      <circle cx="60" cy="60" r="46" fill="none" stroke={d} strokeOpacity=".6" strokeWidth="1.5" />
      <circle cx="60" cy="60" r="41" fill="none" stroke={l} strokeOpacity=".35" strokeWidth="1" strokeDasharray="2 3.2" />
      {glyph && (
        <g transform="translate(36 34) scale(2)" fill="none" strokeLinecap="round" strokeLinejoin="round">
          <g stroke={d} strokeOpacity=".7" strokeWidth="2.6" transform="translate(.4 .6)">{GLYPH[glyph]}</g>
          <g stroke="#fff" strokeWidth="1.9">{GLYPH[glyph]}</g>
        </g>
      )}
      {text && <text x="60" y={sub ? 66 : 72} textAnchor="middle" fontSize={text.length > 2 ? 30 : 36} fontWeight="800" fill="#fff" fontFamily="Onest, sans-serif" style={{ paintOrder: "stroke", stroke: d, strokeWidth: 1.2, strokeOpacity: .5 }}>{text}</text>}
      {sub && <text x="60" y="86" textAnchor="middle" fontSize="12" fontWeight="700" fill="#fff" fillOpacity=".85" fontFamily="Onest, sans-serif">{sub}</text>}
      <ellipse cx="60" cy="34" rx="38" ry="22" fill={`url(#s${id})`} />
    </svg>
  );
}

// Bir nechta tanga ustma-ust (×3 va h.k.)
export function Stack({ n = 3, ...p }) {
  return (
    <span className="pa-stack" style={{ "--n": n }}>
      {Array.from({ length: n }, (_, i) => <span key={i} style={{ "--k": i }}><Token {...p} /></span>)}
    </span>
  );
}

// A'zolik kartasi (Premium)
export function MemberCard({ tone = "black", period }) {
  const id = useId().replace(/:/g, "");
  const gold = tone === "gold";
  return (
    <svg className="pa-card" viewBox="0 0 200 126" width="200" height="126" aria-hidden="true">
      <defs>
        <linearGradient id={`c${id}`} x1="0" y1="0" x2="1" y2="1">
          {gold ? <><stop offset="0" stopColor="#F6E3A8" /><stop offset=".45" stopColor="#C9973A" /><stop offset="1" stopColor="#6E4A12" /></>
                : <><stop offset="0" stopColor="#3A3D45" /><stop offset=".5" stopColor="#16181D" /><stop offset="1" stopColor="#050506" /></>}
        </linearGradient>
        <linearGradient id={`g${id}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#fff" stopOpacity="0" /><stop offset=".5" stopColor="#fff" stopOpacity=".35" /><stop offset="1" stopColor="#fff" stopOpacity="0" /></linearGradient>
      </defs>
      <rect x="1" y="1" width="198" height="124" rx="14" fill={`url(#c${id})`} stroke="#fff" strokeOpacity=".18" />
      <g opacity=".08" stroke="#fff">{[30, 60, 90, 120, 150, 180].map((x) => <path key={x} d={`M${x} 0 L${x - 60} 126`} />)}</g>
      <rect x="18" y="44" width="30" height="22" rx="4" fill={gold ? "#FBEFC6" : "#D9B560"} opacity=".9" />
      <path d="M18 55h30M33 44v22M26 44v22M40 44v22" stroke={gold ? "#8C6420" : "#7A5A1E"} strokeOpacity=".5" strokeWidth=".8" />
      <text x="18" y="30" fontSize="13" fontWeight="800" fill={gold ? "#2A1C05" : "#fff"} fontFamily="Onest, sans-serif" letterSpacing="-.3">Mocklify</text>
      <text x="182" y="30" textAnchor="end" fontSize="9" fontWeight="700" fill={gold ? "#2A1C05" : "#E8C877"} fontFamily="Onest, sans-serif" letterSpacing="1.6">PREMIUM</text>
      <text x="18" y="104" fontSize="10.5" fontWeight="600" fill={gold ? "#3B2808" : "#fff"} fillOpacity=".75" fontFamily="Onest, sans-serif">•••• •••• 2026</text>
      <text x="182" y="106" textAnchor="end" fontSize="15" fontWeight="800" fill={gold ? "#2A1C05" : "#fff"} fontFamily="Onest, sans-serif">{period}</text>
      <rect x="-60" y="0" width="60" height="126" fill={`url(#g${id})`} className="pa-card-shine" />
    </svg>
  );
}

// Sirli sandiq: grafit quti, oltin qirralar, tirqishdan yorug'lik
export function Chest({ size = 130 }) {
  const id = useId().replace(/:/g, "");
  return (
    <svg className="pa-chest" viewBox="0 0 140 130" width={size} height={size * 130 / 140} aria-hidden="true">
      <defs>
        <linearGradient id={`t${id}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4A4E58" /><stop offset="1" stopColor="#2A2D34" /></linearGradient>
        <linearGradient id={`l${id}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#2B2E35" /><stop offset="1" stopColor="#1A1C21" /></linearGradient>
        <linearGradient id={`r${id}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#16171B" /><stop offset="1" stopColor="#0C0D10" /></linearGradient>
        <linearGradient id={`e${id}`} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FCE7A6" /><stop offset="1" stopColor="#B07D1E" /></linearGradient>
      </defs>
      <path d="M70 18l52 24-52 24-52-24z" fill={`url(#t${id})`} />
      <path d="M18 42l52 24v52L18 94z" fill={`url(#l${id})`} />
      <path d="M122 42L70 66v52l52-24z" fill={`url(#r${id})`} />
      <path d="M18 56l52 24 52-24" fill="none" stroke="#FCD679" strokeWidth="2" className="pa-chest-seam" />
      <path d="M70 18l52 24-52 24-52-24zM70 66v52M18 42v52l52 24 52-24V42" fill="none" stroke={`url(#e${id})`} strokeWidth="2.2" strokeLinejoin="round" />
      <path d="M63 72l7 3.2 7-3.2v14l-7 3.2-7-3.2z" fill={`url(#e${id})`} />
      <circle cx="70" cy="80" r="2" fill="#3A2A08" />
      <ellipse cx="70" cy="42" rx="20" ry="9" fill="#FCD679" opacity=".14" />
    </svg>
  );
}

// Emal nishon (profil nishonlari)
export const BADGE = {
  badge_book: ["sapphire", "book"], badge_pen: ["violet", "pen"], badge_mic: ["ember", "mic"], badge_headphones: ["jade", "headphones"],
  badge_flame: ["ruby", "flame"], badge_star: ["amber", "star"], badge_globe: ["ice", "globe"], badge_trophy: ["gold", "trophy"], badge_diamond: ["silver", "diamond"],
};
export function BadgePin({ id: item, size = 96 }) {
  const id = useId().replace(/:/g, "");
  const [metal, glyph] = BADGE[item] || BADGE.badge_star;
  const [l, m, d] = METAL[metal];
  return (
    <svg className="pa-badge" viewBox="0 0 100 110" width={size} height={size * 1.1} aria-hidden="true">
      <defs>
        <linearGradient id={`r${id}`} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FFF6D8" /><stop offset=".5" stopColor="#C9A44E" /><stop offset="1" stopColor="#6B4D12" /></linearGradient>
        <linearGradient id={`e${id}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={m} /><stop offset="1" stopColor={d} /></linearGradient>
      </defs>
      <path d="M50 4l40 14v34c0 26-18 44-40 54C28 96 10 78 10 52V18z" fill={`url(#r${id})`} />
      <path d="M50 12l32 11v29c0 21-14 36-32 45-18-9-32-24-32-45V23z" fill={`url(#e${id})`} />
      <path d="M50 12l32 11v14C66 30 34 30 18 37V23z" fill="#fff" opacity=".18" />
      <g transform="translate(29 30) scale(1.75)" fill="none" stroke="#fff" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">{GLYPH[glyph]}</g>
      <path d="M50 12l32 11" stroke={l} strokeOpacity=".7" strokeWidth="1.2" />
    </svg>
  );
}

// Kichik nishon (ism yonida)
export function BadgeMini({ id, size = 18 }) {
  if (!id || !BADGE[id]) return null;
  return <span className="badge-mini" title=""><BadgePin id={id} size={size} /></span>;
}
