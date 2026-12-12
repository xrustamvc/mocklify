import { useEffect, useMemo, useRef, useState } from "react";
import { useI18n } from "../lib/i18n";

// Instagram uslubidagi "stories": qisqa IELTS maslahatlari. Ko'rilgani kulrang halqa bilan ko'rinadi.
const TIPS = [
  "Read the questions before you read the passage. You'll know exactly what to look for.",
  "In Listening, the answer often comes after a correction: 'Sorry, I mean Thursday'.",
  "In Writing Task 2, give your opinion in the introduction and repeat it in the conclusion.",
  "In Speaking, extend every answer: give a reason and a short example.",
  "Spelling counts in Reading and Listening. Check plurals and capital letters.",
  "Don't memorise Speaking answers. Examiners notice, and it lowers your score.",
  "In Task 1, never give your opinion. Describe only what the chart shows.",
];
const WORDS = [
  ["sustainable", "able to continue for a long time without harming the environment", "Cycling is a sustainable way to get to work."],
  ["drawback", "a disadvantage or problem", "The main drawback of living in a city is the noise."],
  ["significant", "large or important enough to notice", "There was a significant rise in prices in 2020."],
  ["widespread", "happening in many places or among many people", "Smartphone use is now widespread among children."],
  ["accessible", "easy to reach, use or understand", "Public libraries make books accessible to everyone."],
  ["fluctuate", "to rise and fall again and again", "Sales fluctuated throughout the year."],
  ["inevitable", "certain to happen", "Some changes in technology are inevitable."],
];

const G = { fill: "none", stroke: "currentColor", strokeWidth: 1.9, strokeLinecap: "round", strokeLinejoin: "round", viewBox: "0 0 24 24" };
const GLYPH = {
  tip: <svg {...G}><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z" /></svg>,
  word: <span>Aa</span>,
  reading: <svg {...G}><path d="M3 5.5C5 4.5 8.5 4.3 12 6.5c3.5-2.2 7-2 9-1V19c-2-1-5.5-.8-9 1.4C8.5 18.2 5 18 3 19z" /><path d="M12 6.5v13.9" /></svg>,
  listening: <svg {...G}><path d="M4 15v-3a8 8 0 0 1 16 0v3" /><rect x="3" y="14" width="4.5" height="6" rx="1.6" /><rect x="16.5" y="14" width="4.5" height="6" rx="1.6" /></svg>,
  writing: <svg {...G}><path d="M15.5 4.5l4 4L9 19l-5 1 1-5z" /><path d="M13.5 6.5l4 4" /></svg>,
  speaking: <svg {...G}><rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21" /></svg>,
};

const dayIndex = (n) => Math.floor(Date.now() / 86400000) % n;

function buildStories(t) {
  const tip = TIPS[dayIndex(TIPS.length)];
  const [w, def, ex] = WORDS[dayIndex(WORDS.length)];
  return [
    { id: "tip", label: t("sto.tip"), color: "#2F5BEA", slides: [{ kicker: t("sto.tip"), text: tip }] },
    { id: "word", label: t("sto.word"), color: "#0E9384", slides: [
      { kicker: t("sto.word"), big: w, text: def },
      { kicker: t("sto.example"), text: `"${ex}"` },
    ] },
    { id: "reading", label: "Reading", color: "#12A150", slides: [
      { kicker: "Reading", text: "Skim the passage in two minutes first. Read the first line of each paragraph to find the main ideas." },
      { kicker: "True / False / Not Given", text: "'Not Given' means the passage doesn't say. Don't use your own knowledge to decide." },
      { kicker: "Reading", text: "Answers usually appear in the same order as the questions. If you're stuck, move on." },
    ] },
    { id: "listening", label: "Listening", color: "#2F5BEA", slides: [
      { kicker: "Listening", text: "Before the audio starts, guess what kind of word is missing: a number, a name or a place." },
      { kicker: "Listening", text: "Speakers often change their mind. Wait for the final answer before you write." },
      { kicker: "Listening", text: "Names are usually spelled out letter by letter. Write each letter as you hear it." },
    ] },
    { id: "writing", label: "Writing", color: "#7C4DDB", slides: [
      { kicker: "Task 1", text: "Start with a clear overview of the main trends. It's the most important paragraph for your band." },
      { kicker: "Task 2", text: "Plan for five minutes: your position, two main ideas and one example for each." },
      { kicker: "Writing", text: "Write at least 150 words for Task 1 and 250 for Task 2. Short answers lose marks." },
    ] },
    { id: "speaking", label: "Speaking", color: "#D97706", slides: [
      { kicker: "Part 1", text: "Answer, reason, example. 'I love cooking, because it relaxes me. Last night I made plov.'" },
      { kicker: "Part 2", text: "Use your minute to write keywords, not sentences. Then talk through each bullet point." },
      { kicker: "Part 3", text: "It's fine to pause and say 'That's an interesting question'. Then explain your view." },
    ] },
  ];
}

