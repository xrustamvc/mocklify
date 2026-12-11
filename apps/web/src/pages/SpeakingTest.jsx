import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";

const fmt = (s) => `${Math.floor(s / 60)}:${String(Math.max(0, Math.floor(s % 60))).padStart(2, "0")}`;
const pickMime = () => {
  if (typeof MediaRecorder === "undefined") return null;
  return ["audio/webm;codecs=opus", "audio/webm", "audio/mp4", "audio/ogg"].find((m) => MediaRecorder.isTypeSupported(m)) || "";
};

// IELTS Speaking: kirish (mikrofon tekshiruvi) → imtihon (savol → javob yozish) → natija
export default function SpeakingTest({ test, onDone }) {
  const { t } = useI18n();
  const [data, setData] = useState(null);
  const [stage, setStage] = useState("intro");
  const [stream, setStream] = useState(null);
  const [recs, setRecs] = useState({});
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    supabase.from("exam_sections")
      .select("content, exam_items(sort_order, exercise:exercises(id, prompt, content))")
      .eq("exam_id", test.id).order("sort_order").limit(1).single()
      .then(({ data: d, error: e }) => {
        if (e) return setError(e.message);
        d.exam_items.sort((a, b) => a.sort_order - b.sort_order);
        setData({ content: d.content, items: d.exam_items.map((i) => i.exercise) });
      });
  }, [test.id]);

  useEffect(() => () => stream?.getTracks().forEach((tr) => tr.stop()), [stream]);

  if (error) return <div className="alert error">{error}</div>;
  if (!data) return <div className="loader" />;

  if (stage === "intro") {
    return <Intro test={test} items={data.items} stream={stream} setStream={setStream} onStart={() => { setRecs({}); setStage("exam"); }} />;
  }
  if (stage === "exam") {
    return <Exam test={test} data={data} stream={stream}
                 onExit={() => setStage("intro")}
                 onFinish={(r) => { setRecs(r); setStage("saving"); }} />;
  }
  if (stage === "saving") {
    return <Saving test={test} items={data.items} recs={recs}
                   onSaved={(res) => { setResult(res); setStage("result"); onDone?.(); }} />;
  }
  return <Result test={test} items={data.items} recs={recs} result={result}
                 onRetry={() => { setRecs({}); setResult(null); setStage("exam"); }} />;
}

function Intro({ test, items, stream, setStream, onStart }) {
  const { t } = useI18n();
  const [micErr, setMicErr] = useState(null);
  const [level, setLevel] = useState(0);
  const supported = pickMime() !== null && !!navigator.mediaDevices?.getUserMedia;

  const check = async () => {
    setMicErr(null);
    try {
      const s = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } });
      setStream(s);
    } catch {
      setMicErr(t("st.micDenied"));
    }
  };

  useEffect(() => {
    if (!stream) return;
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const an = ctx.createAnalyser();
    an.fftSize = 512;
    ctx.createMediaStreamSource(stream).connect(an);
    const buf = new Uint8Array(an.fftSize);
    let raf;
    const tick = () => {
      an.getByteTimeDomainData(buf);
      let peak = 0;
      for (const v of buf) peak = Math.max(peak, Math.abs(v - 128));
      setLevel(Math.min(1, peak / 64));
      raf = requestAnimationFrame(tick);
    };
    tick();
    return () => { cancelAnimationFrame(raf); ctx.close(); };
  }, [stream]);

  return (
    <div className="rt-intro">
      <p>{t("st.intro")}</p>
      <div className="rt-intro-meta">
        <span><b>3</b> {t("lt.parts")}</span>
        <span><b>{items.length}</b> {t("rt.questions")}</span>
        <span><b>{test.duration_min}</b> {t("sp.min")}</span>
      </div>
      {!supported ? (
        <div className="alert error">{t("st.unsupported")}</div>
      ) : (
        <div className="st-mic">
          {!stream ? (
            <button className="btn-quiet" onClick={check}>{t("st.checkMic")}</button>
          ) : (
            <div className="st-meter" aria-label={t("st.micOk")}>
              <span>{t("st.micOk")}</span>
              <div className="st-meter-bar"><i style={{ width: `${Math.round(level * 100)}%` }} /></div>
            </div>
          )}
          {micErr && <div className="alert error">{micErr}</div>}
        </div>
      )}
      <button className="submit-btn" disabled={!stream} onClick={onStart}>{t("rt.start")}</button>
    </div>
  );
}

