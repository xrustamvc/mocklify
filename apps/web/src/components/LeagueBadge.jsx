import { useId } from "react";

// 7 ta divizion. Har birining o'z shakli bor (raqam emas): tanga, qalqon, toj qalqon,
// kristal, qanotli yurak-tosh, tojli zumrad, nurli olmos. Yuqoriga chiqqan sari belgi boyib boradi.
export const DIVISIONS = [
  { n: 1, key: "bronze", name: "Bronze", c1: "#E0A36B", c2: "#8E5426", c3: "#5E3415" },
  { n: 2, key: "silver", name: "Silver", c1: "#EEF2F7", c2: "#9AA4B2", c3: "#5D6675" },
  { n: 3, key: "gold", name: "Gold", c1: "#FFE58A", c2: "#E8A800", c3: "#8F5E00" },
  { n: 4, key: "sapphire", name: "Sapphire", c1: "#9DBBFF", c2: "#2F5BEA", c3: "#152C8A" },
  { n: 5, key: "ruby", name: "Ruby", c1: "#FF9AAA", c2: "#E0244A", c3: "#7E0F26" },
  { n: 6, key: "emerald", name: "Emerald", c1: "#8BF0C4", c2: "#12A86B", c3: "#05583A" },
  { n: 7, key: "diamond", name: "Diamond", c1: "#F2FDFF", c2: "#7FD8F5", c3: "#2E86C2" },
];
export const division = (n) => DIVISIONS[Math.min(7, Math.max(1, n || 1)) - 1];



