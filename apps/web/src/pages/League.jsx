import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useI18n } from "../lib/i18n";
import Avatar from "../components/Avatar";
import LeagueBadge, { DIVISIONS, division } from "../components/LeagueBadge";

// Haftalik liga: 7 divizion. Eng yaxshi 7 kishi yuqoriga ko'tariladi, oxirgi 5 kishi pastga tushadi.
const UP = 7, DOWN = 5;

function useCountdown(end) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 30000); return () => clearInterval(id); }, []);
  const ms = Math.max(0, new Date(end).getTime() - now);
  return { d: Math.floor(ms / 864e5), h: Math.floor((ms % 864e5) / 36e5), m: Math.floor((ms % 36e5) / 6e4) };
}

export default function League() {
  const { t } = useI18n();
  const [s, setS] = useState(null);
  const [err, setErr] = useState(null);
  const [result, setResult] = useState(null);
  const [how, setHow] = useState(false);
  useEffect(() => {
    if (!how) return;
    const k = (e) => e.key === "Escape" && setHow(false);
    window.addEventListener("keydown", k);
    return () => window.removeEventListener("keydown", k);
  }, [how]);

  useEffect(() => {
    supabase.rpc("league_status").then(({ data, error }) => {
      if (error) return setErr(error.message);
      setS(data);
      if (data.last_result) setResult(data.last_result);
    });
  }, []);
  const left = useCountdown(s?.ends_at || Date.now());

  if (err) return <div className="alert error">{err}</div>;
  if (!s) return <div className="loader" />;
  const d = division(s.division);
  const n = s.members.length;
  const zone = (i) => (s.division < 7 && i < UP ? "up" : s.division > 1 && n >= 10 && i >= n - DOWN ? "down" : "");

  const meI = s.members.findIndex((m) => m.is_me);
  const me = meI >= 0 ? s.members[meI] : null;
  const promoteXp = me && s.division < 7 && meI >= UP && s.members[UP - 1] ? s.members[UP - 1].xp - me.xp + 1 : 0;
  const safeXp = me && z0(meI) === "down" && s.members[n - DOWN - 1] ? s.members[n - DOWN - 1].xp - me.xp + 1 : 0;
  function z0(i) { return zone(i); }

  return (
    <div className="lg lgx">
      <header className="lgx-head" style={{ "--c1": d.c1, "--c2": d.c2 }}>
        <span className="lgx-glow" aria-hidden="true" />
        <div className="lgx-badge"><LeagueBadge n={s.division} size={112} /></div>
        <div className="lgx-title">
          <small>{t("lg.weekly")}</small>
          <h1>
            {t("lg.title", { name: d.name })}
            <button type="button" className="lgx-info" onClick={() => setHow(true)} aria-label={t("lg.how")} title={t("lg.how")}>
              <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><circle cx="12" cy="12" r="9.5" /><path d="M12 11v6M12 7.5v.01" /></svg>
            </button>
          </h1>
          <p>{s.division < 7 ? t("lg.sub", { up: UP }) : t("lg.subTop")}</p>
        </div>
        <div className="lgx-time">
          <small>{t("lg.endsIn")}</small>
          <div className="lgx-clock">
            <span><b>{left.d}</b><i>{t("lg.dd")}</i></span>
            <span><b>{String(left.h).padStart(2, "0")}</b><i>{t("lg.hh")}</i></span>
            <span><b>{String(left.m).padStart(2, "0")}</b><i>{t("lg.mm")}</i></span>
          </div>
        </div>
      </header>

      <nav className="lgx-track" aria-label={t("lg.divisions")}>
        {DIVISIONS.map((x, i) => (
          <div key={x.n} className={`lgx-tier${x.n === s.division ? " on" : ""}${x.n < s.division ? " past" : ""}${x.n > s.division ? " locked" : ""}`} style={{ "--i": i, "--c1": x.c1, "--c2": x.c2 }}>
            <LeagueBadge n={x.n} size={x.n === s.division ? 68 : 52} locked={x.n > s.division} title={x.name} />
            <small>{x.name}</small>
          </div>
        ))}
      </nav>

      {!s.joined ? (
        <div className="lgx-card lg-join">
          <LeagueBadge n={s.division} size={72} />
          <h2>{t("lg.joinTitle")}</h2>
          <p>{t("lg.joinText")}</p>
          <div className="lg-join-btns">
            <Link className="pd-btn" to="/daily">Daily English</Link>
            <Link className="pd-btn ghost" to="/practice">Section Practice</Link>
          </div>
        </div>
      ) : (
        <div className="lgx-grid">
          <section className="lgx-card lgx-table">
            <div className="lgx-th"><span>#</span><span>{t("lg.player")}</span><span>XP</span></div>
            <ol>
              {s.members.map((m, i) => {
                const z = zone(i);
                return (
                  <li key={m.id} className={`lgx-row ${z} ${m.is_me ? "me" : ""}`} style={{ "--i": i }}>
                    {s.division < 7 && i === UP && <div className="lgx-sep up"><span>{t("lg.upZone")}</span></div>}
                    {z === "down" && i === n - DOWN && <div className="lgx-sep down"><span>{t("lg.downZone")}</span></div>}
                    <span className={`lgx-rank r${i + 1}`}>{i + 1}</span>
                    <Link to={`/u/${m.username}`} className="lgx-user">
                      <Avatar user={m} size={38} />
                      <span className="lgx-names"><b>{m.full_name || m.username}</b><small>@{m.username}</small></span>
                    </Link>
                    {m.streak_days > 0 && <span className="lgx-streak" title={t("stat.streak")}><svg viewBox="0 0 24 24" width="13" height="13" fill="currentColor"><path d="M12 2c1 3.5-1.5 5-1.5 7.5 0 1.4 1 2.5 2.2 2.5 1.6 0 2.3-1.5 2-3.4C17.5 10.5 19 13 19 15.5A7 7 0 0 1 5 15.5C5 10 10.5 8 12 2z" /></svg>{m.streak_days}</span>}
                    <span className="lgx-xp">{m.xp}</span>
                  </li>
                );
              })}
            </ol>
          </section>

          <aside className="lgx-side">
            {me && (
              <section className="lgx-card lgx-me">
                <small>{t("lg.yourPlace")}</small>
                <div className="lgx-me-row">
                  <b>{meI + 1}<em>/{n}</em></b>
                  <span className={`lgx-chip ${zone(meI) || "stay"}`}>{zone(meI) === "up" ? t("lg.st.up") : zone(meI) === "down" ? t("lg.st.down") : t("lg.st.stay")}</span>
                </div>
                <div className="lgx-me-xp"><span>{me.xp} XP</span><span>{t("lg.thisWeek")}</span></div>
                {promoteXp > 0 && <p className="lgx-hint">{t("lg.needUp", { n: promoteXp })}</p>}
                {safeXp > 0 && <p className="lgx-hint warn">{t("lg.needSafe", { n: safeXp })}</p>}
                <div className="lgx-me-btns">
                  <Link className="pd-btn" to="/daily">Daily English</Link>
                  <Link className="pd-btn ghost" to="/practice">{t("lg.practice")}</Link>
                </div>
              </section>
            )}
          </aside>
        </div>
      )}

      {how && (
        <div className="lgx-modal-bg" onClick={() => setHow(false)}>
          <div className="lgx-modal" role="dialog" aria-modal="true" aria-label={t("lg.how")} onClick={(e) => e.stopPropagation()}>
            <div className="lgx-modal-h">
              <h2>{t("lg.how")}</h2>
              <button type="button" className="lgx-x" onClick={() => setHow(false)} aria-label={t("de.close")}>
                <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><path d="M6 6l12 12M18 6L6 18" /></svg>
              </button>
            </div>
            <ul className="lgx-how">
              <li><span className="n">1</span><p>{t("lg.r1")}</p></li>
              <li><span className="n u">▲</span><p>{t("lg.r2", { up: UP })}</p></li>
              <li><span className="n d">▼</span><p>{t("lg.r3", { down: DOWN })}</p></li>
              <li><span className="n">7</span><p>{t("lg.r4")}</p></li>
            </ul>
            <div className="lgx-how-tiers">
              {DIVISIONS.map((x) => <span key={x.n} title={x.name}><LeagueBadge n={x.n} size={34} /><small>{x.name}</small></span>)}
            </div>
            <button type="button" className="pd-btn lgx-ok" onClick={() => setHow(false)}>{t("lg.gotIt")}</button>
          </div>
        </div>
      )}

      {result && (
        <div className="pp-modal-bg" onClick={() => { setResult(null); supabase.rpc("league_seen"); }}>
          <div className="pp-modal lg-result" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <LeagueBadge n={s.division} size={96} />
            <h2>{t(`lg.res.${result.outcome}`, { name: d.name })}</h2>
            <p>{t("lg.resText", { rank: result.rank, xp: result.xp })}</p>
            <button className="pp-btn primary wide" onClick={() => { setResult(null); supabase.rpc("league_seen"); }}>{t("ls.continue")}</button>
          </div>
        </div>
      )}
    </div>
  );
}
