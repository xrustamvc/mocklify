import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Examiner from "../components/Examiner";
import UnitIcon from "../components/UnitIcon";
import { useCountUp } from "../components/MockCards";
import { NativePicker, langInfo, saveNativeLang, useGlossary, useNativeLang } from "../lib/glossary";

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

// Chap panel: suhbat animatsiyasi, bo'limlar bo'yicha progress, bugungi dars
// Chap panel: "orbita" — markazda bugungi dars, atrofida bo'lim progress halqasi va 4 ko'nikma aylanadi
const SKILLS = [
  { k: "listen", d: "M4 14v-2a8 8 0 0 1 16 0v2M4 14a2 2 0 0 1 2-2h1v7H6a2 2 0 0 1-2-2zm16 0a2 2 0 0 0-2-2h-1v7h1a2 2 0 0 0 2-2z" },
  { k: "read", d: "M3 5.5A1.5 1.5 0 0 1 4.5 4H10a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H3zM21 5.5A1.5 1.5 0 0 0 19.5 4H14a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h7z" },
  { k: "write", d: "M4 20h4L19 9l-4-4L4 16zM14 6l4 4" },
  { k: "speak", d: "M9 3h6v10a3 3 0 0 1-6 0zM5 11a7 7 0 0 0 14 0M12 18v3" },
];
function DeSide({ t, native, onLang, units, done, firstOpen, doneCount, total, onGo, unitTitle, lessonTitle }) {
  const shown = Math.round(useCountUp(doneCount));
  let next = null;
  units.forEach((u, ui) => u.lessons.forEach((l, li) => { if (l.id === firstOpen) next = { u, ui, l, li }; }));
  const cu = next ? next.u : units[units.length - 1];
  const cuDone = cu ? cu.lessons.filter((l) => done.has(l.id)).length : 0;
  const cuN = cu ? cu.lessons.length : 1;
  const pct = cuDone / cuN;
  const C = 2 * Math.PI * 118;
  const xp = units.reduce((s, u) => s + u.lessons.filter((l) => done.has(l.id)).reduce((a, l) => a + (l.xp_reward || 0), 0), 0);
  return (
    <aside className="de-side">
      <div className="dx">
        <div className="dx-top">
          <div>
            <small>Daily English</small>
            <h1>{t("de.today")}</h1>
          </div>
          <button type="button" className="dx-lang" onClick={onLang} title={t("de.nativeTitle")}>
            <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9" /><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18" /></svg>
            <span dir="auto">{native ? langInfo(native).name : "—"}</span>
          </button>
        </div>

        <div className="dx-orbit" style={{ "--uc": COLORS[(next ? next.ui : 0) % COLORS.length] }}>
          <span className="dx-stars" aria-hidden="true">{Array.from({ length: 14 }, (_, i) => <i key={i} style={{ "--i": i }} />)}</span>
          <svg className="dx-ring" viewBox="0 0 280 280" aria-hidden="true">
            <circle cx="140" cy="140" r="132" className="dx-dash" />
            <circle cx="140" cy="140" r="118" className="dx-track" />
            <circle cx="140" cy="140" r="118" className="dx-arc" style={{ strokeDasharray: C, "--off": C * (1 - pct), "--c": C }} />
          </svg>
          <div className="dx-sats" aria-hidden="true">
            {SKILLS.map((s, i) => (
              <span key={s.k} className="dx-sat" style={{ "--a": `${i * 90}deg`, "--i": i }}>
                <span className="dx-sat-in"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round"><path d={s.d} /></svg></span>
              </span>
            ))}
          </div>
          <div className="dx-core">
            <small>{next ? `${next.u.level} · ${t("de.unit", { n: next.ui + 1 })}` : "✓"}</small>
            <b>{cuDone}<em>/{cuN}</em></b>
            <span>{t("de.inUnit")}</span>
          </div>
        </div>

        <ul className="dx-skills">
          {SKILLS.map((s, i) => <li key={s.k} style={{ "--i": i }}>{t(`de.sk.${s.k}`)}</li>)}
        </ul>

        {next && (
          <div className="dx-lesson">
            <small dir="auto">{next.u.level} · {unitTitle(next.u)}</small>
            <b dir="auto">{lessonTitle(next.l, next.li)}</b>
            <button type="button" className="dx-go" onClick={onGo}>
              <span>{t("de.continue")}</span>
              <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" /></svg>
            </button>
          </div>
        )}

        <div className="dx-stats">
          <span><b>{shown}</b><small>/ {total} {t("de.lessons")}</small></span>
          <span><b>{Math.round((doneCount / Math.max(1, total)) * 100)}%</b><small>{t("de.course")}</small></span>
          <span><b>{xp}</b><small>XP</small></span>
        </div>
      </div>
    </aside>
  );
}

