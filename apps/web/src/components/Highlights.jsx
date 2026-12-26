import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { useI18n } from "../lib/i18n";
import { Icons } from "./Icons";
import { useWorkspace } from "../lib/workspace";

// Dashboard tepasidagi tezkor kartalar: o'zi aylanib turadi, sichqoncha ustida yoki fokusda to'xtaydi.
// Pastdagi nuqtalar: faol nuqta vaqt bo'yicha to'lib boradi, bosilsa o'sha kartaga o'tadi.
const STEP_MS = 3600;

export default function Highlights({ day }) {
  const { t } = useI18n();
  const ws = useWorkspace();
  const all = [
    { to: "/daily", title: "Daily English", text: t("hl.daily"), tone: "blue", big: day, small: t("db.day"), icon: "daily" },
    { to: "/explore/ai-talk", title: "AI Talk", text: t("hl.talk"), tone: "violet", icon: "aiTalk" },
    { to: "/practice", title: "Section Practice", text: t("hl.section"), tone: "sky", icon: "practice" },
    { to: "/mock", title: "Full Mock", text: t("hl.mock"), tone: "ink", big: "9.0", small: "IELTS", icon: "mock" },
    { to: "/vocab", title: t("nav.vocab"), text: t("hl.vocab"), tone: "amber", icon: "vocab" },
    { to: "/explore/shadowing", title: "Shadowing", text: t("hl.shadow"), tone: "teal", icon: "shadowing" },
    { to: "/explore/speaking", title: "Speaking Online", text: t("hl.speaking"), tone: "orange", icon: "speaking" },
    { to: "/explore/games", title: t("nav.games"), text: t("hl.games"), tone: "pink", icon: "games" },
    { to: "/explore/leaderboard", title: t("nav.leaderboard"), text: t("hl.board"), tone: "sky", icon: "leaderboard" },
    { to: "/explore/shop", title: t("nav.shop"), text: t("hl.shop"), tone: "cyan", icon: "shop" },
  ];
  const SAT_HIDE = new Set(["/explore/ai-talk", "/explore/shadowing", "/explore/speaking", "/explore/games"]);
  const items = ws === "msmath"
    ? [{ to: "/topics", title: t("msm.title"), text: t("msm.hl"), tone: "blue", icon: "practice" },
       { to: "/daily", title: t("mdl.nav"), text: t("db.mdlSub"), tone: "amber", big: "10", small: t("hl.q"), icon: "daily" },
       { to: "/mock", title: t("msm.nav.mock"), text: t("db.msmMockSub"), tone: "ink", big: "45", small: t("hl.q"), icon: "mock" },
       ...all.filter((x) => x.to === "/explore/leaderboard" || x.to === "/explore/shop")]
    : ws === "sat"
    ? all.filter((x) => !SAT_HIDE.has(x.to)).map((x) => (x.to === "/mock" ? { ...x, big: "1600", small: "SAT" }
        : x.to === "/daily" ? { ...x, title: t("sd.title"), text: t("sd.hl"), big: undefined, small: undefined }
        : x.to === "/vocab" ? { ...x, to: "/vocab#translate", title: t("sat.nav.tr"), text: t("sat.hl.tr") } : x))
    : all;

  const track = useRef(null);
  const [paused, setPaused] = useState(false);
  const [page, setPage] = useState(0);
  const [pages, setPages] = useState(1);
  const [tick, setTick] = useState(0);
  const reduce = typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

  const cardW = () => {
    const c = track.current?.querySelector(".hl");
    return c ? c.offsetWidth + 14 : 260;
  };
  const goTo = (p) => {
    const el = track.current;
    if (!el) return;
    const max = el.scrollWidth - el.clientWidth;
    el.scrollTo({ left: Math.min(max, p * cardW()), behavior: reduce ? "auto" : "smooth" });
    setTick((x) => x + 1);
  };
  const go = (dir) => {
    const el = track.current;
    if (!el) return;
    const end = el.scrollWidth - el.clientWidth - 4;
    if (dir > 0 && el.scrollLeft >= end) goTo(0);
    else if (dir < 0 && el.scrollLeft <= 4) goTo(pages - 1);
    else goTo(Math.round(el.scrollLeft / cardW()) + dir);
  };

  // Sahifalar soni va joriy sahifa: o'lcham o'zgarsa yoki aylantirilsa yangilanadi
  useEffect(() => {
    const el = track.current;
    if (!el) return;
    const measure = () => {
      const w = cardW();
      setPages(Math.max(1, Math.round((el.scrollWidth - el.clientWidth) / w) + 1));
      setPage(Math.round(el.scrollLeft / w));
    };
    measure();
    el.addEventListener("scroll", measure, { passive: true });
    const ro = new ResizeObserver(measure); ro.observe(el);
    return () => { el.removeEventListener("scroll", measure); ro.disconnect(); };
  }, [items.length]); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (paused || reduce || pages < 2) return;
    const id = setTimeout(() => go(1), STEP_MS);
    return () => clearTimeout(id);
  }, [paused, page, pages, tick]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <section className="hls" aria-label={t("hl.label")} onMouseEnter={() => setPaused(true)} onMouseLeave={() => setPaused(false)}
             onFocus={() => setPaused(true)} onBlur={() => setPaused(false)} onTouchStart={() => setPaused(true)}>
      <div className="hl-track" ref={track}>
        {items.map((x, i) => {
          const Icon = Icons[x.icon] || Icons.practice;
          return (
            <Link key={x.to} to={x.to} className={`hl t-${x.tone}${x.big != null ? " big" : ""}`} style={{ "--i": i }}>
              <span className="hl-ico"><Icon /></span>
              <span className="hl-txt"><b>{x.title}</b><small>{x.text}</small></span>
              {x.big != null && <span className="hl-num"><small>{x.small}</small>{x.big}</span>}
              <span className="hl-go" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
              </span>
            </Link>
          );
        })}
      </div>
      {pages > 1 && (
        <div className="hl-ctrl">
          <div className="hl-dots">
            {Array.from({ length: pages }, (_, i) => (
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
