import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard } from "../components/ExamCheck";

const LETTERS = ["A", "B", "C", "D", "E", "F"];

// IELTS Reading testi: kirish → yechish (matn + savollar, taymer) → natija
export default function ReadingTest({ test, onDone, mock }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [section, setSection] = useState(null);
  const [stage, setStage] = useState(mock ? "test" : "intro"); // intro | test | result
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [timeUp, setTimeUp] = useState(false);

  useEffect(() => {
    supabase.from("exam_sections")
      .select("id, title, sort_order, content, exam_items(sort_order, exercise:exercises(id, type, prompt, content))")
      .eq("exam_id", test.id).order("sort_order")
      .then(({ data, error: e }) => {
        if (e) return setError(e.message);
        if (!data?.length) return setError("no content");
        // Mock'da 3 ta matn bo'ladi: har bir savolga qaysi matnga tegishli ekanini belgilaymiz
        data.forEach((d, i) => { d.exam_items.sort((a, b) => a.sort_order - b.sort_order); d.exam_items.forEach((it) => { it.exercise.passage = i; }); });
        setSection({ ...data[0], passages: data, exam_items: data.flatMap((d) => d.exam_items) });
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
  }, [answers, test.id, refreshProfile, onDone, mock]);

  if (error) return <div className="alert error">{error}</div>;
  if (!section) return <div className="loader" />;

  if (stage === "intro") {
    return (
      <ExamCheck section="reading" onStart={() => { setAnswers({}); setStage("test"); }} info={<>
        <p>{t("rt.intro")}</p>
        <div className="rt-intro-meta">
          <span><b>{questions.length}</b> {t("rt.questions")}</span>
          <span><b>{test.duration_min}</b> {t("sp.min")}</span>
        </div>
      </>} />
    );
  }

  if (stage === "result") {
    return <Results test={test} questions={questions} result={result} answers={answers} timeUp={timeUp}
                    onRetry={() => { setAnswers({}); setResult(null); setStage("test"); }} />;
  }

  return <Player test={test} section={section} questions={questions} answers={answers} setAnswers={setAnswers}
                 onSubmit={submit} onExit={mock ? mock.onExit : () => setStage("intro")} />;
}

function Player({ test, section, questions, answers, setAnswers, onSubmit, onExit }) {
  const { t } = useI18n();
  const [left, setLeft] = useState(test.duration_min * 60);
  const [pane, setPane] = useState("passage"); // telefonda: passage | questions
  const [pi, setPi] = useState(0); // qaysi matn (mock'da 3 ta)
  const passages = section.passages || [section];
  const cur = passages[pi];
  const [confirm, setConfirm] = useState(null); // "submit" | "exit" | null
  const [sending, setSending] = useState(false);
  const submitted = useRef(false);

  const send = useCallback(async (auto) => {
    if (submitted.current) return;
    submitted.current = true;
    setSending(true);
    await onSubmit(auto);
  }, [onSubmit]);

  useEffect(() => {
    const id = setInterval(() => setLeft((s) => s - 1), 1000);
    return () => clearInterval(id);
  }, []);
  useEffect(() => { if (left <= 0) send(true); }, [left, send]);

  const answered = questions.filter((q) => answers[q.id] != null && String(answers[q.id]).trim() !== "").length;
  const set = (id, v) => setAnswers((a) => ({ ...a, [id]: v }));
  const mm = String(Math.max(0, Math.floor(left / 60))).padStart(2, "0");
  const ss = String(Math.max(0, left % 60)).padStart(2, "0");

  const groups = [];
  questions.filter((q) => (q.passage ?? 0) === pi).forEach((q) => {
    const g = q.content.group;
    if (!groups.length || groups[groups.length - 1].id !== g.id) groups.push({ ...g, items: [] });
    groups[groups.length - 1].items.push(q);
  });

  return (
    <div className="rt">
      <FsGuard />
      <header className="rt-bar">
        <button className="rt-exit" onClick={() => setConfirm("exit")}>{t("rt.exit")}</button>
        <div className="rt-title">{test.number}. {test.title}</div>
        <div className={`rt-timer ${left < 120 ? "low" : ""}`} aria-live="polite">{mm}:{ss}</div>
        <button className="rt-submit" disabled={sending}
                onClick={() => (answered < questions.length ? setConfirm("submit") : send(false))}>{t("rt.submit")}</button>
      </header>

      <div className="rt-tabs" role="tablist">
        <button role="tab" aria-selected={pane === "passage"} onClick={() => setPane("passage")}>{t("rt.passage")}</button>
        <button role="tab" aria-selected={pane === "questions"} onClick={() => setPane("questions")}>
          {t("rt.qs")} <span>{answered}/{questions.length}</span>
        </button>
      </div>

      <div className="rt-body">
        <article className={`rt-passage ${pane === "passage" ? "show" : ""}`} key={pi}>
          {passages.length > 1 && <p className="rt-pass-k">Reading Passage {pi + 1}</p>}
          <h2>{cur.content.title}</h2>
          {cur.content.subtitle && <p className="rt-pass-sub">{cur.content.subtitle}</p>}
          {cur.content.paragraphs.map((p, i) => (
            <p key={p.label || i}>{p.label && <b className="para">{p.label}</b>}{p.text}</p>
          ))}
          {cur.content.glossary && <p className="rt-gloss">{cur.content.glossary}</p>}
        </article>

        <section className={`rt-questions ${pane === "questions" ? "show" : ""}`}>
          <div className="rt-progress"><i style={{ width: `${(answered / questions.length) * 100}%` }} />
            <span>{answered}/{questions.length} {t("rt.answered")}</span></div>
          {groups.map((g) => (
            <div key={g.id} className="rt-group">
              <h3>{g.title}</h3>
              <p className="rt-instr">{g.instructions}</p>
              <GroupBox g={g} />
              {g.items.map((q) => (
                <Question key={q.id} q={q} value={answers[q.id]} onChange={(v) => set(q.id, v)} />
              ))}
            </div>
          ))}
          {pi + 1 < passages.length
            ? <button className="submit-btn rt-bottom-submit" onClick={() => { setPi(pi + 1); setPane("passage"); window.scrollTo(0, 0); }}>Reading Passage {pi + 2} →</button>
            : <button className="submit-btn rt-bottom-submit" disabled={sending}
                  onClick={() => (answered < questions.length ? setConfirm("submit") : send(false))}>{t("rt.submit")}</button>}
        </section>
      </div>
      {passages.length > 1 && (
        <nav className="rt-passnav" aria-label="Passages">
          {passages.map((p, i) => {
            const qs = questions.filter((q) => q.passage === i);
            const done = qs.filter((q) => answers[q.id] != null && String(answers[q.id]).trim() !== "").length;
            return (
              <button key={i} type="button" className={i === pi ? "on" : ""} onClick={() => { setPi(i); setPane("passage"); }}>
                <b>Part {i + 1}</b><span>{done}/{qs.length}</span>
              </button>
            );
          })}
        </nav>
      )}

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

// Guruh oldidagi ro'yxat (sarlavhalar, odamlar, so'zlar banki)
export function GroupBox({ g }) {
  if (!g.box) return null;
  return (
    <div className="rt-box">
      {g.box.title && <b>{g.box.title}</b>}
      <ul>{g.box.items.map(([k, v]) => <li key={k}><span>{k}</span>{v}</li>)}</ul>
    </div>
  );
}

export function Question({ q, value, onChange }) {
  const { t } = useI18n();
  const c = q.content;
  return (
    <div className={`rt-q ${value != null && value !== "" ? "done" : ""}`}>
      <span className="rt-num">{c.number}</span>
      <div className="rt-q-body">
        {q.type === "fill_blank" ? (
          <>
            <p className="rt-prompt">{q.prompt}</p>
            <input className="rt-input" value={value || ""} onChange={(e) => onChange(e.target.value)}
                   placeholder={t("rt.answer.ph")} aria-label={`${c.number}`} autoComplete="off" spellCheck="false" />
          </>
        ) : (
          <>
            <p className="rt-prompt">{q.prompt}</p>
            <div className={`rt-options ${c.letters ? "letters" : "inline"}`} role="radiogroup">
              {c.options.map((o, i) => (
                <label key={o} className={`rt-opt ${value === o ? "on" : ""}`}>
                  <input type="radio" name={q.id} checked={value === o} onChange={() => onChange(o)} />
                  {c.letters && <span className="ltr">{LETTERS[i]}</span>}
                  <span>{o}</span>
                </label>
              ))}
            </div>
          </>
        )}
      </div>
    </div>
  );
}

export function Results({ test, questions, result, answers, timeUp, onRetry }) {
  const { t } = useI18n();
  const byId = Object.fromEntries(result.results.map((r) => [r.exercise_id, r]));
  const fmt = (v) => (v == null || v === "" ? null : String(v));
  return (
    <div className="rt-result">
      {timeUp && <div className="alert ok">{t("rt.timeup")}</div>}
      <h2>{t("rt.result")}</h2>
      <div className="rt-scores">
        <div className="rt-score main"><small>{t("rt.band")}</small><b>{Number(result.band).toFixed(1)}</b></div>
        <div className="rt-score"><small>{t("rt.score")}</small><b>{result.raw}/{result.max}</b></div>
        <div className="rt-score"><small>{t("rt.xp")}</small><b>+{result.xp}</b></div>
        {result.gems > 0 && <div className="rt-score gem"><small>{t("rt.gems")}</small><b>+{result.gems} 💎</b></div>}
      </div>
      <p className="rt-note">{t("rt.note")}</p>
      <div className="rt-actions">
        <button className="submit-btn" onClick={onRetry}>{t("rt.again")}</button>
        <Link className="btn-quiet as-link" to="/practice">{t("rt.list")}</Link>
      </div>

      <h3>{t("rt.review")}</h3>
      <ol className="rt-review">
        {questions.map((q) => {
          const r = byId[q.id];
          return (
            <li key={q.id} className={r?.correct ? "ok" : "bad"}>
              <span className="rt-num">{q.content.number}</span>
              <div>
                <p className="rt-prompt">{q.prompt}</p>
                <p className="rt-line"><span>{t("rt.yours")}:</span> <b className="yours">{fmt(answers[q.id]) ?? t("rt.none")}</b></p>
                {!r?.correct && <p className="rt-line"><span>{t("rt.correct")}:</span> <b className="right">{fmt(r?.correct_answer)}</b></p>}
                {r?.explanation && <p className="rt-expl">{r.explanation}</p>}
              </div>
            </li>
          );
        })}
      </ol>
    </div>
  );
}
