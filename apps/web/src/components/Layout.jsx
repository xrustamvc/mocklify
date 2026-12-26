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
import { useWorkspace } from "../lib/workspace";

export const GemIcon = (p) => (
  <svg viewBox="0 0 24 24" width="18" height="18" fill="none" {...p}>
    <path d="M7 4h10l4 5-9 11L3 9z" fill="currentColor" opacity=".9" />
    <path d="M3 9h18M9 4 7.5 9 12 20l4.5-11L15 4" stroke="#fff" strokeOpacity=".55" strokeWidth="1.2" strokeLinejoin="round" />
  </svg>
);

// Ilovaning umumiy ko'rinishi: yuqori menyu (noutbuk) va pastki menyu (telefon)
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

  useEffect(() => setSheet(false), [loc.pathname]);
  // Til: qurilmada tanlangan bo'lsa profilga yozamiz, bo'lmasa profildagi tilni olamiz
  const { lang, setLang } = useI18n();
  useEffect(() => {
    if (!profile?.locale || profile.locale === lang) return;
    if (hasChosenLang()) supabase.from("profiles").update({ locale: lang }).eq("id", profile.id).then(() => {});
    else if (LANGUAGES.some((l) => l.code === profile.locale)) setLang(profile.locale);
  }, [profile?.id]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <div className={`shell ${wide ? "no-side" : ""}`}>
      <header className="hdr">
        <div className="hdr-in">
          <Link to="/dashboard" className="hdr-logo" aria-label="Mocklify">
            <img src="/logo.svg" alt="" width="30" height="30" />
            <span>Mocklify</span>
          </Link>
          <nav className="hdr-nav" aria-label="Main">
            {msm ? (
              <>
                <NavLink to="/topics" className="hdr-link">{t("msm.nav.topics")}</NavLink>
                <NavLink to="/daily" className="hdr-link">{t("mdl.nav")}</NavLink>
                <NavLink to="/mock" className="hdr-link">{t("msm.nav.mock")}</NavLink>
                <NavLink to="/dashboard" className="hdr-link">{t("nav.dashboard")}</NavLink>
                <NavLink to="/explore/leaderboard" className="hdr-link">{t("nav.leaderboard")}</NavLink>
                <NavLink to="/explore/shop" className="hdr-link">{t("nav.shop")}</NavLink>
              </>
            ) : (
              <>
                <PracticeMenu active={inPractice} />
                <NavLink to="/daily" className="hdr-link">{sat ? t("sd.nav") : t("nav.daily")}</NavLink>
                <NavLink to="/explore/shop" className="hdr-link">{t("nav.shop")}</NavLink>
                <NavLink to="/dashboard" className="hdr-link">{t("nav.dashboard")}</NavLink>
                {sat && <NavLink to="/explore/leaderboard" className="hdr-link">{t("nav.leaderboard")}</NavLink>}
                {sat && <NavLink to="/vocab" className="hdr-link">{t("sat.nav.tr")}</NavLink>}
              </>
            )}
          </nav>
          <UserSearch />
          <div className="hdr-right">
            <Stats profile={profile} />
            <MoreMenu profile={profile} />
            <BuddyGreeter />
          </div>
        </div>
      </header>

      <div className="body">
        {!wide && <SideNav />}
        <main className="content">
          <Outlet />
        </main>
      </div>

      <nav className="bnav" aria-label="Main">
        <NavLink to="/dashboard" className="bnav-link"><Icons.explore /><span>{t("nav.home")}</span></NavLink>
        {msm ? (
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
        {/* Matematikada pastki menyuda joy Daily'ga berildi; Do'kon "Ko'proq" ichida */}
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
  const side = ws === "msmath" ? [...SIDE.filter(([to]) => !SAT_HIDDEN.has(to) && to !== "/vocab"), ...(withProfile ? [["/explore/shop", "nav.shop", "shop"]] : [])]
    : sat ? SIDE.filter(([to]) => !SAT_HIDDEN.has(to)).map((x) => (x[0] === "/vocab" ? ["/vocab#translate", "sat.nav.tr", "vocab"] : x)) : SIDE;
  const items = withProfile ? [...side, ["/profile", "nav.profile", "profile"]] : side;
  return (
    <nav className="side-links">
      {items.map(([to, label, icon]) => {
        const Icon = Icons[icon];
        return <NavLink key={to} to={to} className="side-link"><Icon /><span>{t(label)}</span></NavLink>;
      })}
    </nav>
  );
}
function SideNav() {
  const { t } = useI18n();
  return (
    <aside className="side">
      <SideLinks />
      <NavLink to="/profile" className="side-link side-profile"><Icons.profile /><span>{t("nav.profile")}</span></NavLink>
    </aside>
  );
}

function Stats({ profile }) {
  const { t } = useI18n();
  return (
    <div className="hdr-stats">
      <span className="pill flame" title={t("stat.streak")}><Icons.flame /> {profile?.streak_days ?? 0}</span>
      <span className="pill xp" title={t("stat.xp")}><Icons.bolt /> {profile?.xp ?? 0}</span>
      <span className="pill gem" title={t("stat.gems")}><GemIcon /> {profile?.gems ?? 0}</span>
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

// Practice ustiga borilganda ikkiga ajraladi: Section Practice va Full Mock
function PracticeMenu({ active }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(false);
  const timer = useRef(null);
  const loc = useLocation();
  useEffect(() => setOpen(false), [loc.pathname]);
  const show = () => { clearTimeout(timer.current); setOpen(true); };
  const hide = () => { timer.current = setTimeout(() => setOpen(false), 120); };
  return (
    <div className="pm" onMouseEnter={show} onMouseLeave={hide}
         onKeyDown={(e) => e.key === "Escape" && setOpen(false)}>
      <button className={`hdr-link ${active ? "active" : ""}`} aria-expanded={open} aria-haspopup="true" onClick={() => setOpen((o) => !o)}>
        {t("nav.practice")}
        <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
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
