import { useEffect, useMemo, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { Icons } from "../components/Icons";

const shuffle = (arr) => [...arr].sort(() => Math.random() - 0.5);
const speak = (text) => {
  if (!("speechSynthesis" in window)) return;
  const u = new SpeechSynthesisUtterance(text);
  u.lang = "en-US";
  u.rate = 0.9;
  speechSynthesis.cancel();
  speechSynthesis.speak(u);
};

export default function Lesson() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { refreshProfile } = useAuth();
  const [lesson, setLesson] = useState(null);
  const [items, setItems] = useState(null);
  const [idx, setIdx] = useState(0);
  const [response, setResponse] = useState(null);
  const [result, setResult] = useState(null);   // check_answer natijasi
  const [correct, setCorrect] = useState(0);
  const [checking, setChecking] = useState(false);
  const [summary, setSummary] = useState(null);

  useEffect(() => {
    (async () => {
      const [{ data: ls }, { data: ex }] = await Promise.all([
        supabase.from("lessons").select("id, title").eq("id", id).single(),
        supabase.from("exercises").select("id, type, prompt, content, audio_url, image_url")
          .eq("lesson_id", id).eq("status", "approved").order("sort_order"),
      ]);
      setLesson(ls);
      // gapirish va essay hozircha Daily English'da yo'q
      setItems((ex || []).filter((e) => !["speak", "essay"].includes(e.type)));
    })();
  }, [id]);

  const item = items?.[idx];

  async function check() {
    setChecking(true);
    const payload = item.type === "word_order" ? response.map((t) => t.w) : response;
    const { data, error } = await supabase.rpc("check_answer", { p_exercise_id: item.id, p_response: payload });
    setChecking(false);
    if (error) return setResult({ correct: false, explanation: error.message });
    if (data.correct) setCorrect((c) => c + 1);
    setResult(data);
  }

  async function next() {
    if (idx + 1 < items.length) {
      setIdx(idx + 1);
      setResponse(null);
      setResult(null);
      return;
    }
    const { data } = await supabase.rpc("complete_lesson", {
      p_lesson_id: id, p_correct: correct, p_total: items.length,
    });
    await refreshProfile();
    setSummary(data);
  }

  if (!items) return <div className="lesson-page"><div className="loader" /></div>;

  if (!items.length) {
    return (
      <div className="lesson-page center-col">
        <p>Bu darsda hali mashqlar yo'q.</p>
        <button className="btn primary" onClick={() => navigate("/daily")}>Orqaga</button>
      </div>
    );
  }

  if (summary) {
    return (
      <div className="lesson-page center-col summary">
        <div className="big-emoji">{summary.score >= 0.6 ? "🎉" : "💪"}</div>
        <h1>{summary.score >= 0.6 ? "Dars tugadi!" : "Yana bir urinib ko'ring"}</h1>
        <div className="summary-cards">
          <div className="s-card xp"><small>XP</small><b>+{summary.xp_gained}</b></div>
          <div className="s-card acc"><small>Aniqlik</small><b>{Math.round(summary.score * 100)}%</b></div>
          <div className="s-card fl"><small>Streak</small><b>🔥 {summary.streak}</b></div>
        </div>
        <button className="btn primary big" onClick={() => navigate("/daily")}>Davom etish</button>
      </div>
    );
  }

  const progress = ((idx + (result ? 1 : 0)) / items.length) * 100;

  return (
    <div className="lesson-page">
      <div className="lesson-top">
        <button className="icon-btn" onClick={() => navigate("/daily")} aria-label="Chiqish"><Icons.close /></button>
        <div className="bar"><div style={{ width: `${progress}%` }} /></div>
      </div>

      <div className="lesson-body">
        <small className="muted">{lesson?.title}</small>
        <h2 className="prompt">{item.prompt}</h2>
        <Exercise key={item.id} item={item} value={response} onChange={setResponse} locked={!!result} />
      </div>

      <div className={`lesson-foot ${result ? (result.correct ? "ok" : "bad") : ""}`}>
        <div className="foot-inner">
          {result && (
            <div className="feedback">
              <b>{result.correct ? "Barakalla! 👏" : "To'g'ri javob:"}</b>
              {!result.correct && <span>{formatAnswer(result.correct_answer)}</span>}
              {result.explanation && <small>{result.explanation}</small>}
            </div>
          )}
          {result
            ? <button className={`btn big ${result.correct ? "primary" : "danger"}`} onClick={next}>Davom etish</button>
            : <button className="btn primary big" disabled={!isAnswered(item, response) || checking} onClick={check}>
                {checking ? "..." : "Tekshirish"}
              </button>}
        </div>
      </div>
    </div>
  );
}

