import { loadIndex, loadProgress, flatTopics, passed } from "./Topics";
import { useEffect, useMemo, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import { Icons } from "../components/Icons";
import Highlights from "../components/Highlights";
import { useCountUp } from "../components/MockCards";
import { isLangWs, LANG_WS, useWorkspace } from "../lib/workspace";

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



// Har bir yo'nalishning o'z bosh sahifasi
const MSO_SUBJ = { msona: ["ona", "mso.ws"], mstarix: ["tarix", "mst.ws"], msbio: ["bio", "msb.ws"], mshuquq: ["huquq", "msh.ws"], msfizika: ["fizika", "msf.ws"] };
export default function Dashboard() {
  const ws = useWorkspace();
  if (isLangWs(ws)) return <LangDashboard ws={ws} />;
  if (MSO_SUBJ[ws]) return <MsoDashboard ws={ws} />;
  return <DashboardMain />;
}

function DashboardMain() {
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

  const target = num(profile.target_band);
  const firstOpen = items.find((x) => !x.done);
  return (
    <div className="db pd">
      <header className="pd-head">
        <div>
          <p className="pd-date"><DateLine locale={locale} /></p>
          <h1>{t("db.title")}</h1>
        </div>
        <div className="pd-actions">
          <Link to="/mock" className="pd-btn ghost">{t("db.mock")}</Link>
          {firstOpen && <Link to={firstOpen.to} className="pd-btn">{t("db.continue")}<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg></Link>}
        </div>
      </header>

      <Highlights day={Math.max(1, sum.current_streak)} />

      <section className="pd-kpis">
        {!sat && <Kpi i={0} label={t("db.kpi.band")} value={overall != null ? overall.toFixed(1) : "—"} num={overall} dec={1}
          foot={overall != null && target ? (overall >= target ? t("db.kpi.reached") : t("db.kpi.toTarget", { n: (target - overall).toFixed(1) })) : t("db.kpi.noBand")}
          good={overall != null && target ? overall >= target : null} />}
        <Kpi i={1} label={t("db.week")} value={`${sum.tests_week}`} num={sum.tests_week} suffix={`/${WEEK_GOAL}`}
          foot={sum.tests_week >= WEEK_GOAL ? t("db.week.done") : t("db.week.left", { n: WEEK_GOAL - sum.tests_week })}
          bar={Math.min(1, sum.tests_week / WEEK_GOAL)} />
        <Kpi i={2} label={t("stat.streak")} num={sum.current_streak} suffix={` ${t("db.kpi.days")}`} foot={t("db.best", { n: sum.best_streak })}
          dots={lastDays(sum.activity, 7).map((x) => x.xp > 0)} />
        <Kpi i={3} label={t("db.kpi.xp30")} num={xp30(sum.activity)} foot={t("db.kpi.active", { n: active30(sum.activity) })} spark={sum.activity} />
      </section>

      <div className="pd-grid">
        <div className="pd-col">
          <section className="pd-card">
            <div className="pd-card-h">
              <div>
                <h2>{t("db.plan")}</h2>
                <p>{sat ? t("sat.plan") : rec.level ? t("db.planLevel", { band: rec.level.toFixed(1) }) : t("db.planNew")}</p>
              </div>
              <div className="pd-prog"><span><b>{planDone}</b> / {planTotal}</span><i><em style={{ width: `${(planDone / planTotal) * 100}%` }} /></i></div>
            </div>
            <ol className="pd-plan">
              {items.map((x, i) => {
                const Icon = Icons[KIND_ICON[x.kind]] || Icons.practice;
                return (
                  <li key={x.key} style={{ "--i": i }}>
                    <Link to={x.to} className={`pd-task${x.done ? " done" : ""}`}>
                      <span className="pd-check" aria-hidden="true">{x.done && <svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" strokeWidth="3.2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>}</span>
                      <span className={`pd-ico k-${x.kind}`}><Icon /></span>
                      <span className="pd-task-t"><b>{x.title}</b><small>{x.meta}</small></span>
                      {x.tag && <span className={`pd-tag${x.warn ? " warn" : ""}`}>{x.tag}</span>}
                      <span className="pd-go">{x.done ? t("db.done") : t("db.start")}</span>
                    </Link>
                  </li>
                );
              })}
            </ol>
          </section>

          <XpChart activity={sum.activity} t={t} locale={locale} />
        </div>

        <aside className="pd-col">
          {!sat && <SkillsPanel bands={rec.bands} target={target} t={t} />}
          <BoardPanel board={board} me={session.user.id} t={t} />
          <WeekDays activity={sum.activity} locale={locale} t={t} />
        </aside>
      </div>
    </div>
  );
}

// ===== Bosh sahifa: toza, ma'lumotga boy bloklar =====
const dayKey = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
function lastDays(activity, n) {
  const map = Object.fromEntries((activity || []).map((a) => [a.d, a.xp]));
  const now = new Date(); now.setHours(0, 0, 0, 0);
  return Array.from({ length: n }, (_, i) => { const d = new Date(now); d.setDate(now.getDate() - (n - 1 - i)); return { d, xp: map[dayKey(d)] || 0 }; });
}
const xp30 = (a) => lastDays(a, 30).reduce((s, x) => s + x.xp, 0);
const active30 = (a) => lastDays(a, 30).filter((x) => x.xp > 0).length;

function DateLine({ locale }) {
  const now = new Date();
  const UZ_D = ["Yakshanba", "Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba"];
  const UZ_M = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"];
  if (isUz(locale)) return <>{UZ_D[now.getDay()]}, {now.getDate()}-{UZ_M[now.getMonth()]}</>;
  return <>{new Intl.DateTimeFormat(locale, { weekday: "long", day: "numeric", month: "long" }).format(now)}</>;
}

function Kpi({ i, label, value, num: n, dec = 0, suffix = "", foot, good, bar, spark, dots }) {
  const v = useCountUp(n || 0);
  const pts = spark ? lastDays(spark, 14).map((x) => x.xp) : null;
  const max = pts ? Math.max(1, ...pts) : 1;
  const path = pts ? pts.map((y, k) => `${k ? "L" : "M"}${(k / (pts.length - 1)) * 100},${28 - (y / max) * 24}`).join(" ") : "";
  return (
    <div className="pd-kpi" style={{ "--i": i }}>
      <span className="pd-kpi-l">{label}</span>
      <b className="pd-kpi-v">{value != null && n == null ? value : n == null ? "—" : v.toFixed(dec)}<em>{suffix}</em></b>
      {pts && (
        <svg className="pd-spark" viewBox="0 0 100 30" preserveAspectRatio="none" aria-hidden="true">
          <path d={`${path} L100,30 L0,30 Z`} className="a" />
          <path d={path} className="l" />
        </svg>
      )}
      {dots && <span className="pd-kpi-dots" aria-hidden="true">{dots.map((on, k) => <i key={k} className={on ? "on" : ""} style={{ "--k": k }} />)}</span>}
      {bar != null && <span className="pd-kpi-bar"><i style={{ width: `${bar * 100}%` }} /></span>}
      <small className={good === true ? "up" : good === false ? "down" : ""}>{foot}</small>
    </div>
  );
}

function XpChart({ activity, t, locale }) {
  const [hov, setHov] = useState(null);
  const days = lastDays(activity, 30);
  const max = Math.max(10, ...days.map((x) => x.xp));
  const top = Math.ceil(max / 10) * 10;
  const W = 600, H = 180;
  const px = (k) => (k / (days.length - 1)) * W;
  const py = (y) => H - (y / top) * (H - 10);
  // silliq egri chiziq (Catmull-Rom -> Bezier)
  const P = days.map((x, k) => [px(k), py(x.xp)]);
  let line = `M${P[0][0]},${P[0][1]}`;
  for (let k = 0; k < P.length - 1; k++) {
    const p0 = P[k - 1] || P[k], p1 = P[k], p2 = P[k + 1], p3 = P[k + 2] || p2;
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, Math.min(H, p1[1] + (p2[1] - p0[1]) / 6)];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, Math.min(H, p2[1] - (p3[1] - p1[1]) / 6)];
    line += ` C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`;
  }
  const total = days.reduce((s, x) => s + x.xp, 0);
  const fmt = (d) => (isUz(locale) ? `${d.getDate()}-${UZ_MS[d.getMonth()].toLowerCase()}` : new Intl.DateTimeFormat(locale, { day: "numeric", month: "short" }).format(d));
  const h = hov != null ? days[hov] : null;
  return (
    <section className="pd-card">
      <div className="pd-card-h">
        <div><h2>{t("db.activity")}</h2><p>{t("db.chart.sub")}</p></div>
        <div className="pd-chart-sum"><b>{h ? h.xp : total}</b><small>{h ? fmt(h.d) : t("db.chart.total")}</small></div>
      </div>
      <div className="pd-chart" onMouseLeave={() => setHov(null)}>
        <svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="none" aria-hidden="true">
          <defs><linearGradient id="pdA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="rgb(47 91 234)" stopOpacity=".28" /><stop offset="1" stopColor="rgb(47 91 234)" stopOpacity="0" /></linearGradient></defs>
          {[0.25, 0.5, 0.75, 1].map((g) => <line key={g} x1="0" x2={W} y1={py(top * g)} y2={py(top * g)} className="grid" />)}
          <path d={`${line} L${W},${H} L0,${H} Z`} fill="url(#pdA)" className="area" />
          <path d={line} className="ln" pathLength="1" />
          {h && <><line x1={px(hov)} x2={px(hov)} y1="0" y2={H} className="cur" /><circle cx={px(hov)} cy={py(h.xp)} r="4.5" className="dot" /></>}
        </svg>
        <div className="pd-hit">{days.map((_, k) => <span key={k} onMouseEnter={() => setHov(k)} />)}</div>
        <div className="pd-axis"><span>{fmt(days[0].d)}</span><span>{fmt(days[14].d)}</span><span>{t("db.today")}</span></div>
        <span className="pd-ymax">{top} XP</span>
      </div>
    </section>
  );
}

