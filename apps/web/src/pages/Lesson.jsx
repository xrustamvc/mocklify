import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { soundOn } from "../lib/prefs";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Examiner from "../components/Examiner";
import { NO_SPACE, tr, useGlossary, useNativeLang } from "../lib/glossary";

// Daily English darsi: Duolingo uslubida. Xato javoblar dars oxirida yana bir marta chiqadi.
const shuffle = (a) => { const r = [...a]; for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [r[i], r[j]] = [r[j], r[i]]; } return r; };
// Mashq ichidagi barcha {"k": kalit} havolalari
function refs(x, out = []) {
  if (Array.isArray(x)) x.forEach((y) => refs(y, out));
  else if (x && typeof x === "object") { if ("k" in x && Object.keys(x).length === 1) out.push(x.k); else Object.values(x).forEach((y) => refs(y, out)); }
  return out;
}
// Ona tilidagi gapni so'zlarga bo'lish (chetidagi tinish belgilarisiz)
const words = (s) => (s || "").split(/\s+/).map((w) => w.replace(/^[.,!?;:"«»()¿¡؟،。，！？、“”]+|[.,!?;:"«»()¿¡؟،。，！？、“”]+$/g, "")).filter(Boolean);
// Mashqni shu tarjima tilida ko'rsatib bo'ladimi
function usable(ex, gl, native) {
  const c = ex.content || {};
  if (!c.p && !ex.prompt?.startsWith("lx.")) return true; // eski format
  if (refs({ c, p: c.p }).some((k) => !gl[k])) return false;
  if (ex.type === "word_order" && c.mode === "native") return !NO_SPACE.has(native) && !!gl[c.sk] && !!gl[c.distract];
  return true;
}
const SR = typeof window !== "undefined" && (window.SpeechRecognition || window.webkitSpeechRecognition);

let current = null;
function play(url, slow = false) {
  if (!url) return;
  try { current?.pause(); } catch { /* */ }
  const a = new Audio(url);
  a.playbackRate = slow ? 0.7 : 1;
  current = a;
  a.play().catch(() => {});
}

// Kichik tovushlar (fayl kerak emas)
let ctx = null;
function chime(ok) {
  if (!soundOn()) return;
  try {
    ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
    const notes = ok ? [660, 880] : [300, 220];
    notes.forEach((f, i) => {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.type = ok ? "sine" : "triangle"; o.frequency.value = f;
      const t = ctx.currentTime + i * 0.11;
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.18, t + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.22);
      o.connect(g).connect(ctx.destination); o.start(t); o.stop(t + 0.25);
    });
  } catch { /* */ }
}

