import { useCallback, useEffect, useRef, useState } from "react";
import { supabase } from "../lib/supabase";
import { useI18n } from "../lib/i18n";
import Examiner from "../components/Examiner";

// AI Talk: Book buddy bilan istalgan mavzuda erkin og'zaki suhbat (Gemini, server orqali).
const SR = typeof window !== "undefined" ? window.SpeechRecognition || window.webkitSpeechRecognition : null;
const TOPICS = ["at.t.day", "at.t.travel", "at.t.food", "at.t.movies", "at.t.tech", "at.t.sport", "at.t.study", "at.t.interview"];
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const rms = (an) => {
  if (!an) return 0;
  const buf = new Float32Array(an.fftSize);
  an.getFloatTimeDomainData(buf);
  let s = 0;
  for (const v of buf) s += v * v;
  return Math.sqrt(s / buf.length);
};

async function callAi(body, ms = 20000) {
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

export default function AiTalk() {
  const { t, lang } = useI18n();
  const [started, setStarted] = useState(false);
  const [topic, setTopic] = useState(null);
  const [msgs, setMsgs] = useState([]);
  const [mode, setMode] = useState("idle"); // idle | speaking | listening | thinking
  const [heard, setHeard] = useState("");
  const [level, setLevel] = useState(0);
  const [handsFree, setHandsFree] = useState(true);
  const [text, setText] = useState("");
  const [err, setErr] = useState(null);
  const [micOk, setMicOk] = useState(false);
  const eng = useRef(null);
  const ctl = useRef({ stop: false, cancel: false, fake: false });
  const msgsRef = useRef([]);
  const listRef = useRef(null);
  const handsRef = useRef(true);
  handsRef.current = handsFree;

  useEffect(() => { msgsRef.current = msgs; listRef.current?.scrollTo({ top: listRef.current.scrollHeight, behavior: "smooth" }); }, [msgs, heard]);

  // Yuz animatsiyasi
  useEffect(() => {
    let raf;
    const tick = () => {
      const e = eng.current;
      if (mode === "speaking" && ctl.current.fake) { const k = performance.now() / 1000; setLevel(0.45 + 0.3 * Math.sin(k * 11) * Math.sin(k * 3)); }
      else setLevel(e ? Math.min(1, rms(mode === "speaking" ? e.ex : mode === "listening" ? e.mic : null) * (mode === "speaking" ? 5 : 8)) : 0);
      raf = requestAnimationFrame(tick);
    };
    tick();
    return () => cancelAnimationFrame(raf);
  }, [mode]);

  useEffect(() => () => {
    ctl.current.cancel = true;
    const e = eng.current;
    e?.el.pause(); e?.stream?.getTracks().forEach((tr) => tr.stop()); e?.ctx.close();
    window.speechSynthesis?.cancel();
  }, []);

  // Start bosilganda: audio va mikrofonni ochish (foydalanuvchi bosgan paytda bo'lishi shart)
  async function start(tp) {
    setErr(null);
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const el = new Audio();
    const src = ctx.createMediaElementSource(el);
    const ex = ctx.createAnalyser(); ex.fftSize = 512;
    src.connect(ex); ex.connect(ctx.destination);
    ctx.resume();
    el.src = "/audio/silence.mp3"; el.play().catch(() => {});
    let stream = null, mic = null;
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } });
      mic = ctx.createAnalyser(); mic.fftSize = 1024;
      ctx.createMediaStreamSource(stream).connect(mic);
      setMicOk(!!SR);
    } catch {
      setMicOk(false);
      setErr(t("at.noMic"));
    }
    eng.current = { ctx, el, ex, mic, stream };
    ctl.current.cancel = false;
    setTopic(tp);
    setStarted(true);
    respond([], tp);
  }

  const play = async (audio, textToSay) => {
    const e = eng.current;
    setMode("speaking");
    if (audio) {
      await new Promise((res) => {
        e.el.onended = e.el.onerror = () => res();
        e.el.src = audio;
        e.el.play().catch(() => res());
      });
    } else if (window.speechSynthesis) {
      ctl.current.fake = true;
      await new Promise((res) => {
        const u = new SpeechSynthesisUtterance(textToSay);
        u.lang = "en-GB";
        u.onend = u.onerror = () => res();
        speechSynthesis.cancel(); speechSynthesis.speak(u);
        setTimeout(res, 2500 + textToSay.split(/\s+/).length * 450);
      });
      ctl.current.fake = false;
    }
  };

  const respond = useCallback(async (history, tp = topic) => {
    setMode("thinking");
    const res = await callAi({ action: "chat", messages: history, topic: tp ? t(tp) : "", lang, female: true });
    if (ctl.current.cancel) return;
    if (res?.error || !res?.reply) {
      setMode("idle");
      setErr(t(res?.error === "daily_limit" ? "at.limit" : "at.err"));
      return;
    }
    const next = [...history, { role: "ai", text: res.reply }];
    if (res.tip && history.length) next[next.length - 2] = { ...next[next.length - 2], tip: res.tip };
    setMsgs(next);
    await play(res.audio, res.reply);
    if (ctl.current.cancel) return;
    if (handsRef.current && eng.current?.mic && SR) listen(); else setMode("idle");
  }, [topic, lang, t]); // eslint-disable-line react-hooks/exhaustive-deps

  const send = (said) => {
    const clean = said.trim();
    if (!clean) return;
    setErr(null);
    const next = [...msgsRef.current, { role: "user", text: clean }];
    setMsgs(next);
    respond(next);
  };

  // Tinglash: gapirib bo'lganingizni jimlikdan sezadi
  async function listen() {
    const e = eng.current;
    if (!e?.mic || !SR) return;
    ctl.current.stop = false;
    setHeard(""); setMode("listening");
    let finalText = "", interim = "", alive = true;
    const rec = new SR();
    rec.lang = "en-US"; rec.continuous = true; rec.interimResults = true;
    rec.onresult = (ev) => {
      interim = "";
      for (let i = ev.resultIndex; i < ev.results.length; i++) {
        if (ev.results[i].isFinal) finalText += `${ev.results[i][0].transcript.trim()} `;
        else interim += ev.results[i][0].transcript;
      }
      setHeard((finalText + interim).trim());
    };
    rec.onend = () => { if (alive) try { rec.start(); } catch { /* qayta boshlanmadi */ } };
    rec.onerror = () => {};
    try { rec.start(); } catch { /* band */ }
    const t0 = performance.now();
    let floor = 1, speech = 0, lastVoice = null, last = t0;
    while (true) {
      await sleep(100);
      if (ctl.current.cancel) { alive = false; rec.abort(); return; }
      const now = performance.now(), el = now - t0, v = rms(e.mic);
      if (el < 400) floor = Math.min(floor, Math.max(v, 0.002));
      if (v > Math.max(0.012, floor * 3)) { speech += now - last; lastVoice = now; }
      last = now;
      if (ctl.current.stop) break;
      if (el > 60000) break;
      if (speech > 600 && lastVoice && now - lastVoice > 1600) break;
      if (!lastVoice && el > 15000) break;
    }
    await sleep(350);
    alive = false;
    try { rec.stop(); } catch { /* to'xtagan */ }
    const said = (finalText + interim).trim();
    setHeard("");
    if (said) send(said); else setMode("idle");
  }

  const micTap = () => {
    if (mode === "listening") { ctl.current.stop = true; return; }
    if (mode === "speaking") { eng.current?.el.pause(); window.speechSynthesis?.cancel(); eng.current.el.onended?.(); }
    if (mode !== "thinking") listen();
  };

  const restart = () => {
    ctl.current.cancel = true;
    const e = eng.current;
    e?.el.pause(); e?.stream?.getTracks().forEach((tr) => tr.stop()); e?.ctx.close();
    window.speechSynthesis?.cancel();
    eng.current = null;
    setMsgs([]); setStarted(false); setMode("idle"); setErr(null);
  };

  if (!started) {
    return (
      <div className="at-start">
        <Examiner state="idle" size={150} />
        <h1>{t("at.title")}</h1>
        <p>{t("at.sub")}</p>
        <div className="at-topics" role="group" aria-label={t("at.pick")}>
          {TOPICS.map((k) => <button key={k} className="ob-chip" onClick={() => start(k)}>{t(k)}</button>)}
        </div>
        <button className="submit-btn at-go" onClick={() => start(null)}>{t("at.anything")}</button>
        {!SR && <p className="at-note">{t("at.noSr")}</p>}
      </div>
    );
  }

  const status = mode === "speaking" ? t("at.speaking") : mode === "listening" ? t("at.listening") : mode === "thinking" ? t("at.thinking") : micOk ? t("at.tap") : t("at.type");

  return (
    <div className="at">
      <div className="at-head">
        <div className="at-face"><Examiner state={mode === "idle" ? "idle" : mode} level={level} size={110} /></div>
        <div className="at-status" aria-live="polite">{status}</div>
        <div className="at-tools">
          <label className="at-switch"><input type="checkbox" checked={handsFree} onChange={(e) => setHandsFree(e.target.checked)} /> {t("at.hands")}</label>
          <button className="btn-quiet" onClick={restart}>{t("at.new")}</button>
        </div>
      </div>

      <div className="at-list" ref={listRef}>
        {msgs.map((m, i) => (
          <div key={i} className={`at-msg ${m.role}`}>
            <p>{m.text}</p>
            {m.tip && <div className="at-tip"><b>{t("at.tipLabel")}</b> {m.tip}</div>}
          </div>
        ))}
        {mode === "listening" && <div className="at-msg user live"><p>{heard || t("at.speakNow")}</p></div>}
        {mode === "thinking" && <div className="at-msg ai typing" aria-label={t("at.thinking")}><span /><span /><span /></div>}
      </div>

      {err && <div className="alert error at-err">{err}</div>}

      <form className="at-composer" onSubmit={(e) => { e.preventDefault(); send(text); setText(""); }}>
        {micOk && (
          <button type="button" className={`at-mic ${mode}`} onClick={micTap} disabled={mode === "thinking"}
                  aria-label={mode === "listening" ? t("at.stop") : t("at.talk")}>
            {mode === "listening"
              ? <svg viewBox="0 0 24 24" width="22" height="22"><rect x="7" y="7" width="10" height="10" rx="2" fill="currentColor" /></svg>
              : <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></svg>}
          </button>
        )}
        <input value={text} onChange={(e) => setText(e.target.value)} placeholder={t("at.placeholder")} aria-label={t("at.placeholder")}
               disabled={mode === "thinking"} maxLength={500} />
        <button className="at-send" disabled={!text.trim() || mode === "thinking"} aria-label={t("at.send")}>
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
        </button>
      </form>
    </div>
  );
}
