import { loadIndex, loadProgress, flatTopics, passed } from "./Topics";
import { useEffect, useMemo, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import { Icons } from "../components/Icons";
import Highlights from "../components/Highlights";
import { useCountUp } from "../components/MockCards";
import { useWorkspace } from "../lib/workspace";

// O'zbekcha sana nomlari (brauzer uz tilini to'liq bilmaydi)
const UZ_MS = ["Yan", "Fev", "Mar", "Apr", "May", "Iyn", "Iyl", "Avg", "Sen", "Okt", "Noy", "Dek"];
const UZ_WD = ["Y", "D", "S", "Ch", "P", "J", "Sh"];
const isUz = (locale) => String(locale || "").startsWith("uz");
const SECTIONS = ["listening", "reading", "writing", "speaking"];
const WEEK_GOAL = 5;
const num = (v) => (v == null || v === "" || !Number.isFinite(Number(v)) ? null : Number(v));
const avg = (a) => (a.length ? a.reduce((s, x) => s + x, 0) / a.length : null);

// Har bo'limdan bittadan test: eng zaif bo'lim birinchi, daraja foydalanuvchining hozirgi bandiga yaqin
function recommend(tests, today, placement) {
  const bands = {};
  SECTIONS.forEach((s) => { bands[s] = avg(tests.filter((x) => x.section === s && x.solved).map((x) => num(x.best_score)).filter((x) => x != null)); });
  const known = Object.values(bands).filter((b) => b != null);
  const level = known.length ? avg(known) : placement ?? 6;
  const tried = SECTIONS.filter((s) => bands[s] != null);
  const weakest = tried.length > 1 ? tried.reduce((a, b) => (bands[a] <= bands[b] ? a : b)) : null;
  const picks = SECTIONS.map((s) => {
    const pool = tests.filter((x) => x.section === s && x.has_content && (!x.solved || today.includes(x.id)));
    const doneToday = pool.find((x) => today.includes(x.id));
    const pick = doneToday || [...pool].sort((a, b) =>
      Math.abs(num(a.target_band) - (level + 0.5)) - Math.abs(num(b.target_band) - (level + 0.5)) || a.number - b.number)[0];
    if (!pick) return null;
    const reason = bands[s] == null ? "first" : s === weakest ? "weak" : "level";
    return { ...pick, reason, done: today.includes(pick.id) };
  }).filter(Boolean);
  const order = { weak: 0, first: 1, level: 2 };
  picks.sort((a, b) => order[a.reason] - order[b.reason]);
  return { picks, bands, level: known.length || placement != null ? Math.round(level * 2) / 2 : null };
}

// SAT: har bo'limdan bittadan yechilmagan (yoki bugun yechilgan) test
function recommendSat(tests, today) {
  const picks = ["rw", "math"].map((s) => {
    const pool = tests.filter((x) => x.section === s && x.has_content);
    const pick = pool.find((x) => today.includes(x.id)) || pool.find((x) => !x.solved) || pool[0];
    return pick ? { ...pick, reason: pick.solved && !today.includes(pick.id) ? "level" : "first", done: today.includes(pick.id) } : null;
  }).filter(Boolean);
  return { picks, bands: {}, level: null };
}



export default function Dashboard() {
  return useWorkspace() === "msmath" ? <MsDashboard /> : <MainDashboard />;
}

function MainDashboard() {
  const { t, lang, locale } = useI18n();
  const { session, profile } = useAuth();
  const sat = useWorkspace() === "sat";
  const [sum, setSum] = useState(null);
  const [tests, setTests] = useState(null);
  const [board, setBoard] = useState([]);
  const [lesson, setLesson] = useState(undefined);
  const [error, setError] = useState(null);

  useEffect(() => {
    (async () => {
      const [s, p, b] = await Promise.all([
        supabase.rpc("dashboard_summary"),
        supabase.rpc("practice_tests", { p_track: sat ? "sat" : "ielts" }),
        supabase.rpc("weekly_leaderboard", { p_limit: 5 }),
      ]);
      if (s.error || p.error) return setError((s.error || p.error).message);
      setSum(s.data); setTests(p.data || []); setBoard(b.data || []);
      // Keyingi Daily English darsi
      const { data: track } = await supabase.from("tracks").select("id").eq("slug", "english").single();
      if (!track) return setLesson(null);
      const [{ data: lv }, { data: prog }] = await Promise.all([
        supabase.from("levels").select("sort_order, units(sort_order, lessons(id, title, sort_order, xp_reward))").eq("track_id", track.id).order("sort_order"),
        supabase.from("lesson_progress").select("lesson_id, completed_at").eq("user_id", session.user.id),
      ]);
      const done = new Set((prog || []).filter((x) => x.completed_at).map((x) => x.lesson_id));
      const by = (a, c) => a.sort_order - c.sort_order;
      const flat = [];
      (lv || []).forEach((l) => [...l.units].sort(by).forEach((u) => [...u.lessons].sort(by).forEach((ls) => flat.push(ls))));
      setLesson(flat.find((x) => !done.has(x.id)) || null);
    })();
  }, [session.user.id, sat]);

  const rec = useMemo(() => (tests && sum ? (sat ? recommendSat(tests, sum.tests_today || []) : recommend(tests, sum.tests_today || [], num(profile.placement_band))) : null), [tests, sum, profile.placement_band, sat]);

  if (error) return <div className="alert error">{error}</div>;
  if (!sum || !rec || lesson === undefined) return <div className="loader" />;

  const planDone = (sum.daily_done_today ? 1 : 0) + rec.picks.filter((x) => x.done).length;
  const planTotal = Math.max(1, 1 + rec.picks.length);

  const bandVals = SECTIONS.map((x) => rec.bands?.[x]).filter((v) => v != null);
  const overall = bandVals.length ? Math.round(avg(bandVals) * 2) / 2 : null;
  const nextUp = !sum.daily_done_today
    ? { to: lesson ? `/daily/lesson/${lesson.id}` : "/daily" }
    : rec.picks.find((x) => !x.done) ? { to: `/practice/${rec.picks.find((x) => !x.done).id}` } : null;
  const items = [
    sat
      ? { key: "daily", done: sum.daily_done_today, to: "/daily", kind: "daily", title: t("sd.title"), meta: t("sd.meta") }
      : { key: "daily", done: sum.daily_done_today, to: lesson ? `/daily/lesson/${lesson.id}` : "/daily", kind: "daily", title: lesson ? lesson.title : t("db.dailyAll"), meta: t("db.dailyMeta") },
    ...rec.picks.map((x) => ({
      key: x.id, done: x.done, to: `/practice/${x.id}`, kind: x.section, warn: x.reason === "weak", tag: t(`db.tag.${x.reason}`),
      title: new RegExp(`\\b${x.number}$`).test(x.title) ? x.title : `${x.number}. ${x.title}`,
      meta: `${t(`sp.${x.section}`)} · ${x.duration_min} ${t("sp.min")}`,
    })),
  ];

  return (
    <div className="db bxd">
      <div className="bx-grid">
        <PlanHero t={t} locale={locale} items={items} done={planDone} total={planTotal} next={nextUp}
          sub={sat ? t("sat.plan") : rec.level ? t("db.planLevel", { band: rec.level.toFixed(1) }) : t("db.planNew")} />
        <FireTile sum={sum} />
        {!sat && <BandTile bands={rec.bands} overall={overall} target={num(profile.target_band)} />}
        <WeekTile n={sum.tests_week} />
        <MockTile sat={sat} />
        <div className="bx-shelf"><Highlights day={Math.max(1, sum.current_streak)} /></div>
        <Heatmap activity={sum.activity} best={sum.best_streak} current={sum.current_streak} />
        <PodiumTile board={board} me={session.user.id} />
      </div>
    </div>
  );
}

// ===== Yangi bosh sahifa bloklari =====
function PlanHero({ t, locale, items, done, total, next, sub }) {
  const shown = Math.round(useCountUp(done));
  const R = 54, C = 2 * Math.PI * R;
  const now = new Date();
  const UZ_D = ["Yakshanba", "Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba"];
  const UZ_M = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"];
  const uz = String(locale || "").startsWith("uz");
  const wd = uz ? UZ_D[now.getDay()] : new Intl.DateTimeFormat(locale, { weekday: "long" }).format(now);
  const date = uz ? `${now.getDate()}-${UZ_M[now.getMonth()]}` : new Intl.DateTimeFormat(locale, { day: "numeric", month: "long" }).format(now);
  return (
    <section className="bx bx-hero">
      <span className="bx-wipe" aria-hidden="true" />
      <span className="bx-word" aria-hidden="true">{wd}</span>
      <div className="bx-hero-l">
        <small className="bx-date">{wd} · {date}</small>
        <h1>{t("db.plan")}</h1>
        <p>{sub}</p>
        <ol className="bx-plan">
          {items.map((x, i) => {
            const Icon = Icons[KIND_ICON[x.kind]] || Icons.practice;
            return (
              <li key={x.key} style={{ "--i": i }}>
                <Link to={x.to} className={`bx-row${x.done ? " done" : ""}`}>
                  <span className={`bx-row-ico k-${x.kind}`}><Icon /></span>
                  <span className="bx-row-txt"><b>{x.title}</b><small>{x.meta}</small></span>
                  {x.tag && <span className={`bx-tag${x.warn ? " warn" : ""}`}>{x.tag}</span>}
                  <span className="bx-row-st">
                    {x.done
                      ? <svg viewBox="0 0 24 24" width="22" height="22"><circle cx="12" cy="12" r="11" fill="currentColor" /><path d="m7 12.5 3.2 3.2L17 9" stroke="#fff" strokeWidth="2.4" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
                      : <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>}
                  </span>
                </Link>
              </li>
            );
          })}
        </ol>
      </div>
      <div className="bx-hero-r">
        <div className="bx-ring">
          <svg viewBox="0 0 128 128" aria-hidden="true">
            <circle cx="64" cy="64" r={R} className="bg" />
            <circle cx="64" cy="64" r={R} className="fg" style={{ strokeDasharray: C, strokeDashoffset: C * (1 - shown / total) }} />
          </svg>
          <span><b>{shown}</b><em>/{total}</em></span>
        </div>
        <small className="bx-ring-cap">{done >= total ? t("db.planDone") : t("db.planLeft", { n: total - done })}</small>
        {next && <Link to={next.to} className="bx-cta">{t("db.start")}<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" /></svg></Link>}
      </div>
    </section>
  );
}

// Streak: kartaning tagidan haqiqiyga o'xshash olov ko'tariladi, streak qancha uzun bo'lsa shuncha kuchli
function FireTile({ sum }) {
  const { t, lang, locale } = useI18n();
  const n = sum.current_streak || 0;
  const shown = Math.round(useCountUp(n));
  const days = useMemo(() => {
    const set = new Set((sum.activity || []).filter((a) => a.xp > 0).map((a) => a.d));
    const now = new Date(); now.setHours(0, 0, 0, 0);
    const monday = new Date(now); monday.setDate(now.getDate() - ((now.getDay() + 6) % 7));
    const wd = isUz(locale) ? { format: (d) => UZ_WD[d.getDay()] } : new Intl.DateTimeFormat(locale, { weekday: "narrow" });
    return Array.from({ length: 7 }, (_, i) => {
      const d = new Date(monday); d.setDate(monday.getDate() + i);
      const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
      return { label: wd.format(d), on: set.has(key), today: +d === +now };
    });
  }, [sum.activity, lang]); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <section className={`bx bx-fire${n > 0 ? " lit" : ""}`}>
      {n > 0 && <TileFire power={Math.min(1, 0.35 + n / 30)} />}
      <div className="bx-fire-top">
        <small>{t("stat.streak")}</small>
        <span className="bx-fire-best">{t("db.best", { n: sum.best_streak })}</span>
      </div>
      <div className="bx-fire-num"><b>{shown}</b><small>{t("db.streakDays")}</small></div>
      <div className="bx-week">
        {days.map((d, i) => <span key={i} className={`${d.on ? "on" : ""}${d.today ? " today" : ""}`}><i /><small>{d.label}</small></span>)}
      </div>
    </section>
  );
}

function TileFire({ power = 0.6 }) {
  const ref = useRef(null);
  useEffect(() => {
    const cv = ref.current;
    if (!cv || window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) return;
    const ctx = cv.getContext("2d");
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    let W = 0, H = 0;
    const fit = () => { const r = cv.getBoundingClientRect(); W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); };
    fit();
    const P = [];
    let raf, tm = 0, vis = true;
    const io = new IntersectionObserver(([e]) => { vis = e.isIntersecting; });
    io.observe(cv);
    const col = (t) => {
      if (t < 0.15) return [255, 232, 165, 0.3];
      if (t < 0.45) return [255, 150 - (t - 0.15) * 180, 30, 0.28];
      if (t < 0.8) return [215, 55 - (t - 0.45) * 70, 15, 0.2 * (1 - (t - 0.45) * 2.4)];
      return [120, 110, 110, 0.03];
    };
    const tick = () => {
      raf = requestAnimationFrame(tick);
      if (!vis) return;
      tm += 0.016;
      ctx.clearRect(0, 0, W, H);
      const n = Math.round(10 + 34 * power);
      for (let i = 0; i < n; i++) {
        const x = Math.random() * W;
        const hot = 0.3 + 0.7 * Math.max(0, Math.sin(x * 0.035 + tm * 2.1) * Math.sin(x * 0.013 - tm * 1.2 + 1));
        if (Math.random() > hot) continue;
        const ember = Math.random() < 0.025;
        P.push({ x, y: H + 8, vx: (Math.random() - 0.5) * 0.3, vy: -(1 + Math.random() * 1.4) * (0.7 + power * 0.6), s: ember ? 1.6 : 14 + Math.random() * 14, life: 0, max: ember ? 90 : 34 + Math.random() * 30 * power, seed: Math.random() * 6.3, ember });
      }
      for (let i = P.length - 1; i >= 0; i--) {
        const p = P[i]; p.life++;
        const t = p.life / p.max;
        if (t >= 1) { P.splice(i, 1); continue; }
        p.x += p.vx + Math.sin(tm * 6 + p.x * 0.05 + p.seed * 0.3) * 0.7 * t;
        p.y += p.vy; p.vy -= 0.045;
        if (p.ember) {
          ctx.globalCompositeOperation = "lighter";
          ctx.fillStyle = `rgba(255,${200 - t * 120 | 0},80,${1 - t})`;
          ctx.beginPath(); ctx.arc(p.x, p.y, p.s, 0, 6.283); ctx.fill();
          continue;
        }
        const [r, g, b, a] = col(t);
        const rad = p.s * (t < 0.8 ? 1 - t * 0.75 : 0.5 + (t - 0.8) * 3);
        ctx.globalCompositeOperation = t < 0.8 ? "lighter" : "source-over";
        ctx.save(); ctx.translate(p.x, p.y); ctx.scale(0.62, 1.6);
        const gr = ctx.createRadialGradient(0, 0, 0, 0, 0, rad);
        gr.addColorStop(0, `rgba(${r | 0},${g | 0},${b | 0},${a})`);
        gr.addColorStop(0.55, `rgba(${r | 0},${g | 0},${b | 0},${a * 0.45})`);
        gr.addColorStop(1, `rgba(${r | 0},${g | 0},${b | 0},0)`);
        ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(0, 0, rad, 0, 6.283); ctx.fill(); ctx.restore();
      }
    };
    tick();
    window.addEventListener("resize", fit);
    return () => { cancelAnimationFrame(raf); io.disconnect(); window.removeEventListener("resize", fit); };
  }, [power]);
  return <canvas ref={ref} className="bx-firecv" aria-hidden="true" />;
}

