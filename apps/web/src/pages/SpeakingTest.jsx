import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Examiner from "../components/Examiner";

// IELTS Speaking vaqtlari (soniya). TIME_SCALE faqat avtomatik sinov uchun.
const TIME_SCALE = (() => { try { return Number(localStorage.getItem("mocklify.timescale")) || 1; } catch { return 1; } })();
const T = {
  p1Max: 45, p1Silence: 2.2, p1Short: 4,
  p2Prep: 60, p2Max: 120, p2Silence: 4, p2Min: 60,
  p3Max: 75, p3Silence: 3, p3Short: 6,
  noSpeech: 10,
};
const VOICES = ["bf_emma", "bm_george", "bf_isabella", "bm_lewis"];
const SR = typeof window !== "undefined" ? window.SpeechRecognition || window.webkitSpeechRecognition : null;
const fmt = (s) => `${Math.floor(s / 60)}:${String(Math.max(0, Math.floor(s % 60))).padStart(2, "0")}`;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
class Cancelled extends Error {}

// Server AI (Gemini) chaqiruvi, vaqt chegarasi bilan
async function ai(body, ms = 15000) {
  const call = supabase.functions.invoke("speaking-ai", { body });
  const timeout = new Promise((res) => setTimeout(() => res({ error: { message: "timeout" } }), ms));
  const { data, error } = await Promise.race([call, timeout]);
  if (error) {
    let code = error.message;
    try { code = (await error.context?.json())?.error || code; } catch { /* matn emas */ }
    return { error: code };
  }
  return data;
}

export default function SpeakingTest({ test, onDone }) {
  const [data, setData] = useState(null);
  const [stage, setStage] = useState("intro");
  const [stream, setStream] = useState(null);
  const [answers, setAnswers] = useState(null);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const engine = useRef(null);

  // Ovoz faqat foydalanuvchi bosgan paytda ochiladi (iPhone talabi), shuning uchun audio shu yerda tayyorlanadi
  const unlock = () => {
    if (!engine.current) {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const el = new Audio();
      el.preload = "auto";
      const src = ctx.createMediaElementSource(el);
      const ex = ctx.createAnalyser(); ex.fftSize = 512;
      src.connect(ex); ex.connect(ctx.destination);
      const mic = ctx.createAnalyser(); mic.fftSize = 1024;
      ctx.createMediaStreamSource(stream).connect(mic);
      engine.current = { ctx, el, ex, mic };
    }
    const { ctx, el } = engine.current;
    ctx.resume();
    el.src = "/audio/silence.mp3";
    el.play().catch(() => {});
  };
  useEffect(() => () => { engine.current?.el.pause(); engine.current?.ctx.close(); }, []);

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
  if (stage === "intro") return <Intro items={data.items} stream={stream} setStream={setStream} onStart={() => { unlock(); setStage("exam"); }} />;
  if (stage === "exam") {
    return <LiveExam test={test} data={data} engine={engine.current} onExit={() => setStage("intro")}
                     onFinish={(a) => { setAnswers(a); setStage("saving"); }} />;
  }
  if (stage === "saving") {
    return <Saving test={test} answers={answers} onSaved={(r) => { setResult(r); setStage("result"); onDone?.(); }} />;
  }
  return <Result items={data.items} answers={answers} result={result} onRetry={() => { unlock(); setAnswers(null); setResult(null); setStage("exam"); }} />;
}

function useLevel(stream) {
  const [level, setLevel] = useState(0);
  useEffect(() => {
    if (!stream) return;
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const an = ctx.createAnalyser();
    an.fftSize = 512;
    ctx.createMediaStreamSource(stream).connect(an);
    const buf = new Float32Array(an.fftSize);
    let raf;
    const tick = () => {
      an.getFloatTimeDomainData(buf);
      let s = 0;
      for (const v of buf) s += v * v;
      setLevel(Math.min(1, Math.sqrt(s / buf.length) * 8));
      raf = requestAnimationFrame(tick);
    };
    tick();
    return () => { cancelAnimationFrame(raf); ctx.close(); };
  }, [stream]);
  return level;
}

