import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useI18n } from "../lib/i18n";
import { ObIcon } from "../components/ObIcons";
import Examiner from "../components/Examiner";

// Kayfiyat: gap matniga qarab Buddy'ning yuzi va rangi o'zgaradi
function moodOf(text = "", who = "ai") {
  const x = ` ${text.toLowerCase()} `;
  if (who === "me" && /\b(shut up|stupid|idiot|hate you|dumb|useless|boring|go away|fool|loser)\b/.test(x)) return "angry";
  if (/\b(angry|annoyed|not okay|that's rude|not nice|please don't)\b/.test(x)) return "angry";
  if (/\b(sorry|sad|tired|hard|difficult|upset|stress|worried|bad day|miss|lonely|sick)\b/.test(x)) return "sad";
  if (/\b(wow|really\?|no way|seriously|unbelievable|incredible|surprised)\b/.test(x)) return "surprised";
  if (who === "ai" && /\b(actually|instead|correct|should say|better to say|small mistake|we say|try saying)\b/.test(x)) return "correcting";
  if (/\b(great|awesome|amazing|love|wonderful|fantastic|nice|cool|happy|haha|excellent|well done|fun|glad)\b/.test(x) || /!\s*$/.test(text.trim())) return "happy";
  if (who === "ai" && /\?/.test(text)) return "curious";
  return "calm";
}

