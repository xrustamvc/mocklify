import { useCallback, useEffect, useRef, useState } from "react";
import { Link, Navigate, useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Avatar from "../components/Avatar";
import LeagueBadge, { division } from "../components/LeagueBadge";

// Instagram uslubidagi profil: rasm, statistika, obuna, bio, natijalar to'ri va yutuqlar
export function MyProfile() {
  const { profile } = useAuth();
  if (!profile) return <div className="loader" />;
  return <Navigate to={`/u/${profile.username}`} replace />;
}

const SECTIONS = ["listening", "reading", "writing", "speaking"];
const fmtNum = (n, locale) => new Intl.NumberFormat(locale, { notation: n >= 10000 ? "compact" : "standard" }).format(n || 0);

export default function ProfilePage() {
  const { username } = useParams();
  const { t, locale } = useI18n();
  const { refreshProfile } = useAuth();
  const nav = useNavigate();
  const [p, setP] = useState(undefined);
  const [tab, setTab] = useState("results");
  const [edit, setEdit] = useState(false);
  const [list, setList] = useState(null); // "followers" | "following"
  const [busy, setBusy] = useState(false);

  const load = useCallback(async () => {
    const { data } = await supabase.rpc("public_profile", { p_username: username });
    setP(data || null);
  }, [username]);
  useEffect(() => { setP(undefined); setTab("results"); load(); }, [load]);

  const follow = async () => {
    setBusy(true);
    const on = !p.is_following;
    setP((x) => ({ ...x, is_following: on, followers: x.followers + (on ? 1 : -1) }));
    const { data, error } = await supabase.rpc("follow_user", { p_user: p.id, p_on: on });
    if (error) load(); else setP((x) => ({ ...x, is_following: data.is_following, followers: data.followers }));
    setBusy(false);
  };

  if (p === undefined) return <div className="loader" />;
  if (p === null) return (
    <div className="pp-missing">
      <h1>{t("pf2.notFound")}</h1>
      <p>{t("pf2.notFoundText", { u: username })}</p>
      <Link to="/dashboard" className="pp-btn primary">{t("pf2.home")}</Link>
    </div>
  );

  const d = division(p.division);
  const joined = new Intl.DateTimeFormat(locale, { month: "long", year: "numeric" }).format(new Date(p.created_at));

  return (
    <div className="pp">
      <header className="pp-head">
        <div className="pp-avatar">
          <Avatar user={p} size={150} />
          {p.is_me && (
            <button className="pp-avatar-edit" onClick={() => setEdit(true)} aria-label={t("pf2.changePhoto")}>
              <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><path d="M12 5v14M5 12h14" /></svg>
            </button>
          )}
        </div>
        <div className="pp-info">
          <div className="pp-row1">
            <h1>{p.username}</h1>
            {p.is_me ? (
              <>
                <button className="pp-btn" onClick={() => setEdit(true)}>{t("pf2.edit")}</button>
                <button className="pp-btn" onClick={() => nav("/explore/leaderboard")}>{t("pf2.league")}</button>
              </>
            ) : (
              <>
                <button className={`pp-btn ${p.is_following ? "" : "primary"}`} onClick={follow} disabled={busy}>
                  {p.is_following ? t("pf2.following") : p.follows_me ? t("pf2.followBack") : t("pf2.follow")}
                </button>
              </>
            )}
          </div>
          <ul className="pp-stats">
            <li><b>{fmtNum(p.tests, locale)}</b> {t("pf2.tests")}</li>
            <li><button onClick={() => setList("followers")}><b>{fmtNum(p.followers, locale)}</b> {t("pf2.followers")}</button></li>
            <li><button onClick={() => setList("following")}><b>{fmtNum(p.following, locale)}</b> {t("pf2.followingN")}</button></li>
          </ul>
          <div className="pp-bio">
            <b>{p.full_name}</b>
            {p.bio && <p>{p.bio}</p>}
            <p className="pp-meta">{t("pf2.joined", { d: joined })}{p.follows_me && !p.is_me ? ` · ${t("pf2.followsYou")}` : ""}</p>
          </div>
        </div>
      </header>

      {/* Instagram'dagi "highlights" o'rnida: divizion, streak, ochko va bandlar */}
      <div className="pp-highlights">
        <Link to="/explore/leaderboard" className="pp-hl"><span className="pp-hl-ring"><LeagueBadge n={p.division} size={40} /></span><small>{d.name}</small></Link>
        <div className="pp-hl"><span className="pp-hl-ring fire">🔥<b>{p.streak_days}</b></span><small>{t("pf2.streak")}</small></div>
        <div className="pp-hl"><span className="pp-hl-ring xp">⚡<b>{fmtNum(p.xp, locale)}</b></span><small>{t("stat.xp")}</small></div>
        <div className="pp-hl"><span className="pp-hl-ring book">📘<b>{p.lessons}</b></span><small>{t("pf2.lessons")}</small></div>
        {SECTIONS.map((s) => (
          <div key={s} className="pp-hl"><span className={`pp-hl-ring band k-${s}`}><b>{p.bands?.[s] != null ? Number(p.bands[s]).toFixed(1) : "–"}</b></span><small>{t(`sp.${s}`)}</small></div>
        ))}
      </div>

      <nav className="pp-tabs" role="tablist">
        <button role="tab" aria-selected={tab === "results"} className={tab === "results" ? "on" : ""} onClick={() => setTab("results")}>
          <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2"><rect x="3" y="3" width="7" height="7" /><rect x="14" y="3" width="7" height="7" /><rect x="3" y="14" width="7" height="7" /><rect x="14" y="14" width="7" height="7" /></svg>
          {t("pf2.results")}
        </button>
        <button role="tab" aria-selected={tab === "badges"} className={tab === "badges" ? "on" : ""} onClick={() => setTab("badges")}>
          <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinejoin="round"><circle cx="12" cy="9" r="6" /><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7" /></svg>
          {t("pf2.badges")}
        </button>
      </nav>

      {tab === "results" && (p.results.length === 0 ? (
        <div className="pp-empty">
          <span className="pp-empty-ico">📝</span>
          <h2>{p.is_me ? t("pf2.noResultsMe") : t("pf2.noResults")}</h2>
          {p.is_me && <Link className="pp-btn primary" to="/practice">{t("pf2.startTest")}</Link>}
        </div>
      ) : (
        <div className="pp-grid">
          {p.results.map((r) => (
            <Link key={r.exam_id} to={`/practice/${r.exam_id}`} className={`pp-tile k-${r.section}`}>
              <span className="pp-tile-sec">{t(`sp.${r.section}`)}</span>
              <b className="pp-tile-band">{r.band ? Number(r.band).toFixed(1) : "✓"}</b>
              <span className="pp-tile-title">{r.number}. {r.title}</span>
            </Link>
          ))}
        </div>
      ))}

      {tab === "badges" && <Badges p={p} />}

      {edit && <EditProfile p={p} onClose={() => setEdit(false)} onSaved={async (np) => {
        setEdit(false); await refreshProfile();
        if (np.username !== username) nav(`/u/${np.username}`, { replace: true }); else setP(np);
      }} />}
      {list && <FollowList username={p.username} kind={list} onClose={() => { setList(null); load(); }} />}
    </div>
  );
}

function Badges({ p }) {
  const { t } = useI18n();
  const items = [
    { k: "first", ok: p.tests >= 1, ico: "🎯" },
    { k: "ten", ok: p.tests >= 10, ico: "🏅" },
    { k: "streak7", ok: p.streak_days >= 7, ico: "🔥" },
    { k: "streak30", ok: p.streak_days >= 30, ico: "🌋" },
    { k: "xp1000", ok: p.xp >= 1000, ico: "⚡" },
    { k: "lessons10", ok: p.lessons >= 10, ico: "📚" },
    { k: "band7", ok: Object.values(p.bands || {}).some((b) => Number(b) >= 7), ico: "⭐" },
    { k: "gold", ok: p.division >= 3, ico: "🥇" },
    { k: "social", ok: p.followers >= 5, ico: "🤝" },
  ];
  return (
    <div className="pp-badges">
      {items.map((b) => (
        <div key={b.k} className={`pp-badge ${b.ok ? "ok" : ""}`}>
          <span className="pp-badge-ico" aria-hidden="true">{b.ico}</span>
          <b>{t(`bd.${b.k}`)}</b>
          <small>{t(`bd.${b.k}.text`)}</small>
        </div>
      ))}
    </div>
  );
}

// Rasmni markazdan kvadrat qilib 400x400 webp ga keltiramiz
async function squareImage(file) {
  const img = await new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = URL.createObjectURL(file); });
  const s = Math.min(img.naturalWidth, img.naturalHeight);
  const c = document.createElement("canvas"); c.width = c.height = 400;
  c.getContext("2d").drawImage(img, (img.naturalWidth - s) / 2, (img.naturalHeight - s) / 2, s, s, 0, 0, 400, 400);
  URL.revokeObjectURL(img.src);
  return await new Promise((res) => c.toBlob(res, "image/webp", 0.86));
}

