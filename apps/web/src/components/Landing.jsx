// Kirish sahifasi: butun ekran jonli fon + markazda forma. Pastga aylantirilsa Mocklify haqida
// animatsiyali bo'limlar ochiladi. Ikki ustunga bo'linmaydi.
import { useEffect, useRef, useState } from "react";
import { LangSwitch, LanguagePicker, hasChosenLang, useI18n } from "../lib/i18n";
import { Logo } from "./AuthShell";

const EXAMS = ["IELTS", "CEFR", "SAT", "Milliy sertifikat"];
const reduced = () => typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

// Ko'rinishga kirganda "in" klassini qo'yadi (bir marta)
function useReveal() {
  const ref = useRef(null);
  useEffect(() => {
    const root = ref.current;
    if (!root) return;
    const els = root.querySelectorAll("[data-rv]");
    if (reduced() || !("IntersectionObserver" in window)) { els.forEach((e) => e.classList.add("in")); return; }
    const io = new IntersectionObserver((list) => list.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
    }), { threshold: 0.2, rootMargin: "0px 0px -8% 0px" });
    els.forEach((e) => io.observe(e));
    return () => io.disconnect();
  }, []);
  return ref;
}

// Ko'rinishga kirganda 0 dan qiymatgacha sanaydi
function Count({ to, dec = 0, suffix = "" }) {
  const ref = useRef(null);
  const [v, setV] = useState(reduced() ? to : 0);
  useEffect(() => {
    if (reduced()) return;
    const el = ref.current;
    const io = new IntersectionObserver(([en]) => {
      if (!en.isIntersecting) return;
      io.disconnect();
      const s = performance.now();
      const f = (t) => { const k = Math.min(1, (t - s) / 1300); setV(to * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(f); };
      requestAnimationFrame(f);
    }, { threshold: 0.5 });
    io.observe(el);
    return () => io.disconnect();
  }, [to]);
  return <span ref={ref}>{v.toFixed(dec)}{suffix}</span>;
}

// Almashib turadigan imtihon nomi
function Rotator() {
  const [i, setI] = useState(0);
  useEffect(() => {
    if (reduced()) return;
    const id = setInterval(() => setI((x) => (x + 1) % EXAMS.length), 2400);
    return () => clearInterval(id);
  }, []);
  return (
    <span className="ld-rot" aria-live="off">
      <span className="ld-rot-in" key={i}>{EXAMS[i]}</span>
    </span>
  );
}

// Fonda suzib yuradigan elementlar: [x%, y%, chuqurlik, tur, matn]
const FLOAT = [
  [8, 22, 1.4, "badge", "IELTS 7.5"], [84, 16, 1.1, "badge", "CEFR B2"], [90, 62, 1.6, "badge", "SAT 1450"],
  [5, 70, 1.2, "badge", "A+"], [20, 46, 0.6, "bub", "4"], [74, 40, 0.7, "bub", "3"], [64, 84, 0.9, "bub", "2"],
  [24, 76, 1.3, "check", ""], [92, 88, 0.8, "check", ""], [4, 40, 0.5, "glyph", "√x"], [95, 36, 0.6, "glyph", "Aa"],
  [12, 92, 0.4, "glyph", "π"], [80, 94, 0.5, "glyph", "Ж"], [74, 58, 0.35, "glyph", "∑"],
];

function Floaters() {
  return (
    <div className="ld-float" aria-hidden="true">
      {FLOAT.map(([x, y, z, kind, txt], i) => (
        <span key={i} className={`ld-fl ld-fl-${kind}`} style={{ left: `${x}%`, top: `${y}%`, "--z": z, "--d": `${i * -1.3}s`, "--i": i }}>
          {kind === "bub" ? <Bubbles n={+txt} /> : kind === "check" ? <svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7" /></svg> : txt}
        </span>
      ))}
    </div>
  );
}

function Bubbles({ n }) {
  return <>{["A", "B", "C", "D"].map((l, k) => <i key={l} className={k + 1 === n ? "on" : ""}>{l}</i>)}</>;
}

export default function Landing({ children, onCta }) {
  const { t } = useI18n();
  const [picked, setPicked] = useState(hasChosenLang);
  const hero = useRef(null);
  const story = useReveal();
  const [scrolled, setScrolled] = useState(false);

  // Sichqoncha harakatiga qarab qatlamlar siljiydi (parallax)
  useEffect(() => {
    const el = hero.current;
    if (!el || reduced() || !matchMedia("(pointer: fine)").matches) return;
    let raf = 0;
    const move = (e) => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const r = el.getBoundingClientRect();
        el.style.setProperty("--mx", ((e.clientX - r.left) / r.width - 0.5).toFixed(3));
        el.style.setProperty("--my", ((e.clientY - r.top) / r.height - 0.5).toFixed(3));
      });
    };
    el.addEventListener("pointermove", move);
    return () => { el.removeEventListener("pointermove", move); cancelAnimationFrame(raf); };
  }, []);

  useEffect(() => {
    const on = () => setScrolled(window.scrollY > 40);
    on();
    window.addEventListener("scroll", on, { passive: true });
    return () => window.removeEventListener("scroll", on);
  }, []);

  const toForm = () => {
    onCta?.();
    hero.current?.scrollIntoView({ behavior: reduced() ? "auto" : "smooth" });
    setTimeout(() => hero.current?.querySelector("input")?.focus({ preventScroll: true }), reduced() ? 0 : 600);
  };

  return (
    <div className="ld">
      <header className={`ld-top ${scrolled ? "solid" : ""}`}>
        <a href="/" className="ld-brand"><Logo size={32} /><span>Mocklify</span></a>
        <LangSwitch />
      </header>

      <section className="ld-hero" ref={hero}>
        <div className="ld-glow" aria-hidden="true" />
        <div className="ld-grid" aria-hidden="true" />
        <Floaters />
        <div className="ld-hero-in">
          <h1 className="ld-h1">
            <span className="ld-line" style={{ "--d": "80ms" }}>{t("ld.h.pre")}</span>
            <Rotator />
            <span className="ld-line" style={{ "--d": "220ms" }}>{t("ld.h.post")}</span>
          </h1>
          <p className="ld-sub">{t("ld.sub")}</p>
          <div className="ld-card">
            {children}
            <p className="auth-legal">{t("auth.legal")}</p>
          </div>
        </div>
        <button type="button" className="ld-down" onClick={() => document.getElementById("ld-story")?.scrollIntoView({ behavior: reduced() ? "auto" : "smooth" })}>
          <span>{t("ld.more")}</span>
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" /></svg>
        </button>
      </section>

      <div className="ld-story" id="ld-story" ref={story}>
        {/* 1. Imtihonlar */}
        <section className="ld-sec">
          <div className="ld-wrap">
            <h2 className="ld-h2" data-rv>{t("ld.ex.title")}</h2>
            <p className="ld-lead" data-rv>{t("ld.ex.sub")}</p>
            <div className="ld-exams">
              <article className="ld-ex ex-ielts" data-rv style={{ "--d": "0ms" }}>
                <h3>IELTS</h3><p>{t("ld.ex.ielts")}</p>
                <div className="ld-bars">{[["L", 7], ["R", 7.5], ["W", 6], ["S", 6.5]].map(([k, v], i) => <span key={k} style={{ "--h": `${(v / 9) * 100}%`, "--d": `${300 + i * 110}ms` }}><i /><b>{k}</b></span>)}</div>
              </article>
              <article className="ld-ex ex-cefr" data-rv style={{ "--d": "90ms" }}>
                <h3>CEFR</h3><p>{t("ld.ex.cefr")}</p>
                <div className="ld-ladder">{["A1", "A2", "B1", "B2", "C1"].map((l, i) => <span key={l} className={i < 4 ? "on" : ""} style={{ "--d": `${300 + i * 120}ms` }}>{l}</span>)}</div>
              </article>
              <article className="ld-ex ex-sat" data-rv style={{ "--d": "180ms" }}>
                <h3>SAT</h3><p>{t("ld.ex.sat")}</p>
                <div className="ld-score"><Count to={1450} /><small>/ 1600</small></div>
              </article>
              <article className="ld-ex ex-ms" data-rv style={{ "--d": "270ms" }}>
                <h3>{t("ld.ex.ms.name")}</h3><p>{t("ld.ex.ms")}</p>
                <div className="ld-sheet">{[2, 1, 4, 3].map((n, r) => <div key={r} style={{ "--d": `${300 + r * 140}ms` }}><Bubbles n={n} /></div>)}</div>
              </article>
            </div>
          </div>
        </section>

        {/* 2. Haqiqiy imtihon kabi */}
        <section className="ld-sec ld-real">
          <div className="ld-wrap ld-split">
            <div>
              <h2 className="ld-h2" data-rv>{t("ld.real.title")}</h2>
              <ol className="ld-steps">
                {[1, 2, 3].map((n) => (
                  <li key={n} data-rv style={{ "--d": `${n * 120}ms` }}><b>{t(`ld.real.s${n}`)}</b><span>{t(`ld.real.s${n}.t`)}</span></li>
                ))}
              </ol>
            </div>
            <div className="ld-device" data-rv>
              <div className="ld-dv-top"><span>Listening · Part 2</span><span className="ld-timer">29:58</span></div>
              <p className="ld-dv-q">9. The volunteering day will start at ______.</p>
              <div className="ld-dv-input"><span className="ld-typed">9 o'clock</span><i className="ld-caret" /></div>
              <div className="ld-wave">{Array.from({ length: 36 }, (_, i) => <i key={i} style={{ "--d": `${(i % 9) * 90}ms`, "--h": `${30 + ((i * 37) % 60)}%` }} />)}</div>
              <div className="ld-dv-res"><span>{t("ld.real.result")}</span><b>34 / 35</b><em>Band 8.5</em></div>
            </div>
          </div>
        </section>

        {/* 3. AI baholaydi */}
        <section className="ld-sec">
          <div className="ld-wrap ld-split rev">
            <div className="ld-essay" data-rv>
              <p>
                Nowadays, many people <mark style={{ "--d": "500ms" }}>argue that</mark> online shopping has
                changed the way we live. <mark className="fix" style={{ "--d": "900ms" }}>In my opinion</mark>, its
                advantages clearly <mark style={{ "--d": "1300ms" }}>outweigh</mark> the drawbacks.
              </p>
              <div className="ld-crit">
                {[["Task response", 7], ["Coherence", 6.5], ["Lexical resource", 7], ["Grammar", 6.5]].map(([k, v], i) => (
                  <div key={k} style={{ "--w": `${(v / 9) * 100}%`, "--d": `${700 + i * 120}ms` }}><span>{k}</span><i><u /></i><b>{v.toFixed(1)}</b></div>
                ))}
              </div>
              <div className="ld-overall"><small>Writing</small><b><Count to={7} dec={1} /></b></div>
            </div>
            <div>
              <h2 className="ld-h2" data-rv>{t("ld.ai.title")}</h2>
              <p className="ld-lead" data-rv>{t("ld.ai.sub")}</p>
            </div>
          </div>
        </section>

        {/* 4. Har kuni oz-ozdan */}
        <section className="ld-sec ld-daily">
          <div className="ld-wrap ld-split">
            <div>
              <h2 className="ld-h2" data-rv>{t("ld.daily.title")}</h2>
              <p className="ld-lead" data-rv>{t("ld.daily.sub")}</p>
              <div className="ld-stats" data-rv>
                <div><b><Count to={4} /></b><span>{t("ld.stat.exams")}</span></div>
                <div><b><Count to={160} suffix="+" /></b><span>{t("ld.stat.tests")}</span></div>
                <div><b><Count to={15} /></b><span>{t("ld.stat.min")}</span></div>
              </div>
            </div>
            <div className="ld-habit" data-rv>
              <div className="ld-flame"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22c4.4 0 7-2.8 7-6.6 0-4-3-6-4-9.4-2 2-2 4-2 4S12 7 9 5c0 4.2-4 6.1-4 10.4C5 19.2 7.6 22 12 22z" /></svg><b><Count to={21} /></b><span>{t("ld.streak")}</span></div>
              <div className="ld-heat">{Array.from({ length: 84 }, (_, i) => <i key={i} className={`l${(i * 7 + (i % 5) * 3) % 11 % 4}`} style={{ "--d": `${200 + i * 12}ms` }} />)}</div>
            </div>
          </div>
        </section>

        {/* 5. Yakuniy chaqiriq */}
        <section className="ld-cta">
          <div className="ld-wrap" data-rv>
            <h2>{t("ld.cta.title")}</h2>
            <p>{t("ld.cta.sub")}</p>
            <button type="button" className="ld-cta-btn" onClick={toForm}>{t("ld.cta.btn")}</button>
          </div>
        </section>

        <footer className="ld-foot">
          <div className="ld-wrap">
            <span className="ld-brand"><Logo size={24} /><span>Mocklify</span></span>
            <a href="https://t.me/mockfy" target="_blank" rel="noreferrer">Telegram · @mockfy</a>
            <span>© 2026 Mocklify</span>
          </div>
        </footer>
      </div>

      {!picked && (
        <div className="lp-modal-bg">
          <div className="lp-modal" role="dialog" aria-modal="true">
            <LanguagePicker onDone={() => setPicked(true)} />
          </div>
        </div>
      )}
    </div>
  );
}
