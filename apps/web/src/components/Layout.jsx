import { useEffect, useRef, useState } from "react";
import { Link, NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
import { Icons } from "./Icons";
import { useAuth } from "../lib/auth";
import { LANGUAGES, LangSwitch, hasChosenLang, useI18n } from "../lib/i18n";
import { ThemeSwitch } from "../lib/theme";
import Avatar from "./Avatar";
import UserSearch from "./UserSearch";
import { supabase } from "../lib/supabase";
import BuddyGreeter from "./BuddyGreeter";
import { isLangWs, useWorkspace } from "../lib/workspace";

export const GemIcon = (p) => (
  <svg viewBox="0 0 24 24" width="18" height="18" fill="none" {...p}>
    <path d="M7 4h10l4 5-9 11L3 9z" fill="currentColor" opacity=".9" />
    <path d="M3 9h18M9 4 7.5 9 12 20l4.5-11L15 4" stroke="#fff" strokeOpacity=".55" strokeWidth="1.2" strokeLinejoin="round" />
  </svg>
);

const SIDE_KEY = "mocklify.side";
const HomeIcon = () => (<svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M3.5 10.5 12 4l8.5 6.5V20a1 1 0 0 1-1 1h-5v-6h-5v6h-5a1 1 0 0 1-1-1z" /></svg>);
const PanelIcon = () => (<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><rect x="3.5" y="4.5" width="17" height="15" rx="2.5" /><path d="M9.5 4.5v15" /></svg>);

// Ish maydoniga qarab chap panel bo'limlari: [manzil, matn kaliti, belgi]
function navGroups(ws, t) {
  const community = [["/explore/leaderboard", "nav.leaderboard", "leaderboard"], ["/explore/shop", "nav.shop", "shop"]];
  if (ws === "lang-en") return [
    [null, [["/daily", "lw.course", "daily"], ["/vocab", "nav.vocab", "vocab"]]],
    ["nav.g.tools", [["/explore/ai-talk", "AI Talk", "aiTalk"], ["/explore/shadowing", "Shadowing", "shadowing"]]],
    ["nav.g.community", community],
  ];
  if (ws.startsWith("lang-")) return [
    [null, [["/daily", "lw.course", "daily"]]],
    ["nav.g.community", community],
  ];
  if (["msona", "mstarix", "msbio", "mshuquq"].includes(ws)) return [
    [null, [["/mock", "mso.nav.mock", "mock"]]],
    ["nav.g.community", community],
  ];
  if (ws === "msmath") return [
    [null, [["/dashboard", "nav.dashboard", "home"], ["/topics", "msm.nav.topics", "practice"], ["/daily", "mdl.nav", "daily"], ["/mock", "msm.nav.mock", "mock"]]],
    ["nav.g.community", community],
  ];
  if (ws === "sat") return [
    [null, [["/dashboard", "nav.dashboard", "home"], ["/practice", "nav.section", "practice"], ["/mock", "nav.mock", "mock"], ["/daily", "sd.nav", "daily"]]],
    ["nav.g.tools", [["/vocab#translate", "sat.nav.tr", "vocab"]]],
    ["nav.g.community", community],
  ];
  return [
    [null, [["/dashboard", "nav.dashboard", "home"], ["/practice", "nav.section", "practice"], ["/mock", "nav.mock", "mock"], ["/daily", "nav.daily", "daily"]]],
    ["nav.g.tools", [["/explore/ai-talk", "AI Talk", "aiTalk"], ["/explore/shadowing", "Shadowing", "shadowing"], ["/explore/speaking", "Speaking Online", "speaking"], ["/explore/games", "nav.games", "games"], ["/vocab", "nav.vocab", "vocab"]]],
    ["nav.g.community", community],
  ];
}

// Ilova qobig'i: chap panel (yig'iladi), tepada qidiruv va profil; telefonda pastki menyu
export default function Layout() {
  const { t } = useI18n();
  const { profile } = useAuth();
  const loc = useLocation();
  const [sheet, setSheet] = useState(false);
  const ws = useWorkspace();
  const sat = ws === "sat";
  const msm = ws === "msmath";
  const wide = sat || msm;
  const inPractice = loc.pathname.startsWith("/practice") || loc.pathname.startsWith("/mock");
  // Tepadagi panel faqat bosh sahifada (Dashboard) ko'rinadi
  const noHdr = !(loc.pathname === "/" || loc.pathname.startsWith("/dashboard"));
  const [folded, setFolded] = useState(() => { try { return localStorage.getItem(SIDE_KEY) === "1"; } catch { return false; } });
  const fold = () => setFolded((f) => { try { localStorage.setItem(SIDE_KEY, f ? "0" : "1"); } catch { /* yo'q */ } return !f; });

  useEffect(() => setSheet(false), [loc.pathname]);

  // Suyuq shisha tepadagi panel: pastga aylantirganda yashirinadi, tepaga qaytganda prujinadek qaytadi,
  // tezlikka qarab biroz cho'ziladi; sichqoncha yurgan joyda yorug' dog' paydo bo'ladi.
  const hdr = useRef(null);
  const [hideHdr, setHideHdr] = useState(false);
  useEffect(() => {
    let lastY = window.scrollY, v = 0, raf = 0;
    const still = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
    const frame = () => {
      v *= 0.86;
      const k = Math.max(-1, Math.min(1, v / 60));
      if (hdr.current && !still) {
        hdr.current.style.setProperty("--sx", (1 + Math.abs(k) * 0.03).toFixed(4));
        hdr.current.style.setProperty("--sy", (1 - Math.abs(k) * 0.06).toFixed(4));
      }
      raf = Math.abs(v) > 0.2 ? requestAnimationFrame(frame) : 0;
    };
    const on = () => {
      const y = window.scrollY, dy = y - lastY;
      lastY = y; v = v * 0.5 + dy * 0.5;
      if (y < 80) setHideHdr(false); else if (dy > 6) setHideHdr(true); else if (dy < -6) setHideHdr(false);
      if (!raf) raf = requestAnimationFrame(frame);
    };
    window.addEventListener("scroll", on, { passive: true });
    return () => { window.removeEventListener("scroll", on); cancelAnimationFrame(raf); };
  }, []);
  useEffect(() => setHideHdr(false), [loc.pathname]);
  const sheen = (e) => {
    const r = e.currentTarget.getBoundingClientRect();
    e.currentTarget.style.setProperty("--mx", `${e.clientX - r.left}px`);
    e.currentTarget.style.setProperty("--my", `${e.clientY - r.top}px`);
  };
  // Til: qurilmada tanlangan bo'lsa profilga yozamiz, bo'lmasa profildagi tilni olamiz
  const { lang, setLang } = useI18n();
  useEffect(() => {
    if (!profile?.locale || profile.locale === lang) return;
    if (hasChosenLang()) supabase.from("profiles").update({ locale: lang }).eq("id", profile.id).then(() => {});
    else if (LANGUAGES.some((l) => l.code === profile.locale)) setLang(profile.locale);
  }, [profile?.id]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <div className={`shell${wide ? " wide" : ""}${folded ? " folded" : ""}${hideHdr && !sheet ? " hdr-off" : ""}${noHdr ? " no-hdr" : ""}`}>
      <aside className="side" aria-label="Main">
        <div className="side-top">
          <Link to="/dashboard" className="side-brand" aria-label="Mocklify">
            <img src="/logo.svg" alt="" width="28" height="28" /><span>Mocklify</span>
          </Link>
          <button type="button" className="side-fold" onClick={fold} aria-pressed={folded} aria-label={t(folded ? "nav.expand" : "nav.collapse")} data-tip={t(folded ? "nav.expand" : "nav.collapse")}>
            <PanelIcon />
          </button>
        </div>
        <nav className="side-nav">
          {navGroups(ws, t).map(([title, items], gi) => (
            <div key={gi} className="side-group">
              {title && <p className="side-label">{t(title)}</p>}
              {items.map(([to, label, icon]) => {
                const Icon = icon === "home" ? HomeIcon : Icons[icon];
                return (
                  <NavLink key={to} to={to} end={to === "/dashboard"} className={({ isActive }) => `side-link${isActive && !to.includes("#") ? " active" : ""}`} data-tip={t(label)}>
                    <i className={`side-ico c-${icon}`} aria-hidden="true"><Icon /></i><span>{t(label)}</span>
                  </NavLink>
                );
              })}
            </div>
          ))}
        </nav>
        <NavLink to="/profile" className="side-link side-profile" data-tip={t("nav.profile")}>
          <Avatar user={profile} size={28} /><span>{profile?.full_name || t("nav.profile")}</span>
        </NavLink>
      </aside>

      <div className="body">
        {!noHdr && <header className={`hdr${hideHdr && !sheet ? " hide" : ""}`} ref={hdr}>
          <div className="hdr-in" onPointerMove={sheen}>
            <span className="glass-fx" aria-hidden="true" />
            <Link to="/dashboard" className="hdr-logo" aria-label="Mocklify">
              <img src="/logo.svg" alt="" width="26" height="26" /><span>Mocklify</span>
            </Link>
            <nav className="hdr-nav" aria-label="Main">
              <NavLink to="/dashboard" end className="hdr-link">{t("nav.dashboard")}</NavLink>
              {msm ? (
                <>
                  <NavLink to="/topics" className="hdr-link">{t("msm.nav.topics")}</NavLink>
                  <NavLink to="/daily" className="hdr-link">{t("mdl.nav")}</NavLink>
                  <NavLink to="/mock" className="hdr-link">{t("msm.nav.mock")}</NavLink>
                </>
              ) : (
                <>
                  <PracticeMenu active={inPractice} />
                  <NavLink to="/daily" className="hdr-link">{sat ? t("sd.nav") : t("nav.daily")}</NavLink>
                </>
              )}
            </nav>
            <UserSearch />
            <div className="hdr-right">
              <Stats profile={profile} />
              <BuddyGreeter />
              <MoreMenu profile={profile} />
            </div>
          </div>
        </header>}
        <main className="content">
          <Outlet />
        </main>
      </div>

      <nav className="bnav" aria-label="Main">
        {["msona", "mstarix", "msbio", "mshuquq"].includes(ws) ? (
          <>
            <NavLink to="/mock" className="bnav-link"><Icons.mock /><span>{t("mso.nav.mock")}</span></NavLink>
            <NavLink to="/explore/leaderboard" className="bnav-link"><Icons.leaderboard /><span>{t("nav.leaderboard")}</span></NavLink>
          </>
        ) : isLangWs(ws) ? (
          <>
            <NavLink to="/daily" className="bnav-link"><Icons.daily /><span>{t("lw.course")}</span></NavLink>
            {ws === "lang-en" && <NavLink to="/vocab" className="bnav-link"><Icons.vocab /><span>{t("nav.vocab")}</span></NavLink>}
            <NavLink to="/explore/leaderboard" className="bnav-link"><Icons.leaderboard /><span>{t("nav.leaderboard")}</span></NavLink>
          </>
        ) : <NavLink to="/dashboard" className="bnav-link"><HomeIcon /><span>{t("nav.home")}</span></NavLink>}
        {isLangWs(ws) || ["msona", "mstarix", "msbio", "mshuquq"].includes(ws) ? null : msm ? (
          <>
            <NavLink to="/topics" className="bnav-link"><Icons.practice /><span>{t("msm.nav.topics")}</span></NavLink>
            <NavLink to="/daily" className="bnav-link"><Icons.daily /><span>{t("mdl.nav")}</span></NavLink>
            <NavLink to="/mock" className="bnav-link"><Icons.mock /><span>{t("msm.nav.mock")}</span></NavLink>
          </>
        ) : (
          <>
            <button className={`bnav-link ${inPractice ? "active" : ""}`} onClick={() => setSheet(true)} aria-haspopup="dialog">
              <Icons.practice /><span>{t("nav.practice")}</span>
            </button>
            <NavLink to="/daily" className="bnav-link"><Icons.daily /><span>{t("nav.dailyShort")}</span></NavLink>
          </>
        )}
        {!msm && <NavLink to="/explore/shop" className="bnav-link"><Icons.shop /><span>{t("nav.shop")}</span></NavLink>}
        <button className="bnav-link" onClick={() => setSheet("more")}><Icons.explore /><span>{t("nav.more")}</span></button>
      </nav>

      {sheet && (
        <div className="sheet-bg" onClick={() => setSheet(false)}>
          <div className="sheet" role="dialog" aria-label={t("nav.practice")} onClick={(e) => e.stopPropagation()}>
            <span className="sheet-grip" />
            {sheet === "more" ? (
              <>
                <SideLinks withProfile />
                <div className="sheet-prefs"><LangSwitch /><ThemeSwitch /></div>
              </>
            ) : <PracticeOptions />}
          </div>
        </div>
      )}
    </div>
  );
}

// Yon panel: qo'shimcha bo'limlar
export const SIDE = [
  ["/explore/ai-talk", "AI Talk", "aiTalk"], ["/explore/shadowing", "Shadowing", "shadowing"],
  ["/explore/games", "nav.games", "games"], ["/explore/speaking", "Speaking Online", "speaking"],
  ["/explore/leaderboard", "nav.leaderboard", "leaderboard"],
  ["/vocab", "nav.vocab", "vocab"],
];
// SAT'da kerak bo'lmagan bo'limlar
const SAT_HIDDEN = new Set(["/explore/ai-talk", "/explore/shadowing", "/explore/games", "/explore/speaking"]);
function SideLinks({ withProfile }) {
  const { t } = useI18n();
  const ws = useWorkspace();
  const sat = ws === "sat";
  const LANG_OK = ws === "lang-en" ? new Set(["/explore/ai-talk", "/explore/shadowing", "/explore/leaderboard", "/vocab"]) : new Set(["/explore/leaderboard"]);
  const side = isLangWs(ws) ? SIDE.filter(([to]) => LANG_OK.has(to)) : ws === "msmath" || ["msona", "mstarix", "msbio", "mshuquq"].includes(ws) ? [...SIDE.filter(([to]) => !SAT_HIDDEN.has(to) && to !== "/vocab"), ...(withProfile ? [["/explore/shop", "nav.shop", "shop"]] : [])]
    : sat ? SIDE.filter(([to]) => !SAT_HIDDEN.has(to)).map((x) => (x[0] === "/vocab" ? ["/vocab#translate", "sat.nav.tr", "vocab"] : x)) : SIDE;
  const items = withProfile ? [...side, ["/profile", "nav.profile", "profile"]] : side;
  return (
    <nav className="side-links">
      {items.map(([to, label, icon]) => {
        const Icon = Icons[icon];
        return <NavLink key={to} to={to} className="side-link"><i className={`side-ico c-${icon}`} aria-hidden="true"><Icon /></i><span>{t(label)}</span></NavLink>;
      })}
    </nav>
  );
}
function Stats({ profile }) {
  const { t } = useI18n();
  return (
    <div className="hdr-stats">
      <StreakButton n={profile?.streak_days ?? 0} />
      <span className="stat xp" title={t("stat.xp")}><Icons.bolt /><b>{profile?.xp ?? 0}</b></span>
      <span className="stat gem" title={t("stat.gems")}><GemIcon /><b>{profile?.gems ?? 0}</b></span>
    </div>
  );
}

// Streak bosilganda: olov, joriy va eng uzun streak, shu haftaning kunlari va maslahat
const UZ_WD = ["D", "S", "C", "P", "J", "Sh", "Y"];
const dayKey = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
function StreakButton({ n }) {
  const { t, lang, locale } = useI18n();
  const [open, setOpen] = useState(false);
  const [sum, setSum] = useState(null);
  const ref = useRef(null);
  const loc = useLocation();
  useEffect(() => setOpen(false), [loc.pathname]);
  useEffect(() => {
    if (!open) return;
    if (!sum) supabase.rpc("dashboard_summary").then(({ data }) => data && setSum(data));
    const close = (e) => { if (!ref.current?.contains(e.target)) setOpen(false); };
    const esc = (e) => e.key === "Escape" && setOpen(false);
    document.addEventListener("pointerdown", close); document.addEventListener("keydown", esc);
    return () => { document.removeEventListener("pointerdown", close); document.removeEventListener("keydown", esc); };
  }, [open]); // eslint-disable-line react-hooks/exhaustive-deps
  const cur = sum?.current_streak ?? n;
  const set = new Set((sum?.activity || []).filter((a) => a.xp > 0).map((a) => a.d));
  const now = new Date(); now.setHours(0, 0, 0, 0);
  const mon = new Date(now); mon.setDate(now.getDate() - ((now.getDay() + 6) % 7));
  const wd = new Intl.DateTimeFormat(locale, { weekday: "narrow" });
  const days = Array.from({ length: 7 }, (_, i) => {
    const d = new Date(mon); d.setDate(mon.getDate() + i);
    return { label: lang === "uz" ? UZ_WD[i] : wd.format(d), on: set.has(dayKey(d)), today: +d === +now, future: d > now };
  });
  const doneToday = days.find((d) => d.today)?.on;
  const lit = cur > 0;
  return (
    <div className="sk-wrap" ref={ref}>
      <button type="button" className={`stat flame sk-btn${lit ? " lit" : ""}`} onClick={() => setOpen((o) => !o)} aria-expanded={open} aria-haspopup="dialog" title={t("stat.streak")}>
        <Icons.flame /><b>{n}</b>
      </button>
      {open && (
        <div className="sk-pop" role="dialog" aria-label={t("stat.streak")}>
          <span className={`sk-flame${lit ? " lit" : ""}`} aria-hidden="true">
            <svg viewBox="0 0 48 56" width="54" height="62"><path d="M24 2c3 10 14 15 14 30a14 14 0 0 1-28 0c0-7 3-11 6-14 0 5 2 8 5 9-1-10 1-18 3-25z" /><path className="in" d="M24 30c2 4 6 6 6 12a6 6 0 0 1-12 0c0-5 4-7 6-12z" /></svg>
          </span>
          <h3>{lit ? t("sk.days", { n: cur }) : t("sk.start")}</h3>
          <p className="sk-best">{t("sk.best", { n: sum?.best_streak ?? cur })}</p>
          <div className="sk-week">
            {days.map((d, i) => (
              <span key={i} className={`${d.on ? "on" : ""}${d.today ? " today" : ""}${d.future ? " future" : ""}`} style={{ "--k": i }}>
                <small>{d.label}</small>
                <i>{d.on && <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7" /></svg>}</i>
              </span>
            ))}
          </div>
          <p className="sk-hint">{doneToday ? t("sk.hintDone") : lit ? t("sk.hintKeep") : t("sk.hint0")}</p>
        </div>
      )}
    </div>
  );
}

function PracticeOptions() {
  const { t } = useI18n();
  return (
    <div className="pm-options">
      <Link to="/practice" className="pm-opt">
        <span className="pm-ico sec"><Icons.practice /></span>
        <span><b>{t("nav.section")}</b><small>{t("nav.section.text")}</small></span>
      </Link>
      <Link to="/mock" className="pm-opt">
        <span className="pm-ico mock"><Icons.mock /></span>
        <span><b>{t("nav.mock")}</b><small>{t("nav.mock.text")}</small></span>
      </Link>
    </div>
  );
}

// "Mashq" ustiga borilganda ikkiga ajraladi: Section Practice va Full Mock
function PracticeMenu({ active }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(false);
  const timer = useRef(null);
  const loc = useLocation();
  useEffect(() => setOpen(false), [loc.pathname]);
  const hoverAt = useRef(0);
  const show = () => { clearTimeout(timer.current); hoverAt.current = Date.now(); setOpen(true); };
  const hide = () => { timer.current = setTimeout(() => setOpen(false), 140); };
  return (
    <div className="pm" onMouseEnter={show} onMouseLeave={hide} onKeyDown={(e) => e.key === "Escape" && setOpen(false)}>
      <button type="button" className={`hdr-link${active ? " active" : ""}`} aria-expanded={open} aria-haspopup="true" onClick={() => setOpen((o) => (Date.now() - hoverAt.current < 700 ? true : !o))}>
        {t("nav.practice")}
        <svg className="pm-chev" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
      </button>
      {open && <div className="pm-pop" onFocus={show} onBlur={hide}><PracticeOptions /></div>}
    </div>
  );
}

function MoreMenu({ profile }) {
  const { t, lang, setLang } = useI18n();
  const nav = useNavigate();
  const [open, setOpen] = useState(false);
  const ref = useRef(null);
  const loc = useLocation();
  useEffect(() => setOpen(false), [loc.pathname]);
  useEffect(() => {
    if (!open) return;
    const close = (e) => { if (!ref.current?.contains(e.target)) setOpen(false); };
    document.addEventListener("pointerdown", close);
    return () => document.removeEventListener("pointerdown", close);
  }, [open]);
  const links = [["/profile", t("nav.profile")]];
  return (
    <div className="more" ref={ref}>
      <button className="avatar-btn" onClick={() => setOpen((o) => !o)} aria-expanded={open} aria-label={t("nav.menu")}><Avatar user={profile} size={36} /></button>
      {open && (
        <div className="more-pop" role="menu">
          <div className="more-head">
            <b>{profile?.full_name}</b>
            {profile?.username && <small>@{profile.username}</small>}
          </div>
          {links.map(([to, label]) => <Link key={to} to={to} className="more-item" role="menuitem">{label}</Link>)}
          <div className="more-item more-lang">{t("nav.lang")}: <LangSwitch /></div>
          <div className="more-item more-theme"><span>{t("th.label")}</span><ThemeSwitch /></div>
          <button className="more-item danger" role="menuitem" onClick={async () => { await supabase.auth.signOut(); nav("/auth"); }}>{t("nav.signout")}</button>
        </div>
      )}
    </div>
  );
}