function EditProfile({ p, onClose, onSaved }) {
  const { t } = useI18n();
  const { session } = useAuth();
  const [name, setName] = useState(p.full_name || "");
  const [user, setUser] = useState(p.username || "");
  const [bio, setBio] = useState(p.bio || "");
  const [avatar, setAvatar] = useState(p.avatar_url || "");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);
  const file = useRef(null);

  const pick = async (e) => {
    const f = e.target.files?.[0];
    e.target.value = "";
    if (!f) return;
    if (!/^image\//.test(f.type)) return setErr(t("pf2.e.image"));
    setBusy(true); setErr(null);
    try {
      const blob = await squareImage(f);
      const path = `${session.user.id}/${Date.now()}.webp`;
      const { error } = await supabase.storage.from("avatars").upload(path, blob, { contentType: "image/webp", upsert: false });
      if (error) throw error;
      setAvatar(supabase.storage.from("avatars").getPublicUrl(path).data.publicUrl);
    } catch { setErr(t("pf2.e.upload")); }
    setBusy(false);
  };

  const save = async (e) => {
    e.preventDefault();
    setBusy(true); setErr(null);
    const { data, error } = await supabase.rpc("update_profile", { p_full_name: name, p_username: user, p_bio: bio, p_avatar_url: avatar || null });
    setBusy(false);
    if (error) {
      const code = ["username_taken", "bad_username", "bad_name", "bad_bio"].find((c) => error.message.includes(c));
      return setErr(t(code ? `pf2.e.${code}` : "pf2.e.save"));
    }
    // Eski rasmni o'chirib qo'yamiz
    if (p.avatar_url && p.avatar_url !== avatar) {
      const old = p.avatar_url.split("/avatars/")[1];
      if (old?.startsWith(session.user.id)) supabase.storage.from("avatars").remove([old]);
    }
    onSaved(data);
  };

  return (
    <div className="pp-modal-bg" onClick={onClose}>
      <form className="pp-modal" role="dialog" aria-modal="true" aria-label={t("pf2.edit")} onClick={(e) => e.stopPropagation()} onSubmit={save}>
        <div className="pp-modal-head">
          <button type="button" className="pp-link" onClick={onClose}>{t("pf2.cancel")}</button>
          <h2>{t("pf2.edit")}</h2>
          <button type="submit" className="pp-link strong" disabled={busy}>{t("pf2.done")}</button>
        </div>
        <div className="pp-edit-photo">
          <Avatar user={{ ...p, avatar_url: avatar }} size={96} />
          <div>
            <button type="button" className="pp-link strong" onClick={() => file.current?.click()} disabled={busy}>{t("pf2.changePhoto")}</button>
            {avatar && <button type="button" className="pp-link danger" onClick={() => setAvatar("")} disabled={busy}>{t("pf2.removePhoto")}</button>}
          </div>
          <input ref={file} type="file" accept="image/*" hidden onChange={pick} />
        </div>
        <label className="pp-field"><span>{t("pf2.name")}</span>
          <input value={name} onChange={(e) => setName(e.target.value)} maxLength={60} required />
        </label>
        <label className="pp-field"><span>{t("pf2.username")}</span>
          <input value={user} onChange={(e) => setUser(e.target.value.toLowerCase().replace(/[^a-z0-9_.]/g, ""))} maxLength={20} required pattern="[a-z0-9_.]{3,20}" />
        </label>
        <label className="pp-field"><span>{t("pf2.bio")}</span>
          <textarea value={bio} onChange={(e) => setBio(e.target.value.slice(0, 150))} rows={3} placeholder={t("pf2.bioHint")} />
          <small className="pp-count">{bio.length}/150</small>
        </label>
        {err && <p className="pp-err" role="alert">{err}</p>}
        {busy && <div className="loader small" />}
      </form>
    </div>
  );
}