// Suhbat mavzulari: en — Buddy'ga yuboriladigan mavzu (bo'sh = erkin suhbat)
const TOPICS = [
  { k: "free", fx: ["I want talk about", "I want to talk about"], en: "", icon: "spark", c1: "#A78BFA", c2: "#6D28D9", mins: 10,
    q: "Hey! What's on your mind today?", a: "I want to talk about my weekend.", w: ["small talk", "opinions", "stories"] },
  { k: "travel", fx: ["I go there last year", "I went there last year"], en: "travel and holidays", icon: "plane", c1: "#38BDF8", c2: "#0369A1", mins: 8,
    q: "Where did you go on your last trip?", a: "I went to Samarkand with my family.", w: ["book a room", "sightseeing", "luggage"] },
  { k: "work", fx: ["I am work in IT", "I work in IT"], en: "work and jobs", icon: "briefcase", c1: "#2DD4BF", c2: "#0F766E", mins: 10,
    q: "What would your dream job be?", a: "I'd love to work as a developer.", w: ["interview", "salary", "colleague"] },
  { k: "daily", fx: ["I usually goes out", "I usually go out"], en: "daily life and hobbies", icon: "home", c1: "#FB923C", c2: "#C2410C", mins: 6,
    q: "How do you usually spend your evenings?", a: "I read a bit and go for a walk.", w: ["routine", "hobby", "free time"] },
  { k: "ielts", fx: ["more better", "much better"], en: "IELTS Speaking practice questions", icon: "doc", c1: "#60A5FA", c2: "#1D4ED8", mins: 12,
    q: "Describe a place you would like to visit.", a: "I'd like to visit Istanbul because…", w: ["Part 1", "Part 2", "Part 3"] },
  { k: "study", fx: ["I am agree", "I agree"], en: "studying and education", icon: "cap", c1: "#F472B6", c2: "#BE185D", mins: 8,
    q: "What subject do you enjoy the most?", a: "Maths, because I like solving problems.", w: ["exam", "deadline", "revise"] },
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
  const [mood, setMood] = useState("calm");
  const [cap, setCap] = useState(null); // { who: "ai"|"me", text }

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
        let done = false, loud = 0;
        const fin = () => { if (done) return; done = true; clearInterval(iv); res(); };
        // Buddy gapirayotganda siz gap boshlasangiz, u to'xtab sizni tinglaydi
        const iv = setInterval(() => { loud = rms(e.mic) > 0.06 ? loud + 1 : 0; if (loud >= 5) { e.el.pause(); fin(); } }, 100);
        e.el.onended = e.el.onerror = fin;
        e.el.src = audio;
        e.el.play().catch(fin);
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
      if (res?.error !== "daily_limit" && !finish) setTimeout(() => { if (!ctl.current.cancel && !ctl.current.ended) { setErr(null); listen(); } }, 2500);
      return;
    }
    history.current = [...history.current, { role: "ai", text: res.reply }];
    setMood((p) => { const n = moodOf(res.reply, "ai"); return n === "calm" ? p : n; }); setCap({ who: "ai", text: res.reply });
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
    setCap(null);
    let finalText = "", interim = "", alive = true;
    const rec = new SR();
    rec.lang = "en-US"; rec.continuous = true; rec.interimResults = true;
    rec.onresult = (ev) => {
      interim = "";
      for (let i = ev.resultIndex; i < ev.results.length; i++) {
        if (ev.results[i].isFinal) finalText += `${ev.results[i][0].transcript.trim()} `;
        else interim += ev.results[i][0].transcript;
      }
      const live = (finalText + interim).trim();
      if (live) setCap({ who: "me", text: live });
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
      setMood(moodOf(said, "me")); setCap({ who: "me", text: said });
      turn();
    } else if (!ctl.current.cancel) {
      listen(); // jim qoldi: odamdek kutishda davom etadi
    }
  }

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
    setPhase("intro"); setMode("idle"); setErr(null); setMood("calm"); setCap(null);
  }

  const mm = `${Math.floor(secs / 60)}:${String(secs % 60).padStart(2, "0")}`;
  const status = phase === "feedback" && mode !== "speaking" ? t("at2.preparing")
    : mode === "speaking" ? (phase === "feedback" ? t("at2.feedback") : t("at2.buddySpeaks"))
    : mode === "listening" ? t("at2.yourTurn")
    : mode === "thinking" ? t("at2.thinking")
    : t("at2.tapMic");

  return (
    <div className={`vt ${phase} ${mode}`} role="dialog" aria-modal="true" aria-label="AI Talk">

      <header className="vt-top">
        <button className="vt-icon" onClick={close} aria-label={t("at2.close")}>
          <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><path d="M6 6l12 12M18 6 6 18" /></svg>
        </button>
        <span className="vt-title">AI Talk{phase !== "intro" && <em> · {t(`at4.${TOPICS[ti].k}`)}</em>}</span>
        <span className="vt-time" aria-label={t("at2.time")}>{phase === "live" || phase === "feedback" ? mm : ""}</span>
      </header>

      <main className="vt-stage">
        {phase === "intro" ? <TopicStage t={t} ti={ti} setTi={setTi} onStart={start} canStart={!!SR} /> : (
        <div className={`vt-buddy m-${mood}`} style={{ "--l": level.toFixed(3) }}>
          <MoodFx mood={mood} />
          <span className="vt-bd-pop" key={`pop${mood}`}>{mood === "angry" && <FireCanvas level={level} />}<Examiner state={mode === "idle" ? "idle" : mode} level={level} size={280} mood={mood} /></span>
        </div>
        )}
        {phase !== "intro" && phase !== "done" && (
          <p className={`vt-cap ${cap?.who || ""}`} key={cap ? cap.who + (cap.who === "ai" ? cap.text.slice(0, 24) : "") : "none"}>
            {cap ? <><small>{cap.who === "ai" ? "Buddy" : t("at4.you")}</small>{cap.text}</> : <span className="vt-wait"><i /><i /><i /></span>}
          </p>
        )}

        {phase === "intro" && !SR && <p className="vt-warn">{t("at.noSr")}</p>}

        {phase === "feedback" && (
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
        <footer className="vt-bar solo">
          <button className="vt-end" onClick={finish} disabled={mode === "thinking"}>{t("at2.end")}</button>
        </footer>
      )}
    </div>
  );
}

