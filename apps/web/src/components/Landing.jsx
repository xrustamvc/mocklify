// Kirish sahifasi: toza, professional landing. Kirish formasi oynada (modal) ochiladi.
// Harakat faqat sezilar-sezilmas: ekranga kirganda yumshoq paydo bo'lish. Sakrash, konfetti yo'q.
import { useEffect, useRef, useState } from "react";
import HeroSlides from "./HeroSlides";
import { LangSwitch, LanguagePicker, hasChosenLang, useI18n } from "../lib/i18n";
import { Logo } from "./AuthShell";

const reduced = () => typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

function useReveal() {
  const ref = useRef(null);
  useEffect(() => {
    const els = ref.current?.querySelectorAll("[data-rv]") || [];
    if (reduced() || !("IntersectionObserver" in window)) { els.forEach((e) => e.classList.add("in")); return; }
    const io = new IntersectionObserver((list) => list.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
    }), { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
    els.forEach((e) => io.observe(e));
    return () => io.disconnect();
  }, []);
  return ref;
}

const I = {
  format: <path d="M9 4h6M12 4v3M5 13a7 7 0 1 0 14 0 7 7 0 0 0-14 0M12 10v3l2 2" />,
  ai: <path d="M12 3l1.8 4.6L18.5 9l-4.7 1.6L12 15l-1.8-4.4L5.5 9l4.7-1.4zM18 15l.9 2.1L21 18l-2.1.9L18 21l-.9-2.1L15 18l2.1-.9z" />,
  plan: <path d="M4 6h16M4 12h10M4 18h7M17 16l2 2 3-4" />,
  check: <path d="M5 12.5l4.5 4.5L19 7" />,
  arrow: <path d="M5 12h14M13 6l6 6-6 6" />,
  close: <path d="M6 6l12 12M18 6L6 18" />,
};
const Ico = ({ d, s = 20 }) => (
  <svg viewBox="0 0 24 24" width={s} height={s} fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{d}</svg>
);

