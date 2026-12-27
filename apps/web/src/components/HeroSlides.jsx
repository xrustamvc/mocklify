import { useEffect, useRef, useState } from "react";
import { CertSample, Flag, SubjectIcon } from "./PickVisuals";

// Kirish sahifasining boshi: har bir imtihon uchun o'z rangidagi slayd.
// Yangi slayd o'ngdan supurib kiradi (orqaga bo'lsa chapdan), matn va sertifikat namunasi harakat bilan joyiga tushadi.
const SLIDES = [
  { id: "ielts", theme: "blue", cert: "ielts", certName: "IELTS", mark: "IELTS" },
  { id: "cefr", theme: "teal", cert: "cefr", certName: "CEFR", mark: "CEFR" },
  { id: "sat", theme: "dark", cert: "sat", certName: "SAT", mark: "SAT" },
  { id: "ms", theme: "light", cert: "ms", certName: "Milliy sertifikat", mark: "A+" },
  { id: "lang", theme: "violet", kind: "lang", mark: "Hello" },
  { id: "subj", theme: "orange", kind: "subj", mark: "x²" },
];
const AUTO_MS = 5000, WIPE_MS = 950;

const GREET = [["en", "Hello!", "English"], ["ko", "안녕하세요!", "한국어"], ["ru", "Привет!", "Русский"], ["tr", "Merhaba!", "Türkçe"]];
const SUBJ = ["math", "physics", "chemistry", "biology", "history", "geography"];

// Slayd o'rtasidagi rasm: sertifikat namunasi, tillar kartasi yoki fanlar kartasi
function Visual({ x, next, t }) {
  if (x.kind === "lang") return (
    <>
      <span className="hs-card back"><span className="hs-lang">{GREET.slice(2).map(([c, w]) => <span key={c}><Flag code={c} /><b>{w}</b></span>)}</span></span>
      <span className="hs-card front">
        <span className="hs-card-hd"><b>{t("hs.lang.card")}</b><small>{t("hs.lang.lvl")}</small></span>
        <span className="hs-lang">{GREET.map(([c, w, n], i) => <span key={c} style={{ "--k": i }}><Flag code={c} /><b>{w}</b><small>{n}</small></span>)}</span>
      </span>
    </>
  );
  if (x.kind === "subj") return (
    <>
      <span className="hs-card back"><span className="hs-formula">E = mc²</span></span>
      <span className="hs-card front">
        <span className="hs-card-hd"><b>{t("hs.subj.card")}</b><small>{t("hs.subj.lvl")}</small></span>
        <span className="hs-subj">{SUBJ.map((k, i) => <span key={k} style={{ "--k": i }}><SubjectIcon id={k} /></span>)}</span>
        <span className="hs-formula small">x² − 5x + 6 = 0 → x = 2; 3</span>
      </span>
    </>
  );
  return (
    <>
      {next.cert && <span className="hs-cert back"><CertSample id={next.cert} name={next.certName} /></span>}
      <span className="hs-cert front"><CertSample id={x.cert} name={x.certName} /></span>
    </>
  );
}

const nameOf = (x, t) => (x.id === "ms" ? t("hs.ms.name") : x.kind ? t(`hs.${x.id}.name`) : x.certName);
const Thumb = ({ x }) => (x.kind === "lang" ? <span className="hs-thumb-flags"><Flag code="en" /><Flag code="ko" /><Flag code="ru" /></span>
  : x.kind === "subj" ? <span className="hs-thumb-subj"><SubjectIcon id="math" /><SubjectIcon id="physics" /></span>
  : <CertSample id={x.cert} name={x.certName} />);

export default function HeroSlides({ t, onStart, onSignin, onTheme }) {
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
  useEffect(() => { onTheme?.(s.theme); }, [s.theme]); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <section className={`hs t-${s.theme}`} onMouseEnter={() => setPaused(true)} onMouseLeave={() => setPaused(false)} aria-roledescription="carousel" aria-label={t("hs.label")}>
      {SLIDES.map((x, i) => (i === cur || i === prev) && (
        <div key={i === cur ? `c${run}` : `p${i}`} className={`hs-layer t-${x.theme}${i === cur ? ` in ${dir > 0 ? "fwd" : "bwd"}` : " out"}`}
             aria-hidden={i !== cur || undefined}>
          <span className="hs-mark" aria-hidden="true">{x.mark}</span>
          <div className="hs-body">
            <div className="hs-copy">
              <p className="hs-kicker">{t(`hs.${x.id}.k`)}</p>
              <h1 className="hs-title"><span>{nameOf(x, t)}</span><span>{t(`hs.${x.id}.h`)}</span></h1>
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
              <Visual x={x} next={SLIDES[(i + 1) % SLIDES.length]} t={t} />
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
              <span className="hs-pick-img"><Thumb x={x} /></span>
              <span className="hs-pick-txt"><b>{nameOf(x, t)}</b><small>{t(`hs.${x.id}.m`)}</small></span>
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
