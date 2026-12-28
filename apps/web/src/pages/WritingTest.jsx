import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard } from "../components/ExamCheck";
import WritingChart from "../components/WritingChart";

const countWords = (s) => (s.trim() ? s.trim().split(/\s+/).length : 0);
const draftKey = (id) => `mocklify.writing.${id}`;
const loadDraft = (id) => { try { return JSON.parse(localStorage.getItem(draftKey(id))) || {}; } catch { return {}; } };
const saveDraft = (id, v) => { try { localStorage.setItem(draftKey(id), JSON.stringify(v)); } catch { /* xotira yopiq */ } };
const clearDraft = (id) => { try { localStorage.removeItem(draftKey(id)); } catch { /* e'tiborsiz */ } };

// IELTS Writing testi: kirish → yozish (Task 1 + Task 2, 60 daqiqa) → topshirildi
export default function WritingTest({ test, onDone, mock }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [tasks, setTasks] = useState(null);
  const [stage, setStage] = useState(mock ? "test" : "intro");
  const [texts, setTexts] = useState(() => loadDraft(test.id));
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    supabase.from("exam_sections")
      .select("sort_order, exam_items(exercise:exercises(id, prompt, content))")
      .eq("exam_id", test.id).order("sort_order")
      .then(({ data, error: e }) => {
        if (e) return setError(e.message);
        setTasks(data.map((s) => s.exam_items[0].exercise));
      });
  }, [test.id]);

  const hasDraft = Object.values(texts).some((v) => v && v.trim());

  const submit = useCallback(async (auto = false) => {
    const { data, error: e } = await supabase.rpc("submit_writing", { p_exam_id: test.id, p_answers: texts });
    if (e) return setError(e.message);
    clearDraft(test.id);
    if (mock) { onDone?.(data); return; }
    setResult({ ...data, auto });
    setStage("result");
    refreshProfile();
    onDone?.(data);
  }, [texts, test.id, refreshProfile, onDone, mock]);

  if (error) return <div className="alert error">{error}</div>;
  if (!tasks) return <div className="loader" />;

  if (stage === "intro") {
    return (
      <ExamCheck section="writing" onStart={() => setStage("test")} startLabel={hasDraft ? t("wt.continue") : null} info={<>
        <p>{t("wt.intro")}</p>
        <div className="rt-intro-meta">
          <span><b>2</b> {t("wt.tasks")}</span>
          <span><b>{test.duration_min}</b> {t("sp.min")}</span>
        </div>
      </>} />
    );
  }

  if (stage === "result") return <Result tasks={tasks} texts={texts} result={result}
                                         onRetry={() => { setTexts({}); setResult(null); setStage("test"); }} />;

  return <Editor test={test} tasks={tasks} texts={texts}
                 setTexts={(fn) => setTexts((prev) => { const next = fn(prev); saveDraft(test.id, next); return next; })}
                 onSubmit={submit} onExit={mock ? mock.onExit : () => setStage("intro")} />;
}

