// SAT Daily: har kuni 10 ta savol (5 Reading and Writing + 5 Math).
// Javob darhol tekshiriladi, to'g'ri javob va izoh ko'rsatiladi. Qiyinlik serverda moslashadi.
import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useI18n } from "../lib/i18n";
import { HeroDecor } from "../components/MockCards";
import { useAuth } from "../lib/auth";
import { Rich, DataTable, SprInput } from "./SatTest";

const LETTERS = ["A", "B", "C", "D"];
const LVL = { 1: "sd.lvl.1", 2: "sd.lvl.2", 3: "sd.lvl.3" };

export default function SatDaily() {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [data, setData] = useState(null);
  const [err, setErr] = useState("");
  const [started, setStarted] = useState(false);
  const [idx, setIdx] = useState(0);
  const [result, setResult] = useState(null);
  const [showReview, setShowReview] = useState(false);

  const load = async () => {
    setErr("");
    const { data: d, error } = await supabase.rpc("sat_daily_today");
    if (error) { setErr(t("sd.err")); return; }
    setData(d);
    const firstOpen = (d.items || []).findIndex((x) => x.correct === null || x.correct === undefined);
    setIdx(firstOpen < 0 ? 0 : firstOpen);
    if (d.finished) setResult(d.result);
    if (firstOpen > 0 && !d.finished) setStarted(true);
  };
  useEffect(() => { load(); }, []);

  if (err) return <div className="sd-wrap"><div className="sd-card sd-center"><p>{err}</p><button className="btn" onClick={load}>{t("sd.retry")}</button></div></div>;
  if (!data) return <div className="sd-wrap"><div className="sd-card sd-center sd-loading" aria-busy="true">{t("sd.loading")}</div></div>;
  const items = data.items || [];
  if (!items.length) return <div className="sd-wrap"><div className="sd-card sd-center"><p>{t("sd.empty")}</p></div></div>;

  const answered = items.filter((x) => x.correct !== null && x.correct !== undefined).length;
  const update = (it) => setData((d) => ({ ...d, items: d.items.map((x) => (x.pos === it.pos ? it : x)) }));

  const finish = async () => {
    const { data: r, error } = await supabase.rpc("sat_daily_finish");
    if (error) { setErr(t("sd.err")); return; }
    setResult(r); setData((d) => ({ ...d, finished: true, result: r }));
    refreshProfile?.();
  };

  if (result) return (
    <div className="sd-wrap">
      <Header data={data} answered={answered} total={items.length} />
      <Finished result={result} items={items} showReview={showReview} setShowReview={setShowReview} />
    </div>
  );

  if (!started) return (
    <div className="sd-wrap">
      <Header data={data} answered={answered} total={items.length} />
      <section className={`spx-hero t-rw sd-hero`}>
        <HeroDecor tone="rw" mark="DAILY" art="calendar" day={new Date().getDate()} />
        <div className="spx-hero-txt">
        <h2>{t("sd.introTitle")}</h2>
        <p>{t("sd.introText")}</p>
        <ul className="sd-facts">
          <li><b>5</b><span>{t("sp.rw")}</span></li>
          <li><b>5</b><span>{t("sp.math")}</span></li>
          <li><b>~15</b><span>{t("sd.minutes")}</span></li>
        </ul>
        <p className="sd-note">{t("sd.adaptNote")}</p>
        <button className="sd-btn" onClick={() => setStarted(true)}>{answered ? t("sd.continue") : t("sd.start")}</button>
        </div>
      </section>
    </div>
  );

  const it = items[idx];
  return (
    <div className="sd-wrap">
      <Header data={data} answered={answered} total={items.length} />
      <Dots items={items} idx={idx} onGo={setIdx} />
      <QuestionCard key={it.pos} it={it} n={idx + 1} total={items.length} onAnswered={update}
        onNext={() => (idx + 1 < items.length ? setIdx(idx + 1) : null)}
        isLast={idx + 1 === items.length} allDone={answered === items.length} onFinish={finish}
        firstOpen={() => items.findIndex((x) => x.correct === null || x.correct === undefined)} onGo={setIdx} />
    </div>
  );
}

function Header({ data, answered, total }) {
  const { t } = useI18n();
  return (
    <header className="sd-head">
      <div>
        <h1>{t("sd.title")}</h1>
        <p className="muted">{t("sd.sub")}</p>
      </div>
      <dl className="sd-stats">
        <div><dt>{t("sd.today")}</dt><dd>{answered}/{total}</dd></div>
        <div><dt>{t("sp.rw")}</dt><dd>{t(LVL[data.levels?.rw || 2])}</dd></div>
        <div><dt>{t("sp.math")}</dt><dd>{t(LVL[data.levels?.math || 2])}</dd></div>
      </dl>
    </header>
  );
}

function Dots({ items, idx, onGo }) {
  const { t } = useI18n();
  return (
    <ol className="sd-dots" aria-label={t("sd.progress")}>
      {items.map((x, i) => {
        const st = x.correct === true ? "ok" : x.correct === false ? "bad" : "";
        return (
          <li key={x.pos}>
            <button className={`sd-dot ${st} ${i === idx ? "cur" : ""} ${i === 5 ? "gap" : ""}`} onClick={() => onGo(i)}
              aria-label={`${t("sd.q")} ${i + 1}${st === "ok" ? `, ${t("sd.correct")}` : st === "bad" ? `, ${t("sd.wrong")}` : ""}`}
              aria-current={i === idx ? "step" : undefined}>{i + 1}</button>
          </li>
        );
      })}
    </ol>
  );
}

