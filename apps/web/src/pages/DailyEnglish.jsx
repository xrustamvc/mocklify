import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { Icons } from "../components/Icons";

// Duolingo uslubidagi yo'l: daraja → bo'lim → darslar zanjiri
export default function DailyEnglish() {
  const { session, profile } = useAuth();
  const [levels, setLevels] = useState(null);
  const [done, setDone] = useState(new Set());
  const [error, setError] = useState(null);

  useEffect(() => {
    (async () => {
      const { data: track, error: e1 } = await supabase.from("tracks").select("id").eq("slug", "english").single();
      if (e1) return setError(e1.message);
      const [{ data: lv, error: e2 }, { data: prog }] = await Promise.all([
        supabase.from("levels")
          .select("id, code, title, sort_order, units(id, title, sort_order, lessons(id, title, sort_order, xp_reward))")
          .eq("track_id", track.id)
          .order("sort_order"),
        supabase.from("lesson_progress").select("lesson_id, completed_at").eq("user_id", session.user.id),
      ]);
      if (e2) return setError(e2.message);
      setLevels(lv);
      setDone(new Set((prog || []).filter((p) => p.completed_at).map((p) => p.lesson_id)));
    })();
  }, [session.user.id]);

  if (error) return <div className="notice error">Xatolik: {error}</div>;
  if (!levels) return <div className="loader" />;

  // Hamma darslarni tartib bilan tekis ro'yxatga yig'amiz: keyingi dars oldingisi tugagach ochiladi
  const bySort = (a, b) => a.sort_order - b.sort_order;
  const flat = [];
  levels.forEach((l) => [...l.units].sort(bySort).forEach((u) =>
    [...u.lessons].sort(bySort).forEach((ls) => flat.push(ls.id))));
  const firstOpen = flat.find((id) => !done.has(id));

  const sections = levels.filter((l) => l.units.some((u) => u.lessons.length));

  return (
    <div className="daily">
      <div className="goal-card">
        <div>
          <h2>Kunlik maqsad</h2>
          <p className="muted">Har kuni kamida bitta dars — streak uzilmasin 🔥</p>
        </div>
        <div className="streak-big"><Icons.flame /> {profile?.streak_days ?? 0} kun</div>
      </div>

      {sections.length === 0 && <div className="empty">Darslar tez orada qo'shiladi.</div>}

      {sections.map((level) => (
        <section key={level.id}>
          {[...level.units].sort(bySort).filter((u) => u.lessons.length).map((unit) => (
            <div key={unit.id} className="unit">
              <div className="unit-head">
                <small>{level.title}</small>
                <h3>{unit.title}</h3>
              </div>
              <div className="path">
                {[...unit.lessons].sort(bySort).map((ls, i) => {
                  const state = done.has(ls.id) ? "done" : ls.id === firstOpen ? "open" : "locked";
                  const offset = [0, 60, 90, 60, 0, -60, -90, -60][i % 8];
                  const node = (
                    <span className={`node ${state}`} style={{ transform: `translateX(${offset}px)` }}>
                      {state === "done" ? <Icons.check /> : state === "locked" ? <Icons.lock /> : <Icons.daily />}
                    </span>
                  );
                  return (
                    <div key={ls.id} className="path-step">
                      {state === "locked" ? node : <Link to={`/daily/lesson/${ls.id}`}>{node}</Link>}
                      <span className="node-label" style={{ transform: `translateX(${offset}px)` }}>{ls.title}</span>
                      {state === "open" && <span className="start-bubble" style={{ transform: `translateX(${offset}px)` }}>BOSHLASH</span>}
                    </div>
                  );
                })}
              </div>
            </div>
          ))}
        </section>
      ))}
    </div>
  );
}