function BandTile({ bands, overall, target }) {
  const { t } = useI18n();
  const shown = useCountUp(overall || 0);
  return (
    <section className="bx bx-band">
      <div className="bx-head">
        <h2>{t("db.skills")}</h2>
        <Link to="/placement" className="bx-link">{target ? t("db.target", { band: target.toFixed(1) }) : t("pl.setGoal")}</Link>
      </div>
      <div className="bx-band-body">
        <div className="bx-band-big">
          <b>{overall != null ? shown.toFixed(1) : "—"}</b>
          <small>{t("db.overall")}</small>
        </div>
        <div className="bx-bars">
          {target && <span className="bx-goal" style={{ bottom: `${(target / 9) * 100}%` }}><em>{target.toFixed(1)}</em></span>}
          {SECTIONS.map((s, i) => (
            <div key={s} className="bx-bar" style={{ "--i": i }}>
              <span className="bx-bar-v">{bands[s] != null ? (Math.round(bands[s] * 2) / 2).toFixed(1) : "—"}</span>
              <span className="bx-bar-col"><i className={`k-${s}`} style={{ height: `${bands[s] != null ? (bands[s] / 9) * 100 : 3}%` }} /></span>
              <small>{t(`sp.${s}`)}</small>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

function WeekTile({ n }) {
  const { t } = useI18n();
  const shown = Math.round(useCountUp(Math.min(n, 99)));
  const f = Math.min(1, n / WEEK_GOAL);
  return (
    <section className="bx bx-week-t">
      <h2>{t("db.week")}</h2>
      <div className="bx-dots" aria-hidden="true">
        {Array.from({ length: WEEK_GOAL }, (_, i) => <i key={i} className={i < n ? "on" : ""} style={{ "--i": i }} />)}
      </div>
      <div className="bx-week-num"><b>{shown}</b><em>/{WEEK_GOAL}</em></div>
      <p>{n >= WEEK_GOAL ? t("db.week.done") : t("db.week.left", { n: WEEK_GOAL - n })}</p>
      <span className="bx-week-fill" style={{ height: `${f * 100}%` }} aria-hidden="true" />
    </section>
  );
}

function MockTile({ sat }) {
  const { t } = useI18n();
  return (
    <Link to="/mock" className="bx bx-mock">
      <div className="bx-mock-obj" aria-hidden="true">
        <span className="p p3" /><span className="p p2" />
        <span className="p p1">
          <small>{sat ? "SAT" : "IELTS"} · Academic</small>
          <b>{sat ? "1600" : "9.0"}</b>
          <i /><i /><i className="s" />
        </span>
      </div>
      <div className="bx-mock-txt">
        {!sat && <span className="bx-soon">{t("db.soon")}</span>}
        <h2>{t("db.mock")}</h2>
        <p>{t(sat ? "db.mock.sat" : "db.mock.text")}</p>
      </div>
    </Link>
  );
}

function PodiumTile({ board, me }) {
  const { t } = useI18n();
  const top = [board[1], board[0], board[2]];
  return (
    <section className="bx bx-pod">
      <div className="bx-head">
        <h2>{t("db.board")}</h2>
        <Link to="/explore/leaderboard" className="bx-link">{t("db.all")}</Link>
      </div>
      {board.length === 0 ? <p className="bx-note">{t("db.board.empty")}</p> : (
        <>
          <div className="bx-podium">
            {top.map((u, i) => u && (
              <div key={u.user_id} className={`bx-step p${[2, 1, 3][i]}${u.user_id === me ? " me" : ""}`} style={{ "--i": i }}>
                <span className="bx-av">{(u.full_name || "?")[0]}</span>
                <b>{(u.full_name || "—").split(" ")[0]}</b>
                <small>{u.xp} XP</small>
                <span className="bx-block">{[2, 1, 3][i]}</span>
              </div>
            ))}
          </div>
          <ol className="bx-rest" start={4}>
            {board.slice(3).map((u, i) => (
              <li key={u.user_id} className={u.user_id === me ? "me" : ""}><span>{i + 4}</span><b>{u.full_name || "—"}</b><small>{u.xp} XP</small></li>
            ))}
          </ol>
        </>
      )}
    </section>
  );
}

const KIND_ICON = { daily: "daily", listening: "headphones", reading: "reading", writing: "pen", speaking: "speaking", rw: "reading", math: "calc" };

function PlanItem({ done, to, kind, title, meta, tag, warn }) {
  const { t } = useI18n();
  const Icon = Icons[KIND_ICON[kind]] || Icons.practice;
  return (
    <li>
      <Link to={to} className={`plan-item ${done ? "done" : ""}`}>
        <span className={`plan-ico k-${kind}`}><Icon /></span>
        <span className="plan-txt">
          <b>{title}</b>
          <small>{meta}</small>
        </span>
        <span className={`plan-tag ${warn ? "warn" : ""}`}>{tag}</span>
        <span className="plan-act" aria-label={done ? t("db.done") : t("db.start")}>
          {done
            ? <svg viewBox="0 0 24 24" width="20" height="20"><circle cx="12" cy="12" r="11" fill="#12A150" /><path d="m7 12.5 3.2 3.2L17 9" stroke="#fff" strokeWidth="2.4" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
            : <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>}
        </span>
      </Link>
    </li>
  );
}

// 1 yillik faollik kataklari: rang qanchalik to'q bo'lsa, o'sha kuni shuncha ko'p XP
function Heatmap({ activity, best, current }) {
  const { t, lang, locale } = useI18n();
  const scroller = useRef(null);
  const map = useMemo(() => Object.fromEntries((activity || []).map((a) => [a.d, a.xp])), [activity]);
  const weeks = useMemo(() => {
    const today = new Date(); today.setHours(0, 0, 0, 0);
    const start = new Date(today); start.setDate(start.getDate() - 7 * 52 - ((today.getDay() + 6) % 7));
    const out = [];
    for (let w = 0; w < 53; w++) {
      const col = [];
      for (let d = 0; d < 7; d++) {
        const day = new Date(start); day.setDate(start.getDate() + w * 7 + d);
        const key = `${day.getFullYear()}-${String(day.getMonth() + 1).padStart(2, "0")}-${String(day.getDate()).padStart(2, "0")}`;
        col.push(day > today ? null : { key, day, xp: map[key] || 0 });
      }
      out.push(col);
    }
    return out;
  }, [map]);
  useEffect(() => { if (scroller.current) scroller.current.scrollLeft = scroller.current.scrollWidth; }, []);
  const lvl = (xp) => (xp <= 0 ? 0 : xp < 10 ? 1 : xp < 30 ? 2 : xp < 60 ? 3 : 4);
  const fmt = isUz(locale) ? { format: (d) => `${d.getDate()}-${UZ_MS[d.getMonth()].toLowerCase()}` } : new Intl.DateTimeFormat(locale, { day: "numeric", month: "short" });
  const mfmt = isUz(locale) ? { format: (d) => UZ_MS[d.getMonth()] } : new Intl.DateTimeFormat(locale, { month: "short" });
  const activeDays = (activity || []).filter((a) => a.xp > 0).length;
  const totalXp = (activity || []).reduce((s, a) => s + a.xp, 0);

  return (
    <section className="card heat">
      <div className="card-head">
        <div><h2>{t("db.activity")}</h2><p>{t("db.activity.sub", { n: activeDays })}</p></div>
      </div>
      <div className="heat-stats">
        <div><b>{activeDays}</b><small>{t("db.activeDays")}</small></div>
        <div><b>{current}</b><small>{t("db.curStreak")}</small></div>
        <div><b>{best}</b><small>{t("db.bestStreak")}</small></div>
        <div><b>{totalXp}</b><small>{t("db.yearXp")}</small></div>
      </div>
      <div className="heat-scroll" ref={scroller}>
        <div className="heat-grid" role="img" aria-label={t("db.activity.sub", { n: activeDays })}>
          {weeks.map((col, w) => (
            <div key={w} className="heat-col">
              <span className="heat-m">{col[0] && col[0].day.getDate() <= 7 ? mfmt.format(col[0].day) : ""}</span>
              {col.map((c, d) => c
                ? <i key={d} className={`l${lvl(c.xp)}`} title={`${fmt.format(c.day)}: ${c.xp} XP`} />
                : <i key={d} className="empty" />)}
            </div>
          ))}
        </div>
      </div>
      <div className="heat-legend">
        <span>{t("db.less")}</span>{[0, 1, 2, 3, 4].map((l) => <i key={l} className={`l${l}`} />)}<span>{t("db.more")}</span>
      </div>
    </section>
  );
}

function StreakCard({ sum }) {
  const { t, lang, locale } = useI18n();
  const days = useMemo(() => {
    const set = new Set((sum.activity || []).filter((a) => a.xp > 0).map((a) => a.d));
    const now = new Date(); now.setHours(0, 0, 0, 0);
    const monday = new Date(now); monday.setDate(now.getDate() - ((now.getDay() + 6) % 7));
    const wd = new Intl.DateTimeFormat(locale, { weekday: "narrow" });
    return Array.from({ length: 7 }, (_, i) => {
      const d = new Date(monday); d.setDate(monday.getDate() + i);
      const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
      return { label: wd.format(d), on: set.has(key), today: +d === +now, future: d > now };
    });
  }, [sum.activity, lang]);
  return (
    <section className="card streak">
      <div className="streak-top">
        <span className="streak-flame"><Icons.flame /></span>
        <div><b>{sum.current_streak}</b><small>{t("db.streakDays")}</small></div>
      </div>
      <div className="streak-week">
        {days.map((d, i) => (
          <span key={i} className={`${d.on ? "on" : ""} ${d.today ? "today" : ""} ${d.future ? "future" : ""}`}>
            <i>{d.on ? "✓" : ""}</i><small>{d.label}</small>
          </span>
        ))}
      </div>
      <p className="streak-best">{t("db.best", { n: sum.best_streak })}</p>
    </section>
  );
}

function SkillCard({ bands, target }) {
  const { t } = useI18n();
  return (
    <section className="card skills">
      <div className="card-head sk-head">
        <h2>{t("db.skills")}</h2>
        <Link to="/placement" className="sk-target">{target ? t("db.target", { band: target.toFixed(1) }) : t("pl.setGoal")}</Link>
      </div>
      <ul>
        {SECTIONS.map((s) => (
          <li key={s}>
            <span className="sk-name"><i className={`dot k-${s}`} />{t(`sp.${s}`)}</span>
            <span className="sk-val">{bands[s] != null ? (Math.round(bands[s] * 2) / 2).toFixed(1) : "—"}</span>
            <span className="sk-bar"><i className={`k-${s}`} style={{ width: `${bands[s] != null ? (bands[s] / 9) * 100 : 0}%` }} />{target && <b className="sk-goal" style={{ left: `${(target / 9) * 100}%` }} />}</span>
          </li>
        ))}
      </ul>
      <p className="card-note">{t("db.skills.note")}</p>
    </section>
  );
}

function WeekCard({ n }) {
  const { t } = useI18n();
  const r = 30, c = 2 * Math.PI * r, f = Math.min(1, n / WEEK_GOAL);
  return (
    <section className="card week">
      <svg viewBox="0 0 72 72" width="72" height="72" aria-hidden="true">
        <circle cx="36" cy="36" r={r} fill="none" stroke="#E8ECF8" strokeWidth="8" />
        <circle cx="36" cy="36" r={r} fill="none" stroke="#2F5BEA" strokeWidth="8" strokeLinecap="round"
                strokeDasharray={`${c * f} ${c}`} transform="rotate(-90 36 36)" />
        <text x="36" y="41" textAnchor="middle" className="week-num">{Math.min(n, 99)}</text>
      </svg>
      <div>
        <h2>{t("db.week")}</h2>
        <p>{n >= WEEK_GOAL ? t("db.week.done") : t("db.week.left", { n: WEEK_GOAL - n })}</p>
      </div>
    </section>
  );
}

function BoardCard({ board, me }) {
  const { t } = useI18n();
  return (
    <section className="card lb">
      <div className="card-head">
        <h2>{t("db.board")}</h2>
        <Link to="/explore/leaderboard" className="card-link">{t("db.all")}</Link>
      </div>
      {board.length === 0 ? <p className="card-note">{t("db.board.empty")}</p> : (
        <ol>
          {board.map((u, i) => (
            <li key={u.user_id} className={u.user_id === me ? "me" : ""}>
              <span className="b-rank">{i + 1}</span>
              <span className="b-av">{(u.full_name || "?")[0]}</span>
              <span className="b-name">{u.full_name || "—"}</span>
              <span className="b-xp">{u.xp} XP</span>
            </li>
          ))}
        </ol>
      )}
    </section>
  );
}

// Milliy sertifikat · Matematika: salomlashish, keyingi mavzu, boblar bo'yicha natija, faollik va reyting
function MsDashboard() {
  const { t, lang, locale } = useI18n();
  const { session, profile } = useAuth();
  const [sum, setSum] = useState(null);
  const [board, setBoard] = useState([]);
  const [index, setIndex] = useState(null);
  const [prog, setProg] = useState(null);
  const [error, setError] = useState(null);
  useEffect(() => {
    Promise.all([supabase.rpc("dashboard_summary"), supabase.rpc("weekly_leaderboard", { p_limit: 5 }), loadIndex(), loadProgress()])
      .then(([s, b, ix, p]) => { if (s.error) return setError(s.error.message); setSum(s.data); setBoard(b.data || []); setIndex(ix); setProg(p); })
      .catch((e) => setError(String(e.message || e)));
  }, [session.user.id]);
  if (error) return <div className="alert error">{error}</div>;
  if (!sum || !index || !prog) return <div className="loader" />;

  const all = flatTopics(index);
  const done = all.filter((x) => passed(prog[x.code])).length;
  const next = all.find((x) => !passed(prog[x.code]));
  const chTitle = (n) => index.chapters.find((c) => c.n === n)?.title;

  return (
    <div className="db">
      <Highlights day={Math.max(1, sum.current_streak)} />
      <div className="db-grid">
        <div className="db-main">
          <section className="card msm-next">
            <p className="msm-kicker">{t("msm.continue")}</p>
            {next ? (
              <Link to={`/topics/${next.code}`} className="msm-next-row">
                <span className="msm-code">{next.code}</span>
                <span><b>{next.title}</b><small>{t("msm.chapter", { n: next.ch })}. {chTitle(next.ch)}</small></span>
                <span className="msm-next-go" aria-hidden="true">›</span>
              </Link>
            ) : <p>{t("msm.allDone")}</p>}
            <div className="msm-total">
              <div className="msm-bar"><i style={{ width: `${(done / Math.max(1, all.length)) * 100}%` }} /></div>
              <span>{t("msm.done", { a: done, b: all.length })}</span>
            </div>
          </section>
          <section className="card msm-chgrid">
            <h2>{t("msm.progress")}</h2>
            <ul>
              {index.chapters.map((c) => {
                const cd = c.topics.filter((x) => passed(prog[x.code])).length;
                return (
                  <li key={c.n}>
                    <Link to="/topics">
                      <span className="msm-chn">{t("msm.chapter", { n: c.n })}</span>
                      <b>{c.title}</b>
                      <div className="msm-bar sm"><i style={{ width: `${(cd / c.topics.length) * 100}%` }} /></div>
                      <small>{cd}/{c.topics.length}</small>
                    </Link>
                  </li>
                );
              })}
            </ul>
          </section>
          <Heatmap activity={sum.activity} best={sum.best_streak} current={sum.current_streak} />
        </div>
        <aside className="db-rail">
          <StreakCard sum={sum} />
          <BoardCard board={board} me={session.user.id} />
        </aside>
      </div>
    </div>
  );
}
