import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard, getVol } from "../components/ExamCheck";
import { GroupBox, Question, Results } from "./ReadingTest";
import PlanMap from "../components/PlanMap";

const fmtTime = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(Math.floor(s % 60)).padStart(2, "0")}`;

// IELTS Listening testi: kirish → tinglash + javob berish → natija + transcript
export default function ListeningTest({ test, onDone, mock }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [section, setSection] = useState(null);
  const [stage, setStage] = useState(mock ? "test" : "intro");
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);
  const [timeUp, setTimeUp] = useState(false);
  const [script, setScript] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    supabase.from("exam_sections")
      .select("id, content, exam_items(sort_order, exercise:exercises(id, type, prompt, content))")
      .eq("exam_id", test.id).order("sort_order").limit(1).single()
      .then(({ data, error: e }) => {
        if (e) return setError(e.message);
        data.exam_items.sort((a, b) => a.sort_order - b.sort_order);
        setSection(data);
      });
  }, [test.id]);

  const questions = useMemo(() => (section ? section.exam_items.map((i) => i.exercise) : []), [section]);

  const submit = useCallback(async (auto = false) => {
    const { data, error: e } = await supabase.rpc("submit_practice", { p_exam_id: test.id, p_answers: answers });
    if (e) return setError(e.message);
    if (mock) { onDone?.(data); return; }
    setTimeUp(auto);
    setResult(data);
    setStage("result");
    refreshProfile();
    onDone?.(data);
    const { data: tr } = await supabase.rpc("listening_transcript", { p_exam_id: test.id });
    setScript(tr || []);
  }, [answers, test.id, refreshProfile, onDone, mock]);

  if (error) return <div className="alert error">{error}</div>;
  if (!section) return <div className="loader" />;

  if (stage === "intro") {
    return (
      <ExamCheck section="listening" onStart={() => { setAnswers({}); setStage("test"); }} info={<>
        <p>{t("lt.intro")}</p>
        <div className="rt-intro-meta">
          <span><b>{section.content.parts.length}</b> {t("lt.parts")}</span>
          <span><b>{questions.length}</b> {t("rt.questions")}</span>
          <span><b>{test.duration_min}</b> {t("sp.min")}</span>
        </div>
      </>} />
    );
  }

  if (stage === "result") {
    return (
      <>
        <Results test={test} questions={questions} result={result} answers={answers} timeUp={timeUp}
                 onRetry={() => { setAnswers({}); setResult(null); setScript(null); setStage("test"); }} />
        <Transcript parts={section.content.parts} script={script} />
      </>
    );
  }

  return <Player test={test} parts={section.content.parts} questions={questions} answers={answers}
                 setAnswers={setAnswers} onSubmit={submit} onExit={mock ? mock.onExit : () => setStage("intro")} />;
}

function AudioBar({ parts, onAllEnded }) {
  const { t } = useI18n();
  const audio = useRef(null);
  const [idx, setIdx] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [pos, setPos] = useState(0);
  const [dur, setDur] = useState(0);
  const [failed, setFailed] = useState(false);
  const autoNext = useRef(false);

  useEffect(() => {
    const a = audio.current;
    if (!a) return;
    setPos(0); setDur(0); setFailed(false);
    a.volume = getVol();
    a.load();
    if (autoNext.current) a.play().catch(() => setPlaying(false));
  }, [idx]);

  const toggle = () => {
    const a = audio.current;
    if (a.paused) a.play().catch(() => setFailed(true)); else a.pause();
  };

  const ended = () => {
    if (idx < parts.length - 1) { autoNext.current = true; setIdx(idx + 1); }
    else { setPlaying(false); onAllEnded?.(); }
  };

  return (
    <div className="lt-audio">
      <audio ref={audio} src={parts[idx].audio} preload="auto"
             onPlay={() => setPlaying(true)} onPause={() => setPlaying(false)} onEnded={ended}
             onTimeUpdate={(e) => setPos(e.target.currentTime)} onLoadedMetadata={(e) => setDur(e.target.duration)}
             onError={() => setFailed(true)} />
      <button className="lt-play" onClick={toggle} disabled={failed} aria-label={playing ? t("lt.pause") : t("lt.play")}>
        {playing
          ? <svg viewBox="0 0 24 24" width="20" height="20"><rect x="6" y="5" width="4" height="14" rx="1" fill="currentColor" /><rect x="14" y="5" width="4" height="14" rx="1" fill="currentColor" /></svg>
          : <svg viewBox="0 0 24 24" width="20" height="20"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5Z" fill="currentColor" /></svg>}
      </button>
      <div className="lt-track">
        <div className="lt-track-top">
          <b>Part {parts[idx].part}</b>
          <span>{parts[idx].title}</span>
          <span className="lt-time">{failed ? t("lt.noaudio") : `${fmtTime(pos)} / ${dur ? fmtTime(dur) : "--:--"}`}</span>
        </div>
        <div className="lt-progress"><i style={{ width: dur ? `${(pos / dur) * 100}%` : 0 }} /></div>
      </div>
      <div className="lt-parts" role="tablist" aria-label="Parts">
        {parts.map((p, i) => (
          <button key={p.part} role="tab" aria-selected={i === idx} onClick={() => { autoNext.current = playing; setIdx(i); }}>{p.part}</button>
        ))}
      </div>
    </div>
  );
}

function FormQuestion({ q, value, onChange }) {
  const [before, after] = q.prompt.split("______");
  const done = value != null && String(value).trim() !== "";
  return (
    <div className={`lt-form-row ${done ? "done" : ""}`}>
      <span className="rt-num">{q.content.number}</span>
      <label className="lt-form-line">
        {before}
        <input className="lt-blank" value={value || ""} onChange={(e) => onChange(e.target.value)}
               aria-label={`${q.content.number}`} autoComplete="off" spellCheck="false" />
        {after}
      </label>
    </div>
  );
}

function Player({ test, parts, questions, answers, setAnswers, onSubmit, onExit }) {
  const { t } = useI18n();
  const [left, setLeft] = useState(test.duration_min * 60);
  const [confirm, setConfirm] = useState(null);
  const [sending, setSending] = useState(false);
  const [audioDone, setAudioDone] = useState(false);
  const submitted = useRef(false);

  const send = useCallback(async (auto) => {
    if (submitted.current) return;
    submitted.current = true;
    setSending(true);
    await onSubmit(auto);
  }, [onSubmit]);

  useEffect(() => { const id = setInterval(() => setLeft((s) => s - 1), 1000); return () => clearInterval(id); }, []);
  useEffect(() => { if (left <= 0) send(true); }, [left, send]);

  const answered = questions.filter((q) => answers[q.id] != null && String(answers[q.id]).trim() !== "").length;
  const set = (id, v) => setAnswers((a) => ({ ...a, [id]: v }));
  const groups = [];
  questions.forEach((q) => {
    const g = q.content.group;
    if (!groups.length || groups[groups.length - 1].id !== g.id) groups.push({ ...g, items: [] });
    groups[groups.length - 1].items.push(q);
  });
  const trySubmit = () => (answered < questions.length ? setConfirm("submit") : send(false));

  return (
    <div className="rt lt">
      <FsGuard />
      <header className="rt-bar">
        <button className="rt-exit" onClick={() => setConfirm("exit")}>{t("rt.exit")}</button>
        <div className="rt-title">{test.number}. {test.title}</div>
        <div className={`rt-timer ${left < 120 ? "low" : ""}`} aria-live="polite">{fmtTime(Math.max(0, left))}</div>
        <button className="rt-submit" disabled={sending} onClick={trySubmit}>{t("rt.submit")}</button>
      </header>
      <AudioBar parts={parts} onAllEnded={() => setAudioDone(true)} />

      <div className="lt-body">
        <div className="lt-inner">
          {audioDone && <div className="alert ok">{t("lt.ended")}</div>}
          {groups.map((g, gi) => {
            const part = parts.find((p) => p.part === g.part);
            const first = gi === 0 || groups[gi - 1].part !== g.part;
            return (
              <section key={g.id} className={`lt-part${first ? "" : " cont"}`}>
                {first && <><h2>Part {g.part}</h2><p className="lt-context">{part?.context}</p></>}
                <h3>{g.title}</h3>
                <p className="rt-instr">{g.instructions}</p>
                <GroupBox g={g} />
                {g.kind === "map" ? (
                  <div className="lt-map">
                    <div className="lt-map-fig"><PlanMap spec={g.map} title={g.form || g.title} /></div>
                    <div className="lt-grid-wrap"><table className="lt-grid">
                      <thead><tr><th />{g.letters.map((l) => <th key={l}>{l}</th>)}</tr></thead>
                      <tbody>
                        {g.items.map((q) => (
                          <tr key={q.id} className={answers[q.id] ? "done" : ""}>
                            <th scope="row"><span className="rt-num">{q.content.number}</span>{q.prompt}</th>
                            {g.letters.map((l) => (
                              <td key={l}><label><input type="radio" name={q.id} checked={answers[q.id] === l} onChange={() => set(q.id, l)} aria-label={`${q.content.number} ${l}`} /><i>{l}</i></label></td>
                            ))}
                          </tr>
                        ))}
                      </tbody>
                    </table></div>
                  </div>
                ) : g.kind === "form" ? (
                  <div className="lt-form">
                    <div className="lt-form-title">{g.form}</div>
                    {g.items.map((q) => <FormQuestion key={q.id} q={q} value={answers[q.id]} onChange={(v) => set(q.id, v)} />)}
                  </div>
                ) : (
                  g.items.map((q) => <Question key={q.id} q={q} value={answers[q.id]} onChange={(v) => set(q.id, v)} />)
                )}
              </section>
            );
          })}
          <button className="submit-btn rt-bottom-submit" disabled={sending} onClick={trySubmit}>
            {t("rt.submit")} · {answered}/{questions.length}
          </button>
        </div>
      </div>

      {confirm && (
        <div className="rt-modal" role="dialog" aria-modal="true">
          <div className="rt-modal-box">
            <p>{confirm === "exit" ? t("rt.exit.confirm") : t("rt.unanswered", { n: questions.length - answered })}</p>
            <div className="rt-modal-actions">
              <button className="btn-quiet" onClick={() => setConfirm(null)}>{confirm === "exit" ? t("rt.stay") : t("rt.back")}</button>
              <button className={confirm === "exit" ? "btn-danger" : "btn-primary"}
                      onClick={() => { setConfirm(null); if (confirm === "exit") onExit(); else send(false); }}>
                {confirm === "exit" ? t("rt.leave") : t("rt.submitNow")}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function Transcript({ parts, script }) {
  const { t } = useI18n();
  if (!script || !script.length) return null;
  return (
    <div className="lt-transcript">
      <h3>{t("lt.transcript")}</h3>
      {script.map((s) => {
        const p = parts.find((x) => x.part === s.part);
        return (
          <details key={s.part}>
            <summary>Part {s.part}: {p?.title}</summary>
            <audio controls preload="none" src={p?.audio} className="lt-replay" />
            {s.script.map(([who, line], i) => (
              <p key={i}>{Object.keys(p?.names || {}).length > 1 && <b>{p.names[who]}:</b>} {line}</p>
            ))}
          </details>
        );
      })}
    </div>
  );
}
