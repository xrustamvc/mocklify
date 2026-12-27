import { Link } from "react-router-dom";
import { Icons } from "./Icons";

// Mock va practice sahifalari uchun umumiy ko'rinish: rangli banner va rangli polosali kartalar.
const TONES = ["listening", "reading", "writing", "speaking", "rw", "math"];
export const toneAt = (i) => TONES[i % TONES.length];

const Check = () => (<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7" /></svg>);
const Clock = () => (<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></svg>);

// Sahifa tepasidagi banner; steps — mock bosqichlari (masalan Listening 45 daq → Reading 60 daq)
export function MockHero({ tone = "all", ws, wsTo = "/profile#ws", title, sub, steps, right }) {
  return (
    <header className={`spx-hero mkh t-${tone}`}>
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