function SkillsPanel({ bands, target, t }) {
  const vals = SECTIONS.filter((s) => bands[s] != null);
  const weakest = vals.length > 1 ? vals.reduce((a, b) => (bands[a] <= bands[b] ? a : b)) : null;
  return (
    <section className="pd-card">
      <div className="pd-card-h">
        <h2>{t("db.skills")}</h2>
        <Link to="/placement" className="pd-link">{target ? t("db.target", { band: target.toFixed(1) }) : t("pl.setGoal")}</Link>
      </div>
      <ul className="pd-skills">
        {SECTIONS.map((s, i) => {
          const v = bands[s];
          return (
            <li key={s} style={{ "--i": i }}>
              <span className="pd-sk-n"><i className={`dot k-${s}`} />{t(`sp.${s}`)}{s === weakest && <em>{t("db.tag.weak")}</em>}</span>
              <b>{v != null ? (Math.round(v * 2) / 2).toFixed(1) : "—"}</b>
              <span className="pd-sk-bar"><i style={{ width: `${v != null ? (v / 9) * 100 : 0}%` }} />{target && <u style={{ left: `${(target / 9) * 100}%` }} />}</span>
            </li>
          );
        })}
      </ul>
    </section>
  );
}

function BoardPanel({ board, me, t }) {
  const max = Math.max(1, ...board.map((u) => u.xp));
  return (
    <section className="pd-card">
      <div className="pd-card-h"><h2>{t("db.board")}</h2><Link to="/explore/leaderboard" className="pd-link">{t("db.all")}</Link></div>
      {board.length === 0 ? <p className="pd-note">{t("db.board.empty")}</p> : (
        <ol className="pd-board">
          {board.map((u, i) => (
            <li key={u.user_id} className={u.user_id === me ? "me" : ""} style={{ "--i": i }}>
              <span className="pd-rank">{i + 1}</span>
              <span className="pd-av">{(u.full_name || "?")[0]}</span>
              <span className="pd-bn"><b>{u.full_name || "—"}</b><i><em style={{ width: `${(u.xp / max) * 100}%` }} /></i></span>
              <span className="pd-xp">{u.xp}</span>
            </li>
          ))}
        </ol>
      )}
    </section>
  );
}

