import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { useI18n } from "../lib/i18n";
import { useWorkspace } from "../lib/workspace";

// Dashboard tepasidagi tezkor kartalar: o'zi aylanib turadi, sichqoncha ustida yoki fokusda to'xtaydi.
// Pastdagi nuqtalar: faol nuqta vaqt bo'yicha to'lib boradi, bosilsa o'sha kartaga o'tadi.
const STEP_MS = 3600;

// O'ng tomondagi "shisha" rasmlar: oq yarim shaffof shakllar, har bo'limga o'zi
const G = { fill: "rgba(255,255,255,.2)", stroke: "rgba(255,255,255,.45)", strokeWidth: 1 };
const L = "rgba(255,255,255,.9)", L2 = "rgba(255,255,255,.55)";
function Art({ k, big }) {
  const a = {
    talk: <>
      <rect x="10" y="22" width="104" height="58" rx="14" {...G} /><rect x="26" y="40" width="58" height="7" rx="3.5" fill={L} /><rect x="26" y="55" width="40" height="7" rx="3.5" fill={L2} />
      <rect x="54" y="72" width="96" height="52" rx="14" {...G} /><rect x="70" y="89" width="60" height="7" rx="3.5" fill={L} /><rect x="70" y="103" width="44" height="7" rx="3.5" fill={L2} />
      <circle cx="146" cy="20" r="11" {...G} />
    </>,
    daily: <>
      <rect x="26" y="14" width="112" height="108" rx="16" {...G} /><rect x="26" y="14" width="112" height="28" rx="16" fill="rgba(255,255,255,.28)" />
      <circle cx="52" cy="10" r="4" fill={L} /><circle cx="112" cy="10" r="4" fill={L} />
      <text x="82" y="96" textAnchor="middle" fill="#fff" fontSize="44" fontWeight="700" fontFamily="Onest, sans-serif">{big}</text>
    </>,
    practice: <>
      <rect x="44" y="10" width="92" height="112" rx="12" {...G} transform="rotate(8 90 66)" />
      <rect x="28" y="16" width="92" height="112" rx="12" fill="rgba(255,255,255,.26)" stroke="rgba(255,255,255,.5)" />
      {[38, 62, 86].map((y, i) => <g key={y}><circle cx="46" cy={y + 4} r="7" fill={i < 2 ? L : "none"} stroke={L} strokeWidth="1.5" />{i < 2 && <path d={`M42.5 ${y + 4}l2.5 2.5 4.5-4.5`} stroke="#3B82F6" strokeWidth="2" fill="none" strokeLinecap="round" />}<rect x="60" y={y} width={i === 1 ? 34 : 46} height="7" rx="3.5" fill={i < 2 ? L : L2} /></g>)}
    </>,
    mock: <>
      <rect x="20" y="14" width="124" height="104" rx="14" {...G} />
      <text x="34" y="40" fill={L2} fontSize="11" fontWeight="600" fontFamily="Onest, sans-serif">{big?.small}</text>
      <text x="132" y="74" textAnchor="end" fill="#fff" fontSize="38" fontWeight="700" fontFamily="Onest, sans-serif">{big?.n}</text>
      {[0, 1, 2, 3].map((i) => <rect key={i} x={34 + i * 26} y="90" width="20" height="16" rx="4" fill={i === 2 ? L2 : "rgba(255,255,255,.35)"} />)}
    </>,
    vocab: <>
      <rect x="50" y="16" width="96" height="70" rx="14" {...G} transform="rotate(10 98 51)" />
      <rect x="22" y="30" width="104" height="80" rx="14" fill="rgba(255,255,255,.26)" stroke="rgba(255,255,255,.5)" />
      <text x="74" y="78" textAnchor="middle" fill="#fff" fontSize="34" fontWeight="700" fontFamily="Onest, sans-serif">Aa</text>
    </>,
    shadow: <>
      <rect x="10" y="34" width="140" height="64" rx="32" {...G} />
      {[14, 26, 40, 22, 34, 48, 30, 18, 28, 12].map((h, i) => <rect key={i} x={30 + i * 10.5} y={66 - h / 2} width="5" height={h} rx="2.5" fill={i < 6 ? L : L2} className="art-bar" style={{ "--b": i }} />)}
    </>,
    speak: <>
      <circle cx="80" cy="64" r="44" {...G} />
      <rect x="69" y="38" width="22" height="36" rx="11" fill={L} /><path d="M60 64a20 20 0 0 0 40 0M80 84v10" stroke={L} strokeWidth="3" fill="none" strokeLinecap="round" />
      <circle cx="136" cy="30" r="12" fill="rgba(255,255,255,.3)" /><circle cx="24" cy="100" r="10" fill="rgba(255,255,255,.3)" />
    </>,
    games: <>
      <rect x="20" y="22" width="56" height="56" rx="14" {...G} /><rect x="84" y="22" width="56" height="56" rx="14" fill="rgba(255,255,255,.3)" stroke="rgba(255,255,255,.5)" />
      <rect x="20" y="86" width="56" height="34" rx="12" fill="rgba(255,255,255,.3)" stroke="rgba(255,255,255,.5)" /><rect x="84" y="86" width="56" height="34" rx="12" {...G} />
      <text x="48" y="60" textAnchor="middle" fill="#fff" fontSize="22" fontWeight="700" fontFamily="Onest, sans-serif">A</text><text x="112" y="60" textAnchor="middle" fill="#fff" fontSize="22" fontWeight="700" fontFamily="Onest, sans-serif">Z</text>
    </>,
    board: <>
      <rect x="18" y="62" width="40" height="56" rx="10" {...G} /><rect x="62" y="34" width="40" height="84" rx="10" fill="rgba(255,255,255,.3)" stroke="rgba(255,255,255,.5)" /><rect x="106" y="78" width="40" height="40" rx="10" {...G} />
      <text x="82" y="62" textAnchor="middle" fill="#fff" fontSize="20" fontWeight="700" fontFamily="Onest, sans-serif">1</text>
      <path d="M82 10l4.5 9 10 1.4-7.2 7 1.7 9.9L82 32.6l-9 4.7 1.7-9.9-7.2-7 10-1.4z" fill={L} />
    </>,
    shop: <>
      <path d="M40 30h80l22 26-62 66-62-66z" {...G} /><path d="M18 56h124M58 30l-10 26 32 66 32-66-10-26" stroke="rgba(255,255,255,.6)" fill="none" />
      <circle cx="140" cy="22" r="8" fill="rgba(255,255,255,.35)" />
    </>,
  }[k] || null;
  return <svg className="hl-art" viewBox="0 0 160 132" aria-hidden="true">{a}</svg>;
}


