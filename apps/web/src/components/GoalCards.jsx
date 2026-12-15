import { useEffect, useState } from "react";
import { useI18n } from "../lib/i18n";

// "Nimani o'rganmoqchisiz?" — har bir yo'nalish uchun katta rangli kartochka va o'z qahramoni.
// Qahramon burchakdan mo'ralaydi, yonidagi yorliq navbat bilan almashadi.

const Eyes = ({ x = 0, y = 0, gap = 18, r = 4.2 }) => (
  <g transform={`translate(${x} ${y})`}><g className="gk-eyes">
    <ellipse cx={-gap / 2} cy="0" rx={r} ry={r * 1.25} fill="#17181C" />
    <ellipse cx={gap / 2} cy="0" rx={r} ry={r * 1.25} fill="#17181C" />
    <circle cx={-gap / 2 + 1.4} cy="-1.6" r="1.3" fill="#fff" />
    <circle cx={gap / 2 + 1.4} cy="-1.6" r="1.3" fill="#fff" />
  </g></g>
);
const Smile = ({ x = 0, y = 0, w = 10 }) => <path d={`M${x - w / 2} ${y} q${w / 2} ${w * 0.7} ${w} 0`} fill="none" stroke="#17181C" strokeWidth="3" strokeLinecap="round" />;

const MASCOTS = {
  // Ikki gaplashayotgan pufakcha
  language: (
    <svg viewBox="0 0 150 130" aria-hidden="true">
      <g className="gk-float2"><path d="M96 18h34a12 12 0 0 1 12 12v18a12 12 0 0 1-12 12h-8l-8 9v-9h-18a12 12 0 0 1-12-12V30a12 12 0 0 1 12-12z" fill="#FFD43B" />
        <circle cx="105" cy="39" r="3" fill="#17181C" /><circle cx="115" cy="39" r="3" fill="#17181C" /><circle cx="125" cy="39" r="3" fill="#17181C" /></g>
      <g className="gk-body"><path d="M20 40h70a18 18 0 0 1 18 18v30a18 18 0 0 1-18 18H48l-16 14v-14h-12A18 18 0 0 1 2 88V58a18 18 0 0 1 18-18z" fill="#fff" />
        <Eyes x={55} y={68} gap={22} r={5} /><Smile x={55} y={83} w={14} /><circle cx="34" cy="80" r="4" fill="#FF9AA2" opacity=".7" /><circle cx="76" cy="80" r="4" fill="#FF9AA2" opacity=".7" /></g>
    </svg>
  ),
  // Medal: lentali yulduz
  certificate: (
    <svg viewBox="0 0 150 140" aria-hidden="true">
      <path d="M52 78 38 132l20-10 12 18 10-56z" fill="#E5484D" /><path d="M98 78l14 54-20-10-12 18-10-56z" fill="#C2410C" />
      <g className="gk-body"><circle cx="75" cy="62" r="46" fill="#FFC21A" /><circle cx="75" cy="62" r="36" fill="#FFD95A" />
        <path d="M75 36l6.5 13.2 14.5 2.1-10.5 10.2 2.5 14.5L75 69l-13 6.9 2.5-14.5L54 51.3l14.5-2.1z" fill="#FFC21A" opacity=".55" />
        <Eyes x={75} y={60} gap={22} r={5} /><Smile x={75} y={74} w={14} /></g>
    </svg>
  ),
  // Kolba: ichida pufakchalar
  subject: (
    <svg viewBox="0 0 150 140" aria-hidden="true">
      <g className="gk-bubbles"><circle cx="70" cy="14" r="5" fill="#fff" opacity=".8" /><circle cx="84" cy="4" r="3.5" fill="#fff" opacity=".6" /><circle cx="62" cy="0" r="2.5" fill="#fff" opacity=".5" /></g>
      <g className="gk-body"><path d="M58 22h34v8h-4v24l30 52a14 14 0 0 1-12 21H44a14 14 0 0 1-12-21l30-52V30h-4z" fill="#fff" />
        <path d="M43 88h64l8 18a8 8 0 0 1-7 12H42a8 8 0 0 1-7-12z" fill="#7CE0A8" />
        <Eyes x={75} y={74} gap={20} r={4.6} /><Smile x={75} y={86} w={12} /></g>
    </svg>
  ),
  // Bitiruvchi qalpoq kiygan qahramon
  dtm: (
    <svg viewBox="0 0 150 140" aria-hidden="true">
      <g className="gk-body"><circle cx="75" cy="80" r="40" fill="#fff" /><Eyes x={75} y={82} gap={22} r={5} /><Smile x={75} y={96} w={14} />
        <circle cx="52" cy="94" r="4.5" fill="#FF9AA2" opacity=".6" /><circle cx="98" cy="94" r="4.5" fill="#FF9AA2" opacity=".6" />
        <path d="M75 24 132 46 75 68 18 46z" fill="#17181C" /><path d="M48 56v14c0 6 12 11 27 11s27-5 27-11V56l-27 12z" fill="#2B2E36" />
        <g className="gk-tassel"><path d="M118 52v26" stroke="#FFC21A" strokeWidth="3" /><path d="M114 76h8l-2 12h-4z" fill="#FFC21A" /></g></g>
    </svg>
  ),
  // Doska: "A+" yozilgan
  teacher: (
    <svg viewBox="0 0 150 140" aria-hidden="true">
      <path d="M44 118 32 138M106 118l12 20" stroke="#7A4A12" strokeWidth="6" strokeLinecap="round" />
      <g className="gk-body"><rect x="14" y="22" width="122" height="96" rx="12" fill="#8B5A1E" /><rect x="22" y="30" width="106" height="80" rx="7" fill="#1E5E3C" />
        <text x="100" y="58" fill="#fff" fontSize="20" fontWeight="800" fontFamily="Onest, sans-serif" opacity=".9">A+</text>
        <Eyes x={60} y={64} gap={22} r={5} /><path d="M50 82q10 8 20 0" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" />
        <rect x="96" y="104" width="22" height="7" rx="3" fill="#fff" /></g>
    </svg>
  ),
};