export default function Lesson() {
  const { id, kind } = useParams(); // kind: "review" | "test" — bo'lim takrori yoki sinovi (id = bo'lim)
  const unitMode = kind === "review" || kind === "test";
  const nav = useNavigate();
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const native = useNativeLang();
  const { dict: gl, ready: glReady } = useGlossary(native);
  const [vocab, setVocab] = useState([]);
  const [intro, setIntro] = useState(true);
  const [lesson, setLesson] = useState(null);
  const [queue, setQueue] = useState(null);       // {ex, retry}
  const [total, setTotal] = useState(0);
  const [pos, setPos] = useState(0);
  const [value, setValue] = useState(null);
  const [result, setResult] = useState(null);
  const [checking, setChecking] = useState(false);
  const [firstTry, setFirstTry] = useState(new Map()); // exId -> true/false
  const [combo, setCombo] = useState(0);
  const [summary, setSummary] = useState(null);
  const [noSpeak, setNoSpeak] = useState(() => !SR);
  const [quit, setQuit] = useState(false);
  const started = useRef(Date.now());

  useEffect(() => {
    (async () => {
      if (unitMode) {
        const { data } = await supabase.rpc("unit_items", { p_unit: id, p_kind: kind });
        const u = data?.unit;
        setLesson(u ? { id: u.id, title: u.title, title_k: u.title_k, kind } : null);
        setIntro(false);
        setRaw((data?.exercises || []).filter((e) => e.type !== "essay"));
        return;
      }
      const [{ data: ls }, { data: ex }] = await Promise.all([
        supabase.from("lessons").select("id, title, title_k, topic, vocab, part").eq("id", id).single(),
        supabase.from("exercises").select("id, type, prompt, content, audio_url").eq("lesson_id", id).eq("status", "approved").order("sort_order"),
      ]);
      setLesson(ls);
      setVocab(ls?.part > 1 ? [] : ls?.vocab || []); // so'z kartalari faqat tugunning 1-darsida
      setRaw((ex || []).filter((e) => e.type !== "essay"));
    })();
  }, [id, kind, unitMode]);

  // Tarjima tili lug'ati yuklangach, shu tilda ko'rsatib bo'ladigan mashqlarni navbatga qo'yamiz
  const [raw, setRaw] = useState(null);
  useEffect(() => {
    if (!raw || !glReady || queue) return;
    const items = raw.filter((e) => usable(e, gl, native));
    setQueue(items.map((e) => ({ ex: e, retry: false })));
    setTotal(items.length);
  }, [raw, glReady, gl, native, queue]);

  const item = queue?.[pos];
  const ex = item?.ex;

  // gapirish mashqlarini o'tkazib yuborish
  useEffect(() => {
    if (ex?.type === "speak" && noSpeak) {
      setQueue((q) => q.filter((x, i) => i < pos || x.ex.type !== "speak"));
      setTotal((n) => n - queue.slice(pos).filter((x) => x.ex.type === "speak" && !x.retry).length);
    }
  }, [ex, noSpeak]); // eslint-disable-line react-hooks/exhaustive-deps

  // sahifa ochilganda eshitish mashqlarida ovozni o'zi qo'yamiz
  useEffect(() => {
    if (!ex) return;
    if (intro && vocab.length) return;
    if (ex.type === "listen_write" || ["listen", "meaning", "sense"].includes(ex.content?.mode)) setTimeout(() => play(ex.audio_url), 250);
  }, [ex, intro]); // eslint-disable-line react-hooks/exhaustive-deps

  const answered = useMemo(() => {
    if (!ex || value == null) return false;
    if (ex.type === "matching") return value.length === ex.content.left.length;
    if (ex.type === "word_order") return value.length > 0;
    if (typeof value === "string") return value.trim().length > 0;
    return true;
  }, [ex, value]);

  const check = useCallback(async () => {
    if (!answered || checking || result) return;
    setChecking(true);
    const payload = ex.type === "word_order" ? value.map((x) => x.w) : value;
    const { data, error } = await supabase.rpc("check_answer", { p_exercise_id: ex.id, p_response: payload, p_lang: native || "uz" });
    setChecking(false);
    const r = error ? { correct: false, explanation: error.message } : data;
    setResult(r);
    chime(r.correct);
    if (!item.retry) setFirstTry((m) => new Map(m).set(ex.id, !!r.correct));
    setCombo((c) => (r.correct ? c + 1 : 0));
    if (r.correct && ex.audio_url && (["word_order", "fill_blank"].includes(ex.type) || ex.content?.mode === "blank") && ex.content?.mode !== "native") play(ex.audio_url);
    if (!r.correct && !item.retry) setQueue((q) => [...q, { ex, retry: true }]);
  }, [answered, checking, result, ex, value, item]);

  const next = useCallback(async () => {
    if (pos + 1 < queue.length) {
      setPos(pos + 1); setValue(null); setResult(null);
      return;
    }
    const correct = [...firstTry.values()].filter(Boolean).length;
    const n = Math.max(1, total);
    const { data } = unitMode
      ? await supabase.rpc("complete_unit", { p_unit: id, p_kind: kind, p_correct: Math.min(correct, n), p_total: n })
      : await supabase.rpc("complete_lesson", { p_lesson_id: id, p_correct: Math.min(correct, n), p_total: n });
    await refreshProfile();
    setSummary({ ...(data || {}), kind: unitMode ? kind : null, correct, total: n, secs: Math.round((Date.now() - started.current) / 1000) });
  }, [pos, queue, firstTry, total, id, kind, unitMode, refreshProfile]);

  useEffect(() => {
    const onKey = (e) => {
      if (e.key !== "Enter" || summary || quit) return;
      if (document.activeElement?.tagName === "TEXTAREA" && !e.ctrlKey && !e.metaKey && result == null) { e.preventDefault(); }
      result ? next() : check();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [result, next, check, summary, quit]);

  if (!queue) return <div className="ls"><div className="loader full" /></div>;
  if (intro && vocab.length > 0 && queue.length > 0) return <Intro vocab={vocab} gl={gl} lang={queue[0]?.content?.L || "en"} title={gl[lesson?.title_k] || (native === "uz" ? lesson?.title : "")} onStart={() => { setIntro(false); setTimeout(() => { if (ex && (ex.type === "listen_write" || ["listen", "meaning", "sense"].includes(ex.content?.mode))) play(ex.audio_url); }, 200); }} onQuit={() => nav("/daily")} />;
  if (!queue.length) return (
    <div className="ls ls-center"><p>{t("ls.empty")}</p><button className="ls-btn" onClick={() => nav("/daily")}>{t("ls.back")}</button></div>
  );
  if (summary) return <Summary s={summary} title={gl[lesson?.title_k] || lesson?.title} onDone={() => nav("/daily")} />;

  const doneCount = Math.min(total, [...firstTry.keys()].length);
  const progress = queue.length ? ((pos + (result ? 1 : 0)) / queue.length) * 100 : 0;

  return (
    <div className="ls">
      <header className="ls-top">
        <button className="ls-x" onClick={() => setQuit(true)} aria-label={t("ls.quit")}>
          <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><path d="M6 6l12 12M18 6 6 18" /></svg>
        </button>
        <div className="ls-bar" role="progressbar" aria-valuenow={doneCount} aria-valuemax={total}><i style={{ width: `${Math.max(3, progress)}%` }} /></div>
        {combo >= 3 && <span className="ls-combo" aria-live="polite">{t("ls.combo", { n: combo })}</span>}
      </header>

      <main className="ls-body">
        {item.retry && <p className="ls-retry">{t("ls.retry")}</p>}
        <h1 className="ls-prompt" dir="auto">{promptText(ex, t, gl)}</h1>
        <Exercise key={`${pos}-${ex.id}`} ex={ex} gl={gl} vocab={vocab} value={value} onChange={setValue} locked={!!result} onCantSpeak={() => setNoSpeak(true)} />
      </main>

      <footer className={`ls-foot ${result ? (result.correct ? "ok" : "bad") : ""}`}>
        <div className="ls-foot-in">
          {result ? (
            <div className="ls-fb" aria-live="assertive">
              <span className="ls-fb-ico" aria-hidden="true">{result.correct ? "✓" : "✕"}</span>
              <div>
                <b>{result.correct ? pickPraise(t) : t("ls.correctIs")}</b>
                {!result.correct && result.correct_answer != null && <p className="ls-answer" dir="auto">{fmt(result.correct_answer, gl)}</p>}
                {meaningOf(ex, gl) && <p className="ls-expl" dir="auto">{ex.content?.full && ex.type !== "fill_blank" && !(ex.type === "word_order" && ex.content.mode === "translate") ? <span lang={ex.content?.L || "en"}>{ex.content.full} — </span> : null}{meaningOf(ex, gl)}</p>}
                {!meaningOf(ex, gl) && result.explanation && <p className="ls-expl">{result.explanation.split(" — ")[1] ? `${t("ls.meaning")}: ${result.explanation.split(" — ")[1]}` : result.explanation}</p>}
                {ex.type === "speak" && result.heard && <p className="ls-expl">{t("ls.heard")}: “{result.heard}”</p>}
              </div>
            </div>
          ) : ex.type === "speak" ? (
            <button className="ls-skip" onClick={() => setNoSpeak(true)}>{t("ls.cantSpeak")}</button>
          ) : <span />}
          {result
            ? <button className={`ls-btn ${result.correct ? "" : "bad"}`} onClick={next} autoFocus>{t("ls.continue")}</button>
            : <button className="ls-btn" onClick={check} disabled={!answered || checking}>{checking ? "…" : t("ls.check")}</button>}
        </div>
      </footer>

      {quit && (
        <div className="ls-modal-bg" onClick={() => setQuit(false)}>
          <div className="ls-modal" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <Examiner state="idle" size={80} />
            <h2>{t("ls.quitTitle")}</h2>
            <p>{t("ls.quitText")}</p>
            <button className="ls-btn" onClick={() => setQuit(false)}>{t("ls.keep")}</button>
            <button className="ls-link danger" onClick={() => nav("/daily")}>{t("ls.quitYes")}</button>
          </div>
        </div>
      )}
    </div>
  );
}

// Mashq ko'rsatmasi: yangi formatda kalit (lx.*) va parametrlar; eski formatda o'zbekcha matn
const PROMPTS = {
  "Nimani eshitdingiz?": "lx.heard", "Juftlarini toping": "lx.pairs", "Bo'sh joyni to'ldiring": "lx.blank",
  "Bu gapni tarjima qiling": "lx.translate", "Eshitganingizni yozing": "lx.write", "Bu gapni o'zbekchaga tarjima qiling": "lx.toUz",
  "Inglizchaga tarjima qiling": "lx.toEn", "Ovoz chiqarib o'qing": "lx.speak", "Bu so'z nimani anglatadi?": "lx.meaning",
};
function promptText(ex, t, gl) {
  const p = ex.prompt;
  if (p.startsWith("lx.")) {
    const vars = Object.fromEntries(Object.entries(ex.content?.p || {}).map(([k, v]) => [k, tr(gl, v) ?? ""]));
    // o'rganilayotgan til nomi (rus, koreys) — lx.howL, lx.toL
    if (ex.content?.L) vars.L = t(`lw.lang.${ex.content.L}`);
    return t(p, vars);
  }
  if (PROMPTS[p]) return t(PROMPTS[p]);
  let m = p.match(/^«(.+)» qaysi biri\?$/);
  if (m) return t("lx.which", { w: m[1] });
  m = p.match(/^«(.+)» inglizcha qanday\?$/);
  if (m) return t("lx.howEn", { w: m[1] });
  return p;
}
// Javobdan keyin ko'rsatiladigan ma'no (gapning ona tilidagi tarjimasi)
function meaningOf(ex, gl) {
  const c = ex.content || {};
  const k = c.sk || c.hint?.k || c.source?.k;
  if (ex.type === "word_order" && c.mode === "native") return null;
  return k ? gl[k] || null : null;
}

const PRAISE = ["ls.p1", "ls.p2", "ls.p3", "ls.p4"];
const pickPraise = (t) => t(PRAISE[Math.floor(Math.random() * PRAISE.length)]);
function fmt(v, gl = {}) {
  const g = (x) => (typeof x === "string" && gl[x]) || x;
  if (Array.isArray(v)) return Array.isArray(v[0]) ? v.map((p) => `${p[0]} = ${g(p[1])}`).join(", ") : v.join(/[\u3040-\u30ff\u4e00-\u9fff]/.test(v.join("")) ? "" : " ");
  return String(g(v));
}

function Speaker({ url, big }) {
  const { t } = useI18n();
  return (
    <div className={`ls-spk ${big ? "big" : ""}`}>
      <button className="ls-spk-main" onClick={() => play(url)} aria-label={t("ls.listen")}>
        <svg viewBox="0 0 24 24" width={big ? 40 : 22} height={big ? 40 : 22} fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M4 9v6h4l5 4V5L8 9z" fill="currentColor" /><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12" /></svg>
      </button>
      {big && <button className="ls-spk-slow" onClick={() => play(url, true)} aria-label={t("ls.slow")}><b>0.5×</b></button>}
    </div>
  );
}

// Inglizcha matn: darsdagi so'zlar ustiga bosilsa tarjimasi chiqadi (Duolingo'dagi kabi)
function HintText({ text, vocab, gl, className, lang = "en" }) {
  const [open, setOpen] = useState(null);
  const map = useMemo(() => {
    const m = new Map();
    (vocab || []).forEach((v) => { if (gl[v.k]) m.set(v.en.toLowerCase(), gl[v.k]); });
    return m;
  }, [vocab, gl]);
  // ko'p so'zli iboralar (good morning) avval
  // xitoy/yapon tilida so'zlar bo'shliqsiz: har qanday lug'at so'zi joyida moslanadi
  const cjk = lang === "zh" || lang === "ja";
  const phrases = [...map.keys()].filter((k) => cjk || k.includes(" ")).sort((x, y) => y.length - x.length);
  const parts = [];
  let rest = text || "";
  while (rest) {
    const low = rest.toLowerCase();
    const ph = phrases.find((p) => low.startsWith(p) && (cjk || !/[\p{L}\p{M}']/u.test(rest[p.length] || "")));
    if (ph) { parts.push({ w: rest.slice(0, ph.length), g: map.get(ph) }); rest = rest.slice(ph.length); continue; }
    const m = cjk ? null : rest.match(/^[\p{L}\p{M}']+/u);
    if (m) { parts.push({ w: m[0], g: map.get(m[0].toLowerCase()) }); rest = rest.slice(m[0].length); continue; }
    parts.push({ w: rest[0] }); rest = rest.slice(1);
  }
  return (
    <span className={className} lang={lang} dir="auto">
      {parts.map((p, i) => p.g
        ? <span key={i} className={`ls-hw ${open === i ? "on" : ""}`} role="button" tabIndex={0}
                onClick={(e) => { e.stopPropagation(); setOpen(open === i ? null : i); }}
                onKeyDown={(e) => { if (e.key === "Enter") { e.stopPropagation(); setOpen(open === i ? null : i); } }}>
            {p.w}{open === i && <span className="ls-tip" dir="auto" role="tooltip">{p.g}</span>}
          </span>
        : <span key={i}>{p.w}</span>)}
    </span>
  );
}

function Exercise({ ex, gl, vocab, value, onChange, locked, onCantSpeak }) {
  const { t } = useI18n();
  const c = ex.content || {};
  const L = c.L || "en";
  const typeIn = L === "en" ? t("ls.typeEn") : t("ls.typeL", { L: t(`lw.lang.${L}`) });
  const T = (x) => tr(gl, x);
  if (ex.type === "multiple_choice" && c.mode === "picture") return (
    <div className="ls-pics">
      {c.options.map((o, i) => (
        <button key={o.text} disabled={locked} className={`ls-pic ${value === o.text ? "on" : ""}`}
                onClick={() => { onChange(o.text); play(o.audio); }}>
          <span className="ls-emoji" aria-hidden="true">{o.emoji}</span>
          <span className="ls-pic-w" lang={L} dir="auto">{o.text}</span>
          <span className="ls-num">{i + 1}</span>
        </button>
      ))}
    </div>
  );
  if (ex.type === "multiple_choice") {
    // Variantlar: inglizcha matn yoki tarjima kaliti ({k}); javob sifatida kalit yuboriladi
    const opts = c.options.map((o) => (o && typeof o === "object" ? { id: o.k, label: T(o), native: true } : { id: o, label: o }));
    return (
      <div className="ls-stack">
        {c.mode === "listen" && <Speaker url={ex.audio_url} big />}
        {c.mode === "meaning" && <div className="ls-word"><Speaker url={ex.audio_url} /><b lang={L} dir="auto">{c.word}</b></div>}
        {c.mode === "sense" && (
          <div className="ls-source">
            <Examiner state="idle" size={64} />
            <div className="ls-bubble"><button className="ls-mini-spk" onClick={() => play(ex.audio_url)} aria-label={t("ls.listen")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></button>
              <HintText text={c.text} vocab={vocab} gl={gl} lang={L} /></div>
          </div>
        )}
        {c.mode === "blank" && (
          <div className="ls-blank">
            <p className="ls-sentence" lang={L} dir="auto">{c.text.split("___").map((part, i, arr) => (
              <span key={i}><HintText text={part} vocab={vocab} gl={gl} lang={L} />{i < arr.length - 1 && <span className={`ls-slot ${value ? "filled" : ""}`}>{value || " "}</span>}</span>
            ))}</p>
            {T(c.hint) && <p className="ls-hint" dir="auto">{T(c.hint)}</p>}
          </div>
        )}
        <div className={`ls-opts ${c.mode === "blank" ? "row" : ""}`}>
          {opts.map((o, i) => (
            <button key={o.id} disabled={locked} className={`ls-opt ${value === o.id ? "on" : ""}`} onClick={() => onChange(o.id)}
                    dir="auto" lang={o.native ? undefined : "en"}>
              {c.mode !== "blank" && <span className="ls-num">{i + 1}</span>}{o.label}
            </button>
          ))}
        </div>
      </div>
    );
  }
  if (ex.type === "matching") return <Matching c={c} gl={gl} value={value || []} onChange={onChange} locked={locked} />;
  if (ex.type === "word_order" && c.mode === "listen") return (
    <div className="ls-stack">
      <Speaker url={ex.audio_url} big />
      <WordBank words={c.words} value={value || []} onChange={onChange} locked={locked} en lang={L} />
    </div>
  );
  if (ex.type === "word_order" && c.mode === "native") {
    const tiles = [...words(gl[c.sk]), ...words(gl[c.distract]).filter((w) => !words(gl[c.sk]).map((x) => x.toLowerCase()).includes(w.toLowerCase())).slice(0, 3)];
    return (
      <div className="ls-stack">
        <div className="ls-source">
          <Examiner state="idle" size={64} />
          <div className="ls-bubble">
            <button className="ls-mini-spk" onClick={() => play(c.source_audio)} aria-label={t("ls.listen")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></button>
            <HintText text={c.source} vocab={vocab} gl={gl} lang={L} />
          </div>
        </div>
        <WordBank words={tiles} value={value || []} onChange={onChange} locked={locked} />
      </div>
    );
  }
  if (ex.type === "word_order") return (
    <div className="ls-stack">
      <div className="ls-source">
        <Examiner state="idle" size={64} />
        <div className="ls-bubble" dir="auto">
          {c.source_audio && <button className="ls-mini-spk" onClick={() => play(c.source_audio)} aria-label={t("ls.listen")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></button>}
          {T(c.source)}
        </div>
      </div>
      <WordBank words={c.words} value={value || []} onChange={onChange} locked={locked} en lang={L} />
    </div>
  );
  if (ex.type === "listen_write") return (
    <div className="ls-stack">
      <Speaker url={ex.audio_url} big />
      <textarea className="ls-input" rows={3} disabled={locked} value={value || ""} onChange={(e) => onChange(e.target.value)}
                placeholder={typeIn} autoFocus autoCapitalize="off" autoCorrect="off" spellCheck={false} lang={L} dir="auto" />
    </div>
  );
  if (ex.type === "fill_blank") return (
    <div className="ls-stack">
      <div className="ls-source">
        <Examiner state="idle" size={64} />
        <div className="ls-bubble" dir="auto">{T(c.source)}</div>
      </div>
      <textarea className="ls-input" rows={3} disabled={locked} value={value || ""} onChange={(e) => onChange(e.target.value)}
                placeholder={typeIn} autoFocus autoCapitalize="off" autoCorrect="off" spellCheck={false} lang={L} dir="auto" />
    </div>
  );
  if (ex.type === "speak") return <Speak ex={ex} gl={gl} vocab={vocab} onChange={onChange} locked={locked} onCantSpeak={onCantSpeak} />;
  return null;
}

// Dars boshida: shu darsdagi yangi so'zlar (rasm, ovoz, tarjima)
function Intro({ vocab, gl, title, onStart, onQuit, lang = "en" }) {
  const { t } = useI18n();
  const [heard, setHeard] = useState(new Set());
  return (
    <div className="ls">
      <header className="ls-top">
        <button className="ls-x" onClick={onQuit} aria-label={t("ls.quit")}>
          <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><path d="M6 6l12 12M18 6 6 18" /></svg>
        </button>
        <div className="ls-bar"><i style={{ width: "3%" }} /></div>
      </header>
      <main className="ls-body ls-intro">
        <span className="ls-new">{t("lx.newWords")}</span>
        <h1 className="ls-prompt" dir="auto">{title || t("lx.newWordsTitle")}</h1>
        <p className="ls-intro-sub">{t("lx.newWordsSub")}</p>
        <div className="ls-cards">
          {vocab.map((v, i) => (
            <button key={v.k} className={`ls-card ${heard.has(v.k) ? "heard" : ""}`} style={{ "--i": i }}
                    onClick={() => { play(v.a); setHeard((h) => new Set(h).add(v.k)); }}>
              <span className="ls-card-e" aria-hidden="true">{v.e}</span>
              <b lang={lang} dir="auto">{v.en}</b>
              <small dir="auto">{gl[v.k] || ""}</small>
              <span className="ls-card-spk" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></span>
            </button>
          ))}
        </div>
      </main>
      <footer className="ls-foot">
        <div className="ls-foot-in">
          <span />
          <button className="ls-btn" onClick={onStart} autoFocus>{t("lx.start")}</button>
        </div>
      </footer>
    </div>
  );
}

function WordBank({ words, value, onChange, locked, en, lang }) {
  const tl = lang || (en ? "en" : undefined);
  const bank = useMemo(() => shuffle(words.map((w, i) => ({ w, i }))), [words]);
  const used = new Set(value.map((v) => v.i));
  return (
    <div className="ls-wb">
      <div className="ls-line" aria-label="answer" dir={tl === "ar" ? "rtl" : undefined}>
        {value.map((x) => (
          <button key={x.i} className="ls-tile" lang={tl} dir="auto" disabled={locked} onClick={() => onChange(value.filter((v) => v.i !== x.i))}>{x.w}</button>
        ))}
      </div>
      <div className="ls-bank">
        {bank.map((x) => (
          <span key={x.i} className="ls-tile-slot">
            <button className={`ls-tile ${used.has(x.i) ? "used" : ""}`} disabled={locked || used.has(x.i)}
                    lang={tl} dir="auto" onClick={() => onChange([...value, x])}>{x.w}</button>
          </span>
        ))}
      </div>
    </div>
  );
}

function Matching({ c, gl, value, onChange, locked }) {
  const lang = c.L || "en";
  // o'ng ustun: tarjima kaliti ({k}) yoki eski formatda matn; juftlik [inglizcha, kalit] ko'rinishida yuboriladi
  const rid = (r) => (r && typeof r === "object" ? r.k : r);
  const label = (r) => (r && typeof r === "object" ? gl[r.k] ?? "" : r);
  const right = useMemo(() => shuffle(c.right), [c.right]);
  const left = useMemo(() => shuffle(c.left), [c.left]);
  const [sel, setSel] = useState(null);
  const pairs = Object.fromEntries(value);
  const usedR = new Set(Object.values(pairs));
  const order = (next) => c.left.filter((l) => next[l]).map((l) => [l, next[l]]);
  const pickR = (r) => {
    if (locked || !sel || usedR.has(r)) return;
    onChange(order({ ...pairs, [sel]: r })); setSel(null);
  };
  const pairIdx = (l) => c.left.filter((x) => pairs[x]).indexOf(l);
  const rIdx = (r) => c.left.filter((x) => pairs[x]).findIndex((x) => pairs[x] === r);
  return (
    <div className="ls-match">
      <div>
        {left.map((l) => (
          <button key={l} disabled={locked} lang={lang} dir="auto" className={`ls-opt ${sel === l ? "on" : ""} ${pairs[l] ? `paired p${pairIdx(l)}` : ""}`}
                  onClick={() => { if (c.audio?.[l]) play(c.audio[l]); if (pairs[l]) { const n = { ...pairs }; delete n[l]; onChange(order(n)); } else setSel(l); }}>{l}</button>
        ))}
      </div>
      <div>
        {right.map((r) => {
          const id = rid(r);
          return (
            <button key={id} disabled={locked} dir="auto" className={`ls-opt ${usedR.has(id) ? `paired p${rIdx(id)}` : ""}`}
                    onClick={() => pickR(id)}>{label(r)}</button>
          );
        })}
      </div>
    </div>
  );
}

function Speak({ ex, gl, vocab, onChange, locked, onCantSpeak }) {
  const { t } = useI18n();
  const c = ex.content;
  const [state, setState] = useState("idle"); // idle | listening | done | error
  const [heard, setHeard] = useState("");
  const rec = useRef(null);
  useEffect(() => () => { try { rec.current?.abort(); } catch { /* */ } }, []);

  const start = () => {
    if (!SR) return onCantSpeak();
    const r = new SR();
    r.lang = c?.lang || "en-US"; r.interimResults = true; r.maxAlternatives = 1; r.continuous = false;
    let text = "";
    r.onresult = (e) => {
      text = Array.from(e.results).map((x) => x[0].transcript).join(" ");
      setHeard(text); onChange(text);
    };
    r.onerror = (e) => { setState(e.error === "not-allowed" ? "denied" : "error"); };
    r.onend = () => setState((s) => (s === "listening" ? (text ? "done" : "error") : s));
    rec.current = r;
    setHeard(""); onChange(null); setState("listening");
    try { r.start(); } catch { setState("error"); }
  };
  const stop = () => { try { rec.current?.stop(); } catch { /* */ } };

  return (
    <div className="ls-stack">
      <div className="ls-source">
        <Examiner state={state === "listening" ? "listening" : "idle"} size={64} />
        <div className="ls-bubble">
          <button className="ls-mini-spk" onClick={() => play(ex.audio_url)} aria-label={t("ls.listen")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></button>
          <HintText className="ls-say" text={c.say} vocab={vocab} gl={gl} lang={c.L || "en"} />
          <small dir="auto">{tr(gl, c.hint)}</small>
        </div>
      </div>
      <button className={`ls-mic ${state === "listening" ? "on" : ""}`} disabled={locked} onClick={state === "listening" ? stop : start}>
        <svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor" /><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21" /></svg>
        <span>{state === "listening" ? t("ls.listening") : heard ? t("ls.again") : t("ls.tapSpeak")}</span>
      </button>
      {heard && <p className="ls-heard">“{heard}”</p>}
      {state === "error" && !heard && <p className="ls-hint">{t("ls.noHear")}</p>}
      {state === "denied" && <p className="ls-hint">{t("ls.micDenied")}</p>}
    </div>
  );
}

function Summary({ s, title, onDone }) {
  const { t } = useI18n();
  const acc = Math.round((s.correct / s.total) * 100);
  const passed = s.kind === "test" ? !!s.passed : (s.score ?? s.correct / s.total) >= 0.6;
  const mm = `${Math.floor(s.secs / 60)}:${String(s.secs % 60).padStart(2, "0")}`;
  useEffect(() => { chime(true); }, []);
  return (
    <div className="ls ls-center ls-sum">
      <Examiner state="speaking" level={0.4} size={140} />
      <h1>{s.kind === "test" ? (passed ? t("ut.passed") : t("ut.failed")) : passed ? t("ls.doneTitle") : t("ls.almost")}</h1>
      <p className="ls-sum-sub">{s.kind === "test" ? (passed ? t("ut.passedSub") : t("ut.failedSub")) : s.kind === "review" ? t("ut.reviewSub", { title }) : passed ? t("ls.doneSub", { title }) : t("ls.almostSub")}</p>
      <div className="ls-stats">
        <div className="xp"><small>{t("ls.xp")}</small><b>+{s.xp_gained ?? 0}</b></div>
        {s.gems_gained > 0 && <div className="gem"><small>{t("ls.gems")}</small><b>+{s.gems_gained}</b></div>}
        <div className="acc"><small>{t("ls.accuracy")}</small><b>{acc}%</b></div>
        <div className="time"><small>{t("ls.time")}</small><b>{mm}</b></div>
      </div>
      {s.streak != null && <p className="ls-streak">{t("ls.streak", { n: s.streak })}</p>}
      <button className="ls-btn wide" onClick={onDone} autoFocus>{t("ls.continue")}</button>
    </div>
  );
}
