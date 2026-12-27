// Digital SAT bo'limi (Reading and Writing yoki Math): 1-modul → server 2-modulni tanlaydi (oson/qiyin) → natija.
// Javoblar serverda tekshiriladi (sat_route, sat_submit). Math'da Desmos kalkulyatori (kalit bo'lsa) va formulalar varag'i.
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link } from "react-router-dom";
import katex from "katex";
import "katex/dist/katex.min.css";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import { HeroDecor } from "../components/MockCards";
import ExamCheck, { FsGuard } from "../components/ExamCheck";
import { exitFs } from "../lib/fullscreen";

const LETTERS = ["A", "B", "C", "D"];
const SEC_NAME = { rw: "Reading and Writing", math: "Math" };
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

// Matn: $...$ va $$...$$ — KaTeX, <u>...</u> — tagiga chizilgan, <b>...</b> — qalin, \n — yangi qator
function renderRich(text) {
  if (!text) return "";
  const parts = []; let i = 0; const s = String(text);
  const re = /\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g; let m;
  while ((m = re.exec(s))) {
    parts.push({ t: s.slice(i, m.index) });
    parts.push({ m: m[1] ?? m[2], block: m[1] != null });
    i = m.index + m[0].length;
  }
  parts.push({ t: s.slice(i) });
  return parts.map((p) => {
    if (p.m != null) {
      try { return katex.renderToString(p.m, { displayMode: p.block, throwOnError: false }); } catch { return esc(p.m); }
    }
    return esc(p.t).replace(/&lt;(\/?)(u|b)&gt;/g, "<$1$2>").replace(/\n/g, "<br/>");
  }).join("");
}
export function Rich({ text, as: Tag = "span", className }) {
  const html = useMemo(() => renderRich(text), [text]);
  return <Tag className={className} dangerouslySetInnerHTML={{ __html: html }} />;
}

function fmt(sec) { const m = Math.floor(sec / 60), s = sec % 60; return `${m}:${String(s).padStart(2, "0")}`; }

async function loadModules(examId) {
  const { data, error } = await supabase.from("exam_sections")
    .select("id, sort_order, title, content, exam_items(sort_order, exercise:exercises(id, type, prompt, content))")
    .eq("exam_id", examId).order("sort_order");
  if (error) throw error;
  const mods = {};
  for (const s of data || []) {
    mods[s.sort_order] = { ...s, items: [...s.exam_items].sort((a, b) => a.sort_order - b.sort_order).map((x) => x.exercise) };
  }
  return mods;
}