// Imtihon ketma-ketligi: har savol uchun ask → (Part 2: prep → cue) → answer
function buildSteps(items) {
  const steps = [];
  items.forEach((q) => {
    if (q.content.part === 2) {
      steps.push({ kind: "ask", q, key: "p2-intro" });
      steps.push({ kind: "prep", q });
      steps.push({ kind: "ask", q, key: "p2-start" });
    } else {
      steps.push({ kind: "ask", q, key: q.content.key });
    }
    steps.push({ kind: "answer", q });
  });
  steps.push({ kind: "ask", q: null, key: "end" });
  return steps;
}

function Exam({ test, data, stream, onExit, onFinish }) {
  const { t } = useI18n();
  const steps = useMemo(() => buildSteps(data.items), [data.items]);
  const [i, setI] = useState(0);
  const [left, setLeft] = useState(0);
  const [confirm, setConfirm] = useState(false);
  const [notes, setNotes] = useState("");
  const recs = useRef({});
  const rec = useRef(null);
  const audio = useRef(null);
  const step = steps[i];
  const base = data.content.audio;

  const next = useCallback(() => setI((n) => n + 1), []);

  const stopRec = useCallback(() => {
    if (rec.current && rec.current.state !== "inactive") rec.current.stop();
  }, []);

  // Har bosqich boshlanganda
  useEffect(() => {
    if (!step) { onFinish(recs.current); return; }
    if (step.kind === "ask") {
      const a = audio.current;
      a.src = `${base}${step.key}.mp3`;
      a.play().catch(() => setTimeout(next, 1500));
      return () => a.pause();
    }
    if (step.kind === "prep") {
      setLeft(step.q.content.prep_sec || 60);
      return;
    }
    if (step.kind === "answer") {
      const mime = pickMime();
      const r = new MediaRecorder(stream, mime ? { mimeType: mime } : undefined);
      const chunks = [];
      const started = Date.now();
      r.ondataavailable = (e) => e.data.size && chunks.push(e.data);
      r.onstop = () => {
        const blob = new Blob(chunks, { type: r.mimeType || "audio/webm" });
        recs.current[step.q.id] = { blob, url: URL.createObjectURL(blob), sec: Math.round((Date.now() - started) / 1000) };
        next();
      };
      r.start(1000);
      rec.current = r;
      setLeft(step.q.content.max_sec || 45);
      return () => { if (r.state !== "inactive") { r.onstop = null; r.stop(); } };
    }
  }, [i]); // eslint-disable-line react-hooks/exhaustive-deps

  // Qolgan vaqt
  useEffect(() => {
    if (!step || (step.kind !== "prep" && step.kind !== "answer")) return;
    const id = setInterval(() => setLeft((s) => s - 1), 1000);
    return () => clearInterval(id);
  }, [i, step]);

  useEffect(() => {
    if (!step || left > 0) return;
    if (step.kind === "prep") next();
    if (step.kind === "answer") stopRec();
  }, [left]); // eslint-disable-line react-hooks/exhaustive-deps

  const q = step?.q;
  const part = q?.content.part ?? 3;
  const answered = Object.keys(recs.current).length;
  const isCue = !!q && part === 2;

  return (
    <div className="rt st">
      <header className="rt-bar">
        <button className="rt-exit" onClick={() => setConfirm(true)}>{t("rt.exit")}</button>
        <div className="rt-title">{test.number}. {test.title}</div>
        <div className="st-progress-text">{answered}/{data.items.length}</div>
      </header>
      <div className="st-parts" aria-hidden="true">
        {[1, 2, 3].map((p) => <span key={p} className={p === part ? "on" : p < part ? "done" : ""}>Part {p}</span>)}
      </div>
      <audio ref={audio} onEnded={() => step?.kind === "ask" && next()} onError={() => step?.kind === "ask" && setTimeout(next, 1200)} />

      <div className="st-stage">
        {step && (
          <div className="st-card-wrap">
            {isCue && q ? (
              <div className="st-cue">
                <div className="st-cue-label">{t("st.cue")}</div>
                <h2>{q.prompt}</h2>
                <p>{t("st.youShouldSay")}</p>
                <ul>{q.content.bullets.map((b) => <li key={b}>{b}</li>)}</ul>
                <p>{q.content.explain}</p>
              </div>
            ) : q ? (
              <div className="st-question">
                <div className="st-cue-label">{part === 1 ? data.content.p1_topic : data.content.p3_topic}</div>
                <h2>{q.prompt}</h2>
              </div>
            ) : (
              <div className="st-question"><h2>{t("st.end")}</h2></div>
            )}

            {step.kind === "ask" && (
              <div className="st-status"><span className="st-dot listen" />{t("st.listening")}</div>
            )}
            {step.kind === "prep" && (
              <div className="st-prep">
                <div className="st-status"><span className="st-dot" />{t("st.prepare")} · {fmt(left)}</div>
                <textarea value={notes} onChange={(e) => setNotes(e.target.value)} placeholder={t("st.notes")} aria-label={t("st.notes")} />
                <button className="btn-quiet" onClick={next}>{t("st.ready")}</button>
              </div>
            )}
            {step.kind === "answer" && (
              <div className="st-answer">
                <div className="st-status rec"><span className="st-dot rec" />{t("st.recording")} · {fmt(left)}</div>
                <div className="st-timebar"><i style={{ width: `${(left / (q.content.max_sec || 45)) * 100}%` }} /></div>
                <button className="submit-btn" onClick={stopRec}>{t("st.done")}</button>
              </div>
            )}
          </div>
        )}
      </div>

      {confirm && (
        <div className="rt-modal" role="dialog" aria-modal="true">
          <div className="rt-modal-box">
            <p>{t("st.exit.confirm")}</p>
            <div className="rt-modal-actions">
              <button className="btn-quiet" onClick={() => setConfirm(false)}>{t("rt.stay")}</button>
              <button className="btn-danger" onClick={() => { setConfirm(false); onExit(); }}>{t("rt.leave")}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function Saving({ test, items, recs, onSaved }) {
  const { t } = useI18n();
  const { session, refreshProfile } = useAuth();
  const [err, setErr] = useState(null);
  const ran = useRef(false);

  const save = useCallback(async () => {
    setErr(null);
    const uid = session.user.id;
    const folder = `${uid}/${test.id}/${Date.now()}`;
    const answers = {};
    try {
      await Promise.all(items.filter((q) => recs[q.id]).map(async (q) => {
        const r = recs[q.id];
        const ext = r.blob.type.includes("mp4") ? "m4a" : r.blob.type.includes("ogg") ? "ogg" : "webm";
        const path = `${folder}/${q.content.number}.${ext}`;
        const { error } = await supabase.storage.from("speaking").upload(path, r.blob, { contentType: r.blob.type.split(";")[0] });
        if (error) throw error;
        answers[q.id] = path;
      }));
      const { data, error } = await supabase.rpc("submit_speaking", { p_exam_id: test.id, p_answers: answers });
      if (error) throw error;
      refreshProfile();
      onSaved(data);
    } catch (e) {
      setErr(e.message || String(e));
    }
  }, [items, recs, session, test.id, refreshProfile, onSaved]);

  useEffect(() => { if (!ran.current) { ran.current = true; save(); } }, [save]);

  return (
    <div className="rt-intro">
      {err ? (
        <>
          <div className="alert error">{t("st.saveErr")} ({err})</div>
          <button className="submit-btn" onClick={save}>{t("st.retrySave")}</button>
        </>
      ) : (
        <><div className="loader" /><p className="lt-tip">{t("st.saving")}</p></>
      )}
    </div>
  );
}

function Result({ items, recs, result, onRetry }) {
  const { t } = useI18n();
  const criteria = ["st.c.fluency", "st.c.vocab", "st.c.grammar", "st.c.pron"];
  return (
    <div className="rt-result">
      <h2>{t("st.doneTitle")}</h2>
      <div className="rt-scores">
        <div className="rt-score"><small>{t("st.answered")}</small><b>{result.answered}/{items.length}</b></div>
        <div className="rt-score"><small>{t("rt.xp")}</small><b>+{result.xp}</b></div>
      </div>
      <div className="wt-ai-note">{t("st.ai")}</div>
      <div className="rt-actions">
        <button className="submit-btn" onClick={onRetry}>{t("rt.again")}</button>
        <Link className="btn-quiet as-link" to="/practice">{t("rt.list")}</Link>
      </div>

      <div className="wt-review">
        <h3>{t("st.checkTitle")}</h3>
        <ul className="wt-checklist">{criteria.map((k) => <li key={k}>{t(k)}</li>)}</ul>
      </div>

      <h3 className="st-listen-title">{t("st.listenBack")}</h3>
      {[1, 2, 3].map((p) => (
        <section key={p} className="st-review-part">
          <h4>Part {p}</h4>
          {items.filter((q) => q.content.part === p).map((q) => (
            <div key={q.id} className="st-review-item">
              <p>{q.prompt}</p>
              {recs[q.id] ? (
                <div className="st-review-audio">
                  <audio controls src={recs[q.id].url} preload="metadata" />
                  <span>{fmt(recs[q.id].sec)}</span>
                </div>
              ) : <span className="st-none">{t("rt.none")}</span>}
            </div>
          ))}
        </section>
      ))}
    </div>
  );
}
