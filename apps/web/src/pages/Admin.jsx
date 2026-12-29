// Admin panel: platforma ko'rsatkichlari, ro'yxatdan o'tishlar, yo'nalishlar, fikrlar va yangi foydalanuvchilar.
// Ma'lumot admin_overview RPC'dan keladi; server role = 'admin' ekanini tekshiradi.
import { useCallback, useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import { supabase } from "../lib/supabase";
import { wsLabel } from "../components/AppMenu";

const STATUSES = ["new", "seen", "done"];

export default function Admin() {
  const { t, locale } = useI18n();
  const { profile } = useAuth();
  const [d, setD] = useState(null);
  const [err, setErr] = useState(false);
  const load = useCallback(async () => {
    const { data, error } = await supabase.rpc("admin_overview");
    if (error) { setErr(true); return; }
    setErr(false); setD(data);
  }, []);
  useEffect(() => { if (profile?.role === "admin") load(); }, [profile?.role, load]);

  const setStatus = async (id, status) => {
    setD((x) => ({ ...x, feedback: x.feedback.map((f) => (f.id === id ? { ...f, status } : f)) }));
    await supabase.rpc("admin_feedback_status", { p_id: id, p_status: status });
  };

  if (profile?.role !== "admin" || err) return (
    <div className="hd"><header className="set-hero"><h1>{t("ad.title")}</h1><p>{t("ad.denied")}</p></header></div>
  );
  if (!d) return <div className="loader" />;

  const UZM = ["yan", "fev", "mar", "apr", "may", "iyn", "iyl", "avg", "sen", "okt", "noy", "dek"];
  const fmt = (s) => { const d = new Date(s); return String(locale).startsWith("uz") ? `${d.getDate()}-${UZM[d.getMonth()]}` : d.toLocaleDateString(locale, { day: "numeric", month: "short" }); };
  const max = Math.max(1, ...d.signups.map((s) => s.n));
  const wsRows = Object.entries(d.workspaces || {}).sort((a, b) => b[1] - a[1]);
  const wsMax = Math.max(1, ...wsRows.map((r) => r[1]));
  const stats = [["users", d.users], ["new7", d.new_7d], ["today", d.active_today], ["onb", d.onboarded], ["mocks7", d.mocks_7d], ["fbnew", d.feedback_new]];

  return (
    <div className="ad">
      <header className="set-hero ad-hero">
        <div><h1>{t("ad.title")}</h1><p>{t("ad.sub")}</p></div>
        <button type="button" className="set-btn" onClick={load}>{t("ad.refresh")}</button>
      </header>

      <div className="ad-stats">
        {stats.map(([k, v]) => <div key={k} className="ad-stat"><b>{v ?? 0}</b><span>{t(`ad.${k}`)}</span></div>)}
      </div>

      <div className="ad-grid">
        <section className="set-sec">
          <h2>{t("ad.signups")}</h2>
          <div className="set-card ad-chart" role="img" aria-label={t("ad.signups")}>
            {d.signups.map((s) => (
              <div key={s.d} className="ad-bar" title={`${fmt(s.d)}: ${s.n}`}>
                <span>{s.n}</span><i style={{ height: `${(s.n / max) * 88}%` }} /><small>{fmt(s.d)}</small>
              </div>
            ))}
          </div>
        </section>
        <section className="set-sec">
          <h2>{t("ad.ws")}</h2>
          <div className="set-card ad-ws">
            {wsRows.map(([ws, n]) => (
              <div key={ws} className="ad-wsrow"><span>{wsLabel(ws)}</span><i><b style={{ width: `${(n / wsMax) * 100}%` }} /></i><em>{n}</em></div>
            ))}
          </div>
        </section>
      </div>

      <section className="set-sec">
        <h2>{t("ad.fb")}</h2>
        <div className="set-card ad-fb">
          {!d.feedback.length && <p className="ad-empty">{t("ad.empty")}</p>}
          {d.feedback.map((f) => (
            <article key={f.id} className={`ad-fbi s-${f.status}`}>
              <div className="ad-fbh">
                <span className={`ad-kind k-${f.kind}`}>{t(`fb.k.${f.kind}`)}</span>
                <span className="ad-who">{f.username ? <Link to={`/u/${f.username}`}>{f.full_name || `@${f.username}`}</Link> : (f.full_name || "—")}</span>
                <time>{fmt(f.created_at)}</time>
              </div>
              <p>{f.message}</p>
              <div className="ad-fbf">
                {f.page && <code>{f.page}</code>}
                <div className="set-seg sm" role="radiogroup">
                  {STATUSES.map((s) => <button key={s} type="button" role="radio" aria-checked={f.status === s} className={f.status === s ? "on" : ""} onClick={() => setStatus(f.id, s)}>{t(`ad.st.${s}`)}</button>)}
                </div>
              </div>
            </article>
          ))}
        </div>
      </section>

      <section className="set-sec">
        <h2>{t("ad.recent")}</h2>
        <div className="set-card ad-users">
          {d.recent.map((u) => (
            <div key={u.id} className="ad-user">
              <span className="ad-un">{u.username ? <Link to={`/u/${u.username}`}>{u.full_name || `@${u.username}`}</Link> : (u.full_name || "—")}</span>
              <span className="ad-uw">{wsLabel(u.workspace)}</span>
              <span className="ad-ux">{u.xp} XP</span>
              <time>{fmt(u.created_at)}</time>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
