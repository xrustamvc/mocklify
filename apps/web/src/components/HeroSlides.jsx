import { useEffect, useRef, useState } from "react";
import { CertSample } from "./PickVisuals";

// Kirish sahifasining boshi: har bir imtihon uchun o'z rangidagi slayd.
// Yangi slayd o'ngdan supurib kiradi (orqaga bo'lsa chapdan), matn va sertifikat namunasi harakat bilan joyiga tushadi.
const SLIDES = [
  { id: "ielts", theme: "blue", cert: "ielts", certName: "IELTS", mark: "IELTS" },
  { id: "cefr", theme: "teal", cert: "cefr", certName: "CEFR", mark: "CEFR" },
  { id: "sat", theme: "dark", cert: "sat", certName: "SAT", mark: "SAT" },
  { id: "ms", theme: "light", cert: "ms", certName: "Milliy sertifikat", mark: "A+" },
];
const AUTO_MS = 6500, WIPE_MS = 950;

export default function HeroSlides({ t, onStart, onSignin }) {
  const [cur, setCur] = useState(0);
  const [prev, setPrev] = useState(null);
  const [dir, setDir] = useState(1);
  const [run, setRun] = useState(0);
  const [paused, setPaused] = useState(false);
  const timer = useRef(null);
  const reduce = typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

  const go = (i, d) => {
    const n = SLIDES.length, next = ((i % n) + n) % n;
    if (next === cur) return;
    clearTimeout(timer.current);
    setDir(d ?? (next > cur ? 1 : -1));
    setPrev(cur); setCur(next); setRun((r) => r + 1);
    timer.current = setTimeout(() => setPrev(null), reduce ? 0 : WIPE_MS + 50);
  };
  useEffect(() => () => clearTimeout(timer.current), []);
  useEffect(() => {
    if (paused) return;
    const id = setTimeout(() => go(cur + 1, 1), AUTO_MS);
    return () => clearTimeout(id);
  }, [cur, paused]); // eslint-disable-line react-hooks/exhaustive-deps

  const s = SLIDES[cur];
  return (
    <section className={`hs t-${s.theme}`} onMouseEnter={() => setPaused(true)} onMouseLeave={() => setPaused(false)} aria-roledescription="carousel" aria-label={t("hs.label")}>
      {SLIDES.map((x, i) => (i === cur || i === prev) && (
        <div key={i === cur ? `c${run}` : `p${i}`} className={`hs-layer t-${x.theme}${i === cur ? ` in ${dir > 0 ? "fwd" : "bwd"}` : " out"}`}
             aria-hidden={i !== cur || undefined}>
          <span className="hs-mark" aria-hidden="true">{x.mark}</span>
          <div className="hs-body">
            <div className="hs-copy">
              <p className="hs-kicker">{t(`hs.${x.id}.k`)}</p>
              <h1 className="hs-title"><span>{x.certName === "Milliy sertifikat" ? t("hs.ms.name") : x.certName}</span><span>{t(`hs.${x.id}.h`)}</span></h1>
              <p className="hs-lead">{t(`hs.${x.id}.p`)}</p>
              <div className="hs-cta">
                <button type="button" className="hs-btn" onClick={onStart} tabIndex={i === cur ? undefined : -1}>
                  {t("lp.start")}
                  <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" /></svg>
                </button>
                <button type="button" className="hs-link" onClick={onSignin} tabIndex={i === cur ? undefined : -1}>{t("lp.signin.long")}</button>
              </div>
            </div>
            <div className="hs-visual" aria-hidden="true">
              <span className="hs-shadow" />
              <span className="hs-cert back"><CertSample id={SLIDES[(i + 1) % SLIDES.length].cert} name={SLIDES[(i + 1) % SLIDES.length].certName} /></span>
              <span className="hs-cert front"><CertSample id={x.cert} name={x.certName} /></span>
            </div>
          </div>
        </div>
      ))}

      <div className="hs-dots" aria-hidden="true">{SLIDES.map((x, i) => <i key={x.id} className={i === cur ? "on" : ""} />)}</div>

      <div className="hs-bar">
        <button type="button" className="hs-arrow" onClick={() => go(cur - 1, -1)} aria-label={t("hl.prev")}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg>
        </button>
        <div className="hs-picks" role="tablist">
          {SLIDES.map((x, i) => (
            <button key={x.id} type="button" role="tab" aria-selected={i === cur} className={`hs-pick${i === cur ? " on" : ""}`} onClick={() => go(i)}>
              <span className="hs-pick-img"><CertSample id={x.cert} name={x.certName} /></span>
              <span className="hs-pick-txt"><b>{x.id === "ms" ? t("hs.ms.name") : x.certName}</b><small>{t(`hs.${x.id}.m`)}</small></span>
              {i === cur && !paused && !reduce && <i className="hs-pick-bar" key={`b${run}`} style={{ animationDuration: `${AUTO_MS}ms` }} />}
            </button>
          ))}
        </div>
        <button type="button" className="hs-arrow" onClick={() => go(cur + 1, 1)} aria-label={t("hl.next")}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>
        </button>
      </div>
    </section>
  );
}