function QuestionCard({ it, n, total, onAnswered, onNext, isLast, allDone, onFinish, firstOpen, onGo }) {
  const { t } = useI18n();
  const done = it.correct === true || it.correct === false;
  const spr = !it.options;
  const [val, setVal] = useState(it.response || "");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const fbRef = useRef(null);

  const check = async () => {
    if (!val || busy) return;
    setBusy(true); setErr("");
    const { data, error } = await supabase.rpc("sat_daily_answer", { p_pos: it.pos, p_response: val });
    setBusy(false);
    if (error) { setErr(t("sd.err")); return; }
    onAnswered(data);
    setTimeout(() => fbRef.current?.focus(), 50);
  };
  const next = () => {
    if (isLast) { const f = firstOpen(); if (f >= 0) onGo(f); return; }
    onNext();
  };

  const optClass = (L) => {
    if (!done) return val === L ? "on" : "";
    if (L === it.answer) return "right";
    if (L === it.response) return "wrongpick";
    return "dim";
  };

  return (
    <article className="sd-card sd-q">
      <div className="sd-q-top">
        <span className={`sd-tag ${it.section}`}>{t(`sp.${it.section}`)}</span>
        <span className="sd-dom">{it.domain}</span>
        <span className="sd-count">{n}/{total}</span>
      </div>

      {it.passage && (
        <div className="sd-passage">
          {it.tbl && <DataTable table={it.tbl} />}
          <Rich as="div" text={it.passage} />
        </div>
      )}
      <Rich as="p" text={it.question} className="sd-qtext" />

      {spr ? (
        done ? (
          <div className={`sd-spr-res ${it.correct ? "ok" : "bad"}`}>
            <span>{t("sd.yours")}: <b>{it.response}</b></span>
            {!it.correct && <span>{t("sd.correctAns")}: <b><Rich text={it.answer} /></b></span>}
          </div>
        ) : <SprInput value={val} onChange={setVal} />
      ) : (
        <div className="sd-opts" role="radiogroup" aria-label={t("sat.choices")}>
          {it.options.map((o, i) => {
            const L = LETTERS[i];
            return (
              <button key={L} role="radio" aria-checked={(done ? it.response : val) === L} disabled={done}
                className={`sd-opt ${optClass(L)}`} onClick={() => setVal(val === L ? "" : L)}>
                <span className="sd-letter">{L}</span><Rich text={o} />
                {done && L === it.answer && <span className="sd-mark" aria-label={t("sd.correctAns")}>✓</span>}
                {done && L === it.response && L !== it.answer && <span className="sd-mark" aria-label={t("sd.yours")}>✗</span>}
              </button>
            );
          })}
        </div>
      )}

      {err && <p className="sd-err" role="alert">{err}</p>}

      {done ? (
        <div className={`sd-fb ${it.correct ? "ok" : "bad"}`} tabIndex={-1} ref={fbRef} aria-live="polite">
          <b>{it.correct ? t("sd.fbOk") : t("sd.fbBad")}</b>
          {it.explanation && <Rich as="p" text={it.explanation} />}
        </div>
      ) : null}

      <div className="sd-actions">
        {!done && <button className="sd-btn" onClick={check} disabled={!val || busy}>{busy ? t("sd.checking") : t("sd.check")}</button>}
        {done && !allDone && <button className="sd-btn" onClick={next}>{t("sd.next")}</button>}
        {done && allDone && <button className="sd-btn" onClick={onFinish}>{t("sd.finish")}</button>}
      </div>
    </article>
  );
}

function Finished({ result, items, showReview, setShowReview }) {
  const { t } = useI18n();
  const pct = result.total ? result.correct / result.total : 0;
  const msg = pct === 1 ? "sd.res.perfect" : pct >= 0.7 ? "sd.res.good" : pct >= 0.4 ? "sd.res.ok" : "sd.res.low";
  return (
    <>
      <section className="sd-card sd-done">
        <div className="sd-score"><b>{result.correct}</b><span>/{result.total}</span></div>
        <h2>{t(msg)}</h2>
        <p className="muted">{t("sd.tomorrow")}</p>
        <ul className="sd-reward">
          <li><b>+{result.xp}</b><span>XP</span></li>
          <li><b>+{result.gems}</b><span>{t("sd.gems")}</span></li>
        </ul>
        <div className="sd-actions center">
          <button className="sd-btn ghost" onClick={() => setShowReview(!showReview)} aria-expanded={showReview}>
            {showReview ? t("sd.hideReview") : t("sd.review")}
          </button>
          <Link className="sd-btn" to="/practice">{t("sd.toPractice")}</Link>
        </div>
      </section>
      {showReview && (
        <ol className="sd-review">
          {items.map((x, i) => (
            <li key={x.pos} className={`sd-card ${x.correct ? "ok" : "bad"}`}>
              <div className="sd-q-top">
                <span className={`sd-tag ${x.section}`}>{t(`sp.${x.section}`)}</span>
                <span className="sd-dom">{x.domain}</span>
                <span className={`sd-verdict ${x.correct ? "ok" : "bad"}`}>{i + 1}. {x.correct ? t("sd.correct") : t("sd.wrong")}</span>
              </div>
              {x.passage && <div className="sd-passage small">{x.tbl && <DataTable table={x.tbl} />}<Rich as="div" text={x.passage} /></div>}
              <Rich as="p" text={x.question} className="sd-qtext small" />
              <p className="sd-line">{t("sd.yours")}: <b>{x.options ? `${x.response}` : x.response}</b> · {t("sd.correctAns")}: <b><Rich text={x.answer || ""} /></b></p>
              {x.explanation && <Rich as="p" text={x.explanation} className="sd-expl" />}
            </li>
          ))}
        </ol>
      )}
    </>
  );
}