export default function LeagueBadge({ n = 1, size = 40, locked = false, title }) {
  const d = division(n);
  const c = d;
  const uid = useId().replace(/:/g, "");
  const g = `lb${uid}`, h = `lh${uid}`;
  const defs = (
    <defs>
      <linearGradient id={g} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={c.c1} /><stop offset=".55" stopColor={c.c2} /><stop offset="1" stopColor={c.c3} />
      </linearGradient>
      <linearGradient id={h} x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#fff" stopOpacity=".75" /><stop offset=".5" stopColor="#fff" stopOpacity="0" />
      </linearGradient>
    </defs>
  );
  const F = `url(#${g})`, H = `url(#${h})`;
  let body;
  switch (d.n) {
    case 1: // Bronza: tishli tanga, ichida bitta burchak
      body = (
        <>
          <path d="M24 4l3.1 2.6 4-.6 1.9 3.6 3.9 1.2.2 4.1 3 2.8-1.6 3.7 1.6 3.7-3 2.8-.2 4.1-3.9 1.2-1.9 3.6-4-.6L24 44l-3.1-2.6-4 .6-1.9-3.6-3.9-1.2-.2-4.1-3-2.8 1.6-3.7-1.6-3.7 3-2.8.2-4.1 3.9-1.2 1.9-3.6 4 .6z" fill={F} />
          <circle cx="24" cy="24" r="13" fill="none" stroke="#fff" strokeOpacity=".45" strokeWidth="1.6" />
          <path d="M17 27l7-6 7 6" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
          <path d="M14 12a14 14 0 0 1 16-3" fill="none" stroke="#fff" strokeOpacity=".55" strokeWidth="2" strokeLinecap="round" />
        </>
      );
      break;
    case 2: // Kumush: qalqon, ikki burchak
      body = (
        <>
          <path d="M24 3l17 6v13c0 11-7.5 18.8-17 23C14.5 40.8 7 33 7 22V9z" fill={F} />
          <path d="M24 3l17 6v13c0 11-7.5 18.8-17 23z" fill="#000" opacity=".1" />
          <path d="M24 7.5L37 12v10c0 8.5-5.7 14.8-13 18.3" fill="none" stroke="#fff" strokeOpacity=".5" strokeWidth="1.5" />
          <path d="M16 21l8-6 8 6M16 29l8-6 8 6" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
          <path d="M9 10l15-5.3V24H9z" fill={H} opacity=".6" />
        </>
      );
      break;
    case 3: // Oltin: tojli qalqon va yulduz
      body = (
        <>
          <path d="M12 9l4-5 4 4 4-5 4 5 4-4 4 5z" fill={F} />
          <path d="M24 8l16 5v10c0 10.5-7 18.2-16 22-9-3.8-16-11.5-16-22V13z" fill={F} />
          <path d="M24 8l16 5v10c0 10.5-7 18.2-16 22z" fill="#000" opacity=".12" />
          <path d="M24 16.5l2.5 5.1 5.6.8-4 3.9 1 5.6-5.1-2.6-5 2.6.9-5.6-4-3.9 5.6-.8z" fill="#fff" />
          <path d="M10 14l14-4.4V24H10z" fill={H} opacity=".55" />
        </>
      );
      break;
    case 4: // Safir: uzun kristal
      body = (
        <>
          <path d="M24 2l13 11v22L24 46 11 35V13z" fill={F} />
          <path d="M24 2v44L11 35V13z" fill="#fff" opacity=".18" />
          <path d="M24 2l13 11-13 6-13-6zM11 35l13-6 13 6-13 11z" fill="#fff" opacity=".22" />
          <path d="M24 19v10" stroke="#fff" strokeOpacity=".7" strokeWidth="1.4" />
          <path d="M14 14l10 4.6" stroke="#fff" strokeOpacity=".8" strokeWidth="1.6" strokeLinecap="round" />
        </>
      );
      break;
    case 5: // Yoqut: qanotli tosh
      body = (
        <>
          <path d="M14 18C9 14 4 15 2 18c3 0 5 2 6 4-2 0-4 1-5 3 4-1 7 0 9 2z" fill={F} />
          <path d="M34 18c5-4 10-3 12 0-3 0-5 2-6 4 2 0 4 1 5 3-4-1-7 0-9 2z" fill={F} />
          <path d="M24 8l11 8-2 15-9 11-9-11-2-15z" fill={F} />
          <path d="M24 8l11 8-11 4-11-4z" fill="#fff" opacity=".3" />
          <path d="M24 20v22l-9-11-2-15z" fill="#fff" opacity=".14" />
          <path d="M16 15.5l6-4" stroke="#fff" strokeOpacity=".85" strokeWidth="1.6" strokeLinecap="round" />
        </>
      );
      break;
    case 6: // Zumrad: tojli sakkizburchak tosh
      body = (
        <>
          <path d="M15 10l3-6 3 4 3-5 3 5 3-4 3 6z" fill={F} />
          <path d="M17 11h14l8 8v14l-8 8H17l-8-8V19z" fill={F} />
          <path d="M21 17h6l4 4v8l-4 4h-6l-4-4v-8z" fill="#fff" opacity=".24" />
          <path d="M17 11l4 6M31 11l-4 6M39 19l-8 2M39 33l-8-4M31 41l-4-8M17 41l4-8M9 33l8-4M9 19l8 2" stroke="#fff" strokeOpacity=".35" strokeWidth="1.2" />
          <path d="M11 20l6-6" stroke="#fff" strokeOpacity=".85" strokeWidth="1.8" strokeLinecap="round" />
        </>
      );
      break;
    default: // Olmos: nurli brilliant
      body = (
        <>
          <g stroke={c.c2} strokeWidth="2" strokeLinecap="round" opacity=".9">
            <path d="M24 1v4M6 8l3 3M42 8l-3 3M1 22h4M43 22h4" />
          </g>
          <path d="M14 10h20l9 10-19 25L5 20z" fill={F} />
          <path d="M14 10l5 10h10l5-10M5 20h38M19 20l5 25 5-25" fill="none" stroke="#fff" strokeOpacity=".55" strokeWidth="1.2" strokeLinejoin="round" />
          <path d="M14 10h20l-5 10H19z" fill="#fff" opacity=".45" />
          <path d="M5 20h14l5 25z" fill="#fff" opacity=".22" />
          <circle cx="36" cy="13" r="1.6" fill="#fff" />
        </>
      );
  }
  return (
    <svg className={`lg-badge lg-${d.key}${locked ? " locked" : ""}`} width={size} height={size} viewBox="0 0 48 48" role="img" aria-label={title || d.name}>
      {defs}
      {body}
      {locked && (
        <g transform="translate(36 36) scale(.8)">
          <circle r="8.5" fill="#6B7280" stroke="#fff" strokeWidth="2" />
          <path d="M-3 -0.5v-1.6a3 3 0 0 1 6 0v1.6M-4 -0.5h8v5h-8z" fill="none" stroke="#fff" strokeWidth="1.6" strokeLinejoin="round" />
        </g>
      )}
    </svg>
  );
}