// O'ng ustun: bo'limlar mundarijasi
function DeToc({ t, units, done, firstOpen, unitTitle }) {
  return (
    <nav className="dx-toc" aria-label={t("de.units")}>
      <h3>{t("de.units")}</h3>
      <ol>
        {units.map((u, ui) => {
          const d = u.lessons.filter((l) => done.has(l.id)).length;
          const cur = u.lessons.some((l) => l.id === firstOpen);
          const locked = d === 0 && !cur;
          const r = 15, C = 2 * Math.PI * r;
          return (
            <li key={u.id} className={`${cur ? "cur" : ""}${locked ? " locked" : ""}${d === u.lessons.length ? " full" : ""}`} style={{ "--uc": COLORS[ui % COLORS.length] }}>
              <a href={`#unit-${u.id}`} onClick={(e) => { e.preventDefault(); document.getElementById(`unit-${u.id}`)?.scrollIntoView({ behavior: "smooth", block: "start" }); }}>
                <svg viewBox="0 0 36 36" width="36" height="36" aria-hidden="true">
                  <circle cx="18" cy="18" r={r} className="bg" />
                  <circle cx="18" cy="18" r={r} className="fg" style={{ strokeDasharray: C, strokeDashoffset: C * (1 - d / u.lessons.length) }} />
                  <text x="18" y="22" textAnchor="middle">{ui + 1}</text>
                </svg>
                <span><small>{u.level} · {d}/{u.lessons.length}</small><b dir="auto">{unitTitle(u)}</b></span>
              </a>
            </li>
          );
        })}
      </ol>
    </nav>
  );
}

export default function DailyEnglish() {
  const { t } = useI18n();
  const { session, refreshProfile } = useAuth();
  const native = useNativeLang();
  const { dict: gl, ready: glReady } = useGlossary(native);
  const glPct = Math.min(100, Math.round((Object.keys(gl).length / 1366) * 100));
  const [picker, setPicker] = useState(false);
  const [units, setUnits] = useState(null);
  const [done, setDone] = useState(new Set());
  const [error, setError] = useState(null);
  const cur = useRef(null);

  useEffect(() => {
    (async () => {
      const { data: track, error: e1 } = await supabase.from("tracks").select("id").eq("slug", "english").single();
      if (e1) return setError(e1.message);
      const [{ data: lv, error: e2 }, { data: prog }, { data: start }] = await Promise.all([
        supabase.from("levels").select("id, code, title, sort_order, units(id, title, title_en, title_k, sort_order, lessons(id, title, title_k, topic, sort_order, xp_reward, is_published))")
          .eq("track_id", track.id).order("sort_order"),
        supabase.from("lesson_progress").select("lesson_id, completed_at").eq("user_id", session.user.id),
        supabase.rpc("daily_start_level"),
      ]);
      if (e2) return setError(e2.message);
      const by = (a, b) => a.sort_order - b.sort_order;
      const list = [];
      // Foydalanuvchi darajasidan pastdagi darajalar ko'rsatilmaydi
      const codes = (lv || []).map((l) => l.code);
      const from = Math.max(0, codes.indexOf(start || "A1"));
      (lv || []).slice(from).forEach((l) => [...l.units].sort(by).forEach((u) => {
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

  const pick = async (code) => { setPicker(false); if (await saveNativeLang(code)) refreshProfile(); };
  const pickerEl = (picker || !native) && <NativePicker current={native} onPick={pick} onClose={native ? () => setPicker(false) : null} />;

  if (error) return <div className="alert error">{error}</div>;
  if (!units) return <div className="loader" />;
  const unitTitle = (u) => gl[u.title_k] || (native === "uz" ? u.title : u.title_en);
  const lessonTitle = (l, i) => gl[l.title_k] || (native === "uz" ? l.title : t("de.lessonN", { n: i + 1 }));

  const flat = units.flatMap((u) => u.lessons.map((l) => l.id));
  const firstOpen = flat.find((x) => !done.has(x));
  const doneCount = flat.filter((x) => done.has(x)).length;

  return (
    <div className="daily de">
      <div className="de-layout">
      <DeSide t={t} native={native} onLang={() => setPicker(true)} units={units} done={done} firstOpen={firstOpen}
        doneCount={doneCount} total={flat.length} onGo={() => cur.current?.scrollIntoView({ block: "center", behavior: "smooth" })}
        unitTitle={unitTitle} lessonTitle={lessonTitle} />
      <div className="de-main">
      {units.length === 0 && <div className="card">{t("de.empty")}</div>}

      {pickerEl}
      {native && glReady && glPct < 98 && (
        <div className="de-prep" role="status">
          <b>{t("de.prepTitle", { lang: langInfo(native).name })}</b>
          <span>{t("de.prepText", { n: glPct })}</span>
          <button type="button" onClick={() => setPicker(true)}>{t("de.prepPick")}</button>
        </div>
      )}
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
            <section key={u.id} id={`unit-${u.id}`} className={`de-unit${fog ? " fog" : ""}`} style={{ "--uc": color }}>
              <header className="de-banner">
                <div className="de-banner-text">
                  <small>{u.level} · {t("de.unit", { n: ui + 1 })}</small>
                  <h2 dir="auto">{unitTitle(u)}</h2>
                  <p lang="en">{u.title_en || u.lessons[0]?.topic}</p>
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
                      {state === "open" && <span className={`de-start${x >= ROAD_W / 2 ? " to-left" : ""}`}>{t("de.start")}</span>}
                      {state === "locked"
                        ? <span className="de-node-wrap" title={t("de.locked")}>{node}</span>
                        : <Link to={`/daily/lesson/${l.id}`} className="de-node-wrap" aria-label={`${lessonTitle(l, i)}: ${state === "done" ? t("de.again") : t("de.start")}`}>{node}</Link>}
                      <span className={`de-label ${state}`} dir="auto">{lessonTitle(l, i)}</span>
                      {!fog && i === 1 && (
                        <span className={`de-mascot ${(x >= ROAD_W / 2) !== (state === "open") ? "left" : "right"}`} aria-hidden="true"><Examiner state="idle" size={84} /></span>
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
      <DeToc t={t} units={units} done={done} firstOpen={firstOpen} unitTitle={unitTitle} />
      </div>
    </div>
  );
}