// Kirish ekrani: mavzu kartalari. Joriy karta yuqori-chapga uchib ketadi, keyingisi pastki-o'ngdan markazga uchib keladi.
const DUR = 4800;
function TopicCard({ x, cls, t }) {
  return (
    <span className={`vt-card ${cls}`} style={{ "--c1": x.c1, "--c2": x.c2 }}>
      <span className="vt-card-mark" aria-hidden="true"><ObIcon name={x.icon} size={210} /></span>
      <span className="vt-card-top">
        <span className="vt-card-ico"><ObIcon name={x.icon} size={26} /></span>
        <em>~{x.mins} {t("at4.mins")}</em>
      </span>
      <span className="vt-bub ai"><i>Buddy</i>{x.q}</span>
      <span className="vt-bub me"><i>{t("at4.you")}</i>{x.a}</span>
      <span className="vt-fix">
        <span className="vt-fix-ico"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12l5 5 9-10" /></svg></span>
        <span><i>{t("at4.fix")}</i><s>{x.fx[0]}</s> <b>{x.fx[1]}</b></span>
      </span>
      <span className="vt-voice" aria-hidden="true">{Array.from({ length: 28 }, (_, i) => <i key={i} style={{ "--i": i, "--h": (0.3 + 0.7 * Math.abs(Math.sin(i * 1.3) * Math.cos(i * 0.4))).toFixed(2) }} />)}</span>
      <span className="vt-card-foot">
        <b>{t(`at4.${x.k}`)}</b>
        <span className="vt-words">{x.w.map((w) => <span key={w}>{w}</span>)}</span>
      </span>
    </span>
  );
}

