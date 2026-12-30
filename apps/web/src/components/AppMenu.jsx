// Profil menyusi: sarlavhadagi profil rasmi bosilganda pastma-past ochiladi.
// Til, yo'nalish, ko'rinish, hisob bo'limlari, taklif, yo'riqnoma, fikr, o'rnatish, hujjatlar, admin, chiqish.
import { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../lib/auth";
import { LANGUAGES, useI18n } from "../lib/i18n";
import { useTheme } from "../lib/theme";
import { LANG_WS, setWorkspace, useWorkspace } from "../lib/workspace";
import { platform, usePwaInstall } from "../lib/pwa";
import { supabase } from "../lib/supabase";
import { OPTS as EXAM_WS } from "./WorkspaceSwitch";
import { useSettingsExtras } from "./SettingsPanes";
import Avatar from "./Avatar";

const sv = (d) => (
  <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{d}</svg>
);
const I = {
  lang: sv(<><circle cx="12" cy="12" r="9" /><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z" /></>),
  ws: sv(<><path d="M7 4 3 8l4 4" /><path d="M3 8h13" /><path d="m17 20 4-4-4-4" /><path d="M21 16H8" /></>),
  look: sv(<><circle cx="12" cy="12" r="9" /><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor" /></>),
  settings: sv(<><circle cx="12" cy="12" r="3" /><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z" /></>),
  invite: sv(<><circle cx="9" cy="8" r="4" /><path d="M2 21a7 7 0 0 1 14 0" /><path d="M19 8v6M16 11h6" /></>),
  help: sv(<><circle cx="12" cy="12" r="9" /><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3" /><path d="M12 17h.01" /></>),
  feedback: sv(<path d="M21 12a8.5 8.5 0 0 1-12.4 7.6L3 21l1.4-5.6A8.5 8.5 0 1 1 21 12z" />),
  install: sv(<><rect x="5" y="2" width="14" height="20" rx="2.5" /><path d="M12 7v7M9 11l3 3 3-3" /></>),
  docs: sv(<><path d="M2 5.5A1.5 1.5 0 0 1 3.5 4H9a3 3 0 0 1 3 3v13a2.5 2.5 0 0 0-2.5-2.5h-6A1.5 1.5 0 0 1 2 16z" /><path d="M22 5.5A1.5 1.5 0 0 0 20.5 4H15a3 3 0 0 0-3 3v13a2.5 2.5 0 0 1 2.5-2.5h6a1.5 1.5 0 0 0 1.5-1.5z" /></>),
  admin: sv(<path d="M12 3 4 6v6c0 5 3.4 8.3 8 9 4.6-.7 8-4 8-9V6z" />),
  account: sv(<><circle cx="12" cy="8" r="4" /><path d="M4 21a8 8 0 0 1 16 0" /></>),
  goal: sv(<><circle cx="12" cy="12" r="9" /><circle cx="12" cy="12" r="5" /><circle cx="12" cy="12" r="1.2" fill="currentColor" /></>),
  privacy: sv(<><rect x="4" y="10" width="16" height="11" rx="2.5" /><path d="M8 10V7a4 4 0 0 1 8 0v3" /></>),
  device: sv(<><path d="M11 5 6 9H3v6h3l5 4z" /><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13" /></>),
  logout: sv(<><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4" /><path d="m16 17 5-5-5-5M21 12H9" /></>),
  chev: <svg className="am-chev" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" aria-hidden="true"><path d="m9 6 6 6-6 6" /></svg>,
  back: <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" aria-hidden="true"><path d="m15 6-6 6 6 6" /></svg>,
  check: <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="m5 12 5 5 9-10" /></svg>,
};

export const SettingsIcon = () => I.settings;
export const MenuIcons = I;

export function wsLabel(ws) {
  const e = EXAM_WS.find((o) => o.id === ws);
  if (e) return e.name;
  return LANG_WS[ws] ? LANG_WS[ws].native : ws;
}

function Row({ tone, icon, label, value, chev, danger, onClick, to }) {
  const inner = (
    <>
      <span className="am-ic" data-tone={tone}>{icon}</span>
      <span className="am-lb">{label}</span>
      {value && <span className="am-val" dir="auto">{value}</span>}
      {chev && I.chev}
    </>
  );
  const cls = `am-row${danger ? " danger" : ""}`;
  if (to) return <Link to={to} className={cls} role="menuitem">{inner}</Link>;
  return <button type="button" className={cls} role="menuitem" onClick={onClick}>{inner}</button>;
}

function Sub({ title, onBack, children }) {
  const { t } = useI18n();
  return (
    <div className="am-sub">
      <button type="button" className="am-back" onClick={onBack}>{I.back}<span>{t("am.back")}</span></button>
      <b className="am-subt">{title}</b>
      <div className="am-opts" role="radiogroup">{children}</div>
    </div>
  );
}
function Opt({ on, onClick, children, sub, busy }) {
  return (
    <button type="button" role="radio" aria-checked={on} className={`am-opt${on ? " on" : ""}`} onClick={onClick} disabled={busy}>
      <span className="am-opt-t" dir="auto">{children}{sub && <small>{sub}</small>}</span>
      {on ? I.check : busy ? <i className="am-spin" aria-hidden="true" /> : null}
    </button>
  );
}

// extras: sozlamalar sahifasining ichki bo'limlari [{ id, tone, icon, label, value, render }]
export function AppMenuList({ onDone, extras = [] }) {
  const { t, lang, setLang } = useI18n();
  const { profile, refreshProfile } = useAuth();
  const ws = useWorkspace();
  const [mode, setMode] = useTheme();
  const nav = useNavigate();
  const pwa = usePwaInstall();
  const [view, setViewRaw] = useState("main");
  const setView = (v) => { setViewRaw(v); document.querySelector(".am-pop")?.scrollTo({ top: 0 }); };
  const [busy, setBusy] = useState(null);
  const [modal, setModal] = useState(null);
  const [toast, setToast] = useState("");
  useEffect(() => { if (!toast) return; const id = setTimeout(() => setToast(""), 2200); return () => clearTimeout(id); }, [toast]);

  const pickLang = (code) => {
    setLang(code);
    setView("main");
  };
  const pickWs = async (id) => {
    if (id === ws || busy) return;
    setBusy(id);
    if (await setWorkspace(id)) { await refreshProfile(); setView("main"); onDone?.(); nav("/dashboard"); }
    setBusy(null);
  };
  const invite = async () => {
    const url = window.location.origin;
    const text = t("am.inviteText");
    try {
      if (navigator.share) { await navigator.share({ title: "Mocklify", text, url }); return; }
    } catch (e) { if (e?.name === "AbortError") return; }
    try { await navigator.clipboard.writeText(`${text} ${url}`); setToast(t("am.copied")); } catch { setToast(url); }
  };
  const install = async () => {
    if (pwa.canPrompt) { await pwa.prompt(); return; }
    setModal("install");
  };
  const logout = async () => { await supabase.auth.signOut(); onDone?.(); nav("/auth"); };
  const curLang = LANGUAGES.find((l) => l.code === lang);

  const ex = extras.find((e) => e.id === view);
  if (ex) return (
    <div className="am-sub">
      <button type="button" className="am-back" onClick={() => setView("main")}>{I.back}<span>{t("am.back")}</span></button>
      <b className="am-subt">{ex.label}</b>
      <div className="am-pane">{ex.render()}</div>
    </div>
  );
  if (view === "lang") return (
    <Sub title={t("am.lang")} onBack={() => setView("main")}>
      {LANGUAGES.map((l) => <Opt key={l.code} on={l.code === lang} onClick={() => pickLang(l.code)} sub={l.name !== l.en ? l.en : null}>{l.name}</Opt>)}
    </Sub>
  );
  if (view === "ws") return (
    <Sub title={t("am.ws")} onBack={() => setView("main")}>
      <span className="am-group">{t("am.g.exams")}</span>
      {EXAM_WS.map((o) => <Opt key={o.id} on={o.id === ws} busy={busy === o.id} onClick={() => pickWs(o.id)}>{o.name}</Opt>)}
      <span className="am-group">{t("am.g.langs")}</span>
      {Object.entries(LANG_WS).map(([id, l]) => <Opt key={id} on={id === ws} busy={busy === id} onClick={() => pickWs(id)} sub={l.name}>{l.native}</Opt>)}
    </Sub>
  );
  if (view === "look") return (
    <Sub title={t("am.look")} onBack={() => setView("main")}>
      {["light", "dark", "system"].map((m) => <Opt key={m} on={mode === m} onClick={() => setMode(m)}>{t(`th.${m}`)}</Opt>)}
    </Sub>
  );

  return (
    <div className="am-main">
      <div className="am-card">
        <Row tone="violet" icon={I.lang} label={t("am.lang")} value={curLang?.name} onClick={() => setView("lang")} />
        <Row tone="blue" icon={I.ws} label={t("am.ws")} value={wsLabel(ws)} onClick={() => setView("ws")} />
        <Row tone="purple" icon={I.look} label={t("am.look")} chev onClick={() => setView("look")} />
      </div>
      {extras.length > 0 && (
        <div className="am-card">
          {extras.map((e) => <Row key={e.id} tone={e.tone} icon={e.icon} label={e.label} value={e.value} chev={!e.value} onClick={() => setView(e.id)} />)}
        </div>
      )}
      <div className="am-card">
        <Row tone="pink" icon={I.invite} label={t("am.invite")} onClick={invite} />
        <Row tone="orange" icon={I.help} label={t("am.help")} to="/help" />
        <Row tone="amber" icon={I.feedback} label={t("am.feedback")} onClick={() => setModal("feedback")} />
        {!pwa.installed && <Row tone="green" icon={I.install} label={t("am.install")} onClick={install} />}
        <Row tone="sky" icon={I.docs} label={t("am.docs")} to="/docs" />
      </div>
      <div className="am-card">
        {profile?.role === "admin" && <Row tone="indigo" icon={I.admin} label={t("am.admin")} to="/admin" />}
        <Row tone="red" icon={I.logout} label={t("am.logout")} danger onClick={logout} />
      </div>
      {toast && <div className="am-toast" role="status">{toast}</div>}
      {modal === "feedback" && <FeedbackModal onClose={() => setModal(null)} />}
      {modal === "install" && <InstallModal onClose={() => setModal(null)} />}
    </div>
  );
}

// Sarlavhadagi profil rasmi + ochiladigan menyu
export default function AppMenu() {
  const { t } = useI18n();
  const { profile } = useAuth();
  const [open, setOpen] = useState(false);
  const [pos, setPos] = useState(null);
  const ref = useRef(null);
  const popRef = useRef(null);
  const loc = useLocation();
  const { extras, flashEl } = useSettingsExtras(I);
  useEffect(() => setOpen(false), [loc.pathname]);
  const toggle = () => {
    if (!open) {
      // Sarlavha yopishqoq bo'lgani uchun ekranga nisbatan joylashtiramiz
      const r = ref.current.getBoundingClientRect();
      setPos({ right: Math.max(8, window.innerWidth - r.right), top: r.bottom + 10 });
    }
    setOpen((o) => !o);
  };
  useEffect(() => {
    if (!open) return;
    // Menyu ochiq paytda sahifa aylanmaydi
    const html = document.documentElement; const prev = html.style.overflow; html.style.overflow = "hidden";
    const close = (e) => { if (!ref.current?.contains(e.target) && !popRef.current?.contains(e.target) && !e.target.closest?.(".am-modal-bg, .set-flash")) setOpen(false); };
    const esc = (e) => e.key === "Escape" && !document.querySelector(".am-modal-bg") && setOpen(false);
    document.addEventListener("pointerdown", close);
    document.addEventListener("keydown", esc);
    return () => { html.style.overflow = prev; document.removeEventListener("pointerdown", close); document.removeEventListener("keydown", esc); };
  }, [open]);
  return (
    <div className="am" ref={ref}>
      <button type="button" className="am-trigger" onClick={toggle} aria-expanded={open} aria-haspopup="menu" aria-label={t("nav.menu")}>
        <Avatar user={profile} size={36} />
      </button>
 {open && pos && createPortal(
        <div className="am-pop" ref={popRef} role="menu" style={{ right: pos.right, top: pos.top, maxHeight: `calc(100dvh - ${pos.top + 12}px)` }}>
          <Link to="/profile" className="am-head" title={t("am.profile")}>
            <Avatar user={profile} size={40} />
            <span><b>{profile?.full_name}</b>{profile?.username && <small>@{profile.username}</small>}</span>
          </Link>
          <AppMenuList extras={extras} onDone={() => setOpen(false)} />
        </div>,
        document.body,
      )}
      {flashEl}
    </div>
  );
}

function Modal({ title, sub, onClose, children }) {
  useEffect(() => {
    const esc = (e) => e.key === "Escape" && onClose();
    document.addEventListener("keydown", esc);
    return () => document.removeEventListener("keydown", esc);
  }, [onClose]);
  return createPortal(
    <div className="am-modal-bg" onPointerDown={(e) => e.target === e.currentTarget && onClose()}>
      <div className="am-modal" role="dialog" aria-modal="true" aria-labelledby="am-mt">
        <button type="button" className="am-x" onClick={onClose} aria-label="Close">✕</button>
        <h2 id="am-mt">{title}</h2>
        {sub && <p className="am-msub">{sub}</p>}
        {children}
      </div>
    </div>,
    document.body,
  );
}

export function FeedbackModal({ onClose }) {
  const { t } = useI18n();
  const loc = useLocation();
  const [kind, setKind] = useState("idea");
  const [msg, setMsg] = useState("");
  const [state, setState] = useState("idle");
  const [err, setErr] = useState("");
  const send = async () => {
    if (msg.trim().length < 3) { setErr(t("fb.short")); return; }
    setState("busy"); setErr("");
    const { error } = await supabase.rpc("send_feedback", {
      p_kind: kind, p_message: msg.trim(), p_page: loc.pathname,
      p_meta: { ua: navigator.userAgent.slice(0, 160), w: window.innerWidth },
    });
    if (error) { setState("idle"); setErr(String(error.message).includes("feedback_limit") ? t("fb.limit") : t("fb.err")); return; }
    setState("done");
  };
  return (
    <Modal title={t("fb.title")} sub={state === "done" ? null : t("fb.sub")} onClose={onClose}>
      {state === "done" ? (
        <div className="am-done"><span className="am-done-ic">{I.check}</span><p>{t("fb.done")}</p>
          <button type="button" className="am-btn primary" onClick={onClose}>OK</button></div>
      ) : (
        <>
          <div className="am-kinds" role="radiogroup">
            {["idea", "bug", "content", "other"].map((k) => (
              <button key={k} type="button" role="radio" aria-checked={kind === k} className={kind === k ? "on" : ""} onClick={() => setKind(k)}>{t(`fb.k.${k}`)}</button>
            ))}
          </div>
          <textarea className="am-ta" rows={6} maxLength={2000} value={msg} onChange={(e) => setMsg(e.target.value)} placeholder={t("fb.ph")} autoFocus />
          <div className="am-count">{msg.length} / 2000</div>
          {err && <p className="am-err" role="alert">{err}</p>}
          <div className="am-actions">
            <button type="button" className="am-btn" onClick={onClose}>{t("fb.cancel")}</button>
            <button type="button" className="am-btn primary" onClick={send} disabled={state === "busy"}>{state === "busy" ? t("fb.sending") : t("fb.send")}</button>
          </div>
        </>
      )}
    </Modal>
  );
}

export function InstallModal({ onClose }) {
  const { t } = useI18n();
  const pwa = usePwaInstall();
  const p = platform();
  const order = p === "ios" ? ["ios", "android", "desktop"] : p === "android" ? ["android", "ios", "desktop"] : ["desktop", "android", "ios"];
  return (
    <Modal title={t("in.title")} sub={pwa.installed ? t("in.done") : t("in.sub")} onClose={onClose}>
      {!pwa.installed && (
        <>
          {pwa.canPrompt && <button type="button" className="am-btn primary wide" onClick={async () => { if (await pwa.prompt()) onClose(); }}>{t("in.btn")}</button>}
          <ol className="am-steps">
            {order.map((k, i) => <li key={k} className={i === 0 ? "cur" : ""}>{t(`in.${k}`)}</li>)}
          </ol>
        </>
      )}
    </Modal>
  );
}
