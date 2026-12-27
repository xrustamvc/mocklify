import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useI18n } from "../lib/i18n";
import Examiner from "../components/Examiner";
import { ObIcon } from "../components/ObIcons";

// Suhbat mavzulari: en — Buddy'ga yuboriladigan mavzu (bo'sh = erkin suhbat)
const TOPICS = [
  { k: "free", en: "", icon: "spark", c1: "#A78BFA", c2: "#6D28D9" },
  { k: "travel", en: "travel and holidays", icon: "plane", c1: "#38BDF8", c2: "#0369A1" },
  { k: "work", en: "work and jobs", icon: "briefcase", c1: "#2DD4BF", c2: "#0F766E" },
  { k: "daily", en: "daily life and hobbies", icon: "home", c1: "#FB923C", c2: "#C2410C" },
  { k: "ielts", en: "IELTS Speaking practice questions", icon: "doc", c1: "#60A5FA", c2: "#1D4ED8" },
  { k: "study", en: "studying and education", icon: "cap", c1: "#F472B6", c2: "#BE185D" },
];

// AI Talk: Buddy bilan faqat ovozli suhbat. Yozishma yo'q: Buddy gapiradi, siz gapirasiz,
// xatolarni ham ovoz bilan tuzatadi, oxirida esa ovozli umumiy fikr (feedback) beradi.
const SR = typeof window !== "undefined" ? window.SpeechRecognition || window.webkitSpeechRecognition : null;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const rms = (an) => {
  if (!an) return 0;
  const buf = new Float32Array(an.fftSize);
  an.getFloatTimeDomainData(buf);
  let s = 0;
  for (const v of buf) s += v * v;
  return Math.sqrt(s / buf.length);
};

