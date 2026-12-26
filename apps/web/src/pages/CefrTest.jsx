// CEFR (Multilevel) testlari: Listening (6 qism), Reading (5 qism), Writing (yangi format), Speaking (yangi format).
// Natija 75 ballik shkalada: B1 38+, B2 51+, C1 65+.
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard, getVol } from "../components/ExamCheck";
import Examiner from "../components/Examiner";

const L = "ABCDEFGHIJ";
const fmtTime = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s) % 60).padStart(2, "0")}`;
const cefrLevel = (s) => (s >= 65 ? "C1" : s >= 51 ? "B2" : s >= 38 ? "B1" : "—");
const words = (s) => (s || "").trim().split(/\s+/).filter(Boolean).length;

function useSection(examId) {
  const [section, setSection] = useState(null);
  const [error, setError] = useState(null);
  useEffect(() => {
    supabase.from("exam_sections")
      .select("id, content, exam_items(sort_order, exercise:exercises(id, type, prompt, content))")
      .eq("exam_id", examId).order("sort_order").limit(1).single()
      .then(({ data, error: e }) => {
        if (e) return setError(e.message);
        data.exam_items.sort((a, b) => a.sort_order - b.sort_order);
        setSection(data);
      });
  }, [examId]);
  return { section, error, items: useMemo(() => (section ? section.exam_items.map((i) => i.exercise) : []), [section]) };
}

function Timer({ seconds, onEnd }) {
  const [left, setLeft] = useState(seconds);
  const ended = useRef(false);
  useEffect(() => {
    const t0 = Date.now();
    const id = setInterval(() => {
      const l = Math.max(0, seconds - (Date.now() - t0) / 1000);
      setLeft(l);
      if (l <= 0 && !ended.current) { ended.current = true; onEnd?.(); }
    }, 500);
    return () => clearInterval(id);
  }, [seconds]); // eslint-disable-line react-hooks/exhaustive-deps
  return <div className={`rt-timer ${left < 120 ? "low" : ""}`} aria-live="polite">{fmtTime(left)}</div>;
}

function Confirm({ text, yes, no, onYes, onNo, danger }) {
  return (
    <div className="rt-modal" role="dialog" aria-modal="true">
      <div className="rt-modal-box">
        <p>{text}</p>
        <div className="rt-modal-actions">
          <button className="btn-quiet" onClick={onNo}>{no}</button>
          <button className={danger ? "btn-danger" : "btn-primary"} onClick={onYes}>{yes}</button>
        </div>
      </div>
    </div>
  );
}

/* ═════════════ Listening va Reading ═════════════ */
export function CefrPaper({ test, kind, onDone, mock, onExitMock }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const { section, error, items } = useSection(test.id);
  const [stage, setStage] = useState(mock ? "test" : "intro");
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);
  const [err, setErr] = useState(null);

  const submit = useCallback(async () => {
    const { data, error: e } = await supabase.rpc("submit_practice", { p_exam_id: test.id, p_answers: answers });
    if (e) return setErr(e.message);
    refreshProfile();
    if (mock) return onDone?.(data);
    setResult(data); setStage("result"); onDone?.(data);
  }, [answers, test.id, refreshProfile, onDone, mock]);

  if (error || err) return <div className="alert error">{error || err}</div>;
  if (!section) return <div className="loader" />;
  const parts = section.content.parts || [];

  if (stage === "intro") return (
    <ExamCheck section={kind} onStart={() => { setAnswers({}); setStage("test"); }} info={<>
      <p>{t(kind === "listening" ? "cf.l.intro" : "cf.r.intro")}</p>
      <div className="rt-intro-meta">
        <span><b>{parts.length}</b> {t("cf.parts")}</span>
        <span><b>{items.length}</b> {t("rt.questions")}</span>
        <span><b>{test.duration_min}</b> {t("sp.min")}</span>
      </div>
    </>} />
  );
  if (stage === "result") return <PaperResult test={test} kind={kind} parts={parts} items={items} answers={answers} result={result} onRetry={() => { setAnswers({}); setResult(null); setStage("intro"); }} />;
  return <Paper test={test} kind={kind} parts={parts} items={items} answers={answers} setAnswers={setAnswers} onSubmit={submit} onExit={mock ? onExitMock : () => setStage("intro")} mock={mock} />;
}

function Paper({ test, kind, parts, items, answers, setAnswers, onSubmit, onExit, mock }) {
  const { t } = useI18n();
  const [part, setPart] = useState(1);
  const [confirm, setConfirm] = useState(null);
  const [sending, setSending] = useState(false);
  const [pane, setPane] = useState("text");
  const byPart = (n) => items.filter((q) => String(q.content.part) === String(n));
  const p = parts.find((x) => x.part === part) || parts[0];
  const qs = byPart(part);
  const answered = items.filter((q) => answers[q.id] != null && answers[q.id] !== "").length;
  const set = (id, v) => setAnswers((a) => ({ ...a, [id]: v }));
  const send = async () => { setSending(true); await onSubmit(); setSending(false); };
  const body = useRef(null);
  useEffect(() => { body.current?.scrollTo?.(0, 0); }, [part]);

  return (
    <div className={`rt cf cf-${kind}`}>
      {!mock && <FsGuard />}
      <header className="rt-bar">
        <button className="rt-exit" onClick={() => setConfirm("exit")}>{t("rt.exit")}</button>
        <div className="rt-title">CEFR · {test.number}. {test.title}</div>
        <Timer seconds={test.duration_min * 60} onEnd={onSubmit} />
        <button className="rt-submit" disabled={sending} onClick={() => setConfirm(answered < items.length ? "submit" : "go")}>{t("rt.submit")}</button>
      </header>
      <nav className="cf-parts" role="tablist">
        {parts.map((x) => {
          const q = byPart(x.part); const d = q.filter((y) => answers[y.id] != null && answers[y.id] !== "").length;
          return (
            <button key={x.part} role="tab" aria-selected={x.part === part} className={x.part === part ? "on" : ""} onClick={() => setPart(x.part)}>
              <b>Part {x.part}</b><small>{d}/{q.length}</small><i style={{ transform: `scaleX(${q.length ? d / q.length : 0})` }} />
            </button>
          );
        })}
      </nav>
      <div className="cf-mobile-tabs">
        <button className={pane === "text" ? "on" : ""} onClick={() => setPane("text")}>{t(kind === "listening" ? "cf.audio" : "cf.text")}</button>
        <button className={pane === "q" ? "on" : ""} onClick={() => setPane("q")}>{t("rt.questions")} ({qs.length})</button>
      </div>
      <div className={`cf-body pane-${pane}`} ref={body}>
        <section className="cf-material">
          <p className="cf-instr">{p.instructions}</p>
          {kind === "listening" ? <ListeningMaterial key={part} p={p} /> : <ReadingMaterial p={p} qs={qs} answers={answers} set={set} />}
        </section>
        <section className="cf-questions">
          <h3>{p.title}</h3>
          {kind === "reading" && p.summary && <div className="cf-summary"><b>Summary</b><GapText text={p.summary} qs={qs} answers={answers} set={set} /></div>}
          {kind === "reading" && p.part === 1 && <p className="cf-hint">{t("cf.r.gapsInText")}</p>}
          {p.options && <div className="cf-q-opts"><OptionList options={p.options} /></div>}
          {qs.map((q) => <CefrQuestion key={q.id} q={q} p={p} kind={kind} value={answers[q.id]} onChange={(v) => set(q.id, v)} />)}
          <div className="cf-nav">
            {part > 1 && <button className="btn-quiet" onClick={() => setPart(part - 1)}>← Part {part - 1}</button>}
            {part < parts.length && <button className="btn-primary" onClick={() => setPart(part + 1)}>Part {part + 1} →</button>}
          </div>
        </section>
      </div>
      {confirm === "exit" && <Confirm text={t("rt.exitQ")} yes={t("rt.leave")} no={t("rt.stay")} danger onYes={onExit} onNo={() => setConfirm(null)} />}
      {confirm === "submit" && <Confirm text={t("rt.unanswered", { n: items.length - answered })} yes={t("rt.submitNow")} no={t("rt.back")} onYes={() => { setConfirm(null); send(); }} onNo={() => setConfirm(null)} />}
      {confirm === "go" && <Confirm text={t("cf.submitQ")} yes={t("rt.submitNow")} no={t("rt.back")} onYes={() => { setConfirm(null); send(); }} onNo={() => setConfirm(null)} />}
    </div>
  );
}

function PartAudio({ src }) {
  const { t } = useI18n();
  const a = useRef(null);
  const [playing, setPlaying] = useState(false);
  const [pos, setPos] = useState(0);
  const [dur, setDur] = useState(0);
  const [failed, setFailed] = useState(false);
  useEffect(() => { if (a.current) a.current.volume = getVol(); }, []);
  const toggle = () => { const el = a.current; if (el.paused) el.play().catch(() => setFailed(true)); else el.pause(); };
  return (
    <div className="lt-audio cf-audio">
      <audio ref={a} src={src} preload="auto" onPlay={() => setPlaying(true)} onPause={() => setPlaying(false)} onEnded={() => setPlaying(false)}
             onTimeUpdate={(e) => setPos(e.target.currentTime)} onLoadedMetadata={(e) => setDur(e.target.duration)} onError={() => setFailed(true)} />
      <button className="lt-play" onClick={toggle} disabled={failed} aria-label={playing ? t("lt.pause") : t("lt.play")}>
        {playing
          ? <svg viewBox="0 0 24 24" width="20" height="20"><rect x="6" y="5" width="4" height="14" rx="1" fill="currentColor" /><rect x="14" y="5" width="4" height="14" rx="1" fill="currentColor" /></svg>
          : <svg viewBox="0 0 24 24" width="20" height="20"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5Z" fill="currentColor" /></svg>}
      </button>
      <div className="lt-track">
        <div className="lt-track-top"><span className="lt-time">{failed ? t("lt.noaudio") : `${fmtTime(pos)} / ${dur ? fmtTime(dur) : "--:--"}`}</span></div>
        <div className="lt-progress" onClick={(e) => { if (!dur) return; const r = e.currentTarget.getBoundingClientRect(); a.current.currentTime = ((e.clientX - r.left) / r.width) * dur; }}>
          <i style={{ width: dur ? `${(pos / dur) * 100}%` : 0 }} />
        </div>
      </div>
    </div>
  );
}

function MapView({ map }) {
  return (
    <svg className="cf-map" viewBox="0 0 600 420" role="img" aria-label="Map">
      <rect x="0" y="0" width="600" height="420" rx="14" fill="#EAF6E4" />
      {map.streets.map(([x, y, w, h], i) => <rect key={i} x={x} y={y} width={w} height={h} fill="#fff" stroke="#D5DDE5" />)}
      {map.fixed.map(([name, x, y, w, h]) => (
        <g key={name}>
          <rect x={x} y={y} width={w} height={h} rx="8" fill={/lake|river|pond/i.test(name) ? "#BFE3F8" : "#E7E3F7"} stroke="#9AA3B2" />
          <text x={x + w / 2} y={y + h / 2 + 5} textAnchor="middle" fontSize="14" fontWeight="700" fill="#3B4252">{name}</text>
        </g>
      ))}
      {map.you && <g><circle cx={map.you[0]} cy={map.you[1]} r="9" fill="#E5484D" /><text x={map.you[0] + 14} y={map.you[1] - 10} fontSize="12" fontWeight="700" fill="#E5484D">You are here</text></g>}
      {Object.entries(map.letters).map(([l, [x, y]]) => (
        <g key={l}><circle cx={x} cy={y} r="15" fill="#059669" /><text x={x} y={y + 5} textAnchor="middle" fontSize="15" fontWeight="800" fill="#fff">{l}</text></g>
      ))}
    </svg>
  );
}

function ListeningMaterial({ p }) {
  return (
    <>
      <PartAudio src={p.audio} />
      {p.context && <p className="cf-context">{p.context}</p>}
      {p.form && <div className="cf-formtitle">{p.form}</div>}
      {p.options && <OptionList options={p.options} />}
      {p.map && <MapView map={p.map} />}
      {p.extracts && <ol className="cf-extracts">{p.extracts.map((e) => <li key={e}>{e}</li>)}</ol>}
    </>
  );
}

function OptionList({ options }) {
  return <ul className="cf-optlist">{options.map((o) => <li key={o.l}><b>{o.l}</b><span>{o.t}</span></li>)}</ul>;
}

// Matn ichidagi "(n) ____" joylarini kiritish maydoniga aylantiradi
function GapText({ text, qs, answers, set }) {
  const byNum = Object.fromEntries(qs.filter((q) => q.type === "fill_blank").map((q) => [String(q.content.number), q]));
  const parts = text.split(/\((\d+)\)\s*_{3,}/g);
  return (
    <div className="cf-text gaps">
      {parts.map((x, i) => {
        if (i % 2 === 0) return <span key={i}>{x}</span>;
        const q = byNum[x];
        return q
          ? <span key={i} className="cf-gap"><b>{x}</b><input value={answers[q.id] || ""} onChange={(e) => set(q.id, e.target.value)} aria-label={`Gap ${x}`} autoComplete="off" spellCheck="false" /></span>
          : <span key={i}>({x}) ____</span>;
      })}
    </div>
  );
}

function ReadingMaterial({ p, qs, answers, set }) {
  return (
    <>
      {p.heading && <h2 className="cf-heading">{p.heading}</h2>}
      {p.part === 1 && <GapText text={p.text} qs={qs} answers={answers} set={set} />}
      {p.options && <OptionList options={p.options} />}
      {p.texts && <div className="cf-shorts">{p.texts.map((x) => <div key={x.l} className="cf-short"><b>{x.l}</b><p>{x.t}</p></div>)}</div>}
      {p.paragraphs && <div className="cf-text">{p.paragraphs.map((x, i) => <p key={i}><b className="para">{i + 1}</b>{x}</p>)}</div>}
      {p.part !== 1 && p.text && <div className="cf-text">{p.text.split("\n\n").map((x, i) => <p key={i}>{x}</p>)}</div>}
    </>
  );
}

function CefrQuestion({ q, p, kind, value, onChange }) {
  const { t } = useI18n();
  const c = q.content;
  const done = value != null && value !== "";
  // Reading'da bo'shliqlar matn yoki xulosa ichida ko'rsatiladi
  if (kind === "reading" && q.type === "fill_blank") return null;
  return (
    <div className={`cf-q ${done ? "done" : ""}`}>
      <span className="rt-num">{c.number}</span>
      <div className="cf-q-body">
        {q.type === "fill_blank" ? (
          <p className="cf-inline">
            {(q.prompt.split("______")).map((s, i, arr) => (
              <span key={i}>{s}{i < arr.length - 1 && <input className="rt-input" value={value || ""} onChange={(e) => onChange(e.target.value)} placeholder={t("rt.answer.ph")} autoComplete="off" spellCheck="false" />}</span>
            ))}
            {!q.prompt.includes("______") && <input className="rt-input" value={value || ""} onChange={(e) => onChange(e.target.value)} autoComplete="off" />}
          </p>
        ) : c.kind === "match" ? (
          <>
            {q.prompt && <p className="cf-prompt">{q.prompt}</p>}
            <div className="cf-letters" role="radiogroup">
              {c.options.map((o) => <button key={o} type="button" role="radio" aria-checked={value === o} className={value === o ? "on" : ""} onClick={() => onChange(o)}>{o}</button>)}
            </div>
          </>
        ) : (
          <>
            {q.prompt && <p className="cf-prompt">{q.prompt}</p>}
            {!q.prompt && kind === "listening" && <p className="cf-prompt muted">{t("cf.chooseReply")}</p>}
            <div className={`rt-options ${c.letters ? "letters" : "inline"}`} role="radiogroup">
              {c.options.map((o, i) => (
                <label key={o} className={`rt-opt ${value === o ? "on" : ""}`}>
                  <input type="radio" name={q.id} checked={value === o} onChange={() => onChange(o)} />
                  {c.letters && <span className="ltr">{L[i]}</span>}<span>{o}</span>
                </label>
              ))}
            </div>
          </>
        )}
      </div>
    </div>
  );
}

function ScoreBadge({ score, label }) {
  const pct = Math.min(1, score / 75);
  return (
    <div className="cf-score">
      <svg viewBox="0 0 120 120" width="140" height="140" aria-hidden="true">
        <circle cx="60" cy="60" r="52" fill="none" stroke="#E4E7EC" strokeWidth="10" />
        <circle cx="60" cy="60" r="52" fill="none" stroke="#059669" strokeWidth="10" strokeLinecap="round" strokeDasharray={`${pct * 326.7} 400`} transform="rotate(-90 60 60)" />
      </svg>
      <div><b>{score}</b><small>/75</small></div>
      <span className={`cf-level l-${cefrLevel(score)}`}>{label || cefrLevel(score)}</span>
    </div>
  );
}

function PaperResult({ test, kind, parts, items, answers, result, onRetry }) {
  const { t } = useI18n();
  const res = Object.fromEntries((result.results || []).map((r) => [r.exercise_id, r]));
  const [script, setScript] = useState(null);
  useEffect(() => { if (kind === "listening") supabase.rpc("listening_transcript", { p_exam_id: test.id }).then(({ data }) => setScript(data || [])); }, [kind, test.id]);
  return (
    <div className="rt-result cf-result">
      <div className="cf-result-top">
        <ScoreBadge score={Number(result.band)} />
        <div className="rt-scores">
          <div className="rt-score"><small>{t("rt.score")}</small><b>{result.raw}/{result.max}</b></div>
          <div className="rt-score"><small>{t("rt.xp")}</small><b>+{result.xp}</b></div>
          {result.gems > 0 && <div className="rt-score gem"><small>{t("rt.gems")}</small><b>+{result.gems} 💎</b></div>}
        </div>
      </div>
      <p className="rt-note">{t("cf.scaleNote")}</p>
      <div className="rt-actions">
        <button className="submit-btn" onClick={onRetry}>{t("rt.again")}</button>
        <Link to="/practice" className="btn-quiet">{t("pt.back")}</Link>
      </div>
      {parts.map((p) => (
        <section key={p.part} className="cf-review">
          <h3>Part {p.part}</h3>
          <ol className="rt-review">
            {items.filter((q) => String(q.content.part) === String(p.part)).map((q) => {
              const r = res[q.id];
              return (
                <li key={q.id} className={r?.correct ? "ok" : "bad"}>
                  <span className="rt-num">{q.content.number}</span>
                  <div>
                    <p className="rt-prompt">{q.prompt || t("cf.reply")}</p>
                    <p className="rt-line"><span>{t("rt.yours")}:</span> <b className="yours">{answers[q.id] || t("rt.none")}</b></p>
                    {!r?.correct && <p className="rt-line"><span>{t("rt.correct")}:</span> <b className="right">{String(r?.correct_answer ?? "")}</b></p>}
                  </div>
                </li>
              );
            })}
          </ol>
          {script?.find((s) => s.part === p.part) && (
            <details className="cf-script"><summary>{t("lt.transcript")}</summary>
              {script.find((s) => s.part === p.part).script.map((l, i) => <p key={i}><b>{l.who}:</b> {l.text}</p>)}
            </details>
          )}
        </section>
      ))}
    </div>
  );
}

/* ═════════════ Writing ═════════════ */
const draftKey = (id) => `mocklify.cefrw.${id}`;
export function CefrWriting({ test, onDone, mock, onExitMock }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const { section, error, items } = useSection(test.id);
  const [stage, setStage] = useState(mock ? "test" : "intro");
  const [texts, setTexts] = useState(() => { try { return JSON.parse(localStorage.getItem(draftKey(test.id))) || {}; } catch { return {}; } });
  const [result, setResult] = useState(null);
  const [err, setErr] = useState(null);
  useEffect(() => { try { localStorage.setItem(draftKey(test.id), JSON.stringify(texts)); } catch { /* */ } }, [texts, test.id]);

  const submit = useCallback(async () => {
    const { data, error: e } = await supabase.rpc("submit_writing", { p_exam_id: test.id, p_answers: texts });
    if (e) return setErr(e.message);
    try { localStorage.removeItem(draftKey(test.id)); } catch { /* */ }
    refreshProfile();
    if (mock) return onDone?.({ ...data, words: Object.fromEntries(items.map((q) => [q.content.task, words(texts[q.id])])) });
    setResult(data); setStage("result"); onDone?.(data);
  }, [texts, test.id, refreshProfile, onDone, mock, items]);

  if (error || err) return <div className="alert error">{error || err}</div>;
  if (!section) return <div className="loader" />;
  const has = Object.values(texts).some((v) => v?.trim());

  if (stage === "intro") return (
    <ExamCheck section="writing" onStart={() => setStage("test")} startLabel={has ? t("wt.continue") : null} info={<>
      <p>{t("cf.w.intro")}</p>
      <ul className="cf-wtasks">{items.map((q) => <li key={q.id}><b>{q.content.task === "2" ? "Part 2" : `Task ${q.content.task}`}</b><span>{q.content.level} · {q.content.words} {t("cf.words")}</span></li>)}</ul>
      <div className="rt-intro-meta"><span><b>{test.duration_min}</b> {t("sp.min")}</span></div>
    </>} />
  );
  if (stage === "result") return (
    <div className="rt-result cf-result">
      <h2>{t("cf.w.done")}</h2>
      <div className="rt-scores">
        <div className="rt-score"><small>{t("rt.xp")}</small><b>+{result.xp}</b></div>
        {result.gems > 0 && <div className="rt-score gem"><small>{t("rt.gems")}</small><b>+{result.gems} 💎</b></div>}
      </div>
      {items.map((q) => {
        const n = words(texts[q.id]);
        const ok = n >= q.content.min && n <= q.content.max * 1.1;
        return (
          <section key={q.id} className="cf-wreview">
            <h3>{q.content.task === "2" ? "Part 2" : `Task ${q.content.task}`} <small className={ok ? "ok" : "bad"}>{n} {t("cf.words")} · {t("cf.target")} {q.content.words}</small></h3>
            <p className="cf-wprompt">{q.prompt}</p>
            <ul className="wt-checklist">{["cf.w.c1", "cf.w.c2", "cf.w.c3", "cf.w.c4"].map((k) => <li key={k}>{t(k)}</li>)}</ul>
            <p className="wt-text">{texts[q.id] || "—"}</p>
          </section>
        );
      })}
      <div className="rt-actions"><button className="submit-btn" onClick={() => { setTexts({}); setStage("intro"); }}>{t("rt.again")}</button><Link to="/practice" className="btn-quiet">{t("pt.back")}</Link></div>
    </div>
  );
  return <WritingEditor test={test} situation={section.content.situation} items={items} texts={texts} setTexts={setTexts} onSubmit={submit} onExit={mock ? onExitMock : () => setStage("intro")} mock={mock} />;
}

function WritingEditor({ test, situation, items, texts, setTexts, onSubmit, onExit, mock }) {
  const { t } = useI18n();
  const [active, setActive] = useState(0);
  const [confirm, setConfirm] = useState(null);
  const q = items[active];
  const n = words(texts[q.id]);
  const c = q.content;
  const state = n === 0 ? "" : n < c.min ? "low" : n > c.max * 1.1 ? "high" : "ok";
  return (
    <div className="rt cf cf-writing">
      {!mock && <FsGuard />}
      <header className="rt-bar">
        <button className="rt-exit" onClick={() => setConfirm("exit")}>{t("rt.exit")}</button>
        <div className="rt-title">CEFR · {test.number}. {test.title}</div>
        <Timer seconds={test.duration_min * 60} onEnd={onSubmit} />
        <button className="rt-submit" onClick={() => setConfirm("submit")}>{t("rt.submit")}</button>
      </header>
      <nav className="cf-parts" role="tablist">
        {items.map((x, i) => {
          const w = words(texts[x.id]);
          return (
            <button key={x.id} role="tab" aria-selected={i === active} className={i === active ? "on" : ""} onClick={() => setActive(i)}>
              <b>{x.content.task === "2" ? "Part 2" : `Task ${x.content.task}`}</b><small>{w} / {x.content.words}</small>
              <i style={{ transform: `scaleX(${Math.min(1, w / x.content.min)})` }} />
            </button>
          );
        })}
      </nav>
      <div className="cf-body cf-wbody">
        <section className="cf-material">
          {c.task !== "2" && <div className="cf-situation">{situation.split("\n").map((l, i) => <p key={i}>{l}</p>)}</div>}
          <div className="cf-task"><span className="cf-tag">{c.task === "2" ? "Part 2 · C1" : `Task ${c.task} · ${c.level}`}</span><p>{q.prompt}</p>
            <p className="cf-req">{t(c.task === "2" ? "cf.w.req2" : c.task === "1.1" ? "cf.w.req11" : "cf.w.req12", { w: c.words })}</p></div>
        </section>
        <section className="cf-editor">
          <textarea value={texts[q.id] || ""} onChange={(e) => setTexts((x) => ({ ...x, [q.id]: e.target.value }))} placeholder={t("wt.placeholder")} spellCheck="false" lang="en" />
          <div className={`cf-count ${state}`}>
            <b>{n}</b> {t("cf.words")} · {t("cf.target")} {c.words}
            <div className="cf-count-bar"><i style={{ width: `${Math.min(100, (n / c.max) * 100)}%` }} /><span style={{ left: `${(c.min / c.max) * 100}%` }} /></div>
          </div>
        </section>
      </div>
      {confirm === "exit" && <Confirm text={t("wt.exitQ")} yes={t("rt.leave")} no={t("rt.stay")} danger onYes={onExit} onNo={() => setConfirm(null)} />}
      {confirm === "submit" && <Confirm text={t("cf.submitQ")} yes={t("rt.submitNow")} no={t("rt.back")} onYes={() => { setConfirm(null); onSubmit(); }} onNo={() => setConfirm(null)} />}
    </div>
  );
}

/* ═════════════ Speaking ═════════════ */
const SR = typeof window !== "undefined" && (window.SpeechRecognition || window.webkitSpeechRecognition);
export function CefrSpeaking({ test, onDone, mock, onExitMock, mockStream }) {
  const { t } = useI18n();
  const { section, error, items } = useSection(test.id);
  const [stage, setStage] = useState(mock ? "exam" : "intro");
  const [stream, setStream] = useState(mockStream || null);
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);
  const [err, setErr] = useState(null);
  const { refreshProfile } = useAuth();
  useEffect(() => () => { if (!mock) stream?.getTracks().forEach((tr) => tr.stop()); }, [stream, mock]);

  const finish = useCallback(async (ans) => {
    setStage("saving");
    const payload = Object.fromEntries(Object.entries(ans).map(([k, v]) => [k, { sec: v.sec, transcript: v.transcript }]));
    const { data, error: e } = await supabase.rpc("submit_speaking_live", { p_exam_id: test.id, p_answers: payload });
    if (e) { setErr(e.message); return; }
    refreshProfile();
    if (mock) return onDone?.(data);
    setResult(data); setStage("result"); onDone?.(data);
  }, [test.id, refreshProfile, onDone, mock]);

  if (error || err) return <div className="alert error">{error || err}</div>;
  if (!section) return <div className="loader" />;
  const picsMissing = !(section.content.p12?.pics || []).every(Boolean);

  if (stage === "intro") return (
    <ExamCheck section="speaking" stream={stream} setStream={setStream} startLabel={t("sx.start")} onStart={() => setStage("exam")} info={<>
      <p>{t("cf.s.intro")}</p>
      <ul className="cf-wtasks">
        <li><b>Part 1.1</b><span>{t("cf.s.p11")}</span></li><li><b>Part 1.2</b><span>{t("cf.s.p12")}</span></li>
        <li><b>Part 2</b><span>{t("cf.s.p2")}</span></li><li><b>Part 3</b><span>{t("cf.s.p3")}</span></li>
      </ul>
    </>} />
  );
  if (stage === "saving") return <div className="rt-intro"><div className="loader" /></div>;
  if (stage === "result") return (
    <div className="rt-result cf-result">
      <h2>{t("cf.s.done")}</h2>
      <div className="rt-scores">
        <div className="rt-score"><small>{t("cf.s.answered")}</small><b>{result.answered}/{items.length}</b></div>
        <div className="rt-score"><small>{t("rt.xp")}</small><b>+{result.xp}</b></div>
        {result.gems > 0 && <div className="rt-score gem"><small>{t("rt.gems")}</small><b>+{result.gems} 💎</b></div>}
      </div>
      {items.map((q, i) => (
        <section key={q.id} className="cf-wreview">
          <h3>Part {q.content.part} <small>{answers[q.id]?.sec || 0}s / {q.content.time}s</small></h3>
          <p className="cf-wprompt">{q.prompt}</p>
          {answers[q.id]?.url && <audio controls src={answers[q.id].url} />}
          {answers[q.id]?.transcript && <p className="wt-text">“{answers[q.id].transcript}”</p>}
        </section>
      ))}
      <div className="rt-actions"><button className="submit-btn" onClick={() => { setAnswers({}); setStage("intro"); }}>{t("rt.again")}</button><Link to="/practice" className="btn-quiet">{t("pt.back")}</Link></div>
    </div>
  );
  return <SpeakingExam test={test} content={section.content} items={items} stream={stream} picsMissing={picsMissing}
                       onAnswer={(id, v) => setAnswers((a) => ({ ...a, [id]: v }))} onFinish={(all) => finish(all)} answers={answers} onExit={mock ? onExitMock : () => setStage("intro")} mock={mock} />;
}

function SpeakingExam({ test, content, items, stream, onAnswer, onFinish, answers, onExit, mock }) {
  const { t } = useI18n();
  const [idx, setIdx] = useState(0);
  const [phase, setPhase] = useState("listen"); // listen | prep | speak
  const [left, setLeft] = useState(0);
  const [confirm, setConfirm] = useState(false);
  const all = useRef({});
  const q = items[idx];
  const c = q.content;
  const audio = useRef(null);
  const rec = useRef(null);
  const sr = useRef(null);
  const chunks = useRef([]);
  const text = useRef("");
  const startedAt = useRef(0);

  const stopRec = () => {
    try { sr.current?.stop(); } catch { /* */ }
    if (rec.current && rec.current.state !== "inactive") rec.current.stop(); else saveAnswer(null);
  };

  const saveAnswer = (blob) => {
    const sec = Math.round((Date.now() - startedAt.current) / 1000);
    const v = { sec, transcript: text.current.trim(), url: blob ? URL.createObjectURL(blob) : null };
    all.current[q.id] = v; onAnswer(q.id, v);
    if (idx + 1 < items.length) { setIdx(idx + 1); setPhase("listen"); }
    else onFinish(all.current);
  };

  const startSpeak = () => {
    setPhase("speak"); setLeft(c.time); startedAt.current = Date.now(); text.current = ""; chunks.current = [];
    try {
      const r = new MediaRecorder(stream);
      r.ondataavailable = (e) => e.data.size && chunks.current.push(e.data);
      r.onstop = () => saveAnswer(new Blob(chunks.current, { type: r.mimeType }));
      r.start(); rec.current = r;
    } catch { rec.current = null; }
    if (SR) {
      try {
        const s = new SR(); s.lang = "en-US"; s.continuous = true; s.interimResults = false;
        s.onresult = (e) => { for (let i = e.resultIndex; i < e.results.length; i++) if (e.results[i].isFinal) text.current += " " + e.results[i][0].transcript; };
        s.onend = () => { if (rec.current?.state === "recording") try { s.start(); } catch { /* */ } };
        s.start(); sr.current = s;
      } catch { sr.current = null; }
    }
  };

  // Har savol: imtihonchi ovozi → (tayyorgarlik) → signal → javob
  useEffect(() => {
    if (phase !== "listen") return;
    const el = audio.current; if (!el) return;
    el.src = c.audio; el.volume = getVol();
    const next = () => { if (c.prep) { setPhase("prep"); setLeft(c.prep); } else { beep(); startSpeak(); } };
    el.onended = next; el.onerror = next;
    el.play().catch(next);
  }, [idx, phase]); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (phase !== "prep" && phase !== "speak") return;
    const id = setInterval(() => setLeft((l) => {
      if (l <= 1) { clearInterval(id); if (phase === "prep") { beep(); startSpeak(); } else stopRec(); return 0; }
      return l - 1;
    }), 1000);
    return () => clearInterval(id);
  }, [phase, idx]); // eslint-disable-line react-hooks/exhaustive-deps

  const pics = content.p12?.pics || [];
  return (
    <div className="rt cf cf-speaking">
      {!mock && <FsGuard />}
      <audio ref={audio} preload="auto" />
      <header className="rt-bar">
        <button className="rt-exit" onClick={() => setConfirm(true)}>{t("rt.exit")}</button>
        <div className="rt-title">CEFR · {test.number}. {test.title}</div>
        <span className="sx-count">{idx + 1}/{items.length}</span>
      </header>
      <div className="cf-sstage">
        <div className="cf-spart">Part {c.part}</div>
        <Examiner state={phase === "listen" ? "speaking" : phase === "speak" ? "listening" : "idle"} level={phase === "listen" ? 0.5 : 0.2} size={110} />
        <h2 className="cf-sq">{q.prompt}</h2>
        {c.part === "1.2" && (
          <div className="cf-pics">
            {[0, 1].map((i) => pics[i]
              ? <img key={i} src={pics[i]} alt={content.p12.alt?.[i] || ""} />
              : <div key={i} className="cf-pic-alt"><span>🖼️</span><p>{content.p12.alt?.[i]}</p></div>)}
          </div>
        )}
        {c.part === "2" && (
          <div className="cf-card">
            {content.p2?.pic ? <img src={content.p2.pic} alt={content.p2.alt || ""} /> : null}
            <ol>{c.qs.map((x) => <li key={x}>{x}</li>)}</ol>
          </div>
        )}
        {c.part === "3" && (
          <div className="cf-debate">
            <div className="for"><b>FOR</b><ul>{c.for.map((x) => <li key={x}>{x}</li>)}</ul></div>
            <div className="against"><b>AGAINST</b><ul>{c.against.map((x) => <li key={x}>{x}</li>)}</ul></div>
          </div>
        )}
        <div className={`cf-phase ${phase}`}>
          {phase === "listen" && <span>{t("cf.s.listen")}</span>}
          {phase === "prep" && <><span>{t("cf.s.prep")}</span><b>{fmtTime(left)}</b></>}
          {phase === "speak" && <><span className="cf-rec"><i />{t("cf.s.speak")}</span><b>{fmtTime(left)}</b>
            <button className="btn-quiet" onClick={stopRec}>{t("cf.s.next")}</button></>}
        </div>
      </div>
      {confirm && <Confirm text={t("rt.exitQ")} yes={t("rt.leave")} no={t("rt.stay")} danger onYes={() => { try { rec.current?.stop(); sr.current?.abort(); } catch { /* */ } onExit(); }} onNo={() => setConfirm(false)} />}
    </div>
  );
}

let bctx = null;
function beep() {
  try {
    bctx = bctx || new (window.AudioContext || window.webkitAudioContext)();
    const o = bctx.createOscillator(), g = bctx.createGain(), t0 = bctx.currentTime;
    o.frequency.value = 880; g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(0.25, t0 + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.4);
    o.connect(g).connect(bctx.destination); o.start(t0); o.stop(t0 + 0.42);
  } catch { /* */ }
}
