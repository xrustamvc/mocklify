// Kirish sahifasining o'ng paneli: har xil fanlardan "jonli" savol kartochkalari navbat bilan o'ynaydi.
// Savol chiqadi -> javob belgilanadi -> +10 XP uchadi -> keyingi fan kartochkasi oldinga suriladi.
import { useEffect, useState } from "react";
import { useI18n } from "../lib/i18n";

const TICK = 3800;
// tracks: IELTS, CEFR, SAT, DTM, English, Russian, Maths, Physics, Chemistry
const CARDS = [
  { track: 4, color: "#12A150", kind: "choice", q: (t) => t("pv.lang.q"), opts: ["Goodbye", "Hello", "Thanks", "Sorry"], right: 1 },
  { track: 6, color: "#F59E0B", kind: "solve", lines: ["2x + 6 = 14", "2x = 8", "x = 4"] },
  { track: 0, color: "#E5484D", kind: "bands", bands: [["L", 7], ["R", 7.5], ["W", 6], ["S", 6.5]], overall: "7.0" },
  { track: 5, color: "#7C4DDB", kind: "flip", front: "Спасибо", back: "Thank you" },
  { track: 8, color: "#0E9384", kind: "choice", q: () => "2H₂ + O₂ → ?", opts: ["CO₂", "2H₂O", "NaCl", "O₃"], right: 1 },
  { track: 3, color: "#C2410C", kind: "choice", q: () => "Amir Temur · ?", opts: ["1220", "1336", "1405", "1501"], right: 1 },
  { track: 7, color: "#2563EB", kind: "solve", lines: ["F = m · a", "m = 2 kg, a = 3 m/s²", "F = 6 N"] },
];
const N = CARDS.length;
const GLYPHS = ["∑", "π", "あ", "Ж", "H₂O", "√x", "A+", "가", "∫", "Ω", "B2", "7.5", "%", "Δ", "ё", "x²"];

function reduced() {
  return typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
}

function Card({ c, live, t }) {
  return (
    <div className="sx-card-in">
      <span className="sx-tag" style={{ background: c.color }}>{t("tracks")[c.track]}</span>
      {c.kind === "choice" && (
        <>
          <p className="sx-q">{c.q(t)}</p>
          <div className="sx-opts">
            {c.opts.map((o, i) => (
              <span key={o} className={`sx-opt ${i === c.right ? "right" : ""}`} style={{ "--d": `${i * 70}ms` }}>
                {o}{i === c.right && <span className="sx-tap" aria-hidden="true" />}
              </span>
            ))}
          </div>
        </>
      )}
      {c.kind === "solve" && (
        <div className="sx-solve">
          {c.lines.map((l, i) => <p key={l} className={i === c.lines.length - 1 ? "last" : ""} style={{ "--d": `${200 + i * 520}ms` }}>{l}</p>)}
        </div>
      )}
      {c.kind === "bands" && (
        <div className="sx-bands">
          <div className="sx-bars">
            {c.bands.map(([k, v], i) => (
              <span key={k} style={{ "--h": `${(v / 9) * 100}%`, "--d": `${150 + i * 120}ms` }}><i /><b>{k}</b></span>
            ))}
          </div>
          <div className="sx-overall"><small>Overall</small><b>{c.overall}</b></div>
        </div>
      )}
      {c.kind === "flip" && (
        <div className="sx-flip"><div className="sx-flip-in"><span>{c.front}</span><span className="back">{c.back}</span></div></div>
      )}
      {live && <span className="sx-xp" aria-hidden="true">+10 XP</span>}
    </div>
  );
}

export default function AuthShowcase({ compact = false }) {
  const { t } = useI18n();
  const [i, setI] = useState(0);
  const [xp, setXp] = useState(120);
  const still = reduced();

  useEffect(() => {
    if (still) return;
    const a = setInterval(() => setI((x) => x + 1), TICK);
    return () => clearInterval(a);
  }, [still]);
  // XP hisoblagichi uchayotgan chip yetib borganda oshadi
  useEffect(() => {
    if (still || i === 0) return;
    setXp((x) => x + 10);
  }, [i, still]);

  const cur = CARDS[i % N];
  const word = t("tracks")[cur.track];
  const slots = [-1, 0, 1, 2].map((s) => ({ s, n: i + s }));

  return (
    <div className={`sx${compact ? " sx-compact" : ""}`} style={{ "--sc": cur.color }} aria-hidden="true">
      <div className="sx-glow" />
      <div className="sx-glyphs">
        {GLYPHS.map((g, k) => (
          <span key={g} style={{ left: `${(k * 61) % 96}%`, "--dur": `${18 + (k * 7) % 16}s`, "--del": `${-(k * 3.1) % 20}s`, fontSize: `${16 + (k * 5) % 22}px` }}>{g}</span>
        ))}
      </div>

      {!compact && <div className="sx-top">
        <span className="sx-chip">🔥 <b>12</b></span>
        <span className="sx-chip"><span className="sx-bolt">⚡</span> <b key={xp} className="sx-bump">{xp}</b></span>
      </div>}

      <div className="sx-head">
        <h1 className="sx-word" key={i}>
          {[...word].map((ch, k) => <span key={k} style={{ "--d": `${k * 28}ms` }}>{ch === " " ? " " : ch}</span>)}
        </h1>
        <p className="sx-sub">{t("side.title")}</p>
      </div>

      {!compact && <><div className="sx-deck">
        {slots.map(({ s, n }) => {
          if (n < 0) return null;
          const c = CARDS[n % N];
          return (
            <div key={n} className={`sx-card s${s + 1}${s === 0 ? " live" : ""}`}>
              <Card c={c} live={s === 0 && !still} t={t} />
            </div>
          );
        })}
      </div>

      <div className="sx-dots">
        {CARDS.map((c, k) => <span key={k} className={k === i % N ? "on" : ""} style={{ "--c": c.color }} />)}
      </div></>}
    </div>
  );
}

// Telefon uchun: ixcham ko'k karta, fan nomi harfma-harf almashadi
export function TrackMarquee() {
  return <div className="sx-mini"><AuthShowcase compact /></div>;
}