function formatAnswer(v) {
  if (Array.isArray(v)) return v.map((x) => (Array.isArray(x) ? x.join(" — ") : x)).join(Array.isArray(v[0]) ? ", " : " ");
  return String(v ?? "");
}

function isAnswered(item, v) {
  if (v === null || v === undefined || v === "") return false;
  if (item.type === "matching") return v.length === item.content.left.length;
  if (Array.isArray(v)) return v.length > 0;
  return true;
}

// ───────────── Mashq turlari ─────────────
function Exercise({ item, value, onChange, locked }) {
  const c = item.content;
  switch (item.type) {
    case "multiple_choice":
      return (
        <div className="choices">
          {c.options.map((o, i) => (
            <button key={o} disabled={locked} className={`choice ${value === o ? "picked" : ""}`} onClick={() => onChange(o)}>
              <span className="key">{i + 1}</span> {o}
            </button>
          ))}
        </div>
      );
    case "word_order":
      return <WordOrder words={c.words} value={value || []} onChange={onChange} locked={locked} />;
    case "matching":
      return <Matching left={c.left} right={c.right} value={value || []} onChange={onChange} locked={locked} />;
    case "listen_write":
      return (
        <div className="stack">
          <button className="btn listen" onClick={() => (item.audio_url ? new Audio(item.audio_url).play() : speak(c.say))}>
            <Icons.speaker /> Tinglash
          </button>
          <input className="answer-input" disabled={locked} value={value || ""} onChange={(e) => onChange(e.target.value)}
                 placeholder="Eshitganingizni yozing" autoFocus />
        </div>
      );
    case "numeric":
      return <input className="answer-input" type="number" disabled={locked} value={value ?? ""}
                    onChange={(e) => onChange(e.target.value === "" ? null : Number(e.target.value))} autoFocus />;
    case "fill_blank":
    default:
      return (
        <div className="stack">
          {c.text && <p className="sentence">{c.text}</p>}
          <input className="answer-input" disabled={locked} value={value || ""} onChange={(e) => onChange(e.target.value)}
                 placeholder="Javobni yozing" autoFocus />
        </div>
      );
  }
}

function WordOrder({ words, value, onChange, locked }) {
  const bank = useMemo(() => shuffle(words.map((w, i) => ({ w, i }))), [words]);
  const used = new Set(value.map((v) => v.i));
  // check_answer'ga faqat so'zlar yuboriladi, shuning uchun value — {w,i} ro'yxati, tashqariga so'zlar
  const pick = (t) => !locked && onChange([...value, t]);
  const drop = (t) => !locked && onChange(value.filter((v) => v.i !== t.i));
  return (
    <div className="stack">
      <div className="answer-line">
        {value.map((t) => <button key={t.i} className="chip" onClick={() => drop(t)}>{t.w}</button>)}
      </div>
      <div className="bank">
        {bank.map((t) => (
          <button key={t.i} className={`chip ${used.has(t.i) ? "ghost" : ""}`} disabled={used.has(t.i) || locked} onClick={() => pick(t)}>
            {t.w}
          </button>
        ))}
      </div>
    </div>
  );
}

function Matching({ left, right, value, onChange, locked }) {
  const rightShuffled = useMemo(() => shuffle(right), [right]);
  const [sel, setSel] = useState(null);
  const pairs = Object.fromEntries(value.map(([l, r]) => [l, r]));
  const usedRight = new Set(Object.values(pairs));

  function pickRight(r) {
    if (locked || !sel || usedRight.has(r)) return;
    const next = { ...pairs, [sel]: r };
    // javob tartibi chap ustun tartibida bo'lishi kerak
    onChange(left.filter((l) => next[l]).map((l) => [l, next[l]]));
    setSel(null);
  }
  function unpair(l) {
    if (locked) return;
    onChange(value.filter(([x]) => x !== l));
  }

  return (
    <div className="matching">
      <div className="col">
        {left.map((l) => (
          <button key={l} className={`chip wide ${sel === l ? "picked" : ""} ${pairs[l] ? "paired" : ""}`}
                  onClick={() => (pairs[l] ? unpair(l) : setSel(l))} disabled={locked}>
            {l}{pairs[l] && <small> → {pairs[l]}</small>}
          </button>
        ))}
      </div>
      <div className="col">
        {rightShuffled.map((r) => (
          <button key={r} className={`chip wide ${usedRight.has(r) ? "ghost" : ""}`} onClick={() => pickRight(r)}
                  disabled={locked || usedRight.has(r)}>
            {r}
          </button>
        ))}
      </div>
    </div>
  );
}