function Editor({ test, tasks, texts, setTexts, onSubmit, onExit }) {
  const { t } = useI18n();
  const [active, setActive] = useState(0);
  const [left, setLeft] = useState(test.duration_min * 60);
  const [confirm, setConfirm] = useState(null);
  const [sending, setSending] = useState(false);
  const sent = useRef(false);

  const send = useCallback(async (auto) => {
    if (sent.current) return;
    sent.current = true;
    setSending(true);
    await onSubmit(auto);
  }, [onSubmit]);

  useEffect(() => { const id = setInterval(() => setLeft((s) => s - 1), 1000); return () => clearInterval(id); }, []);
  useEffect(() => { if (left <= 0) send(true); }, [left, send]);

  const words = useMemo(() => tasks.map((tk) => countWords(texts[tk.id] || "")), [tasks, texts]);
  const short = tasks.some((tk, i) => words[i] < tk.content.min_words);
  const task = tasks[active];
  const mm = String(Math.max(0, Math.floor(left / 60))).padStart(2, "0");
  const ss = String(Math.max(0, left % 60)).padStart(2, "0");

  return (
    <div className="rt wt">
      <FsGuard />
      <header className="rt-bar">
        <button className="rt-exit" onClick={() => setConfirm("exit")}>{t("rt.exit")}</button>
        <div className="rt-title">{test.number}. {test.title}</div>
        <div className={`rt-timer ${left < 300 ? "low" : ""}`}>{mm}:{ss}</div>
        <button className="rt-submit" disabled={sending} onClick={() => (short ? setConfirm("submit") : send(false))}>{t("rt.submit")}</button>
      </header>

      <div className="wt-tabs" role="tablist">
        {tasks.map((tk, i) => (
          <button key={tk.id} role="tab" aria-selected={active === i} onClick={() => setActive(i)}>
            Task {tk.content.task}
            <span className={words[i] >= tk.content.min_words ? "ok" : ""}>{words[i]}/{tk.content.min_words}</span>
          </button>
        ))}
      </div>

      <div className="wt-body">
        <section className="wt-task">
          <p className="wt-prompt">{task.prompt}</p>
          <WritingChart chart={task.content.chart} />
        </section>
        <section className="wt-editor">
          <textarea key={task.id} value={texts[task.id] || ""} spellCheck="false"
                    onChange={(e) => { const v = e.target.value; setTexts((p) => ({ ...p, [task.id]: v })); }}
                    placeholder={t("wt.placeholder")} aria-label={`Task ${task.content.task}`} />
          <div className="wt-count">
            <span className={words[active] >= task.content.min_words ? "ok" : ""}>
              {words[active]} {t("wt.words")}
            </span>
            <span>{t("wt.min", { n: task.content.min_words })} · {t("wt.saved")}</span>
          </div>
        </section>
      </div>

      {confirm && (
        <div className="rt-modal" role="dialog" aria-modal="true">
          <div className="rt-modal-box">
            <p>{confirm === "exit" ? t("wt.exit.confirm") : t("wt.short")}</p>
            <div className="rt-modal-actions">
              <button className="btn-quiet" onClick={() => setConfirm(null)}>{confirm === "exit" ? t("rt.stay") : t("wt.keep")}</button>
              <button className={confirm === "exit" ? "btn-quiet" : "btn-primary"}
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

function Result({ tasks, texts, result, onRetry }) {
  const { t } = useI18n();
  const checks = {
    1: ["wt.c1.overview", "wt.c1.features", "wt.c1.compare", "wt.c1.noopinion"],
    2: ["wt.c2.position", "wt.c2.paragraphs", "wt.c2.examples", "wt.c2.conclusion"],
  };
  return (
    <div className="rt-result">
      {result.auto && <div className="alert ok">{t("rt.timeup")}</div>}
      <h2>{t("wt.done")}</h2>
      <div className="rt-scores">
        {tasks.map((tk) => {
          const w = countWords(texts[tk.id] || "");
          return (
            <div key={tk.id} className={`rt-score ${w >= tk.content.min_words ? "" : "warn"}`}>
              <small>Task {tk.content.task}</small><b>{w}</b><small>{t("wt.words")} / {tk.content.min_words}</small>
            </div>
          );
        })}
        <div className="rt-score"><small>{t("rt.xp")}</small><b>+{result.xp}</b></div>
        {result.gems > 0 && <div className="rt-score gem"><small>{t("rt.gems")}</small><b>+{result.gems} 💎</b></div>}
      </div>
      <div className="wt-ai-note">{t("wt.ai")}</div>
      <div className="rt-actions">
        <button className="submit-btn" onClick={onRetry}>{t("rt.again")}</button>
        <Link className="btn-quiet as-link" to="/practice">{t("rt.list")}</Link>
      </div>

      {tasks.map((tk) => (
        <div key={tk.id} className="wt-review">
          <h3>Task {tk.content.task}: {t("wt.check")}</h3>
          <ul className="wt-checklist">{checks[tk.content.task].map((k) => <li key={k}>{t(k)}</li>)}</ul>
          <details>
            <summary>{t("wt.yourtext")}</summary>
            <p className="wt-text">{texts[tk.id] || "—"}</p>
          </details>
        </div>
      ))}
    </div>
  );
}