export default function SatTest({ test, mock, onMockDone, onExitMock }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [mods, setMods] = useState(null);
  const [err, setErr] = useState(null);
  const [stage, setStage] = useState(mock ? "m1" : "intro"); // intro | m1 | between | m2 | sending | result
  const [m2, setM2] = useState(null);
  const [answers, setAnswers] = useState({});
  const [marked, setMarked] = useState(() => new Set());
  const [result, setResult] = useState(null);
  const sec = test.section;

  useEffect(() => { loadModules(test.id).then(setMods).catch((e) => setErr(e.message)); }, [test.id]);

  const finishM1 = useCallback(async () => {
    setStage("between");
    const ids = new Set(mods[1].items.map((x) => x.id));
    const a1 = Object.fromEntries(Object.entries(answers).filter(([k]) => ids.has(k)));
    const { data, error } = await supabase.rpc("sat_route", { p_exam: test.id, p_answers: a1 });
    if (error) { setErr(error.message); return; }
    setM2(data.module);
    setTimeout(() => setStage("m2"), 1600);
  }, [mods, answers, test.id]);

  const finishM2 = useCallback(async () => {
    setStage("sending");
    const ids = new Set([...mods[1].items, ...mods[m2].items].map((x) => x.id));
    const all = Object.fromEntries(Object.entries(answers).filter(([k]) => ids.has(k)));
    const { data, error } = await supabase.rpc("sat_submit", { p_exam: test.id, p_answers: all });
    if (error) { setErr(error.message); setStage("m2"); return; }
    refreshProfile?.();
    if (mock) { onMockDone?.(data); return; }
    exitFs(); setResult(data); setStage("result");
  }, [mods, m2, answers, test.id, mock, onMockDone, refreshProfile]);

  if (err) return <div className="alert error">{err}</div>;
  if (!mods) return <div className="loader" />;
  const m1 = mods[1];

  if (stage === "intro") return (
    <div className={`practice pt sat-intro pt-${sec}`}>
      <header className={`spx-hero t-${sec} pt-hero`}>
        <HeroDecor tone={sec} mark={sec === "math" ? "MATH" : "R&W"} />
        <div className="spx-hero-txt">
          <Link to="/practice" className="spx-ws">← {t("pt.back")}</Link>
          <h1>{test.number}. {test.title}</h1>
          <div className="pt-chips">
            <span><small>{t("sat.modules")}</small>2</span>
            <span><small>{t("rt.questions")}</small>{m1.items.length * 2}</span>
            <span><small>{t("sp.min")}</small>{(m1.content?.time || 32) * 2}</span>
          </div>
        </div>
      </header>
      <ExamCheck section="reading" onStart={() => { setAnswers({}); setMarked(new Set()); setStage("m1"); }} info={<>
        <p>{t(sec === "math" ? "sat.intro.math" : "sat.intro.rw")}</p>
        <div className="rt-intro-meta">
          <span><b>2</b> {t("sat.modules")}</span>
          <span><b>{m1.items.length * 2}</b> {t("rt.questions")}</span>
          <span><b>{(m1.content?.time || 32) * 2}</b> {t("sp.min")}</span>
        </div>
        <p className="sat-adapt">{t("sat.adaptNote")}</p>
        {sec === "rw" && <p className="sat-adapt">{t("sat.fictionNote")}</p>}
      </>} />
    </div>
  );
  if (stage === "result") return <SatResult test={test} mods={mods} m2={result.hard ? 3 : 2} answers={answers} result={result}
    onRetry={() => { setAnswers({}); setMarked(new Set()); setResult(null); setM2(null); setStage("intro"); }} />;

  // Imtihon davomida bitta FsGuard (modullar orasida ham to'liq ekran saqlanadi); mock'da u tashqarida
  const mod = stage === "m1" ? m1 : mods[m2];
  return (
    <>
      {!mock && <FsGuard />}
      {(stage === "between" || stage === "sending") ? (
        <div className="sat-wait" role="status">
          <div className="sat-wait-ring" aria-hidden="true" />
          <h2>{stage === "between" ? t("sat.toM2") : t("sat.scoring")}</h2>
          <p>{stage === "between" ? t("sat.toM2Note") : t("sat.scoringNote")}</p>
        </div>
      ) : (
        <ModuleView key={stage} sec={sec} test={test} mod={mod} modNo={stage === "m1" ? 1 : 2}
          answers={answers} setAnswers={setAnswers} marked={marked} setMarked={setMarked}
          onFinish={stage === "m1" ? finishM1 : finishM2} onExit={mock ? onExitMock : () => { exitFs(); setStage("intro"); }} />
      )}
    </>
  );
}

