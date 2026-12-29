// Yo'riqnoma (qisqa qadamlar) va Hujjatlar (formatlar, baholash, AI, ma'lumotlar)
import { useState } from "react";
import { Link } from "react-router-dom";
import { useI18n } from "../lib/i18n";
import { FeedbackModal } from "../components/AppMenu";

export function Help() {
  const { t } = useI18n();
  const [fb, setFb] = useState(false);
  const steps = [1, 2, 3, 4, 5, 6];
  return (
    <div className="hd">
      <header className="set-hero">
        <h1>{t("hp.title")}</h1>
        <p>{t("hp.sub")}</p>
      </header>
      <ol className="hd-steps">
        {steps.map((n) => (
          <li key={n} className="hd-step">
            <span className="hd-n" aria-hidden="true">{n}</span>
            <div>
              <h2>{t(`hp.s${n}`)}</h2>
              <p>{t(`hp.s${n}d`)}</p>
              {n === 6 && <button type="button" className="set-btn" onClick={() => setFb(true)}>{t("am.feedback")}</button>}
            </div>
          </li>
        ))}
      </ol>
      <p className="hd-more">{t("hp.more")} <Link to="/docs">{t("am.docs")}</Link></p>
      {fb && <FeedbackModal onClose={() => setFb(false)} />}
    </div>
  );
}

export function Docs() {
  const { t } = useI18n();
  const parts = [
    ["formats", ["dc.f.ielts", "dc.f.cefr", "dc.f.sat", "dc.f.ms"]],
    ["scoring", ["dc.s1", "dc.s2", "dc.s3"]],
    ["ai", ["dc.a1", "dc.a2", "dc.a3"]],
    ["data", ["dc.d1", "dc.d2", "dc.d3"]],
  ];
  return (
    <div className="hd">
      <header className="set-hero">
        <h1>{t("dc.title")}</h1>
        <p>{t("dc.sub")}</p>
      </header>
      <nav className="hd-toc" aria-label={t("dc.title")}>
        {parts.map(([id]) => <a key={id} href={`#dc-${id}`}>{t(`dc.${id}`)}</a>)}
      </nav>
      {parts.map(([id, keys]) => (
        <section key={id} id={`dc-${id}`} className="set-sec">
          <h2>{t(`dc.${id}`)}</h2>
          <div className="set-card hd-card">
            <ul>{keys.map((k) => <li key={k}>{t(k)}</li>)}</ul>
          </div>
        </section>
      ))}
    </div>
  );
}