function Intro({ items, stream, setStream, onStart }) {
  const { t } = useI18n();
  const [micErr, setMicErr] = useState(null);
  const level = useLevel(stream);
  const supported = !!navigator.mediaDevices?.getUserMedia;

  const check = async () => {
    setMicErr(null);
    try {
      setStream(await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } }));
    } catch {
      setMicErr(t("st.micDenied"));
    }
  };

  return (
    <div className="rt-intro sx-intro">
      <div className="sx-intro-face"><Examiner state={stream ? "listening" : "idle"} level={level} size={130} /></div>
      <p>{t("sx.intro")}</p>
      <ul className="sx-rules">
        <li><b>Part 1</b> {t("sx.r1")}</li>
        <li><b>Part 2</b> {t("sx.r2")}</li>
        <li><b>Part 3</b> {t("sx.r3")}</li>
      </ul>
      <div className="rt-intro-meta">
        <span><b>{items.length}</b> {t("rt.questions")}</span>
        <span><b>11–14</b> {t("sp.min")}</span>
      </div>
      {!SR && <div className="alert note-plain">{t("sx.noCaptions")}</div>}
      {!supported ? (
        <div className="alert error">{t("st.unsupported")}</div>
      ) : (
        <div className="st-mic">
          {!stream
            ? <button className="btn-quiet" onClick={check}>{t("st.checkMic")}</button>
            : <div className="st-meter"><span>{t("st.micOk")}</span><div className="st-meter-bar"><i style={{ width: `${Math.round(level * 100)}%` }} /></div></div>}
          {micErr && <div className="alert error">{micErr}</div>}
        </div>
      )}
      <button className="submit-btn" disabled={!stream} onClick={onStart}>{t("sx.start")}</button>
    </div>
  );
}

const rms = (an) => {
  if (!an) return 0;
  const buf = new Float32Array(an.fftSize);
  an.getFloatTimeDomainData(buf);
  let s = 0;
  for (const v of buf) s += v * v;
  return Math.sqrt(s / buf.length);
};

