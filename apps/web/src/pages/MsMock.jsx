// Milliy sertifikat · Matematika Full Mock: 45 topshiriq, 150 daqiqa.
// 1–32 yopiq test (A–D), 33–35 moslashtirish (A–F), 36–45 ochiq javobli (a va b qism).
// Javoblar serverda tekshiriladi (msm_mock_submit). Ochiq javobning son qiymatini sayt hisoblab yuboradi (lib/mathexpr).
import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard } from "../components/ExamCheck";
import { exitFs } from "../lib/fullscreen";
import { parseAnswer } from "../lib/mathexpr";
import { Rich } from "./SatTest";

const L4 = ["A", "B", "C", "D"];
const L6 = ["A", "B", "C", "D", "E", "F"];
const SAVE = (id) => `mocklify.msmock.${id}`;

function fmt(sec) {
  const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
  return `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}
const filled = (v) => (Array.isArray(v) ? v.some((x) => String(x || "").trim()) : !!String(v || "").trim());
const full = (v) => (Array.isArray(v) ? v.every((x) => String(x || "").trim()) : !!String(v || "").trim());

export default function MsMockList() {
  const { t } = useI18n();
  const [list, setList] = useState(null);
  const [open, setOpen] = useState(null);
  const load = () => supabase.rpc("msm_mocks").then(({ data }) => setList(data || []));
  useEffect(() => { load(); }, []);
  if (open) return <MockRun mock={open} onClose={() => { setOpen(null); load(); }} />;
  return (
    <div className="practice cm">
      <header className="sp-head">
        <h1>Full Mock</h1>
        <p>{t("msmk.sub")}</p>
        <Link to="/profile" className="sp-ws">{t("msm.ws")} · {t("cf.change")}</Link>
      </header>
      <div className="cm-flow" aria-hidden="true">
        <span className="cm-step k-rw"><b>1–32</b>{t("msmk.closed")}<small>A–D</small></span>
        <span className="cm-step k-break"><b>33–35</b>{t("msmk.match")}<small>A–F</small></span>
        <span className="cm-step k-math"><b>36–45</b>{t("msmk.open")}<small>a) · b)</small></span>
      </div>
      {!list && <div className="loader" />}
      {list && list.length === 0 && <div className="empty">{t("msmk.none")}</div>}
      <div className="cm-grid">
        {list?.map((m) => (
          <button key={m.id} className="cm-card" onClick={() => setOpen(m)}>
            <span className="cm-num">{mockName(m)}</span>
            <b>{m.title}</b>
            <span className="cm-meta">{t("msmk.meta", { min: m.duration })}{m.tries > 0 && <> · {t("cm.tries", { n: m.tries })}</>}</span>
            {m.source && <span className="cm-meta">{t("msmk.source", { s: m.source })}</span>}
            {m.best != null ? <span className="cm-best">{m.best}/{m.max}</span> : <span className="cm-go">{t("cm.start")}</span>}
          </button>
        ))}
      </div>
    </div>
  );
}

function MockRun({ mock, onClose }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [items, setItems] = useState(null);
  const [err, setErr] = useState(null);
  const [stage, setStage] = useState("check"); // check | exam | sending | failed | result
  const [answers, setAnswers] = useState({});
  const [endsAt, setEndsAt] = useState(null);
  const [result, setResult] = useState(null);
  const saved = useRef(null);

  useEffect(() => {
    supabase.from("exam_sections")
      .select("sort_order, exam_items(sort_order, exercise:exercises(id, type, content))")
      .eq("exam_id", mock.id).order("sort_order")
      .then(({ data, error }) => {
        if (error) { setErr(error.message); return; }
        const all = (data || []).flatMap((s) => [...s.exam_items].sort((a, b) => a.sort_order - b.sort_order).map((x) => x.exercise));
        setItems(all);
      });
    try {
      const s = JSON.parse(localStorage.getItem(SAVE(mock.id)) || "null");
      if (s && s.endsAt > Date.now()) saved.current = s; else localStorage.removeItem(SAVE(mock.id));
    } catch { /* ignore */ }
  }, [mock.id]);

  useEffect(() => {
    if (stage !== "exam" || !endsAt) return;
    try { localStorage.setItem(SAVE(mock.id), JSON.stringify({ answers, endsAt })); } catch { /* ignore */ }
  }, [answers, endsAt, stage, mock.id]);

  const start = () => {
    const s = saved.current;
    if (s) { setAnswers(s.answers || {}); setEndsAt(s.endsAt); }
    else { setAnswers({}); setEndsAt(Date.now() + (mock.duration || 150) * 60000); }
    setStage("exam");
  };

  const submit = useCallback(async () => {
    setStage("sending");
    const payload = {};
    for (const it of items) {
      const v = answers[it.id];
      if (v == null) continue;
      if (it.content?.kind === "open") {
        payload[it.id] = (Array.isArray(v) ? v : ["", ""]).map((x) => {
          const r = parseAnswer(x);
          return r ? { t: String(x).trim(), v: r.value } : { t: String(x || "").trim() };
        });
      } else if (String(v).trim()) payload[it.id] = v;
    }
    const { data, error } = await supabase.rpc("msm_mock_submit", { p_exam: mock.id, p_answers: payload });
    if (error) { setErr(error.message); setStage("failed"); return; }
    try { localStorage.removeItem(SAVE(mock.id)); } catch { /* ignore */ }
    exitFs(); refreshProfile?.(); setResult(data); setStage("result");
  }, [items, answers, mock.id, refreshProfile]);

  const quit = () => { exitFs(); onClose(); };

  if (stage === "check") return (
    <div className="practice pt">
      <button className="back-link" onClick={onClose}>← {t("cm.back")}</button>
      <h1>Full Mock · {mockName(mock)}</h1>
      <ExamCheck section="reading" onStart={start} startLabel={saved.current ? t("msmk.resume") : t("msmk.go")} info={<>
        <p>{t("msmk.intro", { min: mock.duration })}</p>
        <div className="rt-intro-meta">
          <span><b>45</b> {t("rt.questions")}</span>
          <span><b>{mock.duration}</b> {t("sp.min")}</span>
          <span><b>{mock.max}</b> {t("msmk.points")}</span>
        </div>
        <p className="sat-adapt">{t("msmk.openHint")}</p>
        {mock.source && <p className="sat-adapt">{t("msmk.source", { s: mock.source })}</p>}
        {saved.current && <p className="sat-adapt">{t("msmk.saved")}</p>}
      </>} />
    </div>
  );
  if (err && !items) return <div className="alert error">{err}</div>;
  if (!items) return <div className="loader" />;
  if (stage === "result") return <MsResult mock={mock} items={items} answers={answers} result={result} onClose={onClose} />;
  return (
    <>
      <FsGuard />
      {stage === "sending" && <div className="sat-wait" role="status"><div className="sat-wait-ring" aria-hidden="true" /><h2>{t("sat.scoring")}</h2><p>{t("sat.scoringNote")}</p></div>}
      {stage === "failed" && (
        <div className="sat-wait" role="alert">
          <h2>{t("msmk.failTitle")}</h2>
          <p>{t("msmk.failText")}</p>
          {err && <p className="msmk-bad">{err}</p>}
          <button className="btn big primary" onClick={() => { setErr(null); submit(); }}>{t("msm.retry")}</button>
          <button className="btn outline" onClick={quit}>{t("sat.exit")}</button>
        </div>
      )}
      {stage === "exam" && <ExamView mock={mock} items={items} answers={answers} setAnswers={setAnswers} endsAt={endsAt} onFinish={submit} onExit={quit} />}
    </>
  );
}

function ExamView({ mock, items, answers, setAnswers, endsAt, onFinish, onExit }) {
  const { t } = useI18n();
  const left0 = () => Math.max(0, Math.round((endsAt - Date.now()) / 1000));
  const [left, setLeft] = useState(left0);
  const [hide, setHide] = useState(false);
  const [idx, setIdx] = useState(0); // items.length = tekshirish sahifasi
  const [nav, setNav] = useState(false);
  const [marked, setMarked] = useState(() => new Set());
  const [confirmExit, setConfirmExit] = useState(false);
  const done = useRef(false);
  const finish = useCallback(() => { if (done.current) return; done.current = true; onFinish(); }, [onFinish]);

  useEffect(() => { const id = setInterval(() => setLeft(Math.max(0, Math.round((endsAt - Date.now()) / 1000))), 1000); return () => clearInterval(id); }, [endsAt]);
  useEffect(() => { if (left === 0) finish(); }, [left, finish]);

  const q = items[idx];
  const review = idx >= items.length;
  const setAns = (id, v) => setAnswers((a) => ({ ...a, [id]: v }));
  const toggleMark = (id) => setMarked((m) => { const n = new Set(m); n.has(id) ? n.delete(id) : n.add(id); return n; });
  const warn = left <= 600;

  return (
    <div className="sat math msmk">
      <header className="sat-bar">
        <div className="sat-bar-l"><b>{t("msm.ws")}</b><span>Full Mock · {mockName(mock)}</span></div>
        <div className={`sat-timer ${warn ? "warn" : ""}`} role="timer" aria-live={warn ? "polite" : "off"}>
          {!hide && <span>{fmt(left)}</span>}
          <button onClick={() => setHide((h) => !h)}>{hide ? t("sat.show") : t("sat.hide")}</button>
        </div>
        <div className="sat-bar-r"><button className="sat-tool" onClick={() => setConfirmExit(true)}>{t("sat.exit")}</button></div>
      </header>

      <div className="sat-body">
        <main className="sat-main">
          {review
            ? <Review items={items} answers={answers} marked={marked} onGo={setIdx} />
            : <Question key={q.id} q={q} value={answers[q.id]} onAnswer={(v) => setAns(q.id, v)} marked={marked.has(q.id)} onMark={() => toggleMark(q.id)} />}
        </main>
      </div>

      <footer className="sat-foot">
        <span className="sat-foot-name">{mock.title}</span>
        {!review && (
          <button className="sat-qnav" onClick={() => setNav(true)} aria-haspopup="dialog">
            {t("sat.qOf", { i: idx + 1, n: items.length })}
            <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="m6 15 6-6 6 6" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" /></svg>
          </button>
        )}
        <div className="sat-foot-btns">
          {idx > 0 && <button className="sat-btn ghost" onClick={() => setIdx(idx - 1)}>{t("sat.back")}</button>}
          {review
            ? <button className="sat-btn" onClick={finish}>{t("msmk.submit")}</button>
            : <button className="sat-btn" onClick={() => setIdx(idx + 1)}>{t("sat.next")}</button>}
        </div>
      </footer>

      {nav && (
        <div className="sat-pop-bg" onClick={() => setNav(false)}>
          <div className="sat-pop" role="dialog" aria-modal="true" aria-label={t("msmk.navTitle")} onClick={(e) => e.stopPropagation()}>
            <div className="sat-pop-head"><b>{t("msmk.navTitle")}</b><button onClick={() => setNav(false)} aria-label={t("de.close")}>✕</button></div>
            <Legend />
            <Grid items={items} answers={answers} marked={marked} current={idx} onGo={(i) => { setIdx(i); setNav(false); }} />
            <button className="sat-btn ghost sat-pop-review" onClick={() => { setIdx(items.length); setNav(false); }}>{t("sat.goReview")}</button>
          </div>
        </div>
      )}
      {confirmExit && (
        <div className="lp-modal-bg" onClick={() => setConfirmExit(false)}>
          <div className="lp-modal vs-quit" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <h3>{t("sat.exitTitle")}</h3><p>{t("msmk.exitText")}</p>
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
function Grid({ items, answers, marked, current, onGo }) {
  return (
    <div className="sat-grid">
      {items.map((it, i) => (
        <button key={it.id} onClick={() => onGo(i)} aria-label={`${i + 1}`}
          className={[full(answers[it.id]) ? "ans" : filled(answers[it.id]) ? "ans half" : "", marked.has(it.id) ? "mk" : "", i === current ? "cur" : ""].join(" ")}>
          {i + 1}
        </button>
      ))}
    </div>
  );
}
function Review({ items, answers, marked, onGo }) {
  const { t } = useI18n();
  const un = items.filter((x) => !full(answers[x.id])).length;
  return (
    <div className="sat-review">
      <h2>{t("sat.checkTitle")}</h2>
      <p>{t("msmk.checkText")}</p>
      {un > 0 && <p className="sat-review-warn">{t("msmk.unanswered", { n: un })}</p>}
      <div className="sat-review-box">
        <div className="sat-review-head"><b>Full Mock</b><Legend /></div>
        <Grid items={items} answers={answers} marked={marked} current={-1} onGo={onGo} />
      </div>
    </div>
  );
}

function Figure({ src, n }) {
  const { t } = useI18n();
  if (!src) return null;
  return <figure className="msmk-fig"><img src={src} alt={t("msmk.fig", { n })} loading="lazy" /></figure>;
}

function Question({ q, value, onAnswer, marked, onMark }) {
  const { t } = useI18n();
  const c = q.content || {};
  const head = (
    <div className="sat-qhead">
      <span className="sat-qnum">{c.n}</span>
      {c.kind === "match" && <span className="msmk-kind">{t("msmk.match")}</span>}
      {c.kind === "open" && <span className="msmk-kind">{t("msmk.open")}</span>}
      <button className={`sat-mark ${marked ? "on" : ""}`} onClick={onMark} aria-pressed={marked}>
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 3h12v18l-6-4-6 4z" fill={marked ? "currentColor" : "none"} stroke="currentColor" strokeWidth="2" strokeLinejoin="round" /></svg>
        {t("sat.mark")}
      </button>
    </div>
  );
  if (c.kind === "open") {
    const v = Array.isArray(value) ? value : ["", ""];
    return (
      <div className="sat-math-q msmk-q">
        {head}
        <Rich as="div" text={c.question} className="sat-qtext" />
        <Figure src={c.image} n={c.n} />
        <p className="sat-spr-note">{t("msmk.openHint")}</p>
        {(c.parts || []).map((p, k) => (
          <div key={k} className="msmk-part">
            <div className="msmk-part-q"><b>{k === 0 ? "a)" : "b)"}</b> <Rich text={p} /></div>
            <OpenInput value={v[k] || ""} onChange={(x) => { const n = [...v]; n[k] = x; onAnswer(n); }} label={`${c.n}${k === 0 ? "a" : "b"}`} />
          </div>
        ))}
      </div>
    );
  }
  const letters = c.kind === "match" ? L6 : L4;
  return (
    <div className="sat-math-q msmk-q">
      {head}
      {c.kind === "match" && <Rich as="div" text={c.stem} className="msmk-stem" />}
      <Rich as="div" text={c.question} className="sat-qtext" />
      <Figure src={c.image} n={c.n} />
      <div className={`sat-opts ${c.kind === "match" ? "msmk-opts6" : ""}`} role="radiogroup" aria-label={t("sat.choices")}>
        {(c.options || []).map((o, i) => {
          const L = letters[i];
          return (
            <div key={L} className="sat-opt-row">
              <button role="radio" aria-checked={value === L} className={`sat-opt ${value === L ? "on" : ""}`} onClick={() => onAnswer(value === L ? "" : L)}>
                <span className="sat-letter">{L}</span><Rich text={o} className="sat-opt-t" />
              </button>
            </div>
          );
        })}
      </div>
    </div>
  );
}

function OpenInput({ value, onChange, label }) {
  const { t } = useI18n();
  const r = value.trim() ? parseAnswer(value) : null;
  return (
    <div className="sat-spr msmk-in">
      <input value={value} onChange={(e) => onChange(e.target.value.slice(0, 40))} aria-label={`${t("sat.yourAnswer")} ${label}`}
        autoComplete="off" spellCheck={false} placeholder={t("msmk.ph")} />
      <div className="sat-spr-prev"><span>{t("sat.preview")}</span>
        {!value.trim() ? <i>—</i> : r ? <Rich text={`$${r.tex}$`} /> : <i className="msmk-bad">{t("msmk.badExpr")}</i>}
      </div>
    </div>
  );
}

// Kartochka va sarlavhadagi nom: manbadagi nom (masalan, "30-noyabr, 1-smena"), bo'lmasa "Mock N".
function mockName(m) {
  return m?.label || `Mock ${m?.number ?? ""}`;
}

function showResp(r) {
  if (r == null) return "—";
  if (Array.isArray(r)) return null;
  return String(r) || "—";
}

function MsResult({ mock, items, answers, result, onClose }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(null);
  const byId = Object.fromEntries((result?.results || []).map((r) => [r.exercise_id, r]));
  const s = result?.scores || {};
  return (
    <div className="practice sat-res msmk-res">
      <button className="back-link" onClick={onClose}>← {t("cm.back")}</button>
      <section className="sat-score">
        <div>
          <span className="sec math">{t("msm.ws")}</span>
          <h1>Full Mock · {mockName(mock)}</h1>
          <p>{mock.title}</p>
        </div>
        <div className="sat-score-num"><b>{result?.total}</b><span>{t("msmk.of", { n: result?.max })}</span></div>
      </section>
      <div className="sat-res-stats">
        <div><b>{s.closed}/32</b><span>{t("msmk.closed")} (1–32)</span></div>
        <div><b>{s.match}/3</b><span>{t("msmk.match")} (33–35)</span></div>
        <div><b>{s.open}/20</b><span>{t("msmk.open")} (36–45)</span></div>
        {(result?.xp > 0 || result?.gems > 0) && <div><b>+{result.xp} XP{result.gems ? ` · +${result.gems} 💎` : ""}</b><span>{t("sat.reward")}</span></div>}
      </div>
      <p className="sat-mock-note">{t("msmk.scoreNote")}</p>
      <section className="sat-ans">
        <h2>{t("msmk.answers")}</h2>
        <ol>
          {items.map((q) => {
            const r = byId[q.id]; const c = q.content || {}; const isOpen = c.kind === "open";
            const mine = answers[q.id];
            return (
              <li key={q.id} className={r?.correct ? "ok" : "bad"}>
                <button onClick={() => setOpen(open === q.id ? null : q.id)} aria-expanded={open === q.id}>
                  <span className="n">{c.n}</span>
                  <span className="mark" aria-hidden="true">{r?.correct ? "✓" : isOpen && r?.parts?.some(Boolean) ? "½" : "✕"}</span>
                  {isOpen ? (
                    <span className="you">{t("sat.you")}: <b>{(Array.isArray(mine) ? mine : ["", ""]).map((x, k) => `${k ? "b" : "a"}) ${String(x || "").trim() || "—"}`).join("  ")}</b></span>
                  ) : <span className="you">{t("sat.you")}: <b>{showResp(mine)}</b></span>}
                  {isOpen
                    ? <span className="right">{t("sat.right")}: <Rich text={(r?.correct_answer || []).map((x, k) => `${k ? "b" : "a"}) $${x}$`).join("  ")} /></span>
                    : <span className="right">{t("sat.right")}: <b>{String(r?.correct_answer ?? "")}</b></span>}
                </button>
                {open === q.id && (
                  <div className="sat-ans-body">
                    {c.kind === "match" && <Rich as="div" text={c.stem} className="msmk-stem" />}
                    <Rich as="div" text={c.question} className="sat-qtext" />
                    <Figure src={c.image} n={c.n} />
                    {c.options && <ul className="sat-ans-opts">{c.options.map((o, j) => {
                      const L = (c.kind === "match" ? L6 : L4)[j];
                      return <li key={j} className={L === r?.correct_answer ? "right" : L === mine ? "wrong" : ""}><b>{L}</b> <Rich text={o} /></li>;
                    })}</ul>}
                    {isOpen && <ul className="sat-ans-opts">{(c.parts || []).map((p, k) => (
                      <li key={k} className={r?.parts?.[k] ? "right" : "wrong"}>
                        <b>{k ? "b)" : "a)"}</b> <Rich text={p} /> — {t("sat.right")}: <Rich text={`$${r?.correct_answer?.[k] ?? ""}$`} />
                      </li>
                    ))}</ul>}
                    {r?.explanation && <div className="msmk-sol"><b>{t("msmk.sol")}</b><Rich as="div" text={r.explanation} /></div>}
                  </div>
                )}
              </li>
            );
          })}
        </ol>
      </section>
      <button className="btn big primary" onClick={onClose}>{t("cm.back")}</button>
    </div>
  );
}
