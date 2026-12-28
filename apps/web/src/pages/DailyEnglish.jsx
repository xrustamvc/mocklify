import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Examiner from "../components/Examiner";
import { useCountUp } from "../components/MockCards";
import { Chest, Gem } from "../components/ShopArt";
import { NativePicker, langInfo, saveNativeLang, useGlossary, useNativeLang } from "../lib/glossary";
import { LANG_WS, setWorkspace, useWorkspace } from "../lib/workspace";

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
// Chap panel: bo'lim rangidagi karta — katta xira so'z, ustma-ust suzib turgan shisha dars kartalari
// (bugungi va keyingi darslar), bo'lim progress halqasi va "Davom etish".
function DeSide({ t, native, onLang, units, done, firstOpen, doneCount, total, onGo, unitTitle, lessonTitle, course, onCourse }) {
  const flat = [];
  units.forEach((u, ui) => (u.steps || u.lessons).forEach((l, li) => flat.push({ u, ui, l, li })));
  const at = Math.max(0, flat.findIndex((x) => x.l.id === firstOpen));
  const next = flat[at] && flat[at].l.id === firstOpen ? flat[at] : null;
  const cu = next ? next.u : units[units.length - 1];
  const cui = next ? next.ui : units.length - 1;
  const cuDone = cu ? cu.lessons.filter((l) => done.has(l.id)).length : 0; // halqa faqat darslar bo'yicha
  const cuN = cu ? cu.lessons.length : 1;
  const ring = Math.round(useCountUp(cuDone));
  const coursePct = Math.round(useCountUp(Math.round((doneCount / Math.max(1, total)) * 100)));
  const R = 26, C = 2 * Math.PI * R;
  const stack = next ? flat.slice(at, at + 3) : [];
  const color = COLORS[cui % COLORS.length];
  return (
    <aside className="de-side">
      <div className="dk" style={{ "--uc": color }} key={cu?.id}>
        <span className="dk-wipe" aria-hidden="true" />
        <span className="dk-word" aria-hidden="true">{course.word}</span>
        <div className="dk-top">
          <small>{course.label}</small>
          <button type="button" className="dk-lang" onClick={onLang} title={t("de.nativeTitle")}>
            {t("de.nativeShort")}: <b dir="auto">{native ? langInfo(native).name : "—"}</b>
            <svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
          </button>
        </div>
        <div className="dk-head">
          <span>{cu?.level} · {t("de.unit", { n: cui + 1 })}</span>
          <h1 dir="auto">{cu ? unitTitle(cu) : course.label}</h1>
        </div>
        {course.switch && (
          <div className="dk-langs" role="group" aria-label={t("lw.switch")}>
            {Object.entries(LANG_WS).map(([ws, l]) => (
              <button key={ws} type="button" className={ws === course.ws ? "on" : ""} onClick={() => onCourse(ws)} aria-pressed={ws === course.ws} title={t(`lw.title.${l.code}`)}>
                <b>{l.code.toUpperCase()}</b><span dir="auto">{l.native}</span>
              </button>
            ))}
          </div>
        )}

        <div className="dk-stack">
          {stack.length === 0 && <div className="dk-sheet s0 done"><b>{t("de.allDone")}</b></div>}
          {stack.slice().reverse().map((x) => {
            const k = stack.indexOf(x);
            return (
              <div key={x.l.id} className={`dk-sheet s${k}`}>
                <div className="dk-sheet-top">
                  <span>{x.l.kind && x.l.kind !== "lesson" ? t("de.unit", { n: x.ui + 1 }) : t("de.lessonN", { n: x.l.n || x.li + 1 })}</span>
                  {k === 0 && <em>{t("de.todayShort")}</em>}
                </div>
                <b dir="auto">{lessonTitle(x.l, x.li)}</b>
                <i /><i className="short" />
              </div>
            );
          })}
        </div>

        <div className="dk-foot">
          <div className="dk-ring">
            <svg viewBox="0 0 64 64" aria-hidden="true">
              <circle cx="32" cy="32" r={R} className="bg" />
              <circle cx="32" cy="32" r={R} className="fg" style={{ strokeDasharray: C, strokeDashoffset: C * (1 - ring / cuN) }} />
            </svg>
            <span><b>{ring}</b>/{cuN}</span>
          </div>
          <div className="dk-meta">
            <b>{coursePct}%</b>
            <small>{t("de.course")} · {doneCount}/{total}</small>
          </div>
          {next && (
            <button type="button" className="dk-go" onClick={onGo}>
              {t("de.continue")}
              <svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" /></svg>
            </button>
          )}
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
          const cur = u.steps.some((l) => l.id === firstOpen);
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

// Bo'lim oxiridagi qo'shimcha bosqichlar: takror → bo'lim sinovi → sandiq
const EXTRA = ["review", "test", "chest"];
const ICON = {
  review: <svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M3.5 12a8.5 8.5 0 1 0 2.6-6.1" /><path d="M3.5 4v4.5H8" /><path d="M12 8v4.2l2.8 1.8" /></svg>,
  test: <svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M7 4h10v5a5 5 0 0 1-10 0z" /><path d="M7 6H4v1.5A3.5 3.5 0 0 0 7.5 11M17 6h3v1.5a3.5 3.5 0 0 1-3.5 3.5" /><path d="M12 14v3.5M8.5 20.5h7" /></svg>,
};

// Sandiq ochilishi: silkinadi, qopqog'i ko'tariladi, nur va sovg'a chiqadi
function ChestOpen({ t, unit, onClose, onOpened }) {
  const [phase, setPhase] = useState("idle"); // idle → shake → open
  const [reward, setReward] = useState(null);
  const [err, setErr] = useState(null);
  const open = async () => {
    if (phase !== "idle") return;
    setPhase("shake");
    const [{ data, error }] = await Promise.all([supabase.rpc("open_unit_chest", { p_unit: unit.id, p_kind: unit.kind || "end" }), new Promise((r) => setTimeout(r, 1100))]);
    if (error) { setErr(error.message); setPhase("idle"); return; }
    setReward(data); setPhase("open"); onOpened?.(data);
  };
  useEffect(() => { const k = (e) => e.key === "Escape" && phase !== "shake" && onClose(); window.addEventListener("keydown", k); return () => window.removeEventListener("keydown", k); }, [phase, onClose]);
  const label = reward && (reward.type === "gems" ? t("ch.gems", { n: reward.n }) : reward.type === "freeze" ? t("ch.freeze") : t("ch.boost", { n: reward.n }));
  return (
    <div className={`ch-ov ${phase}`} role="dialog" aria-modal="true" aria-label={t("ch.title")}>
      <div className="ch-box">
        <small>{t("de.unit", { n: unit.n })} · {t("ch.kicker")}</small>
        <h2>{phase === "open" ? t("ch.got") : unit.kind === "mid" ? t("ch.mid") : t("ch.title")}</h2>
        <button type="button" className="ch-stage" onClick={open} disabled={phase !== "idle"} aria-label={t("ch.tap")}>
          <span className="ch-rays" aria-hidden="true" />
          <span className="ch-sparks" aria-hidden="true">{Array.from({ length: 14 }, (_, i) => <i key={i} style={{ "--a": `${i * 25.7}deg`, "--d": `${(i % 4) * 40}ms` }} />)}</span>
          <span className="ch-art"><span className="ch-lid" aria-hidden="true" /><Chest size={190} /></span>
          {reward && (
            <span className="ch-prize">
              {reward.type === "gems" ? <Gem size={44} /> : reward.type === "freeze"
                ? <svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="#7DD3FC" strokeWidth="2.2" strokeLinecap="round"><path d="M12 2v20M3.3 7l17.4 10M20.7 7 3.3 17M9 4l3 2 3-2M9 20l3-2 3 2" /></svg>
                : <svg viewBox="0 0 24 24" width="44" height="44" fill="#FBBF24"><path d="M13 2 4 14h7l-1 8 9-12h-7z" /></svg>}
              <b>{label}</b>
            </span>
          )}
        </button>
        {err && <p className="ch-err">{err}</p>}
        {phase === "open"
          ? <button type="button" className="ls-btn wide" onClick={onClose} autoFocus>{unit.kind === "mid" ? t("ls.continue") : t("ch.next")}</button>
          : <p className="ch-hint">{t("ch.tap")}</p>}
      </div>
    </div>
  );
}

// Yangi bo'limga o'tish: bo'lim rangidagi parda, katta raqam va nom
function UnitIntro({ t, unit, onDone }) {
  useEffect(() => { const id = setTimeout(onDone, 2600); return () => clearTimeout(id); }, [onDone]);
  return (
    <div className="ui-ov" style={{ "--uc": unit.color }} onClick={onDone} role="status">
      <span className="ui-curtain" aria-hidden="true" />
      <div className="ui-in">
        <span className="ui-num" aria-hidden="true">{String(unit.n).padStart(2, "0")}</span>
        <small>{unit.level} · {t("ui.next")}</small>
        <h2 dir="auto">{unit.title}</h2>
        <span className="ui-line" aria-hidden="true" />
      </div>
    </div>
  );
}

export default function DailyEnglish() {
  const { t } = useI18n();
  const { session, refreshProfile } = useAuth();
  const ws = useWorkspace();
  const L = LANG_WS[ws] || LANG_WS["lang-en"];
  const course = { ws, label: ws in LANG_WS ? t(`lw.title.${L.code}`) : "Daily English", word: L.native, switch: ws in LANG_WS };
  const changeCourse = async (w) => { if (w !== ws && await setWorkspace(w)) { setUnits(null); await refreshProfile(); } };
  const native = useNativeLang();
  const { dict: gl, ready: glReady } = useGlossary(native);
  const glPct = Math.min(100, Math.round((Object.keys(gl).length / 1926) * 100));
  const [picker, setPicker] = useState(false);
  const [units, setUnits] = useState(null);
  const [done, setDone] = useState(new Set());
  const [error, setError] = useState(null);
  const [up, setUp] = useState({});        // unit_id -> unit_progress
  const [chest, setChest] = useState(null); // ochilayotgan sandiq bo'limi
  const [intro, setIntro] = useState(null); // yangi bo'lim animatsiyasi
  const cur = useRef(null);
  const firstOpenRef = useRef(null);
  const titleRef = useRef((u) => u.title);

  useEffect(() => {
    (async () => {
      const { data: track, error: e1 } = await supabase.from("tracks").select("id").eq("slug", L.track).single();
      if (e1) return setError(e1.message);
      const [{ data: lv, error: e2 }, { data: prog }, { data: start }, { data: ups }] = await Promise.all([
        supabase.from("levels").select("id, code, title, sort_order, units(id, title, title_en, title_k, sort_order, lessons(id, title, title_k, topic, sort_order, node, part, xp_reward, is_published))")
          .eq("track_id", track.id).order("sort_order"),
        supabase.from("lesson_progress").select("lesson_id, completed_at").eq("user_id", session.user.id),
        L.code === "en" ? supabase.rpc("daily_start_level") : Promise.resolve({ data: "A1" }),
        supabase.from("unit_progress").select("unit_id, mid_opened_at, review_done_at, test_passed_at, test_best, chest_opened_at, chest_reward").eq("user_id", session.user.id),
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
      setUp(Object.fromEntries((ups || []).map((p) => [p.unit_id, p])));
    })();
  }, [session.user.id, L.track]);

  useEffect(() => {
    if (units && cur.current) cur.current.scrollIntoView({ block: "center", behavior: "instant" });
  }, [units]);

  // Boshqa joyda (dars sahifasida) yangi bo'limga o'tilgan bo'lsa, bir marta animatsiya
  useEffect(() => {
    if (!units?.[0]?.steps || chest) return;
    const u = units.find((x) => x.steps.some((s) => s.id === firstOpenRef.current));
    if (!u) return;
    let seen = null;
    try { seen = localStorage.getItem("de.unitSeen"); localStorage.setItem("de.unitSeen", u.id); } catch { /* */ }
    const ui = units.indexOf(u);
    if (seen && seen !== u.id && ui > 0) setIntro({ id: u.id, n: ui + 1, level: u.level, title: titleRef.current(u), color: COLORS[ui % COLORS.length] });
  }, [units, up, chest]); // eslint-disable-line react-hooks/exhaustive-deps

  const pick = async (code) => { setPicker(false); if (await saveNativeLang(code)) refreshProfile(); };
  const pickerEl = (picker || !native) && <NativePicker current={native} onPick={pick} onClose={native ? () => setPicker(false) : null} />;

  if (error) return <div className="alert error">{error}</div>;
  if (!units) return <div className="loader" />;
  const unitTitle = (u) => gl[u.title_k] || (native === "uz" ? u.title : u.title_en);
  const lessonTitle = (l, i) => gl[l.title_k] || (native === "uz" ? l.title : t("de.lessonN", { n: i + 1 }));

  // Har bo'lim: darslar + takror + sinov + sandiq. Keyingi bo'lim sinovdan o'tilgach ochiladi.
  const isDone = (st) => st.kind === "lesson" ? st.parts.every((x) => done.has(x.id))
    : st.kind === "mid" ? !!up[st.unit]?.mid_opened_at
    : st.kind === "review" ? !!up[st.unit]?.review_done_at
    : st.kind === "test" ? !!up[st.unit]?.test_passed_at : !!up[st.unit]?.chest_opened_at;
  units.forEach((u) => {
    // Duolingo kabi: har tugunda 3 ta dars; tugunlar yarmidan keyin kichik sandiq
    const byNode = new Map();
    u.lessons.forEach((l) => { const k = l.node || l.sort_order; if (!byNode.has(k)) byNode.set(k, []); byNode.get(k).push(l); });
    const nodes = [...byNode.values()].map((ls, ni) => ({ ...ls[0], id: ls[0].id, kind: "lesson", n: ni + 1, parts: ls }));
    const half = Math.ceil(nodes.length / 2);
    u.steps = [...nodes.slice(0, half), { id: `${u.id}:mid`, kind: "mid", unit: u.id }, ...nodes.slice(half),
      ...EXTRA.map((k) => ({ id: `${u.id}:${k}`, kind: k, unit: u.id }))];
  });
  const steps = units.flatMap((u) => u.steps);
  const firstOpen = steps.find((x) => !isDone(x))?.id;
  const flat = units.flatMap((u) => u.lessons.map((l) => l.id));
  const doneCount = flat.filter((x) => done.has(x)).length;
  firstOpenRef.current = firstOpen;
  titleRef.current = unitTitle;

  const onChestOpened = (r) => setUp((m) => ({ ...m, [chest.id]: { ...(m[chest.id] || {}), ...(chest.kind === "mid" ? { mid_opened_at: new Date().toISOString() } : { chest_opened_at: new Date().toISOString(), chest_reward: r }) } }));
  const closeChest = () => {
    setChest(null);
    refreshProfile();
  };
  const endIntro = () => { setIntro(null); setTimeout(() => cur.current?.scrollIntoView({ block: "center", behavior: "smooth" }), 60); };

  return (
    <div className="daily de">
      <div className="de-layout">
      <DeSide t={t} native={native} onLang={() => setPicker(true)} units={units} done={done} firstOpen={firstOpen}
        doneCount={doneCount} total={flat.length} onGo={() => cur.current?.scrollIntoView({ block: "center", behavior: "smooth" })}
        course={course} onCourse={changeCourse} unitTitle={unitTitle} lessonTitle={(l, i) => l.kind === "review" ? t("ut.review") : l.kind === "test" ? t("ut.test") : l.kind === "chest" ? t("ch.title") : l.kind === "mid" ? t("ch.mid") : lessonTitle(l, (l.n || i + 1) - 1)} />
      <div className="de-main">
      {units.length === 0 && <div className="card">{t("de.empty")}</div>}

      {pickerEl}
      {native && glReady && glPct < 98 && L.code === "en" && (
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
          const fog = uDone === 0 && !u.steps.some((l) => l.id === firstOpen);
          const n = u.steps.length;
          const H = PAD * 2 + (n - 1) * STEP;
          const pts = u.steps.map((_, i) => [ROAD_W / 2 + OFFSETS[(i + ui * 2) % OFFSETS.length], H - PAD - i * STEP]);
          // yo'l bo'limning pastki chetidan boshlanib tepasigacha boradi, shunda bo'limlar bir-biriga ulanadi
          const road = [[ROAD_W / 2, H], ...pts, [ROAD_W / 2, 0]];
          const reached = u.steps.reduce((k, l, i) => (isDone(l) || l.id === firstOpen ? i + 2 : k), 0);
          return (
            <section key={u.id} id={`unit-${u.id}`} className={`de-unit${fog ? " fog" : ""}`} style={{ "--uc": color }}>
              <header className="de-chapter">
                <span className="de-ch-n" aria-hidden="true">{String(ui + 1).padStart(2, "0")}</span>
                <div className="de-ch-txt">
                  <small>{u.level} · {t("de.unit", { n: ui + 1 })}</small>
                  <h2 dir="auto">{unitTitle(u)}</h2>
                  <p lang="en">{u.title_en || u.lessons[0]?.topic}</p>
                </div>
                <div className="de-ch-prog">
                  {fog
                    ? <span className="de-ch-lock" title={t("de.locked")}><svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><rect x="5" y="11" width="14" height="10" rx="2.5" /><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" strokeWidth="2.4" /></svg>{t("de.lockedShort")}</span>
                    : <><span className="de-ch-count"><b>{uDone}</b>/{u.lessons.length}</span><span className="de-ch-bar"><i style={{ width: `${(uDone / u.lessons.length) * 100}%` }} /></span></>}
                </div>
              </header>

              <div className="de-path" style={{ height: H }}>
                <svg className="de-road" width={ROAD_W} height={H} viewBox={`0 0 ${ROAD_W} ${H}`} aria-hidden="true">
                  <path className="de-road-bed" d={roadPath(road)} />
                  {reached > 0 && <path className="de-road-done" d={roadPath(road.slice(0, reached))} />}
                  <path className="de-road-dash" d={roadPath(road)} />
                </svg>

                {u.steps.map((l, i) => {
                  const state = isDone(l) ? "done" : l.id === firstOpen ? "open" : "locked";
                  const [x, y] = pts[i];
                  const extra = l.kind !== "lesson";
                  const p = up[u.id];
                  const name = l.kind === "lesson" ? lessonTitle(l, l.n - 1) : l.kind === "review" ? t("ut.review")
                    : l.kind === "test" ? (p?.test_best != null && !p.test_passed_at ? t("ut.testBest", { n: Math.round(p.test_best * 100) }) : t("ut.test"))
                    : l.kind === "mid" ? t("ch.mid") : t("ch.title");
                  const isChest = l.kind === "chest" || l.kind === "mid";
                  const partsDone = l.kind === "lesson" ? l.parts.filter((x) => done.has(x.id)).length : 0;
                  const nextPart = l.kind === "lesson" ? (l.parts.find((x) => !done.has(x.id)) || l.parts[0]) : null;
                  const icon = isChest
                    ? <span className={`de-chest-ic${state === "done" ? " opened" : ""}${l.kind === "mid" ? " mini" : ""}`}><Chest size={l.kind === "mid" ? (state === "open" ? 76 : 64) : state === "open" ? 92 : 78} /></span>
                    : state === "done"
                      ? <svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" strokeWidth="3.2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7" /></svg>
                      : extra ? ICON[l.kind]
                        : state === "locked"
                          ? <svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor"><rect x="5" y="11" width="14" height="10" rx="2.5" /><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" strokeWidth="2.4" /></svg>
                          : <svg viewBox="0 0 24 24" width="32" height="32" fill="currentColor"><path d="M12 2.8l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 16.8l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z" /></svg>;
                  const RR = 46, RC = 2 * Math.PI * RR;
                  const node = (
                    <span className={`de-node ${state} k-${isChest ? "chest" : l.kind}`}>
                      {icon}
                      {l.kind === "lesson" && l.parts.length > 1 && state !== "locked" && (
                        <svg className="de-ring" viewBox="0 0 100 100" aria-hidden="true">
                          <circle cx="50" cy="50" r={RR} className="bg" />
                          <circle cx="50" cy="50" r={RR} className="fg" style={{ strokeDasharray: RC, strokeDashoffset: RC * (1 - partsDone / l.parts.length) }} />
                        </svg>
                      )}
                    </span>
                  );
                  const label = `${name}: ${state === "done" ? t("de.again") : t("de.start")}`;
                  let el;
                  if (state === "locked") el = <span className="de-node-wrap" title={extra ? t("ut.locked") : t("de.locked")}>{node}</span>;
                  else if (isChest) el = <button type="button" className="de-node-wrap" aria-label={name} onClick={() => setChest({ id: u.id, n: ui + 1, kind: l.kind === "mid" ? "mid" : "end" })} disabled={state === "done"}>{node}</button>;
                  else el = <Link to={extra ? `/daily/unit/${u.id}/${l.kind}` : `/daily/lesson/${nextPart.id}`} className="de-node-wrap" aria-label={label}>{node}</Link>;
                  return (
                    <div key={l.id} className={`de-step${extra ? ` x-${isChest ? "chest" : l.kind}` : ""}`} style={{ left: `calc(50% + ${x - ROAD_W / 2}px)`, top: y }} ref={state === "open" ? cur : null}>
                      {state === "open" && <span className={`de-start${x >= ROAD_W / 2 ? " to-left" : ""}`}>{isChest ? t("ch.tap") : l.kind === "test" ? t("ut.testGo") : l.kind === "lesson" && partsDone > 0 ? t("de.partN", { n: partsDone + 1, m: l.parts.length }) : t("de.start")}</span>}
                      {el}
                      <span className={`de-label ${state}`} dir="auto">{name}{l.kind === "lesson" && state === "open" && l.parts.length > 1 ? ` · ${partsDone}/${l.parts.length}` : ""}</span>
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
      {chest && <ChestOpen t={t} unit={chest} onClose={closeChest} onOpened={onChestOpened} />}
      {intro && <UnitIntro t={t} unit={intro} onDone={endIntro} />}
      <DeToc t={t} units={units} done={done} firstOpen={firstOpen} unitTitle={unitTitle} />
      </div>
    </div>
  );
}