export default function Highlights({ day }) {
  const { t } = useI18n();
  const ws = useWorkspace();
  const all = [
    { art: "daily", to: "/daily", title: "Daily English", text: t("hl.daily"), tone: "blue", big: day, small: t("db.day"), icon: "daily" },
    { art: "talk", to: "/explore/ai-talk", title: "AI Talk", text: t("hl.talk"), tone: "violet", icon: "aiTalk" },
    { art: "practice", to: "/practice", title: "Section Practice", text: t("hl.section"), tone: "sky", icon: "practice" },
    { art: "mock", to: "/mock", title: "Full Mock", text: t("hl.mock"), tone: "ink", big: "9.0", small: "IELTS", icon: "mock" },
    { art: "vocab", to: "/vocab", title: t("nav.vocab"), text: t("hl.vocab"), tone: "amber", icon: "vocab" },
    { art: "shadow", to: "/explore/shadowing", title: "Shadowing", text: t("hl.shadow"), tone: "teal", icon: "shadowing" },
    { art: "speak", to: "/explore/speaking", title: "Speaking Online", text: t("hl.speaking"), tone: "orange", icon: "speaking" },
    { art: "games", to: "/explore/games", title: t("nav.games"), text: t("hl.games"), tone: "pink", icon: "games" },
    { art: "board", to: "/explore/leaderboard", title: t("nav.leaderboard"), text: t("hl.board"), tone: "sky", icon: "leaderboard" },
    { art: "shop", to: "/explore/shop", title: t("nav.shop"), text: t("hl.shop"), tone: "cyan", icon: "shop" },
  ];
  const SAT_HIDE = new Set(["/explore/ai-talk", "/explore/shadowing", "/explore/speaking", "/explore/games"]);
  const items = ws === "msmath"
    ? [{ art: "practice", to: "/topics", title: t("msm.title"), text: t("msm.hl"), tone: "blue", icon: "practice" },
       { art: "daily", to: "/daily", title: t("mdl.nav"), text: t("db.mdlSub"), tone: "amber", big: "10", small: t("hl.q"), icon: "daily" },
       { art: "mock", to: "/mock", title: t("msm.nav.mock"), text: t("db.msmMockSub"), tone: "ink", big: "45", small: t("hl.q"), icon: "mock" },
       ...all.filter((x) => x.to === "/explore/leaderboard" || x.to === "/explore/shop")]
    : ws === "sat"
    ? all.filter((x) => !SAT_HIDE.has(x.to)).map((x) => (x.to === "/mock" ? { ...x, big: "1600", small: "SAT" }
        : x.to === "/daily" ? { ...x, title: t("sd.title"), text: t("sd.hl"), big: undefined, small: undefined }
        : x.to === "/vocab" ? { ...x, to: "/vocab#translate", title: t("sat.nav.tr"), text: t("sat.hl.tr") } : x))
    : all;

  // Uzluksiz aylanish: ro'yxat uch marta ketma-ket chiziladi, foydalanuvchi doim o'rtadagi nusxada turadi.
  // Chetga yetganda sezdirmasdan bir nusxa orqaga/oldinga sakraydi, shuning uchun orqaga qaytish ko'rinmaydi.
  const n = items.length;
  const track = useRef(null);
  const [paused, setPaused] = useState(false);
  const [page, setPage] = useState(0);
  const [tick, setTick] = useState(0);
  const reduce = typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

  const cardW = () => {
    const c = track.current?.querySelector(".hl");
    return c ? c.offsetWidth + 14 : 260;
  };
  const jump = (left) => { const el = track.current; if (!el) return; el.style.scrollSnapType = "none"; el.scrollTo({ left, behavior: "auto" }); requestAnimationFrame(() => { el.style.scrollSnapType = ""; }); };
  const idx = () => Math.round((track.current?.scrollLeft || 0) / cardW());
  const normalize = () => {
    const el = track.current;
    if (!el) return;
    const w = cardW(), i = idx();
    if (i < n) jump(el.scrollLeft + n * w);
    else if (i >= 2 * n) jump(el.scrollLeft - n * w);
    setPage(((i % n) + n) % n);
  };
  const go = (dir) => {
    const el = track.current;
    if (!el) return;
    let i = idx();
    // chetda turgan bo'lsa avval o'rtadagi nusxaga sakraymiz
    if (i + dir < n || i + dir >= 2 * n) { i = i < n || i + dir < n ? i + n : i - n; jump(i * cardW()); }
    el.scrollTo({ left: (i + dir) * cardW(), behavior: reduce ? "auto" : "smooth" });
    setTick((x) => x + 1);
  };
  const goTo = (p) => {
    const el = track.current;
    if (!el) return;
    el.scrollTo({ left: (n + p) * cardW(), behavior: reduce ? "auto" : "smooth" });
    setTick((x) => x + 1);
  };

  useLayoutEffect(() => { jump(n * cardW()); }, [n]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    const el = track.current;
    if (!el) return;
    let t;
    const onScroll = () => { clearTimeout(t); t = setTimeout(normalize, 140); };
    el.addEventListener("scroll", onScroll, { passive: true });
    return () => { el.removeEventListener("scroll", onScroll); clearTimeout(t); };
  }, [n]); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (paused || reduce || n < 2) return;
    const id = setTimeout(() => go(1), STEP_MS);
    return () => clearTimeout(id);
  }, [paused, page, tick, n]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <section className="hls" aria-label={t("hl.label")} onMouseEnter={() => setPaused(true)} onMouseLeave={() => setPaused(false)}
             onFocus={() => setPaused(true)} onBlur={() => setPaused(false)} onTouchStart={() => setPaused(true)}>
      <div className="hl-track" ref={track}>
        {[0, 1, 2].flatMap((copy) => items.map((x, i) => {
          const ghost = copy !== 1;
          return (
            <Link key={`${copy}-${x.to}`} to={x.to} className={`hl t-${x.tone}${x.big != null ? " big" : ""}`} style={{ "--i": copy === 1 ? i : 0 }}
                  aria-hidden={ghost || undefined} tabIndex={ghost ? -1 : undefined}>
              <span className="hl-txt"><b>{x.title}</b><small>{x.text}</small></span>
              <Art k={x.art} big={x.art === "mock" ? { n: x.big, small: x.small } : x.art === "daily" ? (x.big ?? "") : null} />
              <span className="hl-go" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
              </span>
            </Link>
          );
        }))}
      </div>
      {n > 1 && (
        <div className="hl-ctrl">
          <div className="hl-dots">
            {Array.from({ length: n }, (_, i) => (
              <button key={i} type="button" className={`hl-dot${i === page ? " on" : ""}${paused ? " hold" : ""}`} onClick={() => goTo(i)} aria-label={`${i + 1}`}>
                {i === page && <i key={`${page}-${tick}`} style={{ animationDuration: `${STEP_MS}ms` }} />}
              </button>
            ))}
          </div>
          <button type="button" className="hl-btn" onClick={() => go(-1)} aria-label={t("hl.prev")}>
            <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg>
          </button>
          <button type="button" className="hl-btn" onClick={() => go(1)} aria-label={t("hl.next")}>
            <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>
          </button>
        </div>
      )}
    </section>
  );
}
