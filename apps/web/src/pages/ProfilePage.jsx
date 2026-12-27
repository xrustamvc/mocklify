import { useCallback, useEffect, useRef, useState } from "react";
import { Link, Navigate, useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { WorkspaceSwitch } from "../components/WorkspaceSwitch";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Avatar from "../components/Avatar";
import { BadgeMini, Icon, Token } from "../components/ShopArt";
import LeagueBadge, { division } from "../components/LeagueBadge";

// Instagram uslubidagi profil: rasm, statistika, obuna, bio, natijalar to'ri va yutuqlar
export function MyProfile() {
  const { profile } = useAuth();
  if (!profile) return <div className="loader" />;
  return <Navigate to={`/u/${profile.username}`} replace />;
}

const SECTIONS = ["listening", "reading", "writing", "speaking"];
const fmtNum = (n, locale) => new Intl.NumberFormat(locale, { notation: n >= 10000 ? "compact" : "standard" }).format(n || 0);

// Yutuqlar: [kalit, joriy qiymat, maqsad, metall, belgi]
const ACH = (p) => [
  ["first", p.tests, 1, "silver", "check"], ["ten", p.tests, 10, "gold", "trophy"], ["streak7", p.streak_days, 7, "ember", "flame"],
  ["streak30", p.streak_days, 30, "ruby", "flame"], ["xp1000", p.xp, 1000, "amber", "bolt"], ["lessons10", p.lessons, 10, "sapphire", "book"],
  ["band7", Math.max(0, ...Object.values(p.bands || {}).map(Number).filter((x) => !isNaN(x))), 7, "violet", "star"],
  ["gold", p.division, 3, "gold", "crown"], ["social", p.followers, 5, "jade", "globe"],
];
const UZ_M = ["yan", "fev", "mar", "apr", "may", "iyun", "iyul", "avg", "sen", "okt", "noy", "dek"];
const UZ_ML = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"];

export default function ProfilePage() {
  const { username } = useParams();
  const { t, locale } = useI18n();
  const { refreshProfile } = useAuth();
  const nav = useNavigate();
  const [p, setP] = useState(undefined);
  const [edit, setEdit] = useState(false);
  const [list, setList] = useState(null); // "followers" | "following"
  const [busy, setBusy] = useState(false);
  const [tab, setTab] = useState("results");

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
  const uz = locale?.startsWith("uz");
  const dt = new Date(p.created_at);
  const joined = uz ? `${dt.getFullYear()}-yil ${UZ_ML[dt.getMonth()]}` : new Intl.DateTimeFormat(locale, { month: "long", year: "numeric" }).format(dt);
  const results = p.results || [];
  const ach = ACH(p);
  const got = ach.filter(([, v, g]) => (v || 0) >= g).length;

  const Stats = ({ cls }) => (
    <ul className={`ig-stats ${cls || ""}`}>
      <li><b>{fmtNum(p.tests, locale)}</b><span>{t("pf2.tests")}</span></li>
      <li><button type="button" onClick={() => setList("followers")}><b>{fmtNum(p.followers, locale)}</b><span>{t("pf2.followers")}</span></button></li>
      <li><button type="button" onClick={() => setList("following")}><b>{fmtNum(p.following, locale)}</b><span>{t("pf2.followingN")}</span></button></li>
    </ul>
  );
  const Actions = () => p.is_me ? (
    <div className="ig-act">
      <button type="button" className="ig-btn" onClick={() => setEdit(true)}>{t("pf2.edit")}</button>
      <button type="button" className="ig-btn" onClick={() => nav("/explore/shop")}>{t("ig.style")}</button>
      <button type="button" className="ig-btn icon" onClick={() => nav("/explore/leaderboard")} aria-label={t("pf2.league")} title={t("pf2.league")}><Icon k="trophy" size={18} w={1.9} /></button>
    </div>
  ) : (
    <div className="ig-act">
      <button type="button" className={`ig-btn ${p.is_following ? "" : "primary"}`} onClick={follow} disabled={busy}>
        {p.is_following ? t("pf2.following") : p.follows_me ? t("pf2.followBack") : t("pf2.follow")}
      </button>
      <button type="button" className="ig-btn" onClick={() => nav("/explore/leaderboard")}>{t("pf2.league")}</button>
    </div>
  );

  return (
    <div className="ig">
      {p.banner && <div className={`ig-cover pb ${p.banner}`} aria-hidden="true"><span className="pb-fx" /></div>}
      <header className={`ig-head${p.banner ? " cov" : ""}`}>
        <div className="ig-av">
          <span className={`ig-ring${p.frame ? " framed" : ""}`}><Avatar user={p} size={150} /></span>
        </div>
        <div className="ig-info">
          <div className="ig-row1">
            <h1><span className={p.name_color ? `nc ${p.name_color}` : undefined}>{p.username}</span><BadgeMini id={p.badge} size={20} />
              {p.premium && <span className="ig-verified" title="Premium"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M12 1.5l2.6 1.9 3.2-.2 1 3 2.7 1.8-.9 3.1.9 3.1-2.7 1.8-1 3-3.2-.2L12 22.5l-2.6-1.9-3.2.2-1-3-2.7-1.8.9-3.1-.9-3.1 2.7-1.8 1-3 3.2.2z" fill="rgb(214 160 52)" /><path d="M8 12.2l2.7 2.7L16.2 9.4" fill="none" stroke="#fff" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" /></svg></span>}
            </h1>
            <Actions />
          </div>
          <Stats cls="desk" />
          <div className="ig-bio">
            <b>{p.full_name}</b>
            {p.title && <span className={`ut ${p.title} sm`}>{t(`sh.i.${p.title}`)}</span>}
            {p.bio && <p>{p.bio}</p>}
            <p className="ig-meta">{d.name} · {t("pf2.joined", { d: joined })}{p.follows_me && !p.is_me ? ` · ${t("pf2.followsYou")}` : ""}</p>
          </div>
        </div>
      </header>
      <Stats cls="mob" />

      <div className="ig-hl">
        <Link to="/explore/leaderboard" className="ig-hl-i"><span className="ig-hl-c"><LeagueBadge n={p.division} size={44} /></span><small>{d.name}</small></Link>
        <div className="ig-hl-i"><span className="ig-hl-c k-streak"><Icon k="flame" size={22} w={1.8} /><b>{p.streak_days}</b></span><small>{t("pf2.streak")}</small></div>
        <div className="ig-hl-i"><span className="ig-hl-c k-xp"><Icon k="bolt" size={22} w={1.8} /><b>{fmtNum(p.xp, locale)}</b></span><small>XP</small></div>
        <div className="ig-hl-i"><span className="ig-hl-c k-les"><Icon k="book" size={22} w={1.8} /><b>{p.lessons}</b></span><small>{t("pf2.lessons")}</small></div>
        {SECTIONS.map((s) => (
          <div key={s} className="ig-hl-i"><span className={`ig-hl-c band t-${s}`}><em>{t(`sp.${s}`)[0]}</em><b>{p.bands?.[s] != null ? Number(p.bands[s]).toFixed(1) : "–"}</b></span><small>{t(`sp.${s}`)}</small></div>
        ))}
      </div>

      <nav className="ig-tabs" role="tablist">
        <button type="button" role="tab" aria-selected={tab === "results"} className={tab === "results" ? "on" : ""} onClick={() => setTab("results")}>
          <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2"><rect x="3" y="3" width="18" height="18" rx="1.5" /><path d="M9 3v18M15 3v18M3 9h18M3 15h18" /></svg><span>{t("pf2.results")}</span>
        </button>
        <button type="button" role="tab" aria-selected={tab === "ach"} className={tab === "ach" ? "on" : ""} onClick={() => setTab("ach")}>
          <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2" strokeLinejoin="round"><circle cx="12" cy="9" r="6" /><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7" /></svg><span>{t("pf2.badges")} · {got}/{ach.length}</span>
        </button>
      </nav>

      {tab === "results" ? (
        results.length ? (
          <div className="ig-grid" key="r">
            {results.map((r, i) => {
              const at = new Date(r.at);
              return (
                <Link key={r.exam_id} to={`/practice/${r.exam_id}`} className={`ig-post t-${r.section || "all"}`} style={{ "--i": i }}>
                  <span className="ig-post-sec">{r.section ? t(`sp.${r.section}`) : "Mock"}</span>
                  <b className="ig-post-band">{r.band != null ? (Number(r.band) % 1 ? Number(r.band).toFixed(1) : Number(r.band)) : "✓"}</b>
                  <span className="ig-post-ttl">{r.title || `#${r.number}`}</span>
                  <span className="ig-post-hov"><span><Icon k="star" size={16} w={2} />{r.band ?? "—"}</span><span>{uz ? `${at.getDate()} ${UZ_M[at.getMonth()]}` : at.toLocaleDateString(locale, { day: "numeric", month: "short" })}</span></span>
                </Link>
              );
            })}
          </div>
        ) : (
          <div className="ig-empty">
            <span className="ig-empty-ico"><svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" strokeWidth="1.4"><rect x="3" y="3" width="18" height="18" rx="2" /><path d="M9 3v18M15 3v18M3 9h18M3 15h18" /></svg></span>
            <h3>{p.is_me ? t("pf2.noResultsMe") : t("pf2.noResults")}</h3>
            {p.is_me && <Link to="/practice" className="ig-link">{t("pf2.startTest")}</Link>}
          </div>
        )
      ) : (
        <div className="ig-grid ach" key="a">
          {ach.map(([k, v, g, metal, glyph], i) => {
            const ok = (v || 0) >= g;
            return (
              <div key={k} className={`ig-ach${ok ? " ok" : ""}`} style={{ "--i": i }}>
                <span className="ig-ach-obj"><Token metal={metal} glyph={glyph} size={84} /></span>
                <b>{t(`bd.${k}`)}</b>
                <small>{t(`bd.${k}.text`)}</small>
                {!ok && <span className="ig-ach-bar"><i style={{ width: `${Math.min(100, ((v || 0) / g) * 100)}%` }} /><em>{fmtNum(Math.min(v || 0, g), locale)}/{fmtNum(g, locale)}</em></span>}
              </div>
            );
          })}
        </div>
      )}

      {p.is_me && <div className="ig-ws"><WorkspaceSwitch /></div>}

      {edit && <EditProfile p={p} onClose={() => setEdit(false)} onSaved={async (np) => {
        setEdit(false); await refreshProfile();
        if (np.username !== username) nav(`/u/${np.username}`, { replace: true }); else setP(np);
      }} />}
      {list && <FollowList username={p.username} kind={list} onClose={() => { setList(null); load(); }} />}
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
      if (!blob) throw new Error("no_blob");
      const ext = blob.type === "image/webp" ? "webp" : blob.type === "image/png" ? "png" : "jpg";
      const path = `${session.user.id}/${Date.now()}.${ext}`;
      const { error } = await supabase.storage.from("avatars").upload(path, blob, { contentType: blob.type || "image/jpeg", upsert: false });
      if (error) throw error;
      setAvatar(supabase.storage.from("avatars").getPublicUrl(path).data.publicUrl);
    } catch (ex) { console.error("avatar upload", ex); setErr(t("pf2.e.upload")); }
    setBusy(false);
  };

  const save = async (e) => {
    e.preventDefault();
    setBusy(true); setErr(null);
    const { data, error } = await supabase.rpc("update_profile", { p_full_name: name, p_username: user, p_bio: bio, p_avatar_url: avatar || null });
    setBusy(false);
    if (error) {
      console.error("update_profile", error);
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