const CHIPS = {
  language: () => ["Hello!", "Salom!", "Привет!", "안녕!", "Merhaba!", "Hallo!"],
  certificate: () => ["IELTS 7.5", "SAT 1480", "CEFR C1", "TOPIK 5"],
  subject: () => ["x² = 49", "H₂O", "F = m·a", "π ≈ 3.14"],
  dtm: (t) => t("ob.c.dtm.chips"),
  teacher: (t) => t("ob.c.teacher.chips"),
};

function Card({ g, i, onPick, picking }) {
  const { t } = useI18n();
  const raw = CHIPS[g](t);
  const chips = Array.isArray(raw) ? raw : [String(raw)];
  const [k, setK] = useState(0);
  useEffect(() => {
    if (window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) return;
    const a = setInterval(() => setK((x) => (x + 1) % chips.length), 2200 + i * 230);
    return () => clearInterval(a);
  }, [chips.length, i]);
  return (
    <button type="button" className={`gk gk-${g}${picking === g ? " picking" : ""}${picking && picking !== g ? " away" : ""}`}
      style={{ "--i": i }} onClick={() => onPick(g)} disabled={!!picking}>
      <span className="gk-sparks" aria-hidden="true"><i /><i /><i /></span>
      <span className="gk-mascot">{MASCOTS[g]}</span>
      <span className="gk-chip" key={k} aria-hidden="true">{chips[k]}</span>
      <span className="gk-text">
        <small className="gk-tag">{t(`ob.c.${g}.tag`)}</small>
        <b className="gk-title">{t(`ob.g.${g}`)}</b>
        <span className="gk-sub">{t(`ob.g.${g}.text`)}</span>
      </span>
      <span className="gk-cta">
        {t(`ob.c.${g}.cta`)}
        <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
      </span>
    </button>
  );
}

export default function GoalCards({ goals, onPick }) {
  const [picking, setPicking] = useState(null);
  const pick = (g) => {
    setPicking(g);
    const still = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
    setTimeout(() => onPick(g), still ? 0 : 420); // tanlangan kartochka "ochilib" keyingi qadamga o'tadi
  };
  return (
    <div className="gk-list">
      {goals.map((g, i) => <Card key={g} g={g} i={i} onPick={pick} picking={picking} />)}
    </div>
  );
}