function TopicStage({ t, ti, setTi, onStart, canStart }) {
  const n = TOPICS.length;
  const [prev, setPrev] = useState(null);
  const [run, setRun] = useState(0);
  const [hold, setHold] = useState(false);
  const go = (to) => { if (to === ti) return; setPrev(ti); setTi(to); setRun((r) => r + 1); };
  useEffect(() => {
    if (hold || window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) return;
    const id = setTimeout(() => go((ti + 1) % n), DUR);
    return () => clearTimeout(id);
  }, [ti, hold]); // eslint-disable-line react-hooks/exhaustive-deps
  const cur = TOPICS[ti], b1 = TOPICS[(ti + 1) % n], b2 = TOPICS[(ti + 2) % n];
  return (
    <div className={`vt-hero${hold ? " hold" : ""}`} style={{ "--c1": cur.c1, "--c2": cur.c2, "--dur": `${DUR}ms` }}>
      <div className="vt-left">
        <span className="vt-kicker"><span className="vt-live-dot" />{t("at4.kicker")}</span>
        <h1>{t("at2.title")}</h1>
        <p>{t("at2.sub")}</p>
        <button className="vt-start" onClick={onStart} disabled={!canStart}>
          <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></svg>
          {t("at2.start")}
        </button>
        <ol className="vt-steps">
          <li><span><ObIcon name="mic" size={18} /></span>{t("at4.s1")}</li>
          <li><span><ObIcon name="repeat" size={18} /></span>{t("at4.s2")}</li>
          <li><span><ObIcon name="chart" size={18} /></span>{t("at4.s3")}</li>
        </ol>
      </div>

      <div className="vt-center" aria-live="polite" onMouseEnter={() => setHold(true)} onMouseLeave={() => setHold(false)}>
        <span key={`glow${run}`} className="vt-glow" aria-hidden="true" />
        <span key={`b2${run}`} className="vt-back b2" style={{ "--c1": b2.c1, "--c2": b2.c2 }} aria-hidden="true" />
        <span key={`b1${run}`} className="vt-back b1" style={{ "--c1": b1.c1, "--c2": b1.c2 }} aria-hidden="true" />
        {prev !== null && <TopicCard key={`out${run}`} x={TOPICS[prev]} cls="out" t={t} />}
        <TopicCard key={`in${run}`} x={cur} cls={run ? "in" : "first"} t={t} />
        <span key={`sh${run}`} className="vt-shadow" aria-hidden="true" />
      </div>

      <div className="vt-right">
        <small>{t("at4.pick")}</small>
        <ul className="vt-list">
          {TOPICS.map((x, i) => (
            <li key={x.k}>
              <button type="button" className={i === ti ? "on" : ""} onClick={() => go(i)} style={{ "--c1": x.c1, "--c2": x.c2 }} aria-pressed={i === ti}>
                <span className="vt-li-ico"><ObIcon name={x.icon} size={17} /></span>
                <span className="vt-li-txt"><b>{t(`at4.${x.k}`)}</b><em>{t(`at4.${x.k}d`)}</em></span>
                {i === ti && <span key={`bar${run}`} className="vt-li-bar" />}
              </button>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}

// Kayfiyat effektlari: almashganda portlash, har kayfiyatga o'z effekti (jahl — olov)
const FX_COL = { calm: "#5B80F0", happy: "#FBBF24", curious: "#9B6BF7", sad: "#14B8A6", angry: "#F05252", surprised: "#F472B6", correcting: "#FB923C" };
function MoodFx({ mood }) {
  const burst = Array.from({ length: 12 }, (_, i) => <i key={i} style={{ "--a": `${i * 30}deg`, "--d": `${70 + (i % 3) * 22}px` }} />);
  return (
    <span className={`vt-fx fx-${mood}`} key={mood} aria-hidden="true" style={{ "--fx": FX_COL[mood] || FX_COL.calm }}>
      <span className="fx-burst">{burst}</span>
      <span className="fx-ring" />
      {mood === "happy" && <span className="fx-spark">{[0, 1, 2, 3, 4, 5].map((i) => <i key={i} style={{ "--i": i }}>✦</i>)}</span>}
      {mood === "sad" && <span className="fx-rain">{[0, 1, 2, 3, 4, 5, 6, 7].map((i) => <i key={i} style={{ "--i": i }} />)}</span>}
      {mood === "surprised" && <span className="fx-bang"><b>!</b>{[0, 1, 2, 3, 4].map((i) => <i key={i} style={{ "--i": i }} />)}</span>}
      {mood === "curious" && <span className="fx-q">{[0, 1, 2].map((i) => <i key={i} style={{ "--i": i }}>?</i>)}</span>}
      {mood === "correcting" && <span className="fx-pen"><i /><i /><i /></span>}
    </span>
  );
}

// Haqiqiyga o'xshash olov: zarrachalar Buddy'ning sahifa qirralaridan ko'tariladi,
// oq-sariqdan to'q sariq, qizil va kulrang tutungacha o'zgaradi (additiv aralashtirish).
function FireCanvas({ level = 0 }) {
  const ref = useRef(null);
  const lv = useRef(0);
  lv.current = level;
  useEffect(() => {
    const cv = ref.current;
    if (!cv || window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) return;
    const ctx = cv.getContext("2d");
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    let W = 0, H = 0, k = 1, ox = 0, oy = 0;
    const fit = () => {
      const r = cv.getBoundingClientRect();
      W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      k = (W / 1.4) / 200; ox = W * (0.2 / 1.4); oy = H * (0.45 / 1.45); // SVG 200x200 koordinatalari
    };
    fit();
    // Olov chiqadigan nuqtalar (SVG koordinatalarida): sahifalar tepasi va tashqi qirralari
    const edge = [];
    for (let t = 0; t <= 1; t += 0.04) {
      edge.push([24 + 74 * t, 62 - 9 * Math.sin(Math.PI * t) + 4 * t, 1]);
      edge.push([102 + 74 * t, 66 - 4 * t - 9 * Math.sin(Math.PI * t), 1]);
    }
    for (let y = 66; y <= 150; y += 6) { edge.push([25, y, 0.55]); edge.push([175, y, 0.55]); }
    const P = [];
    const spawn = (n) => {
      for (let i = 0; i < n; i++) {
        const e = edge[(Math.random() * edge.length) | 0];
        // Olov tillari: qirra bo'ylab "issiq nuqtalar" vaqt bilan suriladi
        const hot = 0.25 + 0.75 * Math.max(0, Math.sin(e[0] * 0.11 + tm * 2.2) * Math.sin(e[0] * 0.047 - tm * 1.3 + 1));
        if (Math.random() > e[2] * hot) continue;
        const ember = Math.random() < 0.03;
        P.push({
          x: ox + (e[0] + (Math.random() - 0.5) * 5) * k, y: oy + (e[1] + 3 + Math.random() * 5) * k,
          vx: (Math.random() - 0.5) * 0.25 * k, vy: -(0.9 + Math.random() * 1.2) * k,
          s: (ember ? 1.6 : 8 + Math.random() * 8) * k, life: 0, max: ember ? 70 : 28 + Math.random() * 24,
          seed: Math.random() * 6.28, ember,
        });
      }
    };
    // Rang: tagida oq-sariq yadro, keyin to'q sariq, qizil, oxirida xira tutun
    const col = (t) => {
      if (t < 0.15) return [255, 230, 160, 0.26];
      if (t < 0.45) return [255, 150 - (t - 0.15) * 180, 30, 0.26];
      if (t < 0.8) return [215, 55 - (t - 0.45) * 70, 15, 0.2 * (1 - (t - 0.45) * 2.4)];
      return [140, 130, 130, 0.03];
    };
    let raf, tm = 0;
    const tick = () => {
      tm += 0.016;
      ctx.clearRect(0, 0, W, H);
      spawn(40 + Math.round(lv.current * 24));
      for (let i = P.length - 1; i >= 0; i--) {
        const p = P[i];
        p.life++;
        const t = p.life / p.max;
        if (t >= 1) { P.splice(i, 1); continue; }
        // Olov tillari: yonma-yon zarrachalar birga chayqaladi, yuqoriga tezlashadi
        p.x += p.vx + Math.sin(tm * 7 + (p.x / k) * 0.09 + p.seed * 0.3) * 0.55 * k * t;
        p.y += p.vy; p.vy -= 0.04 * k; p.vx += (W / 2 - p.x) * 0.0011; // tepaga torayadi
        if (p.ember) {
          ctx.globalCompositeOperation = "lighter";
          ctx.fillStyle = `rgba(255,${200 - t * 120 | 0},80,${1 - t})`;
          ctx.beginPath(); ctx.arc(p.x, p.y, p.s, 0, 6.283); ctx.fill();
          continue;
        }
        const [r, g, b, a] = col(t);
        const rad = p.s * (t < 0.8 ? 1 - t * 0.75 : 0.5 + (t - 0.8) * 3);
        ctx.globalCompositeOperation = t < 0.8 ? "lighter" : "source-over";
        ctx.save(); ctx.translate(p.x, p.y); ctx.scale(0.62, 1.6);
        const gr = ctx.createRadialGradient(0, 0, 0, 0, 0, rad);
        gr.addColorStop(0, `rgba(${r | 0},${g | 0},${b | 0},${a})`);
        gr.addColorStop(0.55, `rgba(${r | 0},${g | 0},${b | 0},${a * 0.45})`);
        gr.addColorStop(1, `rgba(${r | 0},${g | 0},${b | 0},0)`);
        ctx.fillStyle = gr;
        ctx.beginPath(); ctx.arc(0, 0, rad, 0, 6.283); ctx.fill();
        ctx.restore();
      }
      raf = requestAnimationFrame(tick);
    };
    tick();
    window.addEventListener("resize", fit);
    return () => { cancelAnimationFrame(raf); window.removeEventListener("resize", fit); };
  }, []);
  return <canvas ref={ref} className="vt-firecv" aria-hidden="true" />;
}
