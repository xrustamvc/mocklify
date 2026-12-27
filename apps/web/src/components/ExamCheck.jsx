// Testga kirishdan oldingi tekshiruv: internet, ovoz, mikrofon, klaviatura, ekran.
// Kerakli tekshiruvlar o'tmaguncha "Boshlash" ochilmaydi; bosilganda test to'liq ekranda ochiladi.
import { useEffect, useRef, useState } from "react";
import { useI18n } from "../lib/i18n";
import { enterFs, exitFs, fsSupported, useExamFullscreen } from "../lib/fullscreen";

const VOL_KEY = "mocklify.vol";
export function getVol() {
  try { const v = Number(localStorage.getItem(VOL_KEY)); return Number.isFinite(v) && v > 0 ? Math.min(1, v) : 0.9; } catch { return 0.9; }
}

// Qaysi bo'limda nimalar tekshiriladi
export const CHECKS = {
  listening: ["net", "sound", "screen"],
  reading: ["net", "screen"],
  writing: ["net", "keys", "screen"],
  speaking: ["net", "sound", "mic", "screen"],
  mock: ["net", "sound", "mic", "keys", "screen"],
};
const REQUIRED = new Set(["net", "sound", "mic", "keys"]);

export default function ExamCheck({ section, info, onStart, stream, setStream, startLabel }) {
  const { t } = useI18n();
  const list = CHECKS[section] || CHECKS.reading;
  const [st, setSt] = useState(() => Object.fromEntries(list.map((k) => [k, k === "screen" ? "ok" : "wait"])));
  const set = (k, v) => setSt((s) => (s[k] === v ? s : { ...s, [k]: v }));
  const ready = list.every((k) => !REQUIRED.has(k) || st[k] === "ok" || (k === "net" && st[k] === "warn"));
  const left = list.filter((k) => REQUIRED.has(k) && !(st[k] === "ok" || (k === "net" && st[k] === "warn"))).length;

  const start = () => { if (!ready) return; enterFs(); onStart(); };

  return (
    <div className={`ec${info ? " has-info" : ""}`}>
      {info && <div className="ec-info">{info}</div>}
      <div className="ec-main">
      <div className="ec-head">
        <h2>{t("ec.title")}</h2>
        <p>{t("ec.sub")}</p>
      </div>
      <ol className="ec-list">
        {list.map((k, i) => (
          <li key={k} className={`ec-row ${st[k]}`} style={{ "--i": i }}>
            <span className="ec-ico" aria-hidden="true">{ICONS[k]}</span>
            <div className="ec-body">
              {k === "net" && <NetCheck state={st.net} set={(v) => set("net", v)} />}
              {k === "sound" && <SoundCheck state={st.sound} set={(v) => set("sound", v)} />}
              {k === "mic" && <MicCheck state={st.mic} set={(v) => set("mic", v)} stream={stream} setStream={setStream} />}
              {k === "keys" && <KeysCheck state={st.keys} set={(v) => set("keys", v)} />}
              {k === "screen" && <ScreenCheck set={(v) => set("screen", v)} />}
            </div>
            <Badge state={st[k]} optional={!REQUIRED.has(k)} />
          </li>
        ))}
      </ol>
      <div className="ec-go">
        <button className="submit-btn ec-start" disabled={!ready} onClick={start}>
          {ready ? (startLabel || t("rt.start")) : t("ec.left", { n: left })}
        </button>
        <p className="ec-fsnote">
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg>
          {fsSupported() ? t("ec.fsNote") : t("ec.fsNoteNo")}
        </p>
      </div>
      </div>
    </div>
  );
}

function Badge({ state, optional }) {
  const { t } = useI18n();
  if (state === "ok") return <span className="ec-badge ok"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" /></svg>{t("ec.ok")}</span>;
  if (state === "warn") return <span className="ec-badge warn">{t("ec.warn")}</span>;
  if (state === "fail") return <span className="ec-badge fail">{t("ec.fail")}</span>;
  if (state === "run") return <span className="ec-badge run"><i /></span>;
  return <span className="ec-badge wait">{optional ? t("ec.optional") : t("ec.todo")}</span>;
}