async function callAi(body, ms = 25000) {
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
  const nav = useNavigate();
  const [phase, setPhase] = useState("intro"); // intro | live | feedback | done
  const [mode, setMode] = useState("idle");    // idle | speaking | listening | thinking
  const [level, setLevel] = useState(0);
  const [err, setErr] = useState(null);
  const [secs, setSecs] = useState(0);
  const eng = useRef(null);
  const ctl = useRef({ stop: false, cancel: false, fake: false });
  const history = useRef([]);
  const [ti, setTi] = useState(0);
  const topicRef = useRef("");

  // Yuz va halqalar animatsiyasi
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

  // Suhbat vaqti
  useEffect(() => {
    if (phase !== "live") return;
    const id = setInterval(() => setSecs((s) => s + 1), 1000);
    return () => clearInterval(id);
  }, [phase]);

  const shutdown = () => {
    ctl.current.cancel = true;
    const e = eng.current;
    try { e?.el.pause(); } catch { /* */ }
    e?.stream?.getTracks().forEach((tr) => tr.stop());
    e?.ctx.close().catch(() => {});
    window.speechSynthesis?.cancel();
    eng.current = null;
  };
  useEffect(() => shutdown, []);
  useEffect(() => {
    const key = (ev) => { if (ev.key === "Escape") close(); };
    window.addEventListener("keydown", key);
    document.body.style.overflow = "hidden";
    return () => { window.removeEventListener("keydown", key); document.body.style.overflow = ""; };
  }); // eslint-disable-line react-hooks/exhaustive-deps

  // Boshlash: audio va mikrofon foydalanuvchi bosgan paytda ochilishi shart (iPhone)
  async function start() {
    setErr(null);
    topicRef.current = TOPICS[ti].en;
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
    } catch {
      ctx.close().catch(() => {});
      setErr(t("at.noMic"));
      return;
    }
    eng.current = { ctx, el, ex, mic, stream };
    ctl.current.cancel = false;
    ctl.current.ended = false;
    history.current = [];
    setSecs(0);
    setPhase("live");
    turn();
  }

  const play = async (audio, text) => {
    const e = eng.current;
    if (!e) return;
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
        const u = new SpeechSynthesisUtterance(text);
        u.lang = "en-GB";
        u.onend = u.onerror = () => res();
        speechSynthesis.cancel(); speechSynthesis.speak(u);
        setTimeout(res, 2500 + text.split(/\s+/).length * 450);
      });
      ctl.current.fake = false;
    }
  };

  // Buddy javob beradi, keyin o'zi tinglashga o'tadi
  async function turn(finish = false) {
    setMode("thinking");
    const res = await callAi({ action: "chat", messages: history.current, lang, female: true, voice_only: true, finish, topic: topicRef.current }, finish ? 45000 : 25000);
    if (ctl.current.cancel) return;
    if (res?.error || !res?.reply) {
      setMode("idle");
      setErr(t(res?.error === "daily_limit" ? "at.limit" : "at.err"));
      return;
    }
    history.current = [...history.current, { role: "ai", text: res.reply }];
    await play(res.audio, res.reply);
    if (ctl.current.cancel) return;
    if (finish) { setMode("idle"); setPhase("done"); return; }
    if (!ctl.current.ended) listen();
  }

  // Tinglash: gapirib bo'lganingizni jimlikdan sezadi
  async function listen() {
    const e = eng.current;
    if (!e?.mic || !SR || ctl.current.ended) { if (!ctl.current.ended) setMode("idle"); return; }
    ctl.current.stop = false;
    setMode("listening");
    let finalText = "", interim = "", alive = true;
    const rec = new SR();
    rec.lang = "en-US"; rec.continuous = true; rec.interimResults = true;
    rec.onresult = (ev) => {
      interim = "";
      for (let i = ev.resultIndex; i < ev.results.length; i++) {
        if (ev.results[i].isFinal) finalText += `${ev.results[i][0].transcript.trim()} `;
        else interim += ev.results[i][0].transcript;
      }
    };
    rec.onend = () => { if (alive) try { rec.start(); } catch { /* */ } };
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
      if (ctl.current.stop || ctl.current.ended) break;
      if (el > 90000) break;
      if (speech > 600 && lastVoice && now - lastVoice > 1800) break;
      if (!lastVoice && el > 20000) break;
    }
    await sleep(350);
    alive = false;
    try { rec.stop(); } catch { /* */ }
    if (ctl.current.ended) return;
    const said = (finalText + interim).trim();
    if (said) {
      history.current = [...history.current, { role: "user", text: said }];
      turn();
    } else {
      setMode("idle"); // jim qoldi: mikrofonni bosib davom etadi
    }
  }

  const micTap = () => {
    setErr(null);
    if (mode === "listening") { ctl.current.stop = true; return; }
    if (mode === "speaking") { eng.current?.el.pause(); window.speechSynthesis?.cancel(); eng.current?.el.onended?.(); return; }
    if (mode === "idle") listen();
  };

  async function finish() {
    if (history.current.filter((m) => m.role === "user").length < 2) { close(); return; }
    ctl.current.ended = true;
    ctl.current.stop = true;
    eng.current?.el.pause(); window.speechSynthesis?.cancel();
    await sleep(500);
    setPhase("feedback");
    turn(true);
  }

  function close() {
    shutdown();
    if (window.history.length > 1) nav(-1); else nav("/dashboard");
  }

  function again() {
    shutdown();
    setPhase("intro"); setMode("idle"); setErr(null);
  }

  const mm = `${Math.floor(secs / 60)}:${String(secs % 60).padStart(2, "0")}`;
  const status = phase === "feedback" && mode !== "speaking" ? t("at2.preparing")
    : mode === "speaking" ? (phase === "feedback" ? t("at2.feedback") : t("at2.buddySpeaks"))
    : mode === "listening" ? t("at2.yourTurn")
    : mode === "thinking" ? t("at2.thinking")
    : t("at2.tapMic");
  const scale = 1 + level * 0.35;

  return (
    <div className={`vt ${phase} ${mode}`} role="dialog" aria-modal="true" aria-label="AI Talk">

      <header className="vt-top">
        <button className="vt-icon" onClick={close} aria-label={t("at2.close")}>
          <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><path d="M6 6l12 12M18 6 6 18" /></svg>
        </button>
        <span className="vt-title">AI Talk</span>
        <span className="vt-time" aria-label={t("at2.time")}>{phase === "live" || phase === "feedback" ? mm : ""}</span>
      </header>

      <main className="vt-stage">
        {phase === "intro" ? <TopicStage t={t} ti={ti} setTi={setTi} onStart={start} canStart={!!SR} /> : (
        <div className="vt-orb" style={{ "--s": scale, "--l": level.toFixed(3) }}>
          <span className="vt-ring r1" /><span className="vt-ring r2" /><span className="vt-ring r3" />
          <span className="vt-wave" aria-hidden="true">
            {Array.from({ length: 48 }, (_, i) => <i key={i} style={{ "--i": i, "--k": (0.45 + 0.55 * Math.abs(Math.sin(i * 1.7))).toFixed(2) }} />)}
          </span>
          <div className="vt-face"><Examiner state={mode === "idle" ? "idle" : mode} level={level} size={190} /></div>
        </div>
        )}
        {phase !== "intro" && <span className="vt-topic" style={{ "--c1": TOPICS[ti].c1, "--c2": TOPICS[ti].c2 }}><ObIcon name={TOPICS[ti].icon} size={15} />{t(`at4.${TOPICS[ti].k}`)}</span>}

        {phase === "intro" && !SR && <p className="vt-warn">{t("at.noSr")}</p>}

        {(phase === "live" || phase === "feedback") && (
          <p className="vt-status" aria-live="polite">
            {mode === "thinking" || (phase === "feedback" && mode !== "speaking") ? <span className="vt-dots"><i /><i /><i /></span> : null}
            {status}
          </p>
        )}

        {phase === "done" && (
          <div className="vt-intro">
            <h1>{t("at2.doneTitle")}</h1>
            <p>{t("at2.doneSub")}</p>
            <div className="vt-row">
              <button className="vt-start" onClick={() => { again(); setTimeout(start, 50); }}>{t("at2.again")}</button>
              <button className="vt-ghost" onClick={close}>{t("at2.close")}</button>
            </div>
          </div>
        )}

        {err && <p className="vt-err" role="alert">{err}</p>}
      </main>

      {phase === "live" && (
        <footer className="vt-bar">
          <span className="vt-side" />
          <button className={`vt-mic ${mode}`} onClick={micTap} disabled={mode === "thinking"}
                  aria-label={mode === "listening" ? t("at2.done") : mode === "speaking" ? t("at2.interrupt") : t("at2.talk")}>
            {mode === "listening"
              ? <svg viewBox="0 0 24 24" width="30" height="30"><rect x="7" y="7" width="10" height="10" rx="2.5" fill="currentColor" /></svg>
              : <svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></svg>}
          </button>
          <button className="vt-end" onClick={finish} disabled={mode === "thinking"}>{t("at2.end")}</button>
        </footer>
      )}
      {phase === "live" && <p className="vt-hint">{mode === "listening" ? t("at2.hintListen") : mode === "speaking" ? t("at2.hintSpeak") : ""}</p>}
    </div>
  );
}

