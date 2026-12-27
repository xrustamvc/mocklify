// Milliy sertifikat · Matematika: to'liq mock (45 topshiriq, 150 daqiqa).
// 1–32 bir javobli test, 33–35 moslashtirish (A–F), 36–45 ikki qismli yozma javob.
// Javoblar har bir o'zgarishdan keyin serverga saqlanadi; baholash serverda (msm_mock_finish).
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { HeroDecor, MockCard, MockHero } from "../components/MockCards";
import { Link, useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import { Rich } from "./SatTest";
import ExamCheck, { FsGuard } from "../components/ExamCheck";
import { exitFs } from "../lib/fullscreen";

const L4 = ["A", "B", "C", "D"];
const L6 = ["A", "B", "C", "D", "E", "F"];

// ---------- Yozma javobni songa aylantirish: 7√3/3, 3π/2, 4,8, 2^5, (1+√5)/2, e-1, ln2 ...
export function parseAnswer(src) {
  if (src == null) return null;
  let s = String(src).trim().toLowerCase()
    .replace(/,/g, ".").replace(/\s+/g, "").replace(/[−–]/g, "-").replace(/[×·]/g, "*").replace(/:/g, "/")
    .replace(/sqrt/g, "√").replace(/pi/g, "π");
  if (!s || s.length > 60) return null;
  let i = 0;
  const peek = () => s[i];
  const num = () => {
    const m = /^\d+(\.\d+)?|^\.\d+/.exec(s.slice(i));
    if (!m) return null; i += m[0].length; return parseFloat(m[0]);
  };
  const atomStart = (c) => c != null && (/[\d.(√πe]/.test(c) || s.startsWith("ln", i));
  function expr() {
    let v = term(); if (v == null) return null;
    while (peek() === "+" || peek() === "-") { const op = s[i++]; const r = term(); if (r == null) return null; v = op === "+" ? v + r : v - r; }
    return v;
  }
  function term() {
    let v = unary(); if (v == null) return null;
    for (;;) {
      if (peek() === "*" || peek() === "/") { const op = s[i++]; const r = unary(); if (r == null) return null; v = op === "*" ? v * r : v / r; }
      else if (atomStart(peek())) { const r = power(); if (r == null) return null; v *= r; } // 2√3, 3π, 2(1+x)
      else return v;
    }
  }
  function unary() { if (peek() === "-") { i++; const v = unary(); return v == null ? null : -v; } if (peek() === "+") { i++; return unary(); } return power(); }
  function power() {
    const b = atom(); if (b == null) return null;
    if (peek() === "^") { i++; const e = unary(); if (e == null) return null; return Math.pow(b, e); }
    return b;
  }
  function atom() {
    const c = peek();
    if (c === "(") { i++; const v = expr(); if (v == null || peek() !== ")") return null; i++; return v; }
    if (c === "√") { i++; const v = power(); return v == null || v < 0 ? null : Math.sqrt(v); }
    if (c === "π") { i++; return Math.PI; }
    if (s.startsWith("ln", i)) { i += 2; const v = power(); return v == null || v <= 0 ? null : Math.log(v); }
    if (c === "e") { i++; return Math.E; }
    return num();
  }
  const v = expr();
  if (v == null || i !== s.length || !Number.isFinite(v)) return null;
  return v;
}
const fmtNum = (v) => (Math.abs(v - Math.round(v)) < 1e-9 ? String(Math.round(v)) : v.toFixed(4).replace(/0+$/, "").replace(".", ","));
const fmtTime = (sec) => { sec = Math.max(0, Math.floor(sec)); const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60; return `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`; };
const answered = (q, a) => (q.t === "open" ? !!(a && ((a.a && a.a.t) || (a.b && a.b.t))) : !!a);

// ---------- Ro'yxat
export function MsmMockList() {
  const { t } = useI18n();
  const [list, setList] = useState(null);
  const [err, setErr] = useState(null);
  useEffect(() => {
    supabase.rpc("msm_mocks").then(({ data, error }) => (error ? setErr(error.message) : setList(data || [])));
  }, []);
  return (
    <div className="practice spx mmk">
      <MockHero tone="math" ws={t("msm.ws")} title={t("mmk.title")} sub={t("mmk.lead")}
        steps={[{ n: "1–32", label: t("mmk.f1") }, { n: "33–35", label: t("mmk.f2") }, { n: "36–45", label: t("mmk.f3") }, { n: "150", label: t("mmk.f4") }]} />
      {err && <p className="err">{err}</p>}
      {!list && !err && <ul className="spx-grid">{Array.from({ length: 6 }, (_, i) => <li key={i}><div className="spx-card skel" /></li>)}</ul>}
      {list && (
        <ul className="spx-grid">
          {list.map((m, i) => (
            /* Ichki raqam (m.number) emas, ro'yxatdagi o'rni: nom bilan mos ("1-variant" -> 1) */
            <MockCard key={m.number} i={i} label={`${i + 1}-variant`} title={m.title} meta={t("mmk.meta", { q: 45, m: m.minutes })}
              done={m.tries > 0 ? t("sp.f.solved") : null}
              best={m.tries > 0 ? <>{t("mmk.best", { p: m.best })}</> : null}
              action={m.open ? t("mmk.resume") : m.tries ? t("mmk.again") : t("mmk.start")} to={`/mock/msm/${m.number}`}
              extra={m.last ? <Link className="mkc-review" to={`/mock/msm/r/${m.last}`}>{t("mmk.review")}</Link> : null} />
          ))}
        </ul>
      )}
    </div>
  );
}

// ---------- Savol ko'rinishi
function OptionGrid({ letters, opts, value, onPick, review }) {
  return (
    <div className={`msm-opts ${letters.length === 6 ? "six" : ""}`} role="radiogroup">
      {opts.map((o, j) => {
        const L = letters[j];
        let cls = value === L ? "on" : "";
        if (review) cls = L === review.a ? "right" : value === L ? "wrongpick" : "dim";
        return (
          <button key={L} type="button" role="radio" aria-checked={value === L} disabled={!!review} className={`msm-opt ${cls}`} onClick={() => onPick?.(L)}>
            <span className="msm-letter">{L}</span><Rich text={o} />
          </button>
        );
      })}
    </div>
  );
}

function OpenPart({ label, part, value, onChange, review }) {
  const { t } = useI18n();
  const txt = value?.t ?? "";
  const v = txt ? parseAnswer(txt) : null;
  const ref = useRef(null);
  const ins = (sym) => {
    const el = ref.current; const st = el?.selectionStart ?? txt.length; const en = el?.selectionEnd ?? txt.length;
    const nt = txt.slice(0, st) + sym + txt.slice(en);
    onChange({ t: nt, v: parseAnswer(nt) });
    requestAnimationFrame(() => { if (el) { el.focus(); el.selectionStart = el.selectionEnd = st + sym.length; } });
  };
  const ok = review ? review.ok : null;
  return (
    <div className={`mmk-part ${ok === true ? "ok" : ok === false ? "bad" : ""}`}>
      <Rich as="p" className="mmk-pq" text={label} />
      {review ? (
        <div className="mmk-rev">
          <span>{t("mmk.yours")}: <b>{txt || "—"}</b></span>
          <span>{t("mmk.correct")}: <Rich text={review.t} /></span>
        </div>
      ) : (
        <>
          <div className="mmk-input">
            <input ref={ref} value={txt} inputMode="text" autoComplete="off" spellCheck={false} maxLength={60}
              placeholder={t("mmk.ph")} aria-label={label}
              onChange={(e) => onChange({ t: e.target.value, v: parseAnswer(e.target.value) })} />
            <div className="mmk-keys" aria-label={t("mmk.keys")}>
              {["√", "π", "/", "^", "(", ")", "-"].map((k) => (
                <button key={k} type="button" onClick={() => ins(k)} aria-label={k}>{k}</button>
              ))}
            </div>
          </div>
          <p className={`mmk-val ${txt && v == null ? "bad" : ""}`}>
            {!txt ? t("mmk.hint") : v == null ? t("mmk.unread") : `${t("mmk.read")} ${fmtNum(v)}`}
          </p>
        </>
      )}
    </div>
  );
}

function Fig({ svg }) {
  if (!svg) return null;
  // Chizmalar o'zimizning tekshirilgan kontentimizdan (build_mocks.py), skriptsiz SVG.
  return <div className="mmk-fig" dangerouslySetInnerHTML={{ __html: svg }} />;
}

function Question({ q, ans, setAns, review }) {
  const { t } = useI18n();
  if (q.t === "open") {
    const a = ans || {};
    return (
      <div className="mmk-q">
        <Rich as="p" className="msm-q" text={q.q} />
        <Fig svg={q.fig} />
        <OpenPart label={q.pa} value={a.a} onChange={(v) => setAns({ ...a, a: v })} review={review && { ok: review.oka, t: review.pa }} />
        <OpenPart label={q.pb} value={a.b} onChange={(v) => setAns({ ...a, b: v })} review={review && { ok: review.okb, t: review.pb }} />
      </div>
    );
  }
  return (
    <div className="mmk-q">
      {q.t === "match" && <Rich as="p" className="mmk-stem" text={q.stem} />}
      <Rich as="p" className="msm-q" text={q.q} />
      <Fig svg={q.fig} />
      <OptionGrid letters={q.t === "match" ? L6 : L4} opts={q.o} value={ans} onPick={setAns} review={review && { a: review.a }} />
      {q.t === "match" && !review && <p className="muted mmk-small">{t("mmk.matchHint")}</p>}
    </div>
  );
}

// ---------- Imtihon
export function MsmMockPlayer() {
  const { n } = useParams();
  const nav = useNavigate();
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [st, setSt] = useState(null);
  const [err, setErr] = useState(null);
  const [stage, setStage] = useState("check"); // check | exam | sending
  const [answers, setAnswers] = useState({});
  const [cur, setCur] = useState(0);
  const [left, setLeft] = useState(null);
  const [confirm, setConfirm] = useState(false);
  const [saveState, setSaveState] = useState("");
  const offset = useRef(0);
  const dirty = useRef(false);
  const ansRef = useRef({});
  ansRef.current = answers;

  useEffect(() => {
    supabase.rpc("msm_mock_start", { p_number: Number(n) }).then(({ data, error }) => {
      if (error) { setErr(error.message); return; }
      offset.current = new Date(data.now).getTime() - Date.now();
      setSt(data); setAnswers(data.answers || {});
      if (data.answers && Object.keys(data.answers).length) setStage("exam"); // davom ettirish
    });
  }, [n]);

  const save = useCallback(async () => {
    if (!st || !dirty.current) return;
    dirty.current = false; setSaveState("saving");
    const { error } = await supabase.rpc("msm_mock_save", { p_attempt: st.attempt, p_answers: ansRef.current });
    setSaveState(error ? "error" : "saved");
    if (error) dirty.current = true;
  }, [st]);

  useEffect(() => { const id = setInterval(save, 4000); return () => clearInterval(id); }, [save]);

  const finish = useCallback(async () => {
    if (!st) return;
    setStage("sending"); setConfirm(false);
    const { data, error } = await supabase.rpc("msm_mock_finish", { p_attempt: st.attempt, p_answers: ansRef.current });
    exitFs();
    if (error) { setErr(error.message); setStage("exam"); return; }
    if (data?.xp) refreshProfile?.();
    nav(`/mock/msm/r/${st.attempt}`, { replace: true, state: { fresh: true } });
  }, [st, nav, refreshProfile]);

  useEffect(() => {
    if (!st || stage !== "exam") return;
    const tick = () => {
      const s = (new Date(st.deadline).getTime() - (Date.now() + offset.current)) / 1000;
      setLeft(s);
      if (s <= 0) finish();
    };
    tick(); const id = setInterval(tick, 1000); return () => clearInterval(id);
  }, [st, stage, finish]);

  useEffect(() => {
    const before = (e) => { if (stage === "exam") { save(); e.preventDefault(); e.returnValue = ""; } };
    window.addEventListener("beforeunload", before); return () => window.removeEventListener("beforeunload", before);
  }, [stage, save]);

  const qs = st?.questions || [];
  const setAns = (key) => (v) => { dirty.current = true; setSaveState(""); setAnswers((a) => ({ ...a, [key]: v })); };
  const done = useMemo(() => qs.filter((q) => answered(q, answers[String(q.n)])).length, [qs, answers]);

  if (err && !st) return <div className="mmk-page"><p className="err">{err}</p><Link to="/mock" className="msm-btn ghost">{t("mmk.back")}</Link></div>;
  if (!st) return <div className="mmk-page"><div className="loader" /></div>;

  if (stage === "check") {
    return (
      <div className="practice pt pt-listening mmk-check">
        <header className="spx-hero t-listening pt-hero">
          <HeroDecor tone="listening" mark="MOCK" />
          <div className="spx-hero-txt">
            <Link to="/mock" className="spx-ws">← {t("mmk.back")}</Link>
            <h1>{st.title} · {t("msm.ws")}</h1>
            <div className="pt-chips">
              <span><small>{t("rt.questions")}</small>{(st.questions || []).length}</span>
              <span><small>{t("sp.min")}</small>{Math.max(0, Math.round((new Date(st.deadline) - new Date(st.now)) / 60000))}</span>
            </div>
          </div>
        </header>
        <ExamCheck section="reading" startLabel={t("mmk.go")} onStart={() => setStage("exam")}
          info={<p>{t("mmk.rules")}</p>} />
      </div>
    );
  }

  const q = qs[cur];
  const warn = left != null && left < 600;
  return (
    <div className="mmk-exam">
      <FsGuard />
      <header className="mmk-top">
        <div className="mmk-title"><b>{st.title}</b><span className="muted">{t("mmk.progress", { a: done, n: qs.length })}</span></div>
        <div className={`mmk-timer ${warn ? "warn" : ""}`} role="timer" aria-live={warn ? "polite" : "off"}>{left == null ? "…" : fmtTime(left)}</div>
        <div className="mmk-topr">
          <span className={`mmk-save ${saveState}`}>{saveState === "saving" ? t("mmk.saving") : saveState === "saved" ? t("mmk.saved") : saveState === "error" ? t("mmk.saveErr") : ""}</span>
          <button className="msm-btn" onClick={() => { save(); setConfirm(true); }} disabled={stage === "sending"}>{t("mmk.finish")}</button>
        </div>
      </header>
      <div className="mmk-main">
        <section className="msm-card mmk-card-q" aria-live="polite">
          <div className="mmk-qhead">
            <span className="msm-pqn">{q.n}</span>
            <span className="muted">{q.t === "mc" ? t("mmk.t1") : q.t === "match" ? t("mmk.t2") : t("mmk.t3")}</span>
          </div>
          <Question key={q.n} q={q} ans={answers[String(q.n)]} setAns={setAns(String(q.n))} />
          <div className="mmk-nav">
            <button className="msm-btn ghost" disabled={cur === 0} onClick={() => setCur(cur - 1)}>{t("mmk.prev")}</button>
            {cur < qs.length - 1
              ? <button className="msm-btn" onClick={() => { save(); setCur(cur + 1); }}>{t("mmk.next")}</button>
              : <button className="msm-btn" onClick={() => { save(); setConfirm(true); }}>{t("mmk.finish")}</button>}
          </div>
        </section>
        <aside className="msm-card mmk-side" aria-label={t("mmk.map")}>
          <p className="mmk-side-h">{t("mmk.map")}</p>
          <div className="mmk-dots">
            {qs.map((x, i) => (
              <button key={x.n} className={`mmk-dot ${i === cur ? "cur" : ""} ${answered(x, answers[String(x.n)]) ? "done" : ""} ${x.t !== "mc" ? "alt" : ""}`}
                onClick={() => { save(); setCur(i); }} aria-label={`${x.n}`} aria-current={i === cur}>{x.n}</button>
            ))}
          </div>
          <p className="muted mmk-small">{t("mmk.legend")}</p>
        </aside>
      </div>
      {err && <p className="err">{err}</p>}
      {(confirm || stage === "sending") && (
        <div className="rt-modal" role="dialog" aria-modal="true">
          <div className="rt-modal-box">
            <h3>{t("mmk.confirmT")}</h3>
            <p>{t("mmk.confirmX", { a: done, n: qs.length })}</p>
            <div className="rt-modal-actions">
              <button className="msm-btn ghost" onClick={() => setConfirm(false)} disabled={stage === "sending"}>{t("mmk.keep")}</button>
              <button className="msm-btn" onClick={finish} disabled={stage === "sending"}>{stage === "sending" ? t("mmk.sending") : t("mmk.finish")}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

// ---------- Natija va tahlil
export function MsmMockReview() {
  const { id } = useParams();
  const { t } = useI18n();
  const [d, setD] = useState(null);
  const [err, setErr] = useState(null);
  const [only, setOnly] = useState(false);
  useEffect(() => {
    supabase.rpc("msm_mock_review", { p_attempt: id }).then(({ data, error }) => (error ? setErr(error.message) : data ? setD(data) : setErr(t("mmk.notFound"))));
  }, [id, t]);
  if (err) return <div className="msm"><p className="err">{err}</p><Link to="/mock" className="msm-btn ghost">{t("mmk.back")}</Link></div>;
  if (!d) return <div className="msm"><div className="loader" /></div>;
  const r = d.result; const items = r.items || {};
  const okQ = (q) => { const it = items[String(q.n)]; return q.t === "open" ? it?.oka && it?.okb : it?.ok; };
  const list = d.questions.filter((q) => !only || !okQ(q));
  const mins = Math.round((r.seconds || 0) / 60);
  return (
    <div className="msm mmk">
      <p className="msm-kicker"><Link to="/mock">{t("mmk.title")}</Link> · {d.title}</p>
      <h1 className="msm-h1">{t("mmk.result")}</h1>
      <div className="msm-card mmk-score">
        <div className="mmk-big"><b>{r.raw}</b><span>/ {r.total}</span></div>
        <div className="mmk-bar" aria-hidden="true"><i style={{ width: `${r.percent}%` }} /></div>
        <div className="mmk-stats">
          <span><b>{r.percent}%</b> {t("mmk.pct")}</span>
          <span><b>{r.closed}</b> / 35 {t("mmk.closed")}</span>
          <span><b>{r.open}</b> / 20 {t("mmk.openP")}</span>
          <span><b>{mins}</b> {t("mmk.min")}</span>
        </div>
        {(r.xp > 0 || r.gems > 0) && <p className="mmk-reward">+{r.xp} XP{r.gems ? ` · +${r.gems} 💎` : ""}</p>}
        <p className="muted mmk-small">{t("mmk.note")}</p>
      </div>
      <div className="mmk-revbar">
        <h2>{t("mmk.analysis")}</h2>
        <label className="mmk-only"><input type="checkbox" checked={only} onChange={(e) => setOnly(e.target.checked)} /> {t("mmk.onlyWrong")}</label>
      </div>
      <ol className="mmk-revlist">
        {list.map((q) => {
          const it = items[String(q.n)] || {};
          const ok = okQ(q);
          return (
            <li key={q.n} className={`msm-card msm-pq ${ok ? "ok" : "bad"}`}>
              <div className="mmk-qhead"><span className="msm-pqn">{q.n}</span><span className={`mmk-tag ${ok ? "ok" : "bad"}`}>{ok ? t("mmk.right") : q.t === "open" && (it.oka || it.okb) ? t("mmk.half") : t("mmk.wrong")}</span></div>
              <Question q={q} ans={d.answers?.[String(q.n)]} review={it} />
              {q.t !== "open" && !it.your && <p className="muted mmk-small">{t("mmk.skipped")}</p>}
              <details className="msm-sol" open={!ok}>
                <summary>{t("mmk.solution")}</summary>
                <Rich as="div" className="mmk-soltext" text={it.s} />
              </details>
            </li>
          );
        })}
      </ol>
      <p><Link className="msm-btn" to="/mock">{t("mmk.back")}</Link></p>
    </div>
  );
}
