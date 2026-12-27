// Lug'at (Vocabulary): ikki bo'lim.
//  1) Kunlik so'zlar — darajaga mos 10 ta yangi so'z, kartochkalar va mashqlar; keyin 1/3/7/14/30 kunda takrorlash.
//  2) Tarjimon — so'z yoki gapni tarjima qiladi (Gemini, "vocab" edge function).
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { supabase } from "../lib/supabase";
import { Gem } from "../components/ShopArt";
import { useAuth } from "../lib/auth";
import { LANGUAGES, langInfo, useI18n } from "../lib/i18n";
import { NativePicker, saveNativeLang, useNativeLang } from "../lib/glossary";
import { useWorkspace } from "../lib/workspace";

const LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"];
const shuffle = (a) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const norm = (s) => (s || "").trim().toLowerCase().replace(/[’`]/g, "'").replace(/\s+/g, " ");
const langName = (code) => langInfo(code)?.en || code;

// Inglizcha talaffuz (brauzer ovozi)
let voice = null;
function speak(text, lang = "en-GB") {
  try {
    const s = window.speechSynthesis; if (!s || !text) return;
    if (!voice || !voice.lang?.startsWith(lang.slice(0, 2))) {
      const vs = s.getVoices();
      voice = vs.find((v) => v.lang === lang) || vs.find((v) => v.lang?.startsWith(lang.slice(0, 2))) || null;
    }
    s.cancel();
    const u = new SpeechSynthesisUtterance(text); u.lang = lang; u.rate = 0.92;
    try { if (voice) u.voice = voice; } catch { /* */ }
    s.speak(u);
  } catch { /* ovoz yo'q */ }
}
// Brauzerda inglizcha ovoz bormi (yo'q bo'lsa "tinglab yozish" mashqi chiqmaydi)
const hasVoice = () => { try { return !!window.speechSynthesis?.getVoices().some((v) => v.lang?.startsWith("en")); } catch { return false; } };
let actx = null;
function beep(ok) {
  try {
    actx = actx || new (window.AudioContext || window.webkitAudioContext)();
    const o = actx.createOscillator(), g = actx.createGain(), t0 = actx.currentTime;
    o.type = ok ? "sine" : "triangle"; o.frequency.setValueAtTime(ok ? 700 : 220, t0); if (ok) o.frequency.exponentialRampToValueAtTime(1050, t0 + .12);
    g.gain.setValueAtTime(.0001, t0); g.gain.exponentialRampToValueAtTime(.14, t0 + .02); g.gain.exponentialRampToValueAtTime(.0001, t0 + .2);
    o.connect(g).connect(actx.destination); o.start(t0); o.stop(t0 + .22);
  } catch { /* */ }
}

// Tarjima: avval bazadagi tayyor tarjimalar (bitta tez so'rov), faqat yo'qlari uchun edge function
async function fillTranslations(words, lang) {
  if (!lang) return { words, failed: false };
  let ids = [...new Set(words.filter((w) => !w.tr).map((w) => w.id))];
  if (!ids.length) return { words, failed: false };
  const tr = {};
  const { data: rows } = await supabase.rpc("vocab_tr_get", { p_ids: ids.slice(0, 200), p_lang: lang });
  for (const r of rows || []) tr[r.word_id] = { tr: r.tr, ex_tr: r.ex_tr };
  ids = ids.filter((id) => !tr[id]).slice(0, 60);
  let failed = false;
  if (ids.length) {
    const { data, error } = await supabase.functions.invoke("vocab", { body: { action: "gloss", ids, lang, lang_name: langName(lang) } });
    if (error || !data?.tr) failed = true; else Object.assign(tr, data.tr);
  }
  return { words: words.map((w) => (tr[w.id] ? { ...w, tr: tr[w.id].tr, ex_tr: tr[w.id].ex_tr } : w)), failed };
}

export default function Vocabulary() {
  const { t } = useI18n();
  const [tab, setTab] = useState(() => (location.hash === "#translate" ? "tr" : "words"));
  const [session, setSession] = useState(null);
  const sat = useWorkspace() === "sat";
  useEffect(() => { if (!sat) history.replaceState(null, "", tab === "tr" ? "#translate" : location.pathname); }, [tab, sat]);

  // SAT: faqat tarjimon
  if (sat) return (
    <div className="vc">
      <header className="vc-head"><h1>{t("vc.tab.tr")}</h1><p>{t("sat.tr.sub")}</p></header>
      <Translator />
    </div>
  );

  if (session) return <Session {...session} onClose={() => setSession(null)} />;
  return (
    <div className="vc">
      <header className="vc-head">
        <h1>{t("vc.title")}</h1>
        <p>{t("vc.sub")}</p>
      </header>
      <div className="vc-tabs" role="tablist">
        <button role="tab" aria-selected={tab === "words"} className={tab === "words" ? "on" : ""} onClick={() => setTab("words")}>{t("vc.tab.words")}</button>
        <button role="tab" aria-selected={tab === "tr"} className={tab === "tr" ? "on" : ""} onClick={() => setTab("tr")}>{t("vc.tab.tr")}</button>
      </div>
      {tab === "words" ? <WordsHome onStart={setSession} /> : <Translator />}
    </div>
  );
}

/* ---------------- Kunlik so'zlar: bosh sahifa ---------------- */
function WordsHome({ onStart }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const native = useNativeLang();
  const [home, setHome] = useState(null);
  const [err, setErr] = useState(false);
  const [trState, setTrState] = useState("ok"); // ok | loading | failed
  const [picker, setPicker] = useState(false);
  const [lvlOpen, setLvlOpen] = useState(false);
  const [busy, setBusy] = useState(false);

  const load = useCallback(async () => {
    setErr(false);
    const { data, error } = await supabase.rpc("vocab_home", { p_lang: native });
    if (error || !data) { setErr(true); return; }
    setHome(data);
    if (native && data.today.some((w) => !w.tr)) {
      setTrState("loading");
      const r = await fillTranslations(data.today, native);
      setHome((h) => ({ ...h, today: r.words }));
      setTrState(r.failed ? "failed" : "ok");
    } else setTrState("ok");
  }, [native]);
  useEffect(() => { load(); }, [load]);

  async function pickLevel(l) {
    setLvlOpen(false); setHome(null);
    await supabase.rpc("set_vocab_level", { p_level: l });
    load();
  }

  async function start(mode) {
    setBusy(true);
    let words;
    if (mode === "review") {
      const { data } = await supabase.rpc("vocab_review", { p_lang: native, p_limit: 20 });
      words = data || [];
    } else words = home.today;
    const levels = [...new Set(words.map((w) => w.level))];
    const { data: pool } = await supabase.rpc("vocab_pool", { p_levels: levels, p_lang: native, p_n: 40 });
    let all = [...words, ...(pool || [])];
    const r = await fillTranslations(all, native);
    all = r.words;
    const byId = Object.fromEntries(all.map((w) => [w.id, w]));
    setBusy(false);
    onStart({ mode: mode === "again" ? "again" : mode, words: words.map((w) => byId[w.id] || w), pool: all, native,
      onDone: () => { refreshProfile?.(); load(); } });
  }

  if (err) return <div className="vc-card vc-msg"><p>{t("vc.loadFailed")}</p><button className="btn" onClick={load}>{t("vc.retry")}</button></div>;
  if (!home) return <div className="vc-card vc-skel" aria-busy="true" />;

  const lvl = home.level;
  const done = home.today.filter((w) => w.stage > 0).length;
  const total = home.today.length || 10;
  const seen = home.learning + home.mastered;
  const lvlPct = seen + home.level_left > 0 ? seen / (seen + home.level_left) : 0;
  return (
    <div className="vx">
      <header className="vx-hero">
        <span className="vx-mark" aria-hidden="true">{lvl}</span>
        <span className="vx-deck" aria-hidden="true">
          {home.today.slice(0, 3).map((w, i) => <i key={w.id} style={{ "--k": i }}>{i === 2 ? <><b>{w.word}</b><small>{w.tr || w.pos || ""}</small></> : <><u /><u /></>}</i>)}
        </span>
        <div className="vx-hero-txt">
          <div className="vx-chips">
            <button type="button" className="vx-chip" onClick={() => setLvlOpen(true)}><b>{lvl}</b>{home.own_level ? t("vc.level") : t("vc.levelAuto")}</button>
            <button type="button" className="vx-chip" onClick={() => setPicker(true)}>{t("vc.trLang")}: <b>{native ? langInfo(native)?.name : "English"}</b></button>
          </div>
          <h2>{home.learn_done ? t("vc.todayDone") : t("vc.today")}</h2>
          <p>{home.learn_done ? t("vc.todayDoneNote") : t("vx.sub")}</p>
          {home.today.length > 0 && (
            home.learn_done
              ? <button type="button" className="vx-cta" disabled={busy} onClick={() => start("again")}>{t("vc.again")}</button>
              : <button type="button" className="vx-cta" disabled={busy} onClick={() => start("learn")}>
                  <svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M8 5.5v13l11-6.5z" /></svg>{busy ? "…" : t("vc.start")}
                </button>
          )}
        </div>
        <div className="vx-ring" aria-label={`${done}/${total}`}>
          <svg width="112" height="112" viewBox="0 0 112 112" aria-hidden="true">
            <circle cx="56" cy="56" r="46" fill="none" stroke="rgba(255,255,255,.22)" strokeWidth="9" />
            <circle cx="56" cy="56" r="46" fill="none" stroke="#fff" strokeWidth="9" strokeLinecap="round" transform="rotate(-90 56 56)"
              strokeDasharray={`${(done / total) * 289} 289`} className="vx-ring-fg" />
          </svg>
          <span><b>{done}</b><small>/{total}</small><em>{t("vx.learned")}</em></span>
        </div>
      </header>

      <div className="vx-body">
        <section className="vx-words">
          <div className="vx-sec-h">
            <h3>{t("vx.words")}</h3>
            <p>{t("vx.flipHint")}</p>
          </div>
          {trState === "loading" && <p className="vc-note">{t("vc.preparing")}</p>}
          {trState === "failed" && <p className="vc-note warn">{t("vc.trFailed")}</p>}
          <ul className="vx-grid">
            {home.today.map((w, i) => <FlipWord key={w.id} w={w} i={i} />)}
          </ul>
          {home.today.length === 0 && <p className="vc-note">{t("vc.levelEnd")}</p>}
          {home.level_left === 0 && home.today.length > 0 && <p className="vc-note">{t("vc.levelEnd")}</p>}
        </section>

        <aside className="vx-side">
          <section className="vx-card vx-rev">
            <div className="vx-rev-top">
              <b className="vx-rev-n">{home.due}</b>
              <div><h3>{home.due ? t("vc.reviewN", { n: home.due }) : t("vc.reviewNone")}</h3><p>{t("vc.reviewNote")}</p></div>
            </div>
            <ol className="vx-srs" aria-hidden="true">
              {[1, 3, 7, 14, 30].map((d, k) => <li key={d} style={{ "--k": k }}><i /><span>{d}{t("vx.d")}</span></li>)}
            </ol>
            <button type="button" className="vx-btn" disabled={!home.due || busy} onClick={() => start("review")}>{t("vc.review")}</button>
          </section>

          <section className="vx-card vx-prog">
            <div className="vx-prog-h"><h3>{t("vx.levelProg", { level: lvl })}</h3><b>{Math.round(lvlPct * 100)}%</b></div>
            <span className="vx-bar"><i style={{ "--w": `${Math.max(2, lvlPct * 100)}%` }} /></span>
            <dl className="vx-stats">
              <div><dt>{t("vc.learning")}</dt><dd>{home.learning}</dd></div>
              <div><dt>{t("vc.mastered")}</dt><dd>{home.mastered}</dd></div>
              <div><dt>{t("vc.left", { level: lvl })}</dt><dd>{home.level_left}</dd></div>
            </dl>
          </section>
        </aside>
      </div>

      {picker && <NativePicker current={native} onClose={() => setPicker(false)}
        onPick={async (code) => { setPicker(false); await saveNativeLang(code); await refreshProfile?.(); }} />}
      {lvlOpen && (
        <div className="lp-modal-bg" onClick={() => setLvlOpen(false)}>
          <div className="lp-modal vc-lvl-modal" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <h3>{t("vc.pickLevel")}</h3>
            <p>{t("vc.pickLevelNote")}</p>
            <div className="vc-lvl-grid">
              {LEVELS.map((l) => <button key={l} className={l === home.own_level ? "on" : ""} onClick={() => pickLevel(l)}>{l}</button>)}
              <button className={`wide ${!home.own_level ? "on" : ""}`} onClick={() => pickLevel(null)}>{t("vc.auto")}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

// Aylanuvchi so'z kartochkasi: old tomonda so'z, orqada tarjima va misol
function FlipWord({ w, i }) {
  const { t } = useI18n();
  const [flip, setFlip] = useState(false);
  return (
    <li className={`vx-fw${flip ? " flip" : ""}${w.stage > 0 ? " done" : ""}`} style={{ "--i": i }}>
      <button type="button" className="vx-fw-in" onClick={() => setFlip((f) => !f)} aria-pressed={flip} aria-label={`${w.word}: ${w.tr || w.def || ""}`}>
        <span className="vx-face front">
          <span className="vx-fw-top">{w.pos ? <PosLabel pos={w.pos} /> : <span />}{w.stage > 0 && <span className="vx-ok" title={t("vx.learned")}>✓</span>}</span>
          <b className="vx-fw-word" style={{ "--fs": w.word.length > 12 ? .72 : w.word.length > 9 ? .84 : 1 }}>{w.word}</b>
          <span className="vx-fw-hint">{t("vx.tap")}</span>
        </span>
        <span className="vx-face back">
          <b className="vx-fw-tr">{w.tr || w.def}</b>
          {w.example && <span className="vx-fw-ex"><Example text={w.example} form={w.form || w.word} /></span>}
        </span>
      </button>
      <button type="button" className="vx-say" onClick={() => speak(w.word)} aria-label={`${t("vc.listen")}: ${w.word}`}>
        <svg viewBox="0 0 24 24" width="15" height="15"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg>
      </button>
    </li>
  );
}

/* ---------------- Mashg'ulot (o'rganish / takrorlash) ---------------- */
const meaningOf = (w) => w.tr || w.def;

function buildQueue(mode, words, pool) {
  const q = [];
  const others = (w, key) => {
    const seen = new Set([norm(key(w)), norm(w.word)]);
    const out = [];
    for (const o of shuffle(pool)) {
      if (o.id === w.id) continue;
      const k = norm(key(o));
      if (!k || seen.has(k) || seen.has(norm(o.word))) continue;
      seen.add(k); seen.add(norm(o.word)); out.push(o);
      if (out.length === 3) break;
    }
    return out;
  };
  const mcq = (type, w) => {
    const key = type === "meaning" ? meaningOf : (x) => x.word;
    const opts = shuffle([w, ...others(w, key)]);
    return { type, w, opts: opts.map((o) => ({ id: o.id, text: key(o) })) };
  };
  const gap = (w) => {
    // misol gapda so'z bo'sh joy bilan; variantlar — boshqa so'zlar
    const opts = shuffle([w, ...others(w, (x) => x.word)]);
    return { type: "gap", w, opts: opts.map((o) => ({ id: o.id, text: o.word })) };
  };
  if (mode === "review") {
    for (const w of shuffle(words)) {
      const r = Math.random();
      q.push(r < 0.34 ? mcq("reverse", w) : r < 0.67 ? gap(w) : { type: "spell", w });
    }
    return q;
  }
  const ws = shuffle(words);
  ws.forEach((w) => q.push(mcq("meaning", w)));
  for (let i = 0; i < ws.length; i += 5) {
    const chunk = ws.slice(i, i + 5);
    if (chunk.length >= 3) q.push({ type: "match", ws: chunk });
  }
  shuffle(ws).forEach((w) => q.push(mcq("reverse", w)));
  shuffle(ws).forEach((w, i) => q.push(i % 2 ? { type: "spell", w, listen: i % 4 === 1 && hasVoice() } : gap(w)));
  return q;
}

function Session({ mode, words, pool, onDone, onClose }) {
  const { t } = useI18n();
  const [phase, setPhase] = useState(mode === "learn" ? "cards" : "quiz");
  const [known, setKnown] = useState(() => new Set());
  const [queue, setQueue] = useState(() => (mode === "learn" ? [] : buildQueue(mode, words, pool)));
  const [pos, setPos] = useState(0);
  const [missed, setMissed] = useState(() => new Set());
  const [firstTry, setFirstTry] = useState(0);
  const [result, setResult] = useState(null);
  const [saveErr, setSaveErr] = useState(false);
  const [confirmQuit, setConfirmQuit] = useState(false);
  const total = useRef(0);

  const practiceWords = useMemo(() => words.filter((w) => !known.has(w.id)), [words, known]);

  function startQuiz() {
    if (!practiceWords.length) { finish(); return; }
    const q = buildQueue("learn", practiceWords, pool);
    total.current = q.length; setQueue(q); setPos(0); setPhase("quiz");
  }
  useEffect(() => { if (phase === "quiz" && !total.current) total.current = queue.length; }, [phase, queue.length]);

  function answered(item, ok) {
    let q = queue, miss = missed;
    if (!ok) {
      const ids = item.type === "match" ? item.ws.map((w) => w.id) : [item.w.id];
      miss = new Set([...missed, ...ids]); setMissed(miss);
      q = [...queue, item]; setQueue(q); // xato bo'lsa, oxirida yana chiqadi
      total.current += 1;
    }
    if (pos + 1 >= q.length) finish(miss);
    else setPos(pos + 1);
  }

  async function finish(miss = missed) {
    setPhase("saving"); setSaveErr(false);
    if (mode === "again") { setResult({ xp: 0, gems: 0 }); setPhase("done"); return; }
    const res = mode === "learn"
      ? words.map((w) => ({ id: w.id, ok: !miss.has(w.id), known: known.has(w.id) }))
      : words.map((w) => ({ id: w.id, ok: !miss.has(w.id) }));
    setFirstTry(res.filter((r) => r.ok && !r.known).length);
    const { data, error } = await supabase.rpc("vocab_finish", { p_mode: mode, p_results: res });
    if (error) { setSaveErr(true); return; }
    setResult(data || { xp: 0, gems: 0 }); setPhase("done");
  }

  const close = () => { onDone?.(); onClose(); };
  const progress = phase === "cards" ? 0 : phase === "quiz" ? Math.min(1, pos / Math.max(1, total.current || queue.length)) : 1;

  return (
    <div className="vs">
      <div className="vs-bar">
        <button className="vs-x" onClick={() => (phase === "done" ? close() : setConfirmQuit(true))} aria-label={t("vc.quit")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" /></svg></button>
        <div className="vs-prog" role="progressbar" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(progress * 100)}>
          <span style={{ width: `${progress * 100}%` }} />
        </div>
      </div>

      {phase === "cards" && <Cards words={words} known={known} setKnown={setKnown} onDone={startQuiz} />}
      {phase === "quiz" && queue[pos] && <Exercise key={pos} item={queue[pos]} onAnswer={(ok) => answered(queue[pos], ok)} />}
      {phase === "saving" && (
        <div className="vs-center">
          {saveErr ? <><p>{t("vc.saveFailed")}</p><button className="btn primary" onClick={() => finish()}>{t("vc.retry")}</button></> : <p>{t("vc.saving")}</p>}
        </div>
      )}
      {phase === "done" && (
        <div className="vs-center vs-done">
          <div className="vs-burst" aria-hidden="true">★</div>
          <h2>{t("vc.doneTitle")}</h2>
          {mode === "review"
            ? <p>{t("vc.doneReview", { n: words.length, ok: firstTry })}</p>
            : <p>{t("vc.doneLearn", { n: practiceWords.length })}</p>}
          {mode === "learn" && known.size > 0 && <p className="vc-note">{t("vc.doneKnown", { n: known.size })}</p>}
          {(result?.xp > 0 || result?.gems > 0) && (
            <div className="vs-reward">
              {result.xp > 0 && <span className="pill xp">+{result.xp} XP</span>}
              {result.gems > 0 && <span className="pill gem">+{result.gems} <Gem size={14} /></span>}
            </div>
          )}
          <button className="btn big primary" onClick={close}>{t("vc.back")}</button>
        </div>
      )}

      {confirmQuit && (
        <div className="lp-modal-bg" onClick={() => setConfirmQuit(false)}>
          <div className="lp-modal vs-quit" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <h3>{t("vc.quitTitle")}</h3><p>{t("vc.quitText")}</p>
            <div className="vs-quit-btns">
              <button className="btn primary" onClick={() => setConfirmQuit(false)}>{t("vc.keep")}</button>
              <button className="btn outline" onClick={onClose}>{t("vc.quit")}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function PosLabel({ pos }) {
  const { t } = useI18n();
  const k = `vc.pos.${pos}`; const s = t(k);
  return <span className="vc-pos">{s === k ? pos : s}</span>;
}
// Misol gapda so'zni ajratib ko'rsatadi
function Example({ text, form, hide }) {
  const i = text.toLowerCase().indexOf((form || "").toLowerCase());
  if (!form || i < 0) return <>{text}</>;
  return <>{text.slice(0, i)}{hide ? <span className="vc-gap">{"_".repeat(Math.max(4, Math.min(10, form.length)))}</span> : <mark>{text.slice(i, i + form.length)}</mark>}{text.slice(i + form.length)}</>;
}

function Cards({ words, known, setKnown, onDone }) {
  const { t } = useI18n();
  const [i, setI] = useState(0);
  const w = words[i];
  useEffect(() => { if (w) speak(w.word); }, [w]);
  const next = () => (i + 1 < words.length ? setI(i + 1) : onDone());
  const toggleKnown = () => {
    setKnown((k) => { const n = new Set(k); n.add(w.id); return n; });
    next();
  };
  return (
    <div className="vs-cards">
      <p className="vs-count">{t("vc.cardOf", { i: i + 1, n: words.length })}</p>
      <article className="vs-card" key={w.id}>
        <div className="vs-card-top">
          <h2 lang="en">{w.word}</h2>
          <button className="vs-speak" onClick={() => speak(w.word)} aria-label={t("vc.listen")}>
            <svg viewBox="0 0 24 24" width="22" height="22"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg>
          </button>
        </div>
        <PosLabel pos={w.pos} />
        {w.tr && <p className="vs-tr">{w.tr}</p>}
        <p className="vs-def" lang="en">{w.def}</p>
        <blockquote className="vs-ex">
          <p lang="en"><Example text={w.example} form={w.form} /></p>
          {w.ex_tr && <p className="vs-ex-tr">{w.ex_tr}</p>}
          <button className="vs-ex-say" onClick={() => speak(w.example)} aria-label={t("vc.listen")}>▶</button>
        </blockquote>
      </article>
      <div className="vs-card-btns">
        <button className="btn outline" onClick={toggleKnown} disabled={known.has(w.id)}>{t("vc.knowIt")}</button>
        <button className="btn primary" onClick={next}>{i + 1 < words.length ? t("vc.next") : t("vc.toPractice")}</button>
      </div>
      {i > 0 && <button className="vs-back" onClick={() => setI(i - 1)}>← {t("vc.prev")}</button>}
    </div>
  );
}

function Exercise({ item, onAnswer }) {
  if (item.type === "match") return <Match ws={item.ws} onAnswer={onAnswer} />;
  if (item.type === "spell") return <Spell w={item.w} listen={item.listen} onAnswer={onAnswer} />;
  return <Choice item={item} onAnswer={onAnswer} />;
}

function Feedback({ ok, answer, onNext }) {
  const { t } = useI18n();
  const ref = useRef(null);
  useEffect(() => { ref.current?.focus(); }, []);
  return (
    <div className={`vs-fb ${ok ? "ok" : "bad"}`} role="status">
      <div>
        <b>{ok ? t("vc.correct") : t("vc.wrong")}</b>
        {!ok && <span>{answer}</span>}
      </div>
      <button ref={ref} className={`btn ${ok ? "primary" : "danger"}`} onClick={onNext}>{t("vc.continue")}</button>
    </div>
  );
}

function Choice({ item, onAnswer }) {
  const { t } = useI18n();
  const { type, w, opts } = item;
  const [pick, setPick] = useState(null);
  const ok = pick === w.id;
  useEffect(() => { if (type === "meaning") speak(w.word); }, [type, w.word]);
  function choose(id) {
    if (pick != null) return;
    setPick(id); beep(id === w.id);
    if (type !== "meaning") speak(w.word);
  }
  useEffect(() => {
    const h = (e) => { const n = Number(e.key); if (n >= 1 && n <= opts.length) choose(opts[n - 1].id); };
    window.addEventListener("keydown", h); return () => window.removeEventListener("keydown", h);
  });
  const title = { meaning: t("vc.q.meaning"), reverse: t("vc.q.reverse"), gap: t("vc.q.gap") }[type];
  return (
    <div className="vs-ex-wrap">
      <h3 className="vs-q">{title}</h3>
      <div className="vs-prompt">
        {type === "meaning" && <div className="vs-row"><p className="vs-big" lang="en">{w.word}</p><button className="vs-speak sm" onClick={() => speak(w.word)} aria-label={t("vc.listen")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></button></div>}
        {type === "reverse" && <><p className="vs-big">{meaningOf(w)}</p>{w.tr && <p className="vs-def" lang="en">{w.def}</p>}</>}
        {type === "gap" && <><p className="vs-sent" lang="en"><Example text={w.example} form={w.form} hide={pick == null} /></p>{w.ex_tr && <p className="vs-ex-tr">{w.ex_tr}</p>}</>}
      </div>
      <div className="vs-opts">
        {opts.map((o, i) => {
          const cls = pick == null ? "" : o.id === w.id ? "right" : o.id === pick ? "wrong" : "dim";
          return (
            <button key={o.id} className={`vs-opt ${cls}`} onClick={() => choose(o.id)} disabled={pick != null} lang={type === "meaning" ? undefined : "en"}>
              <kbd>{i + 1}</kbd><span>{o.text}</span>
            </button>
          );
        })}
      </div>
      {pick != null && <Feedback ok={ok} answer={type === "meaning" ? meaningOf(w) : w.word} onNext={() => onAnswer(ok)} />}
    </div>
  );
}

function Spell({ w, listen, onAnswer }) {
  const { t } = useI18n();
  const [val, setVal] = useState("");
  const [done, setDone] = useState(null);
  const [hint, setHint] = useState(0);
  const inp = useRef(null);
  useEffect(() => { inp.current?.focus(); if (listen) setTimeout(() => speak(w.word), 250); }, [listen, w.word]);
  function check(e) {
    e?.preventDefault();
    if (done != null || !val.trim()) return;
    const ok = norm(val) === norm(w.word);
    setDone(ok); beep(ok); speak(w.word);
  }
  return (
    <form className="vs-ex-wrap" onSubmit={check}>
      <h3 className="vs-q">{listen ? t("vc.q.listen") : t("vc.q.spell")}</h3>
      <div className="vs-prompt">
        {listen
          ? <button type="button" className="vs-speak lg" onClick={() => speak(w.word)} aria-label={t("vc.listen")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></button>
          : <><p className="vs-big">{meaningOf(w)}</p>{w.tr && <p className="vs-def" lang="en">{w.def}</p>}</>}
        <p className="vs-letters">{t("vc.letters", { n: w.word.length })}{hint > 0 && <> · <b lang="en">{w.word.slice(0, hint)}…</b></>}</p>
      </div>
      <input ref={inp} className={`vs-input ${done == null ? "" : done ? "right" : "wrong"}`} value={val} onChange={(e) => setVal(e.target.value)}
        placeholder={t("vc.typeHere")} aria-label={t("vc.typeHere")} autoComplete="off" autoCapitalize="off" spellCheck={false} lang="en" readOnly={done != null} />
      {done == null && (
        <div className="vs-spell-btns">
          <button type="button" className="btn outline" disabled={hint >= Math.min(3, w.word.length - 1)} onClick={() => setHint((h) => h + 1)}>{t("vc.hint")}</button>
          <button type="submit" className="btn primary" disabled={!val.trim()}>{t("vc.check")}</button>
        </div>
      )}
      {done != null && <Feedback ok={done && hint === 0} answer={w.word} onNext={() => onAnswer(done && hint === 0)} />}
    </form>
  );
}

function Match({ ws, onAnswer }) {
  const { t } = useI18n();
  const left = useMemo(() => shuffle(ws), [ws]);
  const right = useMemo(() => shuffle(ws), [ws]);
  const [sel, setSel] = useState(null); // {side, id}
  const [paired, setPaired] = useState(() => new Set());
  const [bad, setBad] = useState(null);
  const [mistakes, setMistakes] = useState(0);
  function tap(side, id) {
    if (paired.has(id)) return;
    if (side === "l") speak(ws.find((w) => w.id === id)?.word);
    if (!sel || sel.side === side) { setSel({ side, id }); return; }
    if (sel.id === id) {
      beep(true);
      const n = new Set(paired); n.add(id); setPaired(n); setSel(null);
      if (n.size === ws.length) setTimeout(() => onAnswer(mistakes === 0), 450);
    } else {
      beep(false); setMistakes((m) => m + 1);
      setBad([sel.id, id]); setSel(null); setTimeout(() => setBad(null), 450);
    }
  }
  const cls = (side, id) => [paired.has(id) ? "paired" : "", sel?.side === side && sel.id === id ? "sel" : "",
    bad && ((side === "l" && bad.includes(id)) || (side === "r" && bad.includes(id))) ? "bad" : ""].join(" ");
  return (
    <div className="vs-ex-wrap">
      <h3 className="vs-q">{t("vc.q.match")}</h3>
      <div className="vs-match">
        <div>{left.map((w) => <button key={w.id} lang="en" className={`vs-m ${cls("l", w.id)}`} disabled={paired.has(w.id)} onClick={() => tap("l", w.id)}>{w.word}</button>)}</div>
        <div>{right.map((w) => <button key={w.id} className={`vs-m ${cls("r", w.id)}`} disabled={paired.has(w.id)} onClick={() => tap("r", w.id)}>{meaningOf(w)}</button>)}</div>
      </div>
    </div>
  );
}

/* ---------------- Tarjimon ---------------- */
const TR_LANGS = LANGUAGES;
function loadHist() { try { return JSON.parse(localStorage.getItem("mocklify.tr.hist")) || []; } catch { return []; } }

function Translator() {
  const { t } = useI18n();
  const native = useNativeLang();
  const [from, setFrom] = useState("auto");
  const [to, setTo] = useState(native || "uz");
  const [text, setText] = useState("");
  const [res, setRes] = useState(null);
  const [state, setState] = useState("idle"); // idle | busy | limit | failed
  const [copied, setCopied] = useState(false);
  const [hist, setHist] = useState(loadHist);
  const lastFrom = useRef("en");

  async function go(e) {
    e?.preventDefault();
    const q = text.trim(); if (!q || state === "busy") return;
    setState("busy"); setRes(null);
    const body = { action: "translate", text: q, from, from_name: from === "auto" ? undefined : langName(from), to, to_name: langName(to) };
    const { data, error } = await supabase.functions.invoke("vocab", { body });
    if (error || !data || data.error) {
      let code = data?.error;
      try { code = code || (await error?.context?.json?.())?.error; } catch { /* */ }
      setState(code === "daily_limit" ? "limit" : "failed"); return;
    }
    setRes({ ...data, src: q, to }); setState("idle");
    if (data.detected) lastFrom.current = data.detected;
    const h = [{ src: q, dst: data.translation, from, to }, ...hist.filter((x) => x.src !== q)].slice(0, 12);
    setHist(h); try { localStorage.setItem("mocklify.tr.hist", JSON.stringify(h)); } catch { /* */ }
  }
  function swap() {
    const f = from === "auto" ? (res?.detected && langInfo(res.detected) ? res.detected : lastFrom.current) : from;
    setFrom(to); setTo(f);
    if (res?.translation) { setText(res.translation); setRes(null); }
  }
  async function copy() {
    try { await navigator.clipboard.writeText(res.translation); setCopied(true); setTimeout(() => setCopied(false), 1500); } catch { /* */ }
  }
  const speakLang = (code) => (code?.startsWith("en") ? "en-GB" : code);

  return (
    <div className="tr">
      <form className="vc-card tr-box" onSubmit={go}>
        <div className="tr-langs">
          <label className="tr-sel">
            <span>{t("tr.from")}</span>
            <select value={from} onChange={(e) => setFrom(e.target.value)}>
              <option value="auto">{t("tr.auto")}</option>
              {TR_LANGS.map((l) => <option key={l.code} value={l.code}>{l.name}</option>)}
            </select>
          </label>
          <button type="button" className="tr-swap" onClick={swap} aria-label={t("tr.swap")} title={t("tr.swap")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M7 7h12l-3-3M17 17H5l3 3" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></button>
          <label className="tr-sel">
            <span>{t("tr.to")}</span>
            <select value={to} onChange={(e) => setTo(e.target.value)}>
              {TR_LANGS.map((l) => <option key={l.code} value={l.code}>{l.name}</option>)}
            </select>
          </label>
        </div>
        <div className="tr-panes">
          <div className="tr-in">
            <textarea value={text} maxLength={1000} onChange={(e) => setText(e.target.value)} placeholder={t("tr.placeholder")} aria-label={t("tr.placeholder")}
              onKeyDown={(e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) go(e); }} />
            <div className="tr-in-foot">
              <span>{t("tr.chars", { n: text.length })}</span>
              {text && <button type="button" className="tr-clear" onClick={() => { setText(""); setRes(null); }} aria-label={t("tr.clear")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" /></svg></button>}
            </div>
          </div>
          <div className={`tr-out ${state === "busy" ? "busy" : ""}`} aria-live="polite">
            {state === "busy" && <p className="tr-wait">{t("tr.going")}</p>}
            {state === "limit" && <p className="tr-err">{t("tr.limit")}</p>}
            {state === "failed" && <p className="tr-err">{t("tr.failed")}</p>}
            {state === "idle" && !res && <p className="tr-hint">{t("tr.note")}</p>}
            {res && (
              <>
                {from === "auto" && res.detected && <p className="tr-det">{t("tr.detected", { lang: langInfo(res.detected)?.name || res.detected })}</p>}
                <p className="tr-main" lang={res.to}>{res.translation}</p>
                <div className="tr-act">
                  <button type="button" onClick={() => speak(res.translation, speakLang(res.to))}><svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg> {t("vc.listen")}</button>
                  <button type="button" onClick={copy}>{copied ? t("tr.copied") : t("tr.copy")}</button>
                </div>
              </>
            )}
          </div>
        </div>
        <button type="submit" className="btn big primary" disabled={!text.trim() || state === "busy"}>{state === "busy" ? t("tr.going") : t("tr.go")}</button>
      </form>

      {res?.kind === "word" && (res.alternatives.length > 0 || res.examples.length > 0 || res.definition) && (
        <section className="vc-card tr-dict">
          <div className="tr-dict-head">
            <h3 lang={res.detected}>{res.src}</h3>
            {res.ipa && <span className="tr-ipa">{res.ipa}</span>}
            {res.pos && <PosLabel pos={res.pos.toLowerCase()} />}
            {res.detected === "en" && <button className="vs-speak sm" onClick={() => speak(res.src)} aria-label={t("vc.listen")}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg></button>}
          </div>
          {res.definition && <><h4>{t("tr.definition")}</h4><p lang="en">{res.definition}</p></>}
          {res.alternatives.length > 0 && <><h4>{t("tr.alts")}</h4><ul className="tr-alts">{res.alternatives.map((a) => <li key={a}>{a}</li>)}</ul></>}
          {res.examples.length > 0 && (
            <><h4>{t("tr.examples")}</h4>
              <ul className="tr-exs">{res.examples.map((x, i) => <li key={i}><p lang={res.detected}>{x.src}</p><p className="vs-ex-tr">{x.dst}</p></li>)}</ul></>
          )}
        </section>
      )}

      {hist.length > 0 && (
        <section className="tr-hist">
          <div className="tr-hist-head"><h3>{t("tr.history")}</h3><button onClick={() => { setHist([]); localStorage.removeItem("mocklify.tr.hist"); }}>{t("tr.clear")}</button></div>
          <ul>
            {hist.map((h) => (
              <li key={h.src}><button onClick={() => { setText(h.src); setFrom(h.from); setTo(h.to); setRes(null); }}>
                <span>{h.src}</span><small>{h.dst}</small>
              </button></li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
