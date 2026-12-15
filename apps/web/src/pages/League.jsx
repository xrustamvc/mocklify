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

  return (
    <div className="lg">
      <div className="lg-strip" aria-label={t("lg.divisions")}>
        {DIVISIONS.map((x) => (
          <div key={x.n} className={`lg-step ${x.n === s.division ? "on" : ""} ${x.n > s.division ? "locked" : ""}`}>
            <LeagueBadge n={x.n} size={x.n === s.division ? 64 : 40} locked={x.n > s.division} title={x.name} />
          </div>
        ))}
      </div>

      <header className="lg-head">
        <h1>{t("lg.title", { name: d.name })}</h1>
        <p>{s.division < 7 ? t("lg.sub", { up: UP }) : t("lg.subTop")}</p>
        <span className="lg-time">⏳ {t("lg.left", { d: left.d, h: left.h, m: left.m })}</span>
      </header>

      {!s.joined ? (
        <div className="lg-join">
          <LeagueBadge n={s.division} size={72} />
          <h2>{t("lg.joinTitle")}</h2>
          <p>{t("lg.joinText")}</p>
          <div className="lg-join-btns">
            <Link className="pp-btn primary" to="/daily">Daily English</Link>
            <Link className="pp-btn" to="/practice">Section Practice</Link>
          </div>
        </div>
      ) : (
        <ol className="lg-list">
          {s.members.map((m, i) => {
            const z = zone(i);
            return (
              <li key={m.id} className={`lg-row ${z} ${m.is_me ? "me" : ""}`}>
                {s.division < 7 && i === UP && <div className="lg-line up">▲ {t("lg.upZone")}</div>}
                {z === "down" && i === n - DOWN && <div className="lg-line down">▼ {t("lg.downZone")}</div>}
                <span className={`lg-rank r${i + 1}`}>{i + 1}</span>
                <Link to={`/u/${m.username}`} className="lg-user">
                  <Avatar user={m} size={44} />
                  <span className="lg-names"><b>{m.full_name || m.username}</b><small>@{m.username}{m.streak_days > 0 ? ` · 🔥 ${m.streak_days}` : ""}</small></span>
                </Link>
                <span className="lg-xp">{m.xp} XP</span>
              </li>
            );
          })}
        </ol>
      )}

      <section className="lg-rules">
        <h2>{t("lg.how")}</h2>
        <ul>
          <li>{t("lg.r1")}</li>
          <li>{t("lg.r2", { up: UP })}</li>
          <li>{t("lg.r3", { down: DOWN })}</li>
          <li>{t("lg.r4")}</li>
        </ul>
      </section>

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
