// Kirish, ro'yxatdan o'tish va onboarding uchun umumiy karkas.
// Noutbuk: chapda forma, o'ngda platformaning namunasi. Telefon: ixcham sarlavha + forma, ortiqcha narsasiz.
import { useState } from "react";
import { LangSwitch, LanguagePicker, hasChosenLang, useI18n } from "../lib/i18n";

export function Logo({ size = 40 }) {
  return <img src="/logo.svg" alt="" width={size} height={size} className="logo-mark" />;
}

function Preview() {
  const { t } = useI18n();
  return (
    <div className="pv" aria-hidden="true">
      <div className="pv-card pv-lang">
        <span className="pv-tag">{t("pv.lang")}</span>
        <p className="pv-q">{t("pv.lang.q")}</p>
        <div className="pv-opts">
          {["Goodbye", "Hello", "Thanks", "Sorry"].map((o) => (
            <span key={o} className={`pv-opt ${o === "Hello" ? "right" : ""}`}>{o}</span>
          ))}
        </div>
      </div>
      <div className="pv-row">
        <div className="pv-card">
          <span className="pv-tag">{t("pv.math")}</span>
          <p className="pv-eq">2x + 6 = 14</p>
          <span className="pv-answer">x = 4 <i>{t("pv.correct")}</i></span>
        </div>
        <div className="pv-card">
          <span className="pv-tag">{t("pv.exam")}</span>
          <p className="pv-eq">{t("pv.exam.score")}</p>
          <span className="pv-bands">
            {[["L", 7], ["R", 6.5], ["W", 6], ["S", 6.5]].map(([k, v]) => (
              <span key={k}><b>{k}</b>{v}</span>
            ))}
          </span>
        </div>
      </div>
    </div>
  );
}

export default function AuthShell({ children }) {
  const { t } = useI18n();
  const [picked, setPicked] = useState(hasChosenLang);
  return (
    <div className="auth">
      <main className="auth-main">
        <header className="auth-head">
          <a href="/" className="auth-brand">
            <Logo size={32} />
            <span className="wordmark">Mocklify</span>
          </a>
          {picked && <LangSwitch />}
        </header>
        <div className="auth-panel">
          {picked ? (
            <>
              {children}
              <p className="auth-legal">{t("auth.legal")}</p>
            </>
          ) : <LanguagePicker onDone={() => setPicked(true)} />}
        </div>
      </main>
      <aside className="auth-side">
        <div className="side-inner">
          <h1>{t("side.title")}</h1>
          <p className="side-text">{t("side.text")}</p>
          <Preview />
          <ul className="tracks">
            {t("tracks").map((x) => <li key={x}>{x}</li>)}
          </ul>
        </div>
      </aside>
    </div>
  );
}

// Telefonda sarlavha ostida ko'rinadigan yo'nalishlar qatori
export function TrackStrip() {
  const { t } = useI18n();
  return (
    <ul className="tracks strip" aria-label="Subjects">
      {t("tracks").map((x) => <li key={x}>{x}</li>)}
    </ul>
  );
}
