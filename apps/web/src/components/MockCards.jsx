import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Icons } from "./Icons";

// Mock va practice sahifalari uchun umumiy ko'rinish: rangli banner va rangli polosali kartalar.
const TONES = ["listening", "reading", "writing", "speaking", "rw", "math"];
export const toneAt = (i) => TONES[i % TONES.length];

const Check = () => (<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7" /></svg>);
const Clock = () => (<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></svg>);

// Banner bezagi: rang almashganda supuriladigan qatlam, katta xira yozuv va suzuvchi shisha varaqlar
export function HeroDecor({ tone, mark, art = "sheets", day }) {
  return (
    <>
      <span key={`w-${tone}`} className="spx-wipe" aria-hidden="true" />
      <span key={`m-${mark}`} className="spx-mark" aria-hidden="true">{mark}</span>
      <span className="spx-art" aria-hidden="true">
        {art === "calendar" ? (
          <svg viewBox="0 0 170 150">
            <g className="a3"><rect x="96" y="20" width="66" height="54" rx="14" fill="rgba(255,255,255,.16)" stroke="rgba(255,255,255,.35)" />
              <rect x="108" y="36" width="40" height="6" rx="3" fill="rgba(255,255,255,.8)" /><rect x="108" y="50" width="26" height="6" rx="3" fill="rgba(255,255,255,.5)" /></g>
            <g className="a1">
              <rect x="20" y="26" width="104" height="104" rx="18" fill="rgba(255,255,255,.26)" stroke="rgba(255,255,255,.6)" transform="rotate(-6 72 78)" />
              <g transform="rotate(-6 72 78)">
                <rect x="20" y="26" width="104" height="28" rx="18" fill="rgba(255,255,255,.3)" />
                <circle cx="46" cy="22" r="4.5" fill="#fff" /><circle cx="98" cy="22" r="4.5" fill="#fff" />
                <text x="72" y="110" textAnchor="middle" fill="#fff" fontSize="46" fontWeight="800" fontFamily="Onest, sans-serif">{day}</text>
              </g>
            </g>
            <g className="a2"><circle cx="140" cy="116" r="20" fill="rgba(255,255,255,.22)" stroke="rgba(255,255,255,.5)" />
              <path d="M131 116l6 6 12-12" fill="none" stroke="#fff" strokeWidth="3.4" strokeLinecap="round" strokeLinejoin="round" /></g>
          </svg>
        ) : (
        <svg viewBox="0 0 170 150">
          <g className="a3"><rect x="70" y="8" width="88" height="112" rx="14" fill="rgba(255,255,255,.14)" stroke="rgba(255,255,255,.35)" transform="rotate(12 114 64)" /></g>
          <g className="a2"><rect x="44" y="16" width="88" height="112" rx="14" fill="rgba(255,255,255,.2)" stroke="rgba(255,255,255,.45)" transform="rotate(4 88 72)" /></g>
          <g className="a1">
            <rect x="16" y="26" width="92" height="116" rx="14" fill="rgba(255,255,255,.28)" stroke="rgba(255,255,255,.6)" transform="rotate(-6 62 84)" />
            <g transform="rotate(-6 62 84)">
              {[52, 76, 100].map((y, i) => (
                <g key={y}>
                  <circle cx="36" cy={y + 4} r="7" fill={i < 2 ? "#fff" : "none"} stroke="#fff" strokeWidth="1.6" />
                  <rect x="50" y={y} width={i === 1 ? 32 : 44} height="7" rx="3.5" fill={i < 2 ? "rgba(255,255,255,.95)" : "rgba(255,255,255,.55)"} />
                </g>
              ))}
            </g>
          </g>
        </svg>
        )}
      </span>
    </>
  );
}

// Son 0 dan sanab chiqadi (bannerdagi natijalar uchun)
export function useCountUp(to, ms = 900) {
  const [v, setV] = useState(0);
  useEffect(() => {
    if (window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) { setV(to); return; }
    let raf, t0;
    const step = (ts) => { t0 ??= ts; const k = Math.min(1, (ts - t0) / ms); setV(to * (1 - Math.pow(1 - k, 3))); if (k < 1) raf = requestAnimationFrame(step); };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
  }, [to, ms]);
  return v;
}

// Sahifa tepasidagi banner; steps — mock bosqichlari (masalan Listening 45 daq → Reading 60 daq)
export function MockHero({ tone = "all", ws, wsTo = "/profile#ws", title, sub, steps, right, mark = "MOCK" }) {
  return (
    <header className={`spx-hero mkh t-${tone}`}>
      <HeroDecor tone={tone} mark={mark} />
      <div className="spx-hero-txt">
        {ws && <Link to={wsTo} className="spx-ws">{ws}</Link>}
        <h1>{title}</h1>
        {sub && <p>{sub}</p>}
        {steps?.length > 0 && (
          <ol className="mkh-steps">
            {steps.map((s, i) => (
              <li key={i}><b>{s.n ?? i + 1}</b><span>{s.label}<small>{s.meta}</small></span></li>
            ))}
          </ol>
        )}
      </div>
      {right && <div className="mkh-right">{right}</div>}
    </header>
  );
}

// Bitta mock kartasi. to (havola) yoki onClick (tugma) beriladi.
export function MockCard({ i = 0, tone, label, title, meta, best, done, action, to, onClick, extra }) {
  const Inner = (
    <>
      <span className="spx-band">
        <i className="spx-ico" aria-hidden="true"><Icons.mock /></i>
        <span className="spx-num" aria-hidden="true">{String(i + 1).padStart(2, "0")}</span>
        {done && <span className="spx-badge"><Check />{done}</span>}
      </span>
      <span className="spx-body">
        <span className="spx-sec">{label}</span>
        <b className="spx-title">{title}</b>
        {meta && <span className="spx-meta"><Clock />{meta}</span>}
        <span className="spx-foot">
          <span className="spx-btn">{action}</span>
          {best && <span className="spx-best">{best}</span>}
        </span>
      </span>
    </>
  );
  const cls = `spx-card s-${tone || toneAt(i)}${done ? " solved" : ""}`;
  // Qo'shimcha havola bo'lsa: karta oddiy blok, asosiy havola uni to'liq qoplaydi, qo'shimchasi ustida turadi
  if (extra) return (
    <li style={{ "--i": Math.min(i, 12) }}>
      <div className={`${cls} has-extra`}>
        {Inner}
        <Link to={to} className="mkc-cover" aria-label={`${label}: ${action}`} />
        <span className="mkc-extra">{extra}</span>
      </div>
    </li>
  );
  return (
    <li style={{ "--i": Math.min(i, 12) }}>
      {to ? <Link to={to} className={cls}>{Inner}</Link> : <button type="button" className={cls} onClick={onClick}>{Inner}</button>}
    </li>
  );
}

// "Tez orada" sahifasi
export function SoonCard({ icon = "mock", tone = "all", title, text, badge, back }) {
  const Icon = Icons[icon] || Icons.mock;
  return (
    <div className="soon">
      <div className={`soon-card t-${tone}`}>
        <span className="soon-glow" aria-hidden="true" />
        <i className="soon-ico" aria-hidden="true"><Icon /></i>
        {badge && <span className="soon-badge">{badge}</span>}
        <h1>{title}</h1>
        {text && <p>{text}</p>}
        {back && <Link to="/dashboard" className="soon-btn">{back}</Link>}
      </div>
    </div>
  );
}