/* ---------------- Modul ekrani ---------------- */
function ModuleView({ sec, test, mod, modNo, answers, setAnswers, marked, setMarked, onFinish, onExit }) {
  const { t } = useI18n();
  const items = mod.items;
  const total = (mod.content?.time || (sec === "math" ? 35 : 32)) * 60;
  const [left, setLeft] = useState(total);
  const [hideTimer, setHideTimer] = useState(false);
  const [idx, setIdx] = useState(0); // items.length = tekshirish sahifasi
  const [nav, setNav] = useState(false);
  const [elim, setElim] = useState(false);
  const [struck, setStruck] = useState({});
  const [calc, setCalc] = useState(false);
  const [ref, setRef] = useState(false);
  const [confirmExit, setConfirmExit] = useState(false);
  const done = useRef(false);
  const finish = useCallback(() => { if (done.current) return; done.current = true; onFinish(); }, [onFinish]);

  useEffect(() => {
    const id = setInterval(() => setLeft((l) => (l <= 1 ? 0 : l - 1)), 1000);
    return () => clearInterval(id);
  }, []);
  useEffect(() => { if (left === 0) finish(); }, [left, finish]);

  const q = items[idx];
  const review = idx >= items.length;
  const answered = (it) => answers[it.id] != null && String(answers[it.id]).trim() !== "";
  const setAns = (id, v) => setAnswers((a) => ({ ...a, [id]: v }));
  const toggleMark = (id) => setMarked((m) => { const n = new Set(m); n.has(id) ? n.delete(id) : n.add(id); return n; });
  const warn = left <= 300;

  return (
    <div className={`sat ${sec}`}>
      <header className="sat-bar">
        <div className="sat-bar-l">
          <b>{SEC_NAME[sec]}</b>
          <span>{t("sat.moduleN", { n: modNo })}</span>
        </div>
        <div className={`sat-timer ${warn ? "warn" : ""}`} role="timer" aria-live={warn ? "polite" : "off"}>
          {!hideTimer && <span>{fmt(left)}</span>}
          <button onClick={() => setHideTimer((h) => !h)}>{hideTimer ? t("sat.show") : t("sat.hide")}</button>
        </div>
        <div className="sat-bar-r">
          {sec === "math" && <button className={`sat-tool ${calc ? "on" : ""}`} onClick={() => setCalc((c) => !c)} aria-pressed={calc}>
            <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2" fill="none" stroke="currentColor" strokeWidth="2" /><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2" stroke="currentColor" strokeWidth="2" strokeLinecap="round" /></svg>
            {t("sat.calc")}</button>}
          {sec === "math" && <button className={`sat-tool ${ref ? "on" : ""}`} onClick={() => setRef((r) => !r)} aria-pressed={ref}>
            <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 4h12l4 4v12H4z M8 10h8M8 14h8M8 18h5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinejoin="round" /></svg>
            {t("sat.ref")}</button>}
          <button className="sat-tool" onClick={() => setConfirmExit(true)}>{t("sat.exit")}</button>
        </div>
      </header>

      <div className={`sat-body ${calc ? "with-calc" : ""}`}>
        {sec === "math" && <CalcPanel open={calc} onClose={() => setCalc(false)} />}
        <main className="sat-main">
          {review ? (
            <ReviewPage items={items} answered={answered} marked={marked} onGo={(i) => setIdx(i)} modNo={modNo} sec={sec} />
          ) : (
            <Question key={q.id} q={q} n={idx + 1} sec={sec} value={answers[q.id] ?? ""} onAnswer={(v) => setAns(q.id, v)}
              marked={marked.has(q.id)} onMark={() => toggleMark(q.id)} elim={elim} onElim={() => setElim((e) => !e)}
              struck={struck[q.id] || []} setStruck={(arr) => setStruck((s) => ({ ...s, [q.id]: arr }))} />
          )}
        </main>
      </div>

      <footer className="sat-foot">
        <span className="sat-foot-name">{test.title}</span>
        {!review && (
          <button className="sat-qnav" onClick={() => setNav(true)} aria-haspopup="dialog">
            {t("sat.qOf", { i: idx + 1, n: items.length })}
            <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="m6 15 6-6 6 6" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" /></svg>
          </button>
        )}
        <div className="sat-foot-btns">
          {idx > 0 && <button className="sat-btn ghost" onClick={() => setIdx(idx - 1)}>{t("sat.back")}</button>}
          {review
            ? <button className="sat-btn" onClick={finish}>{modNo === 1 ? t("sat.nextModule") : t("sat.submit")}</button>
            : <button className="sat-btn" onClick={() => setIdx(idx + 1)}>{t("sat.next")}</button>}
        </div>
      </footer>

      {nav && (
        <div className="sat-pop-bg" onClick={() => setNav(false)}>
          <div className="sat-pop" role="dialog" aria-modal="true" aria-label={t("sat.navTitle")} onClick={(e) => e.stopPropagation()}>
            <div className="sat-pop-head"><b>{t("sat.navTitle", { n: modNo })}</b><button onClick={() => setNav(false)} aria-label={t("de.close")}>✕</button></div>
            <Legend />
            <Grid items={items} answered={answered} marked={marked} current={idx} onGo={(i) => { setIdx(i); setNav(false); }} />
            <button className="sat-btn ghost sat-pop-review" onClick={() => { setIdx(items.length); setNav(false); }}>{t("sat.goReview")}</button>
          </div>
        </div>
      )}
      {ref && <RefSheet onClose={() => setRef(false)} />}
      {confirmExit && (
        <div className="lp-modal-bg" onClick={() => setConfirmExit(false)}>
          <div className="lp-modal vs-quit" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <h3>{t("sat.exitTitle")}</h3><p>{t("sat.exitText")}</p>
            <div className="vs-quit-btns">
              <button className="btn primary" onClick={() => setConfirmExit(false)}>{t("vc.keep")}</button>
              <button className="btn outline" onClick={onExit}>{t("sat.exit")}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function Legend() {
  const { t } = useI18n();
  return (
    <div className="sat-legend">
      <span><i className="cur" />{t("sat.lg.current")}</span>
      <span><i className="un" />{t("sat.lg.unanswered")}</span>
      <span><i className="mk" />{t("sat.lg.marked")}</span>
    </div>
  );
}
function Grid({ items, answered, marked, current, onGo }) {
  return (
    <div className="sat-grid">
      {items.map((it, i) => (
        <button key={it.id} onClick={() => onGo(i)} aria-label={`${i + 1}`}
          className={[answered(it) ? "ans" : "", marked.has(it.id) ? "mk" : "", i === current ? "cur" : ""].join(" ")}>
          {i + 1}
        </button>
      ))}
    </div>
  );
}
function ReviewPage({ items, answered, marked, onGo, modNo, sec }) {
  const { t } = useI18n();
  const un = items.filter((x) => !answered(x)).length;
  return (
    <div className="sat-review">
      <h2>{t("sat.checkTitle")}</h2>
      <p>{t("sat.checkText")}</p>
      {un > 0 && <p className="sat-review-warn">{t("sat.unanswered", { n: un })}</p>}
      <div className="sat-review-box">
        <div className="sat-review-head"><b>{SEC_NAME[sec]} · {t("sat.moduleN", { n: modNo })}</b><Legend /></div>
        <Grid items={items} answered={answered} marked={marked} current={-1} onGo={onGo} />
      </div>
    </div>
  );
}

/* ---------------- Savol ---------------- */
function Question({ q, n, sec, value, onAnswer, marked, onMark, elim, onElim, struck, setStruck }) {
  const { t } = useI18n();
  const c = q.content || {};
  const spr = c.kind === "spr";
  const toggleStrike = (i) => setStruck(struck.includes(i) ? struck.filter((x) => x !== i) : [...struck, i]);
  const head = (
    <div className="sat-qhead">
      <span className="sat-qnum">{n}</span>
      <button className={`sat-mark ${marked ? "on" : ""}`} onClick={onMark} aria-pressed={marked}>
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 3h12v18l-6-4-6 4z" fill={marked ? "currentColor" : "none"} stroke="currentColor" strokeWidth="2" strokeLinejoin="round" /></svg>
        {t("sat.mark")}
      </button>
      {!spr && <button className={`sat-elim ${elim ? "on" : ""}`} onClick={onElim} aria-pressed={elim} title={t("sat.elim")}><s>ABC</s></button>}
    </div>
  );
  const choices = !spr && (
    <div className="sat-opts" role="radiogroup" aria-label={t("sat.choices")}>
      {(c.options || []).map((o, i) => {
        const L = LETTERS[i]; const off = struck.includes(i);
        return (
          <div key={L} className={`sat-opt-row ${off ? "off" : ""}`}>
            <button role="radio" aria-checked={value === L} className={`sat-opt ${value === L ? "on" : ""}`}
              onClick={() => { if (off) toggleStrike(i); onAnswer(value === L ? "" : L); }}>
              <span className="sat-letter">{L}</span><Rich text={o} className="sat-opt-t" />
            </button>
            {elim && <button className="sat-strike" onClick={() => { toggleStrike(i); if (!off && value === L) onAnswer(""); }}
              aria-label={off ? t("sat.undo") : `${t("sat.elim")} ${L}`}>{off ? t("sat.undo") : <s>{L}</s>}</button>}
          </div>
        );
      })}
    </div>
  );
  if (sec === "rw") return (
    <div className="sat-split">
      <section className="sat-passage" aria-label={t("sat.passage")}>
        {c.table && <DataTable table={c.table} />}
        <Rich as="div" text={c.passage} className="sat-ptext" />
      </section>
      <section className="sat-qside">
        {head}
        <Rich as="p" text={c.question} className="sat-qtext" />
        {choices}
      </section>
    </div>
  );
  return (
    <div className="sat-math-q">
      {head}
      {spr && <p className="sat-spr-note">{t("sat.sprNote")}</p>}
      <Rich as="div" text={c.question} className="sat-qtext" />
      {spr ? <SprInput value={value} onChange={onAnswer} /> : choices}
    </div>
  );
}
export function DataTable({ table }) {
  return (
    <figure className="sat-table">
      {table.title && <figcaption>{table.title}</figcaption>}
      <table>
        <thead><tr>{table.cols.map((h) => <th key={h} scope="col">{h}</th>)}</tr></thead>
        <tbody>{table.rows.map((r, i) => <tr key={i}>{r.map((v, j) => (j === 0 ? <th key={j} scope="row">{v}</th> : <td key={j}>{v}</td>))}</tr>)}</tbody>
      </table>
    </figure>
  );
}
export function SprInput({ value, onChange }) {
  const { t } = useI18n();
  const max = String(value).startsWith("-") ? 6 : 5;
  const clean = (v) => v.replace(/[^0-9./-]/g, "").slice(0, String(v).startsWith("-") ? 6 : 5);
  const neg = String(value).startsWith("-"); const v = neg ? String(value).slice(1) : String(value);
  const preview = /^\d+\/\d+$/.test(v) ? `$${neg ? "-" : ""}\\dfrac{${v.split("/")[0]}}{${v.split("/")[1]}}$` : String(value);
  return (
    <div className="sat-spr">
      <input value={value} onChange={(e) => onChange(clean(e.target.value))} inputMode="decimal" maxLength={max} aria-label={t("sat.yourAnswer")} autoComplete="off" />
      <div className="sat-spr-prev"><span>{t("sat.preview")}</span>{value ? <Rich text={preview} /> : <i>—</i>}</div>
    </div>
  );
}

/* ---------------- Kalkulyator (Desmos yoki o'zimizniki) ---------------- */
let desmosKey; let desmosLoading;
async function getDesmosKey() {
  if (desmosKey !== undefined) return desmosKey;
  const { data } = await supabase.from("app_config").select("value").eq("key", "desmos_api_key").maybeSingle();
  desmosKey = data?.value || null;
  return desmosKey;
}
function loadDesmos(key) {
  if (window.Desmos) return Promise.resolve(window.Desmos);
  if (!desmosLoading) desmosLoading = new Promise((res, rej) => {
    const s = document.createElement("script");
    s.src = `https://www.desmos.com/api/v1.11/calculator.js?apiKey=${encodeURIComponent(key)}`;
    s.onload = () => res(window.Desmos); s.onerror = rej; document.head.appendChild(s);
  });
  return desmosLoading;
}
function CalcPanel({ open, onClose }) {
  const { t } = useI18n();
  const [mode, setMode] = useState(null); // desmos | basic
  const host = useRef(null); const calc = useRef(null);
  useEffect(() => {
    if (!open || mode) return;
    getDesmosKey().then((k) => {
      if (!k) { setMode("basic"); return; }
      loadDesmos(k).then(() => setMode("desmos")).catch(() => setMode("basic"));
    });
  }, [open, mode]);
  useEffect(() => {
    if (mode === "desmos" && host.current && !calc.current && window.Desmos) {
      calc.current = window.Desmos.GraphingCalculator(host.current, { keypad: true, expressions: true, settingsMenu: false, zoomButtons: true });
    }
  }, [mode]);
  useEffect(() => () => { calc.current?.destroy?.(); calc.current = null; }, []);
  return (
    <aside className={`sat-calc ${open ? "open" : ""}`} aria-hidden={!open} aria-label={t("sat.calc")}>
      <div className="sat-calc-head"><b>{mode === "desmos" ? "Desmos" : t("sat.calc")}</b><button onClick={onClose} aria-label={t("de.close")}>✕</button></div>
      {mode === "desmos" && <div ref={host} className="sat-desmos" />}
      {mode === "basic" && <BasicCalc />}
      {!mode && <div className="loader" />}
    </aside>
  );
}

// Oddiy ilmiy kalkulyator (Desmos kaliti bo'lmasa)
function evaluate(src, deg) {
  const s = src.replace(/×/g, "*").replace(/÷/g, "/").replace(/π/g, "pi").replace(/√/g, "sqrt").replace(/\s+/g, "");
  let i = 0;
  const peek = () => s[i];
  const num = () => { const m = /^(\d+\.?\d*|\.\d+)(e[+-]?\d+)?/i.exec(s.slice(i)); if (!m) throw 0; i += m[0].length; return parseFloat(m[0]); };
  const FN = { sqrt: Math.sqrt, abs: Math.abs, ln: Math.log, log: Math.log10,
    sin: (x) => Math.sin(deg ? x * Math.PI / 180 : x), cos: (x) => Math.cos(deg ? x * Math.PI / 180 : x), tan: (x) => Math.tan(deg ? x * Math.PI / 180 : x) };
  function atom() {
    if (peek() === "(") { i++; const v = expr(); if (peek() !== ")") throw 0; i++; return v; }
    if (peek() === "-") { i++; return -factor(); }
    if (peek() === "+") { i++; return factor(); }
    const m = /^[a-z]+/.exec(s.slice(i));
    if (m) {
      const w = m[0]; i += w.length;
      if (w === "pi") return Math.PI; if (w === "e") return Math.E;
      if (FN[w]) { if (peek() !== "(") throw 0; i++; const v = expr(); if (peek() !== ")") throw 0; i++; return FN[w](v); }
      throw 0;
    }
    return num();
  }
  function factor() {
    let b = atom();
    if (peek() === "!") { i++; let r = 1; for (let k = 2; k <= b; k++) r *= k; b = r; }
    if (peek() === "^") { i++; return Math.pow(b, factor()); }
    return b;
  }
  function term() {
    let v = factor();
    for (;;) {
      if (peek() === "*") { i++; v *= factor(); }
      else if (peek() === "/") { i++; v /= factor(); }
      else if (peek() === "(" || /[a-z0-9.]/.test(peek() || "")) v *= factor(); // 2pi, 3(4)
      else return v;
    }
  }
  function expr() { let v = term(); for (;;) { if (peek() === "+") { i++; v += term(); } else if (peek() === "-") { i++; v -= term(); } else return v; } }
  const v = expr(); if (i !== s.length || !Number.isFinite(v)) throw 0;
  return Math.round(v * 1e10) / 1e10;
}
function BasicCalc() {
  const { t } = useI18n();
  const [x, setX] = useState("");
  const [deg, setDeg] = useState(true);
  const [hist, setHist] = useState([]);
  const [bad, setBad] = useState(false);
  const run = () => { try { const v = evaluate(x, deg); setHist((h) => [{ e: x, v }, ...h].slice(0, 8)); setX(String(v)); setBad(false); } catch { setBad(true); } };
  const keys = ["7", "8", "9", "÷", "sqrt(", "4", "5", "6", "×", "^", "1", "2", "3", "-", "(", "0", ".", "π", "+", ")"];
  return (
    <div className="bc">
      <ul className="bc-hist">{hist.map((h, i) => <li key={i}><button onClick={() => setX(h.e)}>{h.e}</button><b>= {h.v}</b></li>)}</ul>
      <input className={`bc-in ${bad ? "bad" : ""}`} value={x} onChange={(e) => { setX(e.target.value); setBad(false); }} onKeyDown={(e) => e.key === "Enter" && run()} aria-label={t("sat.calc")} spellCheck={false} autoComplete="off" />
      <div className="bc-fn">
        {["sin(", "cos(", "tan(", "log(", "ln(", "abs("].map((k) => <button key={k} onClick={() => setX((v) => v + k)}>{k.slice(0, -1)}</button>)}
        <button className={deg ? "on" : ""} onClick={() => setDeg((d) => !d)}>{deg ? "DEG" : "RAD"}</button>
      </div>
      <div className="bc-keys">
        {keys.map((k) => <button key={k} onClick={() => setX((v) => v + k)}>{k === "sqrt(" ? "√" : k}</button>)}
        <button className="wide" onClick={() => setX((v) => v.slice(0, -1))}>⌫</button>
        <button onClick={() => { setX(""); setBad(false); }}>C</button>
        <button className="eq" onClick={run}>=</button>
      </div>
      <p className="bc-note">{t("sat.calcNote")}</p>
    </div>
  );
}

function RefSheet({ onClose }) {
  const { t } = useI18n();
  const F = [
    ["Circle", "$A = \\pi r^2$, $C = 2\\pi r$"], ["Rectangle", "$A = \\ell w$"], ["Triangle", "$A = \\tfrac{1}{2}bh$"],
    ["Right triangle", "$c^2 = a^2 + b^2$"], ["Rectangular prism", "$V = \\ell w h$"], ["Cylinder", "$V = \\pi r^2 h$"],
    ["Sphere", "$V = \\tfrac{4}{3}\\pi r^3$"], ["Cone", "$V = \\tfrac{1}{3}\\pi r^2 h$"], ["Pyramid", "$V = \\tfrac{1}{3}\\ell w h$"],
  ];
  return (
    <div className="sat-ref" role="dialog" aria-label={t("sat.ref")}>
      <div className="sat-calc-head"><b>{t("sat.ref")}</b><button onClick={onClose} aria-label={t("de.close")}>✕</button></div>
      <div className="sat-ref-grid">
        {F.map(([n, f]) => <div key={n} className="sat-ref-f"><small>{n}</small><Rich text={f} /></div>)}
      </div>
      <p><Rich text={"Special right triangles: $30^\\circ$-$60^\\circ$-$90^\\circ$ with sides $x$, $x\\sqrt{3}$, $2x$; $45^\\circ$-$45^\\circ$-$90^\\circ$ with sides $s$, $s$, $s\\sqrt{2}$."} /></p>
      <p><Rich text={"The number of degrees of arc in a circle is 360. The number of radians of arc in a circle is $2\\pi$. The sum of the measures in degrees of the angles of a triangle is 180."} /></p>
    </div>
  );
}

/* ---------------- Natija ---------------- */
export function SatResult({ test, mods, m2, answers, result, onRetry }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(null);
  const byId = Object.fromEntries((result.results || []).map((r) => [r.exercise_id, r]));
  const groups = [[1, mods[1].items], [2, mods[m2].items]];
  return (
    <div className="practice sat-res">
      <Link to="/practice" className="back-link">← {t("pt.back")}</Link>
      <section className="sat-score">
        <div>
          <span className={`sec ${test.section}`}>{t(`sp.${test.section}`)}</span>
          <h1>{test.number}. {test.title}</h1>
          <p>{result.hard ? t("sat.routeHard") : t("sat.routeEasy")}</p>
        </div>
        <div className="sat-score-num"><b>{result.score}</b><span>200–800</span></div>
      </section>
      <div className="sat-res-stats">
        <div><b>{result.raw}/{result.max}</b><span>{t("sat.correctAll")}</span></div>
        <div><b>{result.m1}/{mods[1].items.length}</b><span>{t("sat.moduleN", { n: 1 })}</span></div>
        <div><b>{result.m2}/{mods[m2].items.length}</b><span>{t("sat.moduleN", { n: 2 })}</span></div>
        {(result.xp > 0 || result.gems > 0) && <div><b>+{result.xp} XP{result.gems ? ` · +${result.gems} 💎` : ""}</b><span>{t("sat.reward")}</span></div>}
      </div>
      <section className="sat-domains">
        <h2>{t("sat.byDomain")}</h2>
        {Object.entries(result.domains || {}).map(([d, v]) => (
          <div key={d} className="sat-dom">
            <span>{d}</span>
            <div className="sat-dom-bar"><i style={{ width: `${(v.c / v.n) * 100}%` }} /></div>
            <b>{v.c}/{v.n}</b>
          </div>
        ))}
      </section>
      {groups.map(([no, items]) => (
        <section key={no} className="sat-ans">
          <h2>{t("sat.moduleN", { n: no })}</h2>
          <ol>
            {items.map((q, i) => {
              const r = byId[q.id]; const key = `${no}-${i}`;
              return (
                <li key={q.id} className={r?.correct ? "ok" : "bad"}>
                  <button onClick={() => setOpen(open === key ? null : key)} aria-expanded={open === key}>
                    <span className="n">{i + 1}</span>
                    <span className="mark" aria-hidden="true">{r?.correct ? "✓" : "✕"}</span>
                    <span className="d">{q.content?.domain}</span>
                    <span className="you">{t("sat.you")}: <b>{answers[q.id] || "—"}</b></span>
                    <span className="right">{t("sat.right")}: <b>{String(r?.correct_answer ?? "")}</b></span>
                  </button>
                  {open === key && (
                    <div className="sat-ans-body">
                      {q.content?.table && <DataTable table={q.content.table} />}
                      {q.content?.passage && <Rich as="div" text={q.content.passage} className="sat-ptext" />}
                      <Rich as="p" text={q.content?.question} className="sat-qtext" />
                      {q.content?.options && <ul className="sat-ans-opts">{q.content.options.map((o, j) => (
                        <li key={j} className={LETTERS[j] === r?.correct_answer ? "right" : LETTERS[j] === answers[q.id] ? "wrong" : ""}><b>{LETTERS[j]}</b> <Rich text={o} /></li>
                      ))}</ul>}
                      {r?.explanation && <div className="sat-expl"><b>{t("sat.why")}</b> <Rich text={r.explanation} /></div>}
                    </div>
                  )}
                </li>
              );
            })}
          </ol>
        </section>
      ))}
      <button className="btn big primary" onClick={onRetry}>{t("sat.retry")}</button>
    </div>
  );
}