// 1) Internet: sayt serveriga so'rov va javob vaqti
function NetCheck({ state, set }) {
  const { t } = useI18n();
  const [ms, setMs] = useState(null);
  const run = async () => {
    set("run"); setMs(null);
    if (!navigator.onLine) return set("fail");
    const t0 = performance.now();
    try {
      const ctl = new AbortController(); const to = setTimeout(() => ctl.abort(), 8000);
      await fetch(`/?ping=${Date.now()}`, { method: "HEAD", cache: "no-store", signal: ctl.signal });
      clearTimeout(to);
      const d = Math.round(performance.now() - t0);
      setMs(d); set(d < 1500 ? "ok" : "warn");
    } catch { set("fail"); }
  };
  useEffect(() => { run(); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <>
      <b>{t("ec.net")}</b>
      <p>{state === "fail" ? t("ec.netFail") : state === "warn" ? t("ec.netSlow", { ms }) : ms != null ? t("ec.netOk", { ms }) : t("ec.netRun")}</p>
      {state === "fail" && <button className="ec-btn" onClick={run}>{t("ec.retry")}</button>}
    </>
  );
}

// 2) Ovoz: WebAudio bilan qo'ng'iroq ohangi, chap/o'ng quloqchin va ovoz balandligi
function SoundCheck({ state, set }) {
  const { t } = useI18n();
  const [vol, setVol] = useState(getVol);
  const [playing, setPlaying] = useState(null); // "both" | "left" | "right"
  const [asked, setAsked] = useState(false);
  const [no, setNo] = useState(false);
  const ctx = useRef(null);
  useEffect(() => () => { ctx.current?.close?.(); }, []);

  const play = (pan = "both") => {
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) { setAsked(true); return; }
    const c = ctx.current || (ctx.current = new AC());
    c.resume?.();
    const out = c.createGain(); out.gain.value = vol;
    let node = out;
    if (c.createStereoPanner) { const p = c.createStereoPanner(); p.pan.value = pan === "left" ? -1 : pan === "right" ? 1 : 0; out.connect(p); node = p; }
    node.connect(c.destination);
    const now = c.currentTime + 0.03;
    [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => {
      const o = c.createOscillator(), g = c.createGain();
      o.type = "sine"; o.frequency.value = f;
      const s = now + i * 0.22;
      g.gain.setValueAtTime(0.0001, s); g.gain.exponentialRampToValueAtTime(0.5, s + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, s + 0.7);
      o.connect(g).connect(out); o.start(s); o.stop(s + 0.75);
    });
    setPlaying(pan); setTimeout(() => { setPlaying(null); setAsked(true); }, 1450);
  };
  const changeVol = (v) => { setVol(v); try { localStorage.setItem(VOL_KEY, String(v)); } catch { /* saqlanmadi */ } };

  return (
    <>
      <b>{t("ec.sound")}</b>
      <p>{state === "ok" ? t("ec.soundOk") : t("ec.soundHint")}</p>
      <div className="ec-sound">
        <button className={`ec-play ${playing ? "on" : ""}`} onClick={() => play("both")} disabled={!!playing}>
          <span className="ec-eq" aria-hidden="true"><i /><i /><i /><i /></span>{t("ec.play")}
        </button>
        <div className="ec-lr" role="group" aria-label={t("ec.lr")}>
          <button onClick={() => play("left")} disabled={!!playing} className={playing === "left" ? "on" : ""}>L</button>
          <button onClick={() => play("right")} disabled={!!playing} className={playing === "right" ? "on" : ""}>R</button>
        </div>
        <label className="ec-vol">
          <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z" fill="currentColor" /><path d="M16 9a4 4 0 0 1 0 6M18.5 6.5a7.5 7.5 0 0 1 0 11" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" /></svg>
          <input type="range" min="0.1" max="1" step="0.05" value={vol} onChange={(e) => changeVol(Number(e.target.value))} aria-label={t("ec.volume")} style={{ "--v": `${vol * 100}%` }} />
        </label>
      </div>
      {asked && state !== "ok" && (
        <div className="ec-ask">
          <span>{t("ec.heard")}</span>
          <button className="ec-btn yes" onClick={() => { setNo(false); set("ok"); }}>{t("ec.yes")}</button>
          <button className="ec-btn" onClick={() => { setNo(true); set("fail"); }}>{t("ec.no")}</button>
        </div>
      )}
      {no && state !== "ok" && <p className="ec-tip">{t("ec.soundTip")}</p>}
    </>
  );
}

