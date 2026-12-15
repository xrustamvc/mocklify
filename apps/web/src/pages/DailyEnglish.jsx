import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Examiner from "../components/Examiner";
import UnitIcon from "../components/UnitIcon";

// Duolingo uslubidagi yo'l: pastdan tepaga, darslar bitta yo'l bilan ulangan.
// Har bo'lim tepasida yopishqoq sarlavha, hali ochilmagan bo'limlar tuman ichida.
const COLORS = ["#58A700", "#1CB0F6", "#CE82FF", "#FF9600", "#FF4B4B", "#2B70C9", "#00B894", "#E5A800"];
const OFFSETS = [0, 52, 80, 52, 0, -52, -80, -52];
const STEP = 124;       // ikki dars orasidagi masofa
const PAD = 70;         // yo'lning past/tepa chetidan birinchi/oxirgi darsgacha
const ROAD_W = 400;     // yo'l chiziladigan SVG kengligi (markaz = 200)

// Nuqtalar orqali silliq egri yo'l: har bo'g'in vertikal boshqaruv nuqtalari bilan
function roadPath(pts) {
  let d = `M${pts[0][0]},${pts[0][1]}`;
  for (let i = 1; i < pts.length; i++) {
    const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], m = (y0 - y1) / 2;
    d += ` C${x0},${y0 - m} ${x1},${y1 + m} ${x1},${y1}`;
  }
  return d;
}

export default function DailyEnglish() {
  const { t } = useI18n();
  const { session } = useAuth();
  const [units, setUnits] = useState(null);
  const [done, setDone] = useState(new Set());
  const [error, setError] = useState(null);
  const cur = useRef(null);

  useEffect(() => {
    (async () => {
      const { data: track, error: e1 } = await supabase.from("tracks").select("id").eq("slug", "english").single();
      if (e1) return setError(e1.message);
      const [{ data: lv, error: e2 }, { data: prog }] = await Promise.all([
        supabase.from("levels").select("id, code, title, sort_order, units(id, title, sort_order, lessons(id, title, topic, sort_order, xp_reward, is_published))")
          .eq("track_id", track.id).order("sort_order"),
        supabase.from("lesson_progress").select("lesson_id, completed_at").eq("user_id", session.user.id),
      ]);
      if (e2) return setError(e2.message);
      const by = (a, b) => a.sort_order - b.sort_order;
      const list = [];
      (lv || []).forEach((l) => [...l.units].sort(by).forEach((u) => {
        const lessons = [...u.lessons].filter((x) => x.is_published !== false).sort(by);
        if (lessons.length) list.push({ ...u, level: l.code, lessons });
      }));
      setUnits(list);
      setDone(new Set((prog || []).filter((p) => p.completed_at).map((p) => p.lesson_id)));
    })();
  }, [session.user.id]);

  useEffect(() => {
    if (units && cur.current) cur.current.scrollIntoView({ block: "center", behavior: "instant" });
  }, [units]);

  if (error) return <div className="alert error">{error}</div>;
  if (!units) return <div className="loader" />;

  const flat = units.flatMap((u) => u.lessons.map((l) => l.id));
  const firstOpen = flat.find((x) => !done.has(x));
  const doneCount = flat.filter((x) => done.has(x)).length;

  return (
    <div className="daily de">
      <div className="de-top">
        <div>
          <h1>Daily English</h1>
          <p>{t("de.sub")}</p>
        </div>
        <div className="de-progress">
          <b>{doneCount}</b><span>/{flat.length}</span>
          <small>{t("de.lessons")}</small>
        </div>
      </div>

      {units.length === 0 && <div className="card">{t("de.empty")}</div>}

      <p className="de-more">{t("de.more")}</p>
      <div className="de-units">
        {units.map((u, ui) => {
          const color = COLORS[ui % COLORS.length];
          const uDone = u.lessons.filter((l) => done.has(l.id)).length;
          const fog = uDone === 0 && !u.lessons.some((l) => l.id === firstOpen);
          const n = u.lessons.length;
          const H = PAD * 2 + (n - 1) * STEP;
          const pts = u.lessons.map((_, i) => [ROAD_W / 2 + OFFSETS[(i + ui * 2) % OFFSETS.length], H - PAD - i * STEP]);
          // yo'l bo'limning pastki chetidan boshlanib tepasigacha boradi, shunda bo'limlar bir-biriga ulanadi
          const road = [[ROAD_W / 2, H], ...pts, [ROAD_W / 2, 0]];
          const reached = u.lessons.reduce((k, l, i) => (done.has(l.id) || l.id === firstOpen ? i + 2 : k), 0);
          return (
            <section key={u.id} className={`de-unit${fog ? " fog" : ""}`} style={{ "--uc": color }}>
              <header className="de-banner">
                <div className="de-banner-text">
                  <small>{u.level} · {t("de.unit", { n: ui + 1 })}</small>
                  <h2>{u.title}</h2>
                  <p>{u.lessons[0]?.topic}</p>
                </div>
                {fog
                  ? <span className="de-count lock" aria-label={t("de.locked")}><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><rect x="5" y="11" width="14" height="10" rx="2.5" /><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" strokeWidth="2.4" /></svg></span>
                  : <span className="de-count">{uDone}/{n}</span>}
                <UnitIcon index={ui} className="de-banner-ico" />
              </header>

              <div className="de-path" style={{ height: H }}>
                <svg className="de-road" width={ROAD_W} height={H} viewBox={`0 0 ${ROAD_W} ${H}`} aria-hidden="true">
                  <path className="de-road-bed" d={roadPath(road)} />
                  {reached > 0 && <path className="de-road-done" d={roadPath(road.slice(0, reached))} />}
                  <path className="de-road-dash" d={roadPath(road)} />
                </svg>

                {u.lessons.map((l, i) => {
                  const state = done.has(l.id) ? "done" : l.id === firstOpen ? "open" : "locked";
                  const [x, y] = pts[i];
                  const node = (
                    <span className={`de-node ${state}`}>
                      {state === "done"
                        ? <svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" strokeWidth="3.2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7" /></svg>
                        : state === "locked"
                          ? <svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor"><rect x="5" y="11" width="14" height="10" rx="2.5" /><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" strokeWidth="2.4" /></svg>
                          : <svg viewBox="0 0 24 24" width="32" height="32" fill="currentColor"><path d="M12 2.8l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 16.8l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z" /></svg>}
                    </span>
                  );
                  return (
                    <div key={l.id} className="de-step" style={{ left: `calc(50% + ${x - ROAD_W / 2}px)`, top: y }} ref={state === "open" ? cur : null}>
                      {state === "open" && <span className="de-start">{t("de.start")}</span>}
                      {state === "locked"
                        ? <span className="de-node-wrap" title={t("de.locked")}>{node}</span>
                        : <Link to={`/daily/lesson/${l.id}`} className="de-node-wrap" aria-label={`${l.title}: ${state === "done" ? t("de.again") : t("de.start")}`}>{node}</Link>}
                      <span className={`de-label ${state}`}>{l.title}</span>
                      {!fog && i === 1 && (
                        <span className={`de-mascot ${x >= ROAD_W / 2 ? "left" : "right"}`} aria-hidden="true"><Examiner state="idle" size={84} /></span>
                      )}
                    </div>
                  );
                })}

                {fog && (
                  <div className="de-fog">
                    <span className="de-fog-note">
                      <svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2.5" /><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" strokeWidth="2.4" /></svg>
                      {t("de.unlock", { n: ui })}
                    </span>
                  </div>
                )}
              </div>
            </section>
          );
        })}
      </div>
    </div>
  );
}
