import { useEffect, useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import { Logo } from "../components/AuthShell";
import { ObIcon } from "../components/ObIcons";
import { LangSwitch } from "../lib/i18n";

// 18 savollik daraja testi. To'g'ri javoblar serverda (submit_placement) tekshiriladi.
const PASSAGE = "Urban beekeeping has grown rapidly in the past decade. Supporters argue that rooftop hives help pollinate city gardens and raise awareness of declining bee populations. However, some ecologists warn that adding large numbers of honeybees may increase competition for limited flowers, harming wild bee species that are already under pressure. They suggest that planting more flowering plants would benefit pollinators more than simply adding hives.";

const QUESTIONS = [
  { q: "She ___ to work by bus every day.", o: ["go", "goes", "going", "is go"] },
  { q: "I haven't seen him ___ last summer.", o: ["for", "since", "from", "ago"] },
  { q: "If it rains tomorrow, we ___ at home.", o: ["stay", "will stay", "would stay", "stayed"] },
  { q: "Which word is closest in meaning to “purchase”?", o: ["sell", "borrow", "buy", "rent"] },
  { q: "There aren't ___ chairs for everyone.", o: ["enough", "many enough", "too", "so"] },
  { q: "The film was so ___ that I fell asleep.", o: ["bored", "boring", "bore", "boredom"] },
  { q: "By the time we arrived, the concert ___.", o: ["already started", "has already started", "had already started", "was already start"] },
  { q: "The government should ___ more money in public transport.", o: ["invest", "spend", "pay", "afford"] },
  { q: "Not only ___ late, but he also forgot the tickets.", o: ["he was", "was he", "he is", "did he be"] },
  { q: "The data shows a ___ increase in sales.", o: ["significance", "significantly", "significant", "signify"] },
  { q: "I'd rather you ___ smoke in here.", o: ["don't", "didn't", "won't", "not"] },
  { q: "Despite ___ hard, she failed the exam.", o: ["study", "she studied", "studying", "to study"] },
  { q: "What worries some ecologists?", o: ["Honeybees sting city residents", "Honeybees may compete with wild bees for food", "Rooftops are unsafe for hives", "City honey is polluted"], passage: true },
  { q: "What do the ecologists recommend?", o: ["Banning all hives", "Moving hives to the countryside", "Planting more flowering plants", "Bringing in more wild bees"], passage: true },
  { q: "In the passage, “pressure” is closest in meaning to:", o: ["threat", "weight", "speed", "payment"], passage: true },
  { q: "Had I known about the traffic, I ___ earlier.", o: ["would leave", "would have left", "had left", "will have left"] },
  { q: "The proposal was rejected on the ___ that it was too expensive.", o: ["reason", "grounds", "cause", "basis"] },
  { q: "Scarcely ___ the room when the lights went out.", o: ["I had entered", "had I entered", "I entered", "did I entered"] },
];

const NAMES = { 9: "Expert", 8: "Very good", 7: "Good", 6: "Competent", 5: "Modest", 4: "Limited", 3: "Extremely limited", 2: "Intermittent", 1: "Non-user" };

// Umumiy qobiq: tepada brend va (test paytida) progress chizig'i
function Shell({ children, progress, wide }) {
  return (
    <div className="pl">
      <header className="pl-head">
        <div className="pl-head-in">
          <span />
          <a href="/" className="pl-brand"><Logo size={26} /><span className="wordmark">Mocklify</span></a>
          <span className="pl-lang"><LangSwitch /></span>
        </div>
        <span className="pl-line" style={{ "--p": progress ?? 0 }} />
      </header>
      <main className={`pl-main${wide ? " wide" : ""}`}>{children}</main>
    </div>
  );
}

// Natija raqami 0 dan sanab chiqadi
function useCount(to, ms = 900) {
  const [v, setV] = useState(0);
  useEffect(() => {
    if (window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) { setV(to); return; }
    let raf, t0;
    const step = (ts) => { t0 ??= ts; const k = Math.min(1, (ts - t0) / ms); setV(to * (1 - Math.pow(1 - k, 3))); if (k < 1) raf = requestAnimationFrame(step); };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
  }, [to, ms]);
  return v;
}

export default function Placement() {
  const { t } = useI18n();
  const { profile, refreshProfile } = useAuth();
  const nav = useNavigate();
  const [step, setStep] = useState(profile?.placement_done_at ? "goal" : "intro");
  const [i, setI] = useState(0);
  const [answers, setAnswers] = useState(Array(QUESTIONS.length).fill(null));
  const [result, setResult] = useState(profile?.placement_band != null ? { band: Number(profile.placement_band) } : null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState(null);

  const submit = async (skip, arr = answers) => {
    setBusy(true); setError(null);
    const { data, error: e } = await supabase.rpc("submit_placement", { p_answers: skip ? [] : arr });
    setBusy(false);
    if (e) return setError(e.message);
    setResult(data.band != null ? { band: Number(data.band), correct: data.correct } : null);
    setStep(skip ? "goal" : "result");
  };

  if (step === "intro") return (
    <Shell>
      <div className="pl-intro pl-in">
        <span className="pl-ico"><ObIcon name="doc" size={26} /></span>
        <h1>{t("pl.title")}</h1>
        <p className="pl-lead">{t("pl.intro")}</p>
        <ul className="pl-facts">
          <li><b>18</b><span>{t("pl.f.q")}</span></li>
          <li><b>~10</b><span>{t("pl.f.min")}</span></li>
          <li><b>0–9</b><span>{t("pl.f.band")}</span></li>
        </ul>
        <button className="pl-btn" onClick={() => setStep("test")}>{t("pl.start")}</button>
        <button className="pl-link" onClick={() => submit(true)} disabled={busy}>{t("pl.skip")}</button>
        {error && <p className="pl-err">{error}</p>}
      </div>
    </Shell>
  );

  if (step === "test") {
    const q = QUESTIONS[i];
    const last = i === QUESTIONS.length - 1;
    const pick = (k) => setAnswers((a) => a.map((x, j) => (j === i ? k : x)));
    return (
      <Shell progress={(i + 1) / QUESTIONS.length}>
        <div className="pl-test">
          <div className="pl-top">
            <button className="pl-back" onClick={() => (i ? setI(i - 1) : setStep("intro"))} aria-label={t("pl.back")}>
              <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg>
            </button>
            <span className="pl-count" role="progressbar" aria-valuemin={1} aria-valuemax={18} aria-valuenow={i + 1}><b>{i + 1}</b> / {QUESTIONS.length}</span>
          </div>
          <div className="pl-q" key={i}>
          {q.passage && <blockquote className="pl-passage">{PASSAGE}</blockquote>}
          <h2>{q.q}</h2>
          <div className="pl-opts" role="radiogroup">
            {q.o.map((o, k) => (
              <button key={k} role="radio" style={{ "--i": k }} aria-checked={answers[i] === k} className={`pl-opt ${answers[i] === k ? "on" : ""}`} onClick={() => pick(k)}>
                <span className="pl-key">{"ABCD"[k]}</span>{o}
              </button>
            ))}
          </div>
          </div>
          <div className="pl-foot">
            <button className="pl-link" onClick={() => { const a = answers.map((x, j) => (j === i ? -1 : x)); setAnswers(a); last ? submit(false, a) : setI(i + 1); }} disabled={busy}>{t("pl.dontknow")}</button>
            <button className="pl-btn" disabled={answers[i] == null || busy}
                    onClick={() => (last ? submit(false) : setI(i + 1))}>{last ? t("pl.finish") : t("pl.next")}</button>
          </div>
          {error && <p className="pl-err">{error}</p>}
        </div>
      </Shell>
    );
  }

  if (step === "result") return <Result result={result} t={t} onNext={() => setStep("goal")} />;

  return <GoalStep current={result?.band ?? null} initial={profile?.target_band} onDone={async () => { await refreshProfile(); nav("/dashboard", { replace: true }); }} />;
}

function Result({ result, t, onNext }) {
  const v = useCount(result.band);
  return (
    <Shell progress={1}>
      <div className="pl-result pl-in">
        <p className="pl-kicker">{t("pl.yourLevel")}</p>
        <div className="pl-band">{v.toFixed(1)}</div>
        <p className="pl-name">{NAMES[Math.floor(result.band)]} user</p>
        <div className="pl-scale" aria-hidden="true">
          <span className="pl-scale-bar"><i style={{ width: `${(result.band / 9) * 100}%` }} /></span>
          <span className="pl-scale-ax">{[0, 3, 6, 9].map((x) => <small key={x}>{x}</small>)}</span>
        </div>
        {result.correct != null && <p className="pl-sub">{t("pl.correct", { n: result.correct, total: 18 })}</p>}
        <p className="pl-note">{t("pl.resultNote")}</p>
        <button className="pl-btn" onClick={onNext}>{t("pl.setGoal")}</button>
      </div>
    </Shell>
  );
}

const STOPS = Array.from({ length: 19 }, (_, k) => k * 0.5);

function GoalStep({ current, initial, onDone }) {
  const { t } = useI18n();
  const [target, setTarget] = useState(() => Number(initial) || Math.min(9, current != null ? Math.max(current + 1, 6.5) : 7));
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState(null);
  const gap = current != null ? target - current : null;
  const weeks = useMemo(() => (gap > 0 ? Math.round(gap / 0.5) * 8 : 0), [gap]);

  const save = async () => {
    setBusy(true); setError(null);
    const { error: e } = await supabase.rpc("set_target_band", { p_target: target });
    setBusy(false);
    if (e) return setError(e.message);
    onDone();
  };

  return (
    <Shell progress={1}>
      <div className="pl-goal pl-in">
        <h1>{t("pl.goalTitle")}</h1>
        <p>{current != null ? t("pl.goalSub") : t("pl.goalSubSkip")}</p>

        <div className="gc" aria-hidden="true">
          {STOPS.map((b) => {
            const cls = current != null && b <= current ? "done" : b <= target ? "todo" : "";
            return (
              <button key={b} tabIndex={-1} className={`gc-col ${cls} ${b === target ? "is-target" : ""} ${b === current ? "is-now" : ""}`}
                      style={{ "--h": `${8 + b * 9.5}%`, "--d": b * 50 }} onClick={() => setTarget(Math.max(1, b))}>
                {b === current && <span className="gc-tag now">{t("pl.now")} {b.toFixed(1)}</span>}
                {b === target && <span className="gc-tag goal">{t("pl.goal")} {b.toFixed(1)}</span>}
                <i />
              </button>
            );
          })}
        </div>
        <div className="gc-axis" aria-hidden="true">{STOPS.map((b) => <span key={b}>{Number.isInteger(b) ? b : ""}</span>)}</div>

        <label className="gc-range">
          <span className="sr-only">{t("pl.goal")}</span>
          <input type="range" min={1} max={9} step={0.5} value={target} onChange={(e) => setTarget(Number(e.target.value))}
                 aria-valuetext={`${target.toFixed(1)} ${NAMES[Math.floor(target)]}`} />
        </label>

        <div className="gc-sum">
          <div><small>{t("pl.now")}</small><b>{current != null ? current.toFixed(1) : "—"}</b></div>
          <div className="arrow" aria-hidden="true">→</div>
          <div><small>{t("pl.goal")}</small><b className="goal">{target.toFixed(1)}</b></div>
          <p>
            <b>{NAMES[Math.floor(target)]} user.</b>{" "}
            {gap == null ? "" : gap <= 0 ? t("pl.already") : t("pl.gap", { gap: gap.toFixed(1), w: weeks })}
          </p>
        </div>

        <button className="pl-btn" onClick={save} disabled={busy}>{t("pl.save")}</button>
        {error && <p className="pl-err">{error}</p>}
      </div>
    </Shell>
  );
}