// 3) Mikrofon: ruxsat va ovoz darajasi; yarim soniya aniq gapirilsa — tayyor
function MicCheck({ state, set, stream, setStream }) {
  const { t } = useI18n();
  const [level, setLevel] = useState(0);
  const [err, setErr] = useState(null);
  const heard = useRef(0);
  const supported = !!navigator.mediaDevices?.getUserMedia;

  useEffect(() => {
    if (!stream) return;
    const AC = window.AudioContext || window.webkitAudioContext;
    const c = new AC(); const an = c.createAnalyser(); an.fftSize = 1024;
    c.createMediaStreamSource(stream).connect(an);
    const buf = new Float32Array(an.fftSize);
    let raf = 0, last = performance.now();
    const loop = (now) => {
      an.getFloatTimeDomainData(buf);
      let sum = 0; for (let i = 0; i < buf.length; i++) sum += buf[i] * buf[i];
      const v = Math.min(1, Math.sqrt(sum / buf.length) * 6);
      setLevel(v);
      if (v > 0.12) heard.current += now - last;
      if (heard.current > 500) set("ok");
      last = now; raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => { cancelAnimationFrame(raf); c.close(); };
  }, [stream]); // eslint-disable-line react-hooks/exhaustive-deps

  const ask = async () => {
    setErr(null); set("run");
    try {
      setStream(await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } }));
      set("wait");
    } catch { setErr(t("st.micDenied")); set("fail"); }
  };

  const bars = 18;
  return (
    <>
      <b>{t("ec.mic")}</b>
      <p>{!supported ? t("st.unsupported") : state === "ok" ? t("ec.micOk") : stream ? t("ec.micSay") : t("ec.micHint")}</p>
      {supported && !stream && <button className="ec-btn main" onClick={ask}>{t("st.checkMic")}</button>}
      {stream && (
        <div className="ec-meter" aria-hidden="true">
          {Array.from({ length: bars }, (_, i) => <i key={i} className={level * bars * 1.4 > i ? "on" : ""} />)}
        </div>
      )}
      {err && <p className="ec-tip">{err}</p>}
    </>
  );
}

// 4) Klaviatura: gapni yozish; kirill harflari bo'lsa — lotinga o'tish maslahati
const PHRASE = "I am ready";
function KeysCheck({ state, set }) {
  const { t } = useI18n();
  const [v, setV] = useState("");
  const cyr = /[Ѐ-ӿ]/.test(v);
  const change = (x) => {
    setV(x);
    set(x.trim().toLowerCase().replace(/\s+/g, " ") === PHRASE.toLowerCase() ? "ok" : "wait");
  };
  return (
    <>
      <b>{t("ec.keys")}</b>
      <p>{state === "ok" ? t("ec.keysOk") : t("ec.keysHint", { s: PHRASE })}</p>
      {state !== "ok" && (
        <input className="ec-input" value={v} onChange={(e) => change(e.target.value)} placeholder={PHRASE}
               autoComplete="off" autoCorrect="off" spellCheck={false} aria-label={t("ec.keys")} />
      )}
      {cyr && <p className="ec-tip">{t("ec.keysCyr")}</p>}
    </>
  );
}

// 5) Ekran: to'liq ekran imkoni va o'lcham (majburiy emas)
function ScreenCheck({ set }) {
  const { t } = useI18n();
  const [w, setW] = useState(() => window.innerWidth);
  useEffect(() => { const on = () => setW(window.innerWidth); window.addEventListener("resize", on); return () => window.removeEventListener("resize", on); }, []);
  useEffect(() => { set(w < 760 ? "warn" : "ok"); }, [w]); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <>
      <b>{t("ec.screen")}</b>
      <p>{w < 760 ? t("ec.screenSmall") : t("ec.screenOk")}</p>
    </>
  );
}

// Test vaqtida: to'liq ekrandan chiqilsa — qaytish oynasi
export function FsGuard() {
  const { t } = useI18n();
  const { lost, resume } = useExamFullscreen();
  if (!lost) return null;
  return (
    <div className="rt-modal ec-guard" role="dialog" aria-modal="true">
      <div className="rt-modal-box">
        <svg viewBox="0 0 24 24" width="40" height="40" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" fill="none" stroke="#2F5BEA" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" /></svg>
        <h3>{t("ec.lostTitle")}</h3>
        <p>{t("ec.lostText")}</p>
        <div className="rt-modal-actions"><button className="submit-btn" onClick={resume} autoFocus>{t("ec.lostBack")}</button></div>
      </div>
    </div>
  );
}

export { exitFs };

const ic = { width: 22, height: 22, viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", strokeWidth: 2, strokeLinecap: "round", strokeLinejoin: "round" };
const ICONS = {
  net: <svg {...ic}><path d="M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0" /><circle cx="12" cy="19" r="1.2" fill="currentColor" /></svg>,
  sound: <svg {...ic}><path d="M3 14v-2a9 9 0 0 1 18 0v2" /><rect x="3" y="14" width="4" height="7" rx="1.5" /><rect x="17" y="14" width="4" height="7" rx="1.5" /></svg>,
  mic: <svg {...ic}><rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></svg>,
  keys: <svg {...ic}><rect x="2" y="6" width="20" height="12" rx="2" /><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10" /></svg>,
  screen: <svg {...ic}><rect x="3" y="4" width="18" height="12" rx="2" /><path d="M8 20h8M12 16v4" /></svg>,
};
