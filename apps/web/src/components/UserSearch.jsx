import { createPortal } from "react-dom";
import { useEffect, useRef, useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useI18n } from "../lib/i18n";
import Avatar from "./Avatar";
import LeagueBadge from "./LeagueBadge";

// Yuqori menyudagi foydalanuvchi qidiruvi. Telefonda ikonka bosilsa butun ekranli oyna ochiladi.
export default function UserSearch() {
  const { t } = useI18n();
  const nav = useNavigate();
  const loc = useLocation();
  const [q, setQ] = useState("");
  const [res, setRes] = useState(null);
  const [open, setOpen] = useState(false);
  const [mobile, setMobile] = useState(false);
  const [active, setActive] = useState(-1);
  const box = useRef(null);
  const input = useRef(null);

  useEffect(() => { setOpen(false); setMobile(false); setQ(""); }, [loc.pathname]);
  useEffect(() => {
    const term = q.trim();
    if (!term) { setRes(null); return; }
    const id = setTimeout(async () => {
      const { data } = await supabase.rpc("search_users", { p_q: term });
      setRes(data || []); setActive(-1);
    }, 220);
    return () => clearTimeout(id);
  }, [q]);
  useEffect(() => {
    if (!open) return;
    const close = (e) => { if (!box.current?.contains(e.target)) setOpen(false); };
    document.addEventListener("pointerdown", close);
    return () => document.removeEventListener("pointerdown", close);
  }, [open]);
  useEffect(() => { if (mobile) setTimeout(() => input.current?.focus(), 50); }, [mobile]);

  const go = (u) => nav(`/u/${u.username}`);
  const onKey = (e) => {
    if (!res?.length) return;
    if (e.key === "ArrowDown") { e.preventDefault(); setActive((a) => Math.min(res.length - 1, a + 1)); }
    if (e.key === "ArrowUp") { e.preventDefault(); setActive((a) => Math.max(0, a - 1)); }
    if (e.key === "Enter") { e.preventDefault(); go(res[Math.max(0, active)]); }
    if (e.key === "Escape") { setOpen(false); setMobile(false); }
  };

  const list = (
    <div className="us-pop" role="listbox" aria-label={t("sr.results")}>
      {res === null ? <p className="us-empty">{t("sr.hint")}</p>
        : res.length === 0 ? <p className="us-empty">{t("sr.none", { q: q.trim() })}</p>
        : res.map((u, i) => (
          <button key={u.id} role="option" aria-selected={i === active} className={`us-item ${i === active ? "on" : ""}`}
                  onMouseEnter={() => setActive(i)} onClick={() => go(u)}>
            <Avatar user={u} size={40} />
            <span className="us-names"><b>{u.username}</b><small>{u.full_name}</small></span>
            {u.is_following && <span className="us-tag">{t("pf2.following")}</span>}
            <LeagueBadge n={u.division} size={24} />
          </button>
        ))}
    </div>
  );

  const field = (
    <label className="us-field">
      <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7" /><path d="m20 20-3.5-3.5" /></svg>
      <input ref={input} type="search" value={q} placeholder={t("sr.placeholder")} aria-label={t("sr.placeholder")}
             onChange={(e) => { setQ(e.target.value); setOpen(true); }} onFocus={() => setOpen(true)} onKeyDown={onKey}
             autoComplete="off" spellCheck={false} />
    </label>
  );

  return (
    <>
      <div className="us" ref={box}>
        {field}
        {open && q.trim() && list}
      </div>
      <button className="us-mobile-btn" onClick={() => setMobile(true)} aria-label={t("sr.placeholder")}>
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><circle cx="11" cy="11" r="7" /><path d="m20 20-3.5-3.5" /></svg>
      </button>
      {mobile && createPortal(
        <div className="us-sheet" role="dialog" aria-modal="true" aria-label={t("sr.placeholder")}>
          <div className="us-sheet-top">
            {field}
            <button className="us-cancel" onClick={() => setMobile(false)}>{t("sr.cancel")}</button>
          </div>
          {list}
        </div>,
        document.body
      )}
    </>
  );
}