function LiveExam({ test, data, engine, onExit, onFinish }) {
  const { t } = useI18n();
  const [ui, setUi] = useState({ part: 1, mode: "idle", caption: "", card: null, left: null, total: null, heard: "" });
  const [level, setLevel] = useState(0);
  const [subs, setSubs] = useState(() => { try { return localStorage.getItem("mocklify.subs") !== "0"; } catch { return true; } });
  const [confirm, setConfirm] = useState(false);
  const [notes, setNotes] = useState("");
  const [done, setDone] = useState(0);
  const r = useRef({ cancelled: false, manual: false, skip: false, fake: false });
  const audio = useRef(engine.el);
  const exAnalyser = useRef(engine.ex);
  const micAnalyser = useRef(engine.mic);

  const voice = VOICES[(Math.round((test.number - 4) / 4) % 4 + 4) % 4];
  const base = data.content.audio;
  const set = (patch) => setUi((u) => ({ ...u, ...patch }));
  const check = () => { if (r.current.cancelled) throw new Cancelled(); };

  // Yuz animatsiyasi uchun ovoz darajasi
  useEffect(() => {
    let raf;
    const tick = () => {
      const an = ui.mode === "speaking" ? exAnalyser.current : ui.mode === "listening" ? micAnalyser.current : null;
      if (ui.mode === "speaking" && r.current.fake) { const k = performance.now() / 1000; setLevel(0.45 + 0.3 * Math.sin(k * 11) * Math.sin(k * 3)); }
      else setLevel(an ? Math.min(1, rms(an) * (ui.mode === "speaking" ? 5 : 8)) : 0);
      raf = requestAnimationFrame(tick);
    };
    tick();
    return () => cancelAnimationFrame(raf);
  }, [ui.mode]);

  const say = async (src, caption) => {
    check();
    set({ mode: "speaking", caption: caption ?? "", left: null, heard: "" });
    const a = audio.current;
    a.src = src;
    await new Promise((res) => {
      const end = () => { a.onended = a.onerror = null; res(); };
      a.onended = end;
      a.onerror = () => setTimeout(end, 800);
      a.play().catch(() => setTimeout(end, 800));
    });
    check();
  };
  const phrase = (k) => say(`/audio/speaking/common/${voice}/${k}.mp3`, null);
  const speakText = async (text) => {
    check();
    if (!window.speechSynthesis) return;
    set({ mode: "speaking", caption: text, left: null, heard: "" });
    r.current.fake = true;
    await new Promise((res) => {
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "en-GB"; u.rate = 0.95;
      const v = speechSynthesis.getVoices().find((x) => x.lang === "en-GB");
      if (v) u.voice = v;
      u.onend = u.onerror = () => res();
      speechSynthesis.cancel(); speechSynthesis.speak(u);
      setTimeout(res, 12000);
    });
    r.current.fake = false;
    check();
  };
  // AI qo'shimcha savoli: javobga qarab imtihonchi o'zi savol tuzadi
  const aiFollow = async (q, answer, part, topic) => {
    if (answer.split(/\s+/).filter(Boolean).length < 6) return null;
    set({ mode: "thinking", caption: "", left: null, total: null });
    const res = await ai({ action: "followup", part, topic, question: q.prompt, answer, female: voice.startsWith("bf") });
    check();
    if (!res?.text) return null;
    if (res.audio) await say(res.audio, res.text); else await speakText(res.text);
    return res.text;
  };

  // Tinglash: ovoz faolligini kuzatadi, jim qolganda yoki vaqt tugaganda to'xtaydi
  const listen = async ({ max, silence, part }) => {
    check();
    r.current.manual = false;
    const maxMs = max * 1000 * TIME_SCALE, silMs = silence * 1000 * TIME_SCALE, noMs = T.noSpeech * 1000 * TIME_SCALE;
    let text = "", interim = "", rec = null, alive = true;
    if (SR) {
      rec = new SR();
      rec.lang = "en-GB"; rec.continuous = true; rec.interimResults = true;
      rec.onresult = (e) => {
        interim = "";
        for (let i = e.resultIndex; i < e.results.length; i++) {
          if (e.results[i].isFinal) text += `${e.results[i][0].transcript.trim()} `;
          else interim += e.results[i][0].transcript;
        }
        set({ heard: (text + interim).trim().split(" ").slice(-18).join(" ") });
      };
      rec.onend = () => { if (alive) try { rec.start(); } catch { /* qayta boshlanmadi */ } };
      rec.onerror = () => {};
      try { rec.start(); } catch { rec = null; }
    }
    set({ mode: "listening", caption: "", total: max, left: max, heard: "", part });
    const t0 = performance.now();
    let floor = 1, speechMs = 0, lastVoice = null, last = t0, reason = "max";
    try {
      while (true) {
        await sleep(100);
        check();
        const now = performance.now(), el = now - t0, v = rms(micAnalyser.current);
        if (el < 400) floor = Math.min(floor, Math.max(v, 0.002));
        if (v > Math.max(0.012, floor * 3)) { speechMs += now - last; lastVoice = now; }
        last = now;
        setUi((u) => ({ ...u, left: Math.max(0, Math.ceil((maxMs - el) / 1000 / TIME_SCALE)) }));
        if (r.current.manual) { reason = "manual"; break; }
        if (el >= maxMs) { reason = "max"; break; }
        if (speechMs > 1200 * TIME_SCALE && lastVoice && now - lastVoice > silMs) { reason = "silence"; break; }
        if (!lastVoice && el > noMs) { reason = "nospeech"; break; }
      }
    } finally {
      alive = false;
      try { rec?.abort(); } catch { /* to'xtagan */ }
    }
    return { reason, sec: Math.round(speechMs / 1000 / TIME_SCALE), transcript: (text + interim).trim() };
  };

  const prep = async (sec) => {
    r.current.skip = false;
    const t0 = performance.now();
    set({ mode: "thinking", total: sec, left: sec, caption: "" });
    while (true) {
      await sleep(200); check();
      const el = (performance.now() - t0) / 1000 / TIME_SCALE;
      setUi((u) => ({ ...u, left: Math.max(0, Math.ceil(sec - el)) }));
      if (el >= sec || r.current.skip) break;
    }
  };

  // Imtihon ssenariysi: Part 1 → Part 2 (1 daqiqa tayyorgarlik, 2 daqiqa nutq) → Part 3
  useEffect(() => {
    const ctl = r.current;
    ctl.cancelled = false;
    const answers = {};
    const add = (q, res) => {
      const prev = answers[q.id] || { sec: 0, transcript: "" };
      answers[q.id] = { sec: prev.sec + res.sec, transcript: `${prev.transcript} ${res.transcript}`.trim() };
      setDone(Object.keys(answers).length);
    };
    const acks = ["thanks", "ok", "right"];
    (async () => {
      try {
        await engine.ctx.resume();
        const p1 = data.items.filter((q) => q.content.part === 1);
        const p2 = data.items.find((q) => q.content.part === 2);
        const p3 = data.items.filter((q) => q.content.part === 3);

        set({ part: 1 });
        for (const [i, q] of p1.entries()) {
          await say(`${base}${q.content.key}.mp3`, q.prompt);
          let res = await listen({ max: T.p1Max, silence: T.p1Silence, part: 1 });
          if (res.reason === "nospeech") { await phrase("hear"); res = await listen({ max: 30, silence: T.p1Silence, part: 1 }); }
          add(q, res);
          if (res.reason === "silence" && res.sec < T.p1Short) {
            await phrase("why");
            add(q, await listen({ max: 30, silence: T.p1Silence, part: 1 }));
          }
          await phrase(acks[i % acks.length]);
        }

        set({ part: 2 });
        await say(`${base}p2-intro.mp3`, p2.prompt);
        set({ card: { title: p2.prompt, bullets: p2.content.bullets, explain: p2.content.explain } });
        await prep(T.p2Prep);
        await say(`${base}p2-start.mp3`, null);
        let res = await listen({ max: T.p2Max, silence: T.p2Silence, part: 2 });
        if (res.reason === "nospeech") { await phrase("hear"); res = await listen({ max: T.p2Max, silence: T.p2Silence, part: 2 }); }
        add(p2, res);
        if (res.reason === "silence" && res.sec < T.p2Min) {
          await phrase("p2more");
          res = await listen({ max: Math.max(20, T.p2Max - res.sec), silence: T.p2Silence, part: 2 });
          add(p2, res);
        }
        await phrase(res.reason === "max" ? "stop" : "thanks");
        set({ card: null, part: 3 });

        for (const [i, q] of p3.entries()) {
          await say(`${base}${q.content.key}.mp3`, q.prompt);
          let r3 = await listen({ max: T.p3Max, silence: T.p3Silence, part: 3 });
          if (r3.reason === "nospeech") { await phrase("hear"); r3 = await listen({ max: 40, silence: T.p3Silence, part: 3 }); }
          add(q, r3);
          if (r3.reason === "silence" && r3.sec < T.p3Short) {
            await phrase("more");
            add(q, await listen({ max: 40, silence: T.p3Silence, part: 3 }));
          } else if (i % 2 === 0 && r3.reason !== "nospeech") {
            const fq = await aiFollow(q, answers[q.id].transcript, 3, data.content.p3_topic);
            if (fq) {
              const rf = await listen({ max: 50, silence: T.p3Silence, part: 3 });
              add(q, { ...rf, transcript: `(Examiner: ${fq}) ${rf.transcript}` });
            }
          }
        }
        await say(`${base}end.mp3`, t("st.end"));
        set({ mode: "idle" });
        await sleep(600);
        onFinish(answers);
      } catch (e) {
        if (!(e instanceof Cancelled)) console.error(e);
      }
    })();
    return () => { ctl.cancelled = true; audio.current?.pause(); };
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  const toggleSubs = () => setSubs((s) => { try { localStorage.setItem("mocklify.subs", s ? "0" : "1"); } catch { /* yopiq */ } return !s; });
  const status = ui.mode === "speaking" ? t("sx.speaking") : ui.mode === "listening" ? t("sx.listening")
    : ui.mode === "thinking" ? (ui.card ? t("st.prepare") : t("sx.thinking")) : "";

  return (
    <div className="rt sx">
      <header className="rt-bar">
        <button className="rt-exit" onClick={() => setConfirm(true)}>{t("rt.exit")}</button>
        <div className="rt-title">{test.number}. {test.title}</div>
        <button className={`sx-subs ${subs ? "on" : ""}`} onClick={toggleSubs} aria-pressed={subs}>{t("sx.subs")}</button>
      </header>
      <div className="st-parts" aria-hidden="true">
        {[1, 2, 3].map((p) => <span key={p} className={p === ui.part ? "on" : p < ui.part ? "done" : ""}>Part {p}</span>)}
        <span className="sx-count">{done}/{data.items.length}</span>
      </div>

      <div className={`sx-stage ${ui.card ? "with-card" : ""}`}>
        <div className="sx-face"><Examiner state={ui.mode} level={level} size={ui.card ? 110 : 200} /></div>
        <div className="sx-status" aria-live="polite">
          <span className={`st-dot ${ui.mode === "listening" ? "rec" : ui.mode === "speaking" ? "listen" : ""}`} />
          {status}{ui.left != null && (ui.mode === "listening" || ui.mode === "thinking") ? ` · ${fmt(ui.left)}` : ""}
        </div>

        {subs && ui.mode === "speaking" && ui.caption && !ui.card && <p className="sx-caption">{ui.caption}</p>}
        {ui.card && (
          <div className="st-cue sx-card">
            <div className="st-cue-label">{t("st.cue")}</div>
            <h2>{ui.card.title}</h2>
            <p>{t("st.youShouldSay")}</p>
            <ul>{ui.card.bullets.map((b) => <li key={b}>{b}</li>)}</ul>
            <p>{ui.card.explain}</p>
          </div>
        )}
        {ui.mode === "thinking" && (
          <div className="st-prep sx-prep">
            <textarea value={notes} onChange={(e) => setNotes(e.target.value)} placeholder={t("st.notes")} aria-label={t("st.notes")} />
            <button className="btn-quiet" onClick={() => { r.current.skip = true; }}>{t("st.ready")}</button>
          </div>
        )}
        {ui.mode === "listening" && (
          <div className="sx-listen">
            {ui.total && <div className="st-timebar"><i style={{ width: `${(ui.left / ui.total) * 100}%` }} /></div>}
            {SR && <p className={`sx-heard ${ui.heard ? "" : "empty"}`}>{ui.heard || t("sx.speakNow")}</p>}
            <button className="btn-quiet sx-done" onClick={() => { r.current.manual = true; }}>{t("sx.finished")}</button>
          </div>
        )}
      </div>

      {confirm && (
        <div className="rt-modal" role="dialog" aria-modal="true">
          <div className="rt-modal-box">
            <p>{t("sx.exit.confirm")}</p>
            <div className="rt-modal-actions">
              <button className="btn-quiet" onClick={() => setConfirm(false)}>{t("rt.stay")}</button>
              <button className="btn-danger" onClick={() => { setConfirm(false); r.current.cancelled = true; onExit(); }}>{t("rt.leave")}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function Saving({ test, answers, onSaved }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [err, setErr] = useState(null);
  const ran = useRef(false);
  const save = useCallback(async () => {
    setErr(null);
    const { data, error } = await supabase.rpc("submit_speaking_live", { p_exam_id: test.id, p_answers: answers });
    if (error) return setErr(error.message);
    refreshProfile();
    onSaved(data);
  }, [answers, test.id, refreshProfile, onSaved]);
  useEffect(() => { if (!ran.current) { ran.current = true; save(); } }, [save]);
  return (
    <div className="rt-intro">
      {err ? (<><div className="alert error">{t("sx.saveErr")}</div><button className="submit-btn" onClick={save}>{t("st.retrySave")}</button></>)
           : <div className="loader" />}
    </div>
  );
}

function AiScore({ attemptId, words }) {
  const { t, lang } = useI18n();
  const { refreshProfile } = useAuth();
  const [state, setState] = useState({ loading: true });
  const ran = useRef(false);
  const run = useCallback(async () => {
    setState({ loading: true });
    const res = await ai({ action: "evaluate", attempt_id: attemptId, lang }, 60000);
    if (res?.error || res?.overall == null) return setState({ error: res?.error || "ai_failed" });
    setState({ data: res });
    refreshProfile();
  }, [attemptId, lang, refreshProfile]);
  useEffect(() => { if (!ran.current && words >= 30) { ran.current = true; run(); } }, [run, words]);

  if (words < 30) return <div className="wt-ai-note">{t("sx.ai.short")}</div>;
  if (state.loading) return <div className="sx-ai-card loading"><div className="loader" /><span>{t("sx.ai.grading")}</span></div>;
  if (state.error) {
    const key = state.error === "daily_limit" ? "sx.ai.limit" : state.error === "too_short" ? "sx.ai.short" : "sx.ai.err";
    return (
      <div className="alert error sx-ai-err">{t(key)}
        {key === "sx.ai.err" && <button className="text-link" onClick={run}>{t("sx.ai.retry")}</button>}
      </div>
    );
  }
  const d = state.data;
  const crit = [["fluency", "sx.c.fluency"], ["lexical", "sx.c.lexical"], ["grammar", "sx.c.grammar"], ["pronunciation", "sx.c.pron"]];
  return (
    <div className="sx-ai-card">
      <div className="sx-band">
        <div><small>{t("sx.ai.overall")}</small><b>{d.overall.toFixed(1)}</b></div>
        <ul>{crit.map(([k, l]) => <li key={k}><span>{t(l)}</span><b>{Number(d[k]).toFixed(1)}</b><i style={{ width: `${(d[k] / 9) * 100}%` }} /></li>)}</ul>
      </div>
      {d.summary && <p className="sx-ai-sum">{d.summary}</p>}
      <div className="sx-ai-cols">
        {d.strengths?.length > 0 && <div><h4>{t("sx.ai.strengths")}</h4><ul>{d.strengths.map((x) => <li key={x}>{x}</li>)}</ul></div>}
        {d.improvements?.length > 0 && <div><h4>{t("sx.ai.improve")}</h4><ul>{d.improvements.map((x) => <li key={x}>{x}</li>)}</ul></div>}
      </div>
      {d.corrections?.length > 0 && (
        <div className="sx-fixes">
          <h4>{t("sx.ai.fixes")}</h4>
          {d.corrections.map((c, i) => <p key={i}><s>{c.original}</s><span>{c.better}</span></p>)}
        </div>
      )}
      <p className="sx-ai-disclaimer">{t("sx.ai.disclaimer")}</p>
    </div>
  );
}

function Result({ items, answers, result, onRetry }) {
  const { t } = useI18n();
  const total = items.reduce((s, q) => s + (answers[q.id]?.sec || 0), 0);
  const words = items.reduce((s, q) => s + ((answers[q.id]?.transcript || "").split(/\s+/).filter(Boolean).length), 0);
  const wpm = total > 20 && words ? Math.round(words / (total / 60)) : null;
  return (
    <div className="rt-result">
      <h2>{t("st.doneTitle")}</h2>
      <div className="rt-scores">
        <div className="rt-score"><small>{t("sx.talkTime")}</small><b>{fmt(total)}</b></div>
        {wpm && <div className="rt-score"><small>{t("sx.wpm")}</small><b>{wpm}</b></div>}
        <div className="rt-score"><small>{t("rt.xp")}</small><b>+{result.xp}</b></div>
      </div>
      {wpm && <p className="sx-wpm-note">{t(wpm < 90 ? "sx.wpm.slow" : wpm > 170 ? "sx.wpm.fast" : "sx.wpm.ok")}</p>}
      <AiScore attemptId={result.attempt_id} words={words} />
      <div className="rt-actions">
        <button className="submit-btn" onClick={onRetry}>{t("rt.again")}</button>
        <Link className="btn-quiet as-link" to="/practice">{t("rt.list")}</Link>
      </div>
      <h3 className="st-listen-title">{t("sx.yourAnswers")}</h3>
      {[1, 2, 3].map((p) => (
        <section key={p} className="st-review-part">
          <h4>Part {p}</h4>
          {items.filter((q) => q.content.part === p).map((q) => {
            const a = answers[q.id];
            return (
              <div key={q.id} className="st-review-item">
                <p className="sx-q">{q.prompt} <span>{fmt(a?.sec || 0)}</span></p>
                {a?.transcript ? <p className="sx-transcript">{a.transcript}</p>
                  : <p className="st-none">{a?.sec ? t("sx.noText") : t("rt.none")}</p>}
              </div>
            );
          })}
        </section>
      ))}
    </div>
  );
}