function FollowList({ username, kind, onClose }) {
  const { t } = useI18n();
  const nav = useNavigate();
  const [rows, setRows] = useState(null);
  useEffect(() => { supabase.rpc("follow_list", { p_username: username, p_kind: kind }).then(({ data }) => setRows(data || [])); }, [username, kind]);
  const toggle = async (u) => {
    setRows((r) => r.map((x) => (x.id === u.id ? { ...x, is_following: !x.is_following } : x)));
    await supabase.rpc("follow_user", { p_user: u.id, p_on: !u.is_following });
  };
  const { session } = useAuth();
  return (
    <div className="pp-modal-bg" onClick={onClose}>
      <div className="pp-modal list" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
        <div className="pp-modal-head">
          <span />
          <h2>{kind === "following" ? t("pf2.followingN") : t("pf2.followers")}</h2>
          <button className="pp-link" onClick={onClose} aria-label={t("pf2.cancel")}>✕</button>
        </div>
        {!rows ? <div className="loader small" /> : rows.length === 0 ? <p className="pp-empty-small">{t("pf2.nobody")}</p> : (
          <ul className="pp-users">
            {rows.map((u) => (
              <li key={u.id}>
                <button className="pp-user" onClick={() => { onClose(); nav(`/u/${u.username}`); }}>
                  <Avatar user={u} size={44} />
                  <span className="pp-user-names"><b>{u.username}</b><small>{u.full_name}</small></span>
                </button>
                {u.id !== session.user.id && (
                  <button className={`pp-btn small ${u.is_following ? "" : "primary"}`} onClick={() => toggle(u)}>
                    {u.is_following ? t("pf2.following") : t("pf2.follow")}
                  </button>
                )}
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
