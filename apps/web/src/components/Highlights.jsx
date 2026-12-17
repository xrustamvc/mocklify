import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { useI18n } from "../lib/i18n";
import { Icons } from "./Icons";
import Examiner from "./Examiner";
import { useWorkspace } from "../lib/workspace";

// Dashboard tepasidagi kichik kartalar: o'zi aylanib turadi, sichqoncha ustida bo'lsa to'xtaydi.
export default function Highlights({ day }) {
  const { t } = useI18n();
  const sat = useWorkspace() === "sat";
  const all = [
    { to: "/explore/ai-talk", title: "AI Talk", text: t("hl.talk"), cls: "h-talk", art: <Examiner state="idle" size={72} /> },
    { to: "/daily", title: "Daily English", text: t("hl.daily"), cls: "h-daily", num: day, small: t("db.day") },
    { to: "/vocab", title: t("nav.vocab"), text: t("hl.vocab"), cls: "h-vocab", icon: "vocab" },
    { to: "/practice", title: "Section Practice", text: t("hl.section"), cls: "h-section", icon: "practice" },
    { to: "/mock", title: "Full Mock", text: t("hl.mock"), cls: "h-mock", num: "9.0", small: "IELTS" },
    { to: "/explore/shadowing", title: "Shadowing", text: t("hl.shadow"), cls: "h-shadow", icon: "shadowing" },
    { to: "/explore/speaking", title: "Speaking Online", text: t("hl.speaking"), cls: "h-speak", icon: "speaking" },
    { to: "/explore/games", title: t("nav.games"), text: t("hl.games"), cls: "h-games", icon: "games" },
    { to: "/explore/leaderboard", title: t("nav.leaderboard"), text: t("hl.board"), cls: "h-board", icon: "leaderboard" },
    { to: "/explore/shop", title: t("nav.shop"), text: t("hl.shop"), cls: "h-shop", icon: "shop" },
  ];
  // SAT: SAT Daily, amaliyot, Full Mock, tarjimon, reyting va do'kon
  const SAT_HIDE = new Set(["/explore/ai-talk", "/explore/shadowing", "/explore/speaking", "/explore/games"]);
  const msm = useWorkspace() === "msmath";
  const items = msm
    ? [{ to: "/topics", title: t("msm.title"), text: t("msm.hl"), cls: "h-section", icon: "practice" },
       ...all.filter((x) => x.to === "/explore/leaderboard" || x.to === "/explore/shop")]
    : sat
    ? all.filter((x) => !SAT_HIDE.has(x.to)).map((x) => (x.to === "/mock" ? { ...x, num: "1600", small: "SAT" }
        : x.to === "/daily" ? { ...x, title: t("sd.title"), text: t("sd.hl"), num: undefined, small: undefined, icon: "daily" }
        : x.to === "/vocab" ? { ...x, to: "/vocab#translate", text: t("sat.hl.tr") } : x))
    : all;
  const track = useRef(null);
  const [paused, setPaused] = useState(false);
  const [page, setPage] = useState(0);
  const [pages, setPages] = useState(1);

  const step = () => {
    const el = track.current;
    if (!el) return 0;
    const card = el.querySelector(".hl");
    return card ? card.offsetWidth + 12 : 240;
  };
  const go = (dir) => {
    const el = track.current;
    if (!el) return;
    const end = el.scrollWidth - el.clientWidth - 4;
    if (dir > 0 && el.scrollLeft >= end) el.scrollTo({ left: 0, behavior: "smooth" });
    else if (dir < 0 && el.scrollLeft <= 4) el.scrollTo({ left: end, behavior: "smooth" });
    else el.scrollBy({ left: dir * step(), behavior: "smooth" });
  };

  useEffect(() => {
    const reduce = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
    if (paused || reduce) return;
    const id = setInterval(() => go(1), 3200);
    return () => clearInterval(id);
  }, [paused]); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    const el = track.current;
    if (!el) return;
    const upd = () => {
      const s = step();
      const n = Math.max(1, Math.round((el.scrollWidth - el.clientWidth) / s) + 1);
      setPages(n);
      setPage(Math.min(n - 1, Math.round(el.scrollLeft / s)));
    };
    upd();
    el.addEventListener("scroll", upd, { passive: true });
    window.addEventListener("resize", upd);
    return () => { el.removeEventListener("scroll", upd); window.removeEventListener("resize", upd); };
  }, []);

  return (
    <section className="hls" aria-label={t("hl.label")}
             onMouseEnter={() => setPaused(true)} onMouseLeave={() => setPaused(false)}
             onFocus={() => setPaused(true)} onBlur={() => setPaused(false)}
             onTouchStart={() => setPaused(true)}>
      <div className="hl-track" ref={track}>
        {items.map((x) => {
          const Icon = x.icon && Icons[x.icon];
          return (
            <Link key={x.to} to={x.to} className={`hl ${x.cls}`}>
              <span className="hl-txt"><b>{x.title}</b><small>{x.text}</small></span>
              {x.art && <span className="hl-art">{x.art}</span>}
              {x.num != null && <span className="hl-num"><small>{x.small}</small>{x.num}</span>}
              {Icon && <span className="hl-ico"><Icon /></span>}
            </Link>
          );
        })}
      </div>
      {pages > 1 && <div className="hl-ctrl">
        <div className="hl-dots" aria-hidden="true">
          {Array.from({ length: pages }, (_, i) => <i key={i} className={i === page ? "on" : ""} />)}
        </div>
        <button className="hl-btn" onClick={() => go(-1)} aria-label={t("hl.prev")}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg>
        </button>
        <button className="hl-btn" onClick={() => go(1)} aria-label={t("hl.next")}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>
        </button>
      </div>}
    </section>
  );
}