const seenKey = () => `mocklify.stories.${new Date().toISOString().slice(0, 10)}`;

export default function Stories() {
  const { t } = useI18n();
  const stories = useMemo(() => buildStories(t), [t]);
  const [seen, setSeen] = useState(() => { try { return JSON.parse(localStorage.getItem(seenKey())) || []; } catch { return []; } });
  const [open, setOpen] = useState(null);

  const markSeen = (id) => setSeen((s) => {
    if (s.includes(id)) return s;
    const next = [...s, id];
    try { localStorage.setItem(seenKey(), JSON.stringify(next)); } catch { /* yopiq */ }
    return next;
  });

  return (
    <>
      <div className="stories" role="list" aria-label={t("sto.label")}>
        {stories.map((s, i) => (
          <button key={s.id} role="listitem" className={`story ${seen.includes(s.id) ? "seen" : ""}`} onClick={() => setOpen(i)}>
            <span className="story-ring" style={{ "--c": s.color }}>
              <span className="story-face" style={{ background: s.color }}>{GLYPH[s.id]}</span>
            </span>
            <span className="story-label">{s.label}</span>
          </button>
        ))}
      </div>
      {open != null && (
        <StoryViewer stories={stories} start={open} onSeen={markSeen} onClose={() => setOpen(null)} />
      )}
    </>
  );
}

function StoryViewer({ stories, start, onSeen, onClose }) {
  const { t } = useI18n();
  const [si, setSi] = useState(start);
  const [sl, setSl] = useState(0);
  const [paused, setPaused] = useState(false);
  const [p, setP] = useState(0);
  const story = stories[si];
  const t0 = useRef(performance.now());
  const elapsed = useRef(0);
  const DUR = 6000;

  const next = () => {
    if (sl < story.slides.length - 1) { setSl(sl + 1); return; }
    onSeen(story.id);
    if (si < stories.length - 1) { setSi(si + 1); setSl(0); } else onClose();
  };
  const prev = () => {
    if (sl > 0) setSl(sl - 1);
    else if (si > 0) { setSi(si - 1); setSl(0); }
  };

  useEffect(() => { t0.current = performance.now(); elapsed.current = 0; setP(0); }, [si, sl]);
  useEffect(() => { onSeen(stories[si].id); }, [si]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    let raf;
    const tick = () => {
      if (!paused) {
        const e = elapsed.current + (performance.now() - t0.current);
        setP(Math.min(1, e / DUR));
        if (e >= DUR) { next(); return; }
      }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  });
  useEffect(() => {
    if (paused) elapsed.current += performance.now() - t0.current; else t0.current = performance.now();
  }, [paused]);
  useEffect(() => {
    const key = (e) => { if (e.key === "Escape") onClose(); if (e.key === "ArrowRight") next(); if (e.key === "ArrowLeft") prev(); };
    window.addEventListener("keydown", key);
    return () => window.removeEventListener("keydown", key);
  });

  const slide = story.slides[sl];
  return (
    <div className="sv-bg" role="dialog" aria-modal="true" aria-label={story.label}>
      <div className="sv" style={{ background: story.color }}
           onPointerDown={() => setPaused(true)} onPointerUp={() => setPaused(false)} onPointerLeave={() => setPaused(false)}>
        <div className="sv-bars">
          {story.slides.map((_, i) => <span key={i}><i style={{ width: `${i < sl ? 100 : i === sl ? p * 100 : 0}%` }} /></span>)}
        </div>
        <div className="sv-top">
          <span className="sv-name">{story.label}</span>
          <button className="sv-close" onClick={onClose} aria-label={t("sto.close")}>
            <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><path d="M6 6l12 12M18 6 6 18" /></svg>
          </button>
        </div>
        <div className="sv-body" aria-live="polite">
          {slide.kicker !== story.label && <small>{slide.kicker}</small>}
          {slide.big && <h2>{slide.big}</h2>}
          <p className={slide.big ? "" : "sv-lead"}>{slide.text}</p>
        </div>
        <button className="sv-tap prev" onClick={prev} aria-label={t("sto.prev")} />
        <button className="sv-tap next" onClick={next} aria-label={t("sto.next")} />
      </div>
    </div>
  );
}