function WeekDays({ activity, locale, t }) {
  const days = lastDays(activity, 7);
  const max = Math.max(1, ...days.map((x) => x.xp));
  const wd = (d) => (isUz(locale) ? UZ_WD[d.getDay()] : new Intl.DateTimeFormat(locale, { weekday: "narrow" }).format(d));
  return (
    <section className="pd-card">
      <div className="pd-card-h"><h2>{t("db.last7")}</h2><span className="pd-link">{days.reduce((s, x) => s + x.xp, 0)} XP</span></div>
      <div className="pd-bars7">
        {days.map((x, i) => (
          <span key={i} style={{ "--i": i }} className={i === 6 ? "today" : ""} title={`${x.xp} XP`}>
            <i><em style={{ height: `${Math.max(x.xp ? 8 : 0, (x.xp / max) * 100)}%` }} /></i>
            <small>{wd(x.d)}</small>
          </span>
        ))}
      </div>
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

// ===== Milliy sertifikat fanlari (Ona tili, Tarix, Biologiya, Huquq): mocklar bo'yicha bosh sahifa =====
const GRADES = [["A+", 70], ["A", 65], ["B+", 60], ["B", 55], ["C+", 50], ["C", 46]];
const gradeOf = (p) => (p == null ? null : (GRADES.find(([, min]) => p >= min) || [null])[0]);
const p75 = (m) => (m.tries > 0 && m.best != null ? (Number(m.best) * 75) / Number(m.max || 100) : null);
const sx = (p) => Math.max(0, Math.min(100, ((p - 30) / 45) * 100));
const fmt1 = (v) => (Math.round(v * 10) / 10).toString().replace(".", ",");
const ArrowR = () => <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" /></svg>;

function usePulse() {
  const { session } = useAuth();
  const [sum, setSum] = useState(null);
  const [board, setBoard] = useState([]);
  const [error, setError] = useState(null);
  useEffect(() => {
    Promise.all([supabase.rpc("dashboard_summary"), supabase.rpc("weekly_leaderboard", { p_limit: 5 })])
      .then(([a, b]) => { if (a.error) return setError(a.error.message); setSum(a.data); setBoard(b.data || []); });
  }, [session.user.id]);
  return { sum, board, error, me: session.user.id };
}

function MsoDashboard({ ws }) {
  const { t, locale } = useI18n();
  const [subject, wsKey] = MSO_SUBJ[ws];
  const { sum, board, error, me } = usePulse();
  const [list, setList] = useState(null);
  const [err2, setErr2] = useState(null);
  useEffect(() => {
    setList(null);
    supabase.rpc("mso_mocks", { p_subject: subject }).then(({ data, error: e }) => (e ? setErr2(e.message) : setList(data || [])));
  }, [subject]);
  if (error || err2) return <div className="alert error">{error || err2}</div>;
  if (!sum || !list) return <div className="loader" />;

  const scored = list.map((m, i) => ({ ...m, i, p: p75(m) }));
  const tried = scored.filter((m) => m.p != null);
  const best = tried.length ? tried.reduce((a, b) => (b.p > a.p ? b : a)) : null;
  const mean = tried.length ? tried.reduce((s, m) => s + m.p, 0) / tried.length : null;
  const next = scored.find((m) => m.open) || scored.find((m) => !m.tries) || null;
  const last = [...scored].filter((m) => m.last).pop();
  const bestG = best ? gradeOf(best.p) : null;

  return (
    <div className={`db pd dbx s-${subject}`}>
      <header className="pd-head">
        <div>
          <p className="pd-date"><DateLine locale={locale} /></p>
          <h1>{t(wsKey)}</h1>
        </div>
        <div className="pd-actions">
          <Link to="/mock" className="pd-btn ghost">{t("dbx.allMocks")}</Link>
          {next && <Link to={`/mock/mso/${next.number}`} className="pd-btn">{next.open ? t("mmk.resume") : t("db.continue")}<ArrowR /></Link>}
        </div>
      </header>

      <section className="pd-kpis">
        <Kpi i={0} label={t("dbx.kpi.best")} value={bestG || (best ? fmt1(best.p) : "—")} foot={best ? t("dbx.kpi.bestFoot", { p: fmt1(best.p) }) : t("dbx.kpi.none")} good={best ? best.p >= 46 : null} />
        <Kpi i={1} label={t("dbx.kpi.solved")} num={tried.length} suffix={`/${list.length}`} bar={list.length ? tried.length / list.length : 0}
          foot={tried.length >= list.length ? t("dbx.kpi.allDone") : t("dbx.kpi.left", { n: list.length - tried.length })} />
        <Kpi i={2} label={t("stat.streak")} num={sum.current_streak} suffix={` ${t("db.kpi.days")}`} foot={t("db.best", { n: sum.best_streak })}
          dots={lastDays(sum.activity, 7).map((x) => x.xp > 0)} />
        <Kpi i={3} label={t("db.kpi.xp30")} num={xp30(sum.activity)} foot={t("db.kpi.active", { n: active30(sum.activity) })} spark={sum.activity} />
      </section>

      <div className="pd-grid">
        <div className="pd-col">
          <section className="pd-card dbx-next">
            <div className="pd-card-h">
              <div><h2>{t("dbx.next")}</h2><p>{next ? t("mmk.meta", { q: next.nq || 45, m: next.minutes }) : t("dbx.kpi.allDone")}</p></div>
              {last && <Link to={`/mock/mso/r/${last.last}`} className="pd-link">{t("mmk.review")}</Link>}
            </div>
            {next ? (
              <Link to={`/mock/mso/${next.number}`} className="dbx-hero">
                <span className="dbx-num">{next.i + 1}</span>
                <span className="dbx-ht"><small>{t("dbx.variant", { n: next.i + 1 })}</small><b>{next.title}</b></span>
                <span className="dbx-go">{next.open ? t("mmk.resume") : t("mmk.start")}<ArrowR /></span>
              </Link>
            ) : <p className="pd-note">{t("dbx.againHint")}</p>}
            <div className="dbx-scale" aria-label={t("mso.scale")}>
              <div className="dbx-track">
                {mean != null && <i className="avg" style={{ left: `${sx(mean)}%` }} title={t("dbx.avg")} />}
                {best && <i className="best" style={{ left: `${sx(best.p)}%` }} title={t("dbx.kpi.best")} />}
                {GRADES.map(([g, min]) => <u key={g} style={{ left: `${sx(min)}%` }}><em>{g}</em></u>)}
              </div>
              <p>{mean != null ? t("dbx.scaleNote", { a: fmt1(mean), b: best ? fmt1(best.p) : "—" }) : t("dbx.scaleEmpty")}</p>
            </div>
          </section>
          <XpChart activity={sum.activity} t={t} locale={locale} />
          <BoardPanel board={board} me={me} t={t} />
        </div>

        <aside className="pd-col">
          <section className="pd-card">
            <div className="pd-card-h"><div><h2>{t("dbx.results")}</h2><p>{t("dbx.resultsSub")}</p></div><Link to="/mock" className="pd-link">{t("db.all")}</Link></div>
            <ul className="pd-skills dbx-res">
              {scored.map((m) => (
                <li key={m.number} style={{ "--i": m.i }}>
                  <Link to={m.last ? `/mock/mso/r/${m.last}` : `/mock/mso/${m.number}`} className="pd-sk-n">{t("dbx.variant", { n: m.i + 1 })}{m.open && <em>{t("dbx.open")}</em>}</Link>
                  <b>{m.p != null ? gradeOf(m.p) || fmt1(m.p) : "—"}</b>
                  <span className="pd-sk-bar"><i style={{ width: `${m.p != null ? (m.p / 75) * 100 : 0}%` }} /><u style={{ left: `${(46 / 75) * 100}%` }} /></span>
                </li>
              ))}
            </ul>
          </section>
          <WeekDays activity={sum.activity} locale={locale} t={t} />
        </aside>
      </div>
    </div>
  );
}

// ===== Til kurslari: darslar va darajalar bo'yicha bosh sahifa =====
function LangDashboard({ ws }) {
  const { t, locale, lang } = useI18n();
  const { session, profile } = useAuth();
  const L = LANG_WS[ws];
  const { sum, board, error, me } = usePulse();
  const [course, setCourse] = useState(null);
  const [err2, setErr2] = useState(null);
  useEffect(() => {
    setCourse(null);
    (async () => {
      const { data: track, error: e1 } = await supabase.from("tracks").select("id").eq("slug", L.track).single();
      if (e1) return setErr2(e1.message);
      const [{ data: lv, error: e2 }, { data: prog }, { data: start }] = await Promise.all([
        supabase.from("levels").select("code, sort_order, units(id, title, title_en, sort_order, lessons(id, title, sort_order, is_published))").eq("track_id", track.id).order("sort_order"),
        supabase.from("lesson_progress").select("lesson_id, completed_at").eq("user_id", session.user.id),
        L.code === "en" ? supabase.rpc("daily_start_level") : Promise.resolve({ data: "A1" }),
      ]);
      if (e2) return setErr2(e2.message);
      const done = new Set((prog || []).filter((p) => p.completed_at).map((p) => p.lesson_id));
      const by = (a, b) => a.sort_order - b.sort_order;
      const codes = (lv || []).map((l) => l.code);
      const from = Math.max(0, codes.indexOf(start || "A1"));
      const levels = (lv || []).slice(from).map((l) => {
        const units = [...l.units].sort(by).map((u) => ({ ...u, level: l.code, lessons: [...u.lessons].filter((x) => x.is_published !== false).sort(by) })).filter((u) => u.lessons.length);
        const all = units.flatMap((u) => u.lessons);
        return { code: l.code, units, total: all.length, done: all.filter((x) => done.has(x.id)).length };
      }).filter((l) => l.total);
      setCourse({ levels, done });
    })();
  }, [session.user.id, L.track, L.code]);
  if (error || err2) return <div className="alert error">{error || err2}</div>;
  if (!sum || !course) return <div className="loader" />;

  const units = course.levels.flatMap((l) => l.units);
  const lessons = units.flatMap((u, ui) => u.lessons.map((x) => ({ ...x, unit: u, ui })));
  const total = lessons.length;
  const doneN = lessons.filter((x) => course.done.has(x.id)).length;
  const nextIdx = lessons.findIndex((x) => !course.done.has(x.id));
  const next = nextIdx >= 0 ? lessons[nextIdx] : null;
  const upcoming = next ? lessons.slice(nextIdx, nextIdx + 5) : [];
  const native = profile?.native_lang || (lang === "uz" ? "uz" : "en");
  const unitTitle = (u) => (native === "uz" ? u.title : u.title_en || u.title);
  const curLevel = next ? next.unit.level : course.levels[course.levels.length - 1]?.code;

  return (
    <div className="db pd dbl">
      <header className="pd-head">
        <div>
          <p className="pd-date"><DateLine locale={locale} /></p>
          <h1>{t(`lw.title.${L.code}`)}</h1>
        </div>
        <div className="pd-actions">
          <Link to="/daily" className="pd-btn ghost">{t("dbl.openCourse")}</Link>
          {next && <Link to={`/daily/lesson/${next.id}`} className="pd-btn">{t("db.continue")}<ArrowR /></Link>}
        </div>
      </header>

      <section className="pd-kpis">
        <Kpi i={0} label={t("dbl.kpi.level")} value={curLevel || "—"} foot={next ? t("dbl.kpi.unit", { n: next.ui + 1, all: units.length }) : t("dbl.allDone")} />
        <Kpi i={1} label={t("dbl.kpi.lessons")} num={doneN} suffix={`/${total}`} bar={total ? doneN / total : 0}
          foot={doneN >= total ? t("dbl.allDone") : t("dbl.kpi.left", { n: total - doneN })} />
        <Kpi i={2} label={t("stat.streak")} num={sum.current_streak} suffix={` ${t("db.kpi.days")}`} foot={t("db.best", { n: sum.best_streak })}
          dots={lastDays(sum.activity, 7).map((x) => x.xp > 0)} />
        <Kpi i={3} label={t("db.kpi.xp30")} num={xp30(sum.activity)} foot={t("db.kpi.active", { n: active30(sum.activity) })} spark={sum.activity} />
      </section>

      <div className="pd-grid">
        <div className="pd-col">
          <section className="pd-card">
            <div className="pd-card-h">
              <div><h2>{t("dbl.next")}</h2><p>{next ? `${next.unit.level} · ${t("dbl.unit", { n: next.ui + 1 })}. ${unitTitle(next.unit)}` : t("dbl.allDone")}</p></div>
              <div className="pd-prog"><span><b>{doneN}</b> / {total}</span><i><em style={{ width: `${total ? (doneN / total) * 100 : 0}%` }} /></i></div>
            </div>
            {upcoming.length ? (
              <ol className="pd-plan">
                {upcoming.map((x, i) => (
                  <li key={x.id} style={{ "--i": i }}>
                    <Link to={i === 0 ? `/daily/lesson/${x.id}` : "/daily"} className={`pd-task${i === 0 ? " cur" : " locked"}`}>
                      <span className="pd-check" aria-hidden="true" />
                      <span className="pd-ico k-daily"><Icons.daily /></span>
                      <span className="pd-task-t"><b>{x.title}</b><small>{x.unit.level} · {t("dbl.unit", { n: x.ui + 1 })}</small></span>
                      <span className="pd-go">{i === 0 ? t("db.start") : t("dbl.soon")}</span>
                    </Link>
                  </li>
                ))}
              </ol>
            ) : <p className="pd-note">{t("dbl.allDone")}</p>}
          </section>
          <XpChart activity={sum.activity} t={t} locale={locale} />
        </div>

        <aside className="pd-col">
          <section className="pd-card">
            <div className="pd-card-h"><div><h2>{t("dbl.levels")}</h2><p>{t("dbl.levelsSub")}</p></div><Link to="/daily" className="pd-link">{t("lw.course")}</Link></div>
            <ul className="pd-skills">
              {course.levels.map((l, i) => (
                <li key={l.code} style={{ "--i": i }}>
                  <span className="pd-sk-n"><i className="dot lvl" />{l.code}{l.code === curLevel && next && <em>{t("dbl.now")}</em>}</span>
                  <b>{Math.round((l.done / l.total) * 100)}%</b>
                  <span className="pd-sk-bar"><i style={{ width: `${(l.done / l.total) * 100}%` }} /></span>
                </li>
              ))}
            </ul>
          </section>
          <BoardPanel board={board} me={me} t={t} />
          <WeekDays activity={sum.activity} locale={locale} t={t} />
        </aside>
      </div>
    </div>
  );
}