// Ilovaning namunaviy ko'rinishi (haqiqiy dashboard uslubida)
function Preview({ t }) {
  const plan = [
    ["Talking about your daily routine", "Daily English · 5 min", true],
    ["Online shopping trends", "Writing · 60 min", false, t("lp.weak")],
    ["Booking a holiday cottage", "Listening · 30 min", false],
    ["The history of glass", "Reading · 60 min", true],
  ];
  const bands = [["Listening", 7], ["Reading", 7.5], ["Writing", 6], ["Speaking", 6.5]];
  return (
    <div className="mk-shot" aria-hidden="true">
      <div className="mk-shot-bar"><i /><i /><i /><span>mockfy.uz/dashboard</span></div>
      <div className="mk-shot-body">
        <aside className="mk-shot-nav">
          <b><Logo size={18} />Mocklify</b>
          {["Dashboard", "Section practice", "Full mock", "Daily English", "AI Talk", "Vocabulary"].map((x, i) => <span key={x} className={i === 0 ? "on" : ""}>{x}</span>)}
        </aside>
        <div className="mk-shot-main">
          <div className="mk-shot-hd"><div><small>Saturday, December 26</small><h4>Good evening, Ali</h4></div><span className="mk-pill">Band 6.5</span></div>
          <div className="mk-shot-grid">
            <div className="mk-box">
              <div className="mk-box-h"><b>Today's plan</b><span>2 / 4</span></div>
              {plan.map(([a, m, d, w]) => (
                <div key={a} className={`mk-row ${d ? "done" : ""}`}><i className="mk-cb">{d && <Ico d={I.check} s={11} />}</i><div><b>{a}</b><small>{m}</small></div>{w && <em>{w}</em>}</div>
              ))}
            </div>
            <div className="mk-box">
              <div className="mk-box-h"><b>Your bands</b><span>Goal 7.5</span></div>
              {bands.map(([k, v]) => <div key={k} className="mk-band"><span>{k}</span><i><u style={{ width: `${(v / 9) * 100}%` }} /></i><b>{v.toFixed(1)}</b></div>)}
              <div className="mk-mock"><span>Full mock</span><b>Sat, 10:00</b></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default function Landing({ children, onOpen }) {
  const { t } = useI18n();
  const [picked, setPicked] = useState(hasChosenLang);
  const [open, setOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const page = useReveal();
  const dlg = useRef(null);

  // Suyuq shisha panel: pastga aylantirganda yashirinadi, tepaga qaytganda prujinadek qaytadi;
  // aylantirish tezligiga qarab biroz cho'ziladi (jelli), slayd ustidan o'tib bo'lgach oqroq shishaga o'tadi.
  const nav = useRef(null);
  const [hidden, setHidden] = useState(false);
  const [tone, setTone] = useState("blue");
  useEffect(() => {
    let lastY = window.scrollY, v = 0, raf = 0, still = reduced();
    const frame = () => {
      v *= 0.86;
      const el = nav.current;
      if (el && !still) {
        const k = Math.max(-1, Math.min(1, v / 60));
        el.style.setProperty("--sx", (1 + Math.abs(k) * 0.035).toFixed(4));
        el.style.setProperty("--sy", (1 - Math.abs(k) * 0.06).toFixed(4));
        el.style.setProperty("--ty", `${(k * 3).toFixed(2)}px`);
      }
      if (Math.abs(v) > 0.2) raf = requestAnimationFrame(frame); else raf = 0;
    };
    const on = () => {
      const y = window.scrollY, dy = y - lastY;
      lastY = y;
      v = v * 0.5 + dy * 0.5;
      setScrolled(y > window.innerHeight - 90);
      if (y < 80) setHidden(false);
      else if (dy > 6) setHidden(true);
      else if (dy < -6) setHidden(false);
      if (!raf) raf = requestAnimationFrame(frame);
    };
    on();
    window.addEventListener("scroll", on, { passive: true });
    return () => { window.removeEventListener("scroll", on); cancelAnimationFrame(raf); };
  }, []);
  const sheen = (e) => {
    const r = e.currentTarget.getBoundingClientRect();
    e.currentTarget.style.setProperty("--mx", `${e.clientX - r.left}px`);
    e.currentTarget.style.setProperty("--my", `${e.clientY - r.top}px`);
  };

  useEffect(() => {
    if (!open) return;
    const esc = (e) => e.key === "Escape" && setOpen(false);
    document.addEventListener("keydown", esc);
    document.body.style.overflow = "hidden";
    setTimeout(() => dlg.current?.querySelector("input")?.focus(), 60);
    return () => { document.removeEventListener("keydown", esc); document.body.style.overflow = ""; };
  }, [open]);

  const start = (mode) => { onOpen?.(mode); setOpen(true); };
  const go = (id) => document.getElementById(id)?.scrollIntoView({ behavior: reduced() ? "auto" : "smooth" });

  const exams = [
    ["IELTS", t("lp.ex.ielts")], ["CEFR", t("lp.ex.cefr")], ["SAT", t("lp.ex.sat")], [t("lp.ex.ms.name"), t("lp.ex.ms")],
  ];
  const feats = [["format", "f1"], ["ai", "f2"], ["plan", "f3"]];

  return (
    <div className="mk" ref={page}>
      <svg className="mk-defs" aria-hidden="true" focusable="false">
        <filter id="mk-liquid" x="0" y="0" width="100%" height="100%">
          <feTurbulence type="fractalNoise" baseFrequency="0.008 0.02" numOctaves="2" seed="7" result="n" />
          <feGaussianBlur in="n" stdDeviation="2" result="nb" />
          <feDisplacementMap in="SourceGraphic" in2="nb" scale="22" xChannelSelector="R" yChannelSelector="G" />
        </filter>
      </svg>
      <header ref={nav} className={`mk-nav${scrolled ? " solid" : ` tone-${tone}`}${hidden && !open ? " hide" : ""}`}>
        <div className="mk-nav-in" onPointerMove={sheen}>
          <span className="mk-glass-fx" aria-hidden="true" />
          <a href="/" className="mk-brand"><Logo size={28} /><span>Mocklify</span></a>
          <nav className="mk-links" aria-label={t("lp.nav.label")}>
            <button type="button" onClick={() => go("mk-exams")}>{t("lp.nav.exams")}</button>
            <button type="button" onClick={() => go("mk-why")}>{t("lp.nav.why")}</button>
            <button type="button" onClick={() => go("mk-how")}>{t("lp.nav.how")}</button>
          </nav>
          <div className="mk-actions">
            <LangSwitch />
            <button type="button" className="mk-signin" onClick={() => start("signin")}>{t("lp.signin")}</button>
            <button type="button" className="mk-btn" onClick={() => start("signup")}>{t("lp.start")}</button>
          </div>
        </div>
      </header>

      <div className="hs-frame mk-in" style={{ "--d": "0ms" }}>
        <HeroSlides t={t} onStart={() => start("signup")} onSignin={() => start("signin")} onTheme={setTone} />
      </div>

      <section className="mk-sec" id="mk-exams">
        <div className="mk-wrap">
          <div className="mk-head" data-rv><h2>{t("lp.ex.title")}</h2><p>{t("lp.ex.sub")}</p></div>
          <div className="mk-exams">
            {exams.map(([n, d], i) => (
              <article key={n} className="mk-exam" data-rv style={{ "--d": `${i * 60}ms` }}><h3>{n}</h3><p>{d}</p></article>
            ))}
          </div>
        </div>
      </section>

      <section className="mk-sec soft" id="mk-why">
        <div className="mk-wrap">
          <div className="mk-head" data-rv><h2>{t("lp.why.title")}</h2><p>{t("lp.why.sub")}</p></div>
          <div className="mk-shot-wrap mk-shot-sec" data-rv><Preview t={t} /></div>
          <div className="mk-feats">
            {feats.map(([ic, k], i) => (
              <article key={k} className="mk-feat" data-rv style={{ "--d": `${i * 60}ms` }}>
                <span className="mk-ico"><Ico d={I[ic]} s={22} /></span>
                <h3>{t(`lp.${k}`)}</h3><p>{t(`lp.${k}.t`)}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="mk-sec" id="mk-how">
        <div className="mk-wrap">
          <div className="mk-head" data-rv><h2>{t("lp.how.title")}</h2></div>
          <ol className="mk-steps">
            {[1, 2, 3].map((n) => (
              <li key={n} data-rv style={{ "--d": `${(n - 1) * 60}ms` }}><span>{n}</span><h3>{t(`lp.s${n}`)}</h3><p>{t(`lp.s${n}.t`)}</p></li>
            ))}
          </ol>
        </div>
      </section>

      <section className="mk-final">
        <div className="mk-wrap" data-rv>
          <h2>{t("lp.final")}</h2>
          <p>{t("lp.free")}</p>
          <button type="button" className="mk-btn mk-lg light" onClick={() => start("signup")}>{t("lp.start")}<Ico d={I.arrow} s={18} /></button>
        </div>
      </section>

      <footer className="mk-foot">
        <div className="mk-wrap mk-foot-in">
          <span className="mk-brand"><Logo size={22} /><span>Mocklify</span></span>
          <a href="https://t.me/mockfy" target="_blank" rel="noreferrer">Telegram · @mockfy</a>
          <span>© 2026 Mocklify</span>
        </div>
      </footer>

      {open && (
        <div className="lp-modal-bg" onMouseDown={(e) => e.target === e.currentTarget && setOpen(false)}>
          <div className="mk-dialog" role="dialog" aria-modal="true" ref={dlg}>
            <button type="button" className="mk-x" onClick={() => setOpen(false)} aria-label={t("lp.close")}><Ico d={I.close} s={18} /></button>
            {children}
            <p className="auth-legal">{t("auth.legal")}</p>
          </div>
        </div>
      )}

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