// Kirish ekrani: mavzu kartalari. Joriy karta yuqori-chapga uchib ketadi, keyingisi pastki-o'ngdan markazga uchib keladi.
function TopicStage({ t, ti, setTi, onStart, canStart }) {
  const n = TOPICS.length;
  const [prev, setPrev] = useState(null);
  const [run, setRun] = useState(0);
  const [hold, setHold] = useState(false);
  const go = (d) => { setPrev(ti); setTi((ti + d + n) % n); setRun((r) => r + 1); };
  useEffect(() => {
    if (hold || window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) return;
    const id = setTimeout(() => go(1), 4200);
    return () => clearTimeout(id);
  }, [ti, hold]); // eslint-disable-line react-hooks/exhaustive-deps
  const cur = TOPICS[ti], next = TOPICS[(ti + 1) % n];
  const Card = ({ x, cls }) => (
    <span className={`vt-card ${cls}`} style={{ "--c1": x.c1, "--c2": x.c2 }}>
      <span className="vt-card-ico"><ObIcon name={x.icon} size={44} /></span>
      <b>{t(`at4.${x.k}`)}</b>
      <span className="vt-card-lines"><i /><i /><i /></span>
    </span>
  );
  return (
    <div className="vt-hero" onMouseEnter={() => setHold(true)} onMouseLeave={() => setHold(false)} style={{ "--c1": cur.c1, "--c2": cur.c2 }}>
      <div className="vt-left">
        <span className="vt-kicker">AI Talk</span>
        <h1>{t("at2.title")}</h1>
        <p>{t("at2.sub")}</p>
        <button className="vt-start" onClick={onStart} disabled={!canStart}>
          <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></svg>
          {t("at2.start")}
        </button>
      </div>
      <div className="vt-center" aria-live="polite">
        <span key={`glow${run}`} className="vt-glow" aria-hidden="true" />
        {prev !== null && <Card key={`out${run}`} x={TOPICS[prev]} cls="out" />}
        <Card key={`in${run}`} x={cur} cls={run ? "in" : "first"} />
        <span key={`sh${run}`} className="vt-shadow" aria-hidden="true" />
        <button type="button" key={`nx${run}`} className="vt-next" onClick={() => go(1)} style={{ "--c1": next.c1, "--c2": next.c2 }} aria-label={t("hl.next")}>
          <ObIcon name={next.icon} size={22} />
        </button>
      </div>
      <div className="vt-right">
        <small>{t("at4.topic")}</small>
        <b key={`name${run}`}>{t(`at4.${cur.k}`)}</b>
        <span className="vt-count"><em>{String(ti + 1).padStart(2, "0")}</em> / {String(n).padStart(2, "0")}</span>
        <span className="vt-arrows">
          <button type="button" onClick={() => go(-1)} aria-label={t("hl.prev")}><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg></button>
          <button type="button" onClick={() => go(1)} aria-label={t("hl.next")}><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg></button>
        </span>
      </div>
    </div>
  );
}
