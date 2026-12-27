// Milliy sertifikat · Matematika: Daily Math — har kuni 10 ta savol.
// Javob darhol tekshiriladi, to'g'ri javob va yechim ko'rsatiladi. Qiyinlik serverda moslashadi.
// SAT Daily uslubi (sd-*) va mock'dagi ifoda kiritish qatori (mmk-input) qayta ishlatilgan.
import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useI18n } from "../lib/i18n";
import { HeroDecor } from "../components/MockCards";
import { useAuth } from "../lib/auth";
import { Rich } from "./SatTest";
import { parseAnswer } from "./MsmMock";

const LETTERS = ["A", "B", "C", "D"];
const LVL = { 1: "sd.lvl.1", 2: "sd.lvl.2", 3: "sd.lvl.3" };
const fmtNum = (v) => (Math.abs(v - Math.round(v)) < 1e-9 ? String(Math.round(v)) : v.toFixed(4).replace(/0+$/, "").replace(".", ","));
const isDone = (x) => x.correct === true || x.correct === false;

function Fig({ svg }) {
  if (!svg) return null;
  // Chizmalar o'zimizning tekshirilgan kontentimizdan, skriptsiz SVG.
  return <div className="mmk-fig" dangerouslySetInnerHTML={{ __html: svg }} />;
}

export default function MsmDaily() {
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
    const { data: d, error } = await supabase.rpc("msm_daily_today");
    if (error) { setErr(t("sd.err")); return; }
    setData(d);
    const firstOpen = (d.items || []).findIndex((x) => !isDone(x));
    setIdx(firstOpen < 0 ? 0 : firstOpen);
    if (d.finished) setResult(d.result);
    if (firstOpen > 0 && !d.finished) setStarted(true);
  };
  useEffect(() => { load(); }, []);

  if (err) return <div className="sd-wrap"><div className="sd-card sd-center"><p>{err}</p><button className="btn" onClick={load}>{t("sd.retry")}</button></div></div>;
  if (!data) return <div className="sd-wrap"><div className="sd-card sd-center sd-loading" aria-busy="true">{t("sd.loading")}</div></div>;
  const items = data.items || [];
  if (!items.length) return <div className="sd-wrap"><div className="sd-card sd-center"><p>{t("sd.empty")}</p></div></div>;

  const answered = items.filter(isDone).length;
  const update = (it) => setData((d) => ({ ...d, items: d.items.map((x) => (x.pos === it.pos ? it : x)) }));

  const finish = async () => {
    const { data: r, error } = await supabase.rpc("msm_daily_finish");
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
      <section className={`spx-hero t-listening sd-hero`}>
        <HeroDecor tone="listening" mark="DAILY" art="calendar" day={new Date().getDate()} />
        <div className="spx-hero-txt">
        <h2>{t("sd.introTitle")}</h2>
        <p>{t("mdl.introText")}</p>
        <ul className="sd-facts">
          <li><b>10</b><span>{t("mdl.questions")}</span></li>
          <li><b>7</b><span>{t("mdl.areas")}</span></li>
          <li><b>~20</b><span>{t("sd.minutes")}</span></li>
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
        firstOpen={() => items.findIndex((x) => !isDone(x))} onGo={setIdx} />
    </div>
  );
}

function Header({ data, answered, total }) {
  const { t } = useI18n();
  return (
    <header className="sd-head">
      <div>
        <h1>{t("mdl.title")}</h1>
        <p className="muted">{t("mdl.sub")}</p>
      </div>
      <dl className="sd-stats">
        <div><dt>{t("sd.today")}</dt><dd>{answered}/{total}</dd></div>
        <div><dt>{t("mdl.level")}</dt><dd>{t(LVL[data.level || 2])}</dd></div>
        <div><dt>{t("mdl.days")}</dt><dd>{data.days_done || 0}</dd></div>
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
            <button className={`sd-dot ${st} ${i === idx ? "cur" : ""}`} onClick={() => onGo(i)}
              aria-label={`${t("sd.q")} ${i + 1}${st === "ok" ? `, ${t("sd.correct")}` : st === "bad" ? `, ${t("sd.wrong")}` : ""}`}
              aria-current={i === idx ? "step" : undefined}>{i + 1}</button>
          </li>
        );
      })}
    </ol>
  );
}

function ExprInput({ value, onChange, onEnter }) {
  const { t } = useI18n();
  const ref = useRef(null);
  const v = value ? parseAnswer(value) : null;
  const ins = (sym) => {
    const el = ref.current; const st = el?.selectionStart ?? value.length; const en = el?.selectionEnd ?? value.length;
    onChange(value.slice(0, st) + sym + value.slice(en));
    requestAnimationFrame(() => { if (el) { el.focus(); el.selectionStart = el.selectionEnd = st + sym.length; } });
  };
  return (
    <div className="mdl-open">
      <div className="mmk-input">
        <input ref={ref} value={value} inputMode="text" autoComplete="off" spellCheck={false} maxLength={60}
          placeholder={t("mmk.ph")} aria-label={t("mdl.yourAnswer")}
          onChange={(e) => onChange(e.target.value)} onKeyDown={(e) => { if (e.key === "Enter") onEnter(); }} />
        <div className="mmk-keys" aria-label={t("mmk.keys")}>
          {["√", "π", "/", "^", "(", ")", "-"].map((k) => (
            <button key={k} type="button" onClick={() => ins(k)} aria-label={k}>{k}</button>
          ))}
        </div>
      </div>
      <p className={`mmk-val ${value && v == null ? "bad" : ""}`}>
        {!value ? t("mmk.hint") : v == null ? t("mmk.unread") : `${t("mmk.read")} ${fmtNum(v)}`}
      </p>
    </div>
  );
}

function QuestionCard({ it, n, total, onAnswered, onNext, isLast, allDone, onFinish, firstOpen, onGo }) {
  const { t } = useI18n();
  const done = isDone(it);
  const open = !it.options;
  const [val, setVal] = useState(it.response || "");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const fbRef = useRef(null);
  const parsed = open && val ? parseAnswer(val) : null;
  const canCheck = !!val && !busy && (!open || parsed != null);

  const check = async () => {
    if (!canCheck) return;
    setBusy(true); setErr("");
    const { data, error } = await supabase.rpc("msm_daily_answer", { p_pos: it.pos, p_response: val, p_value: open ? parsed : null });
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
        <span className="sd-tag math">{t(`mdl.dom.${it.domain}`)}</span>
        <span className="sd-dom">{t(LVL[it.difficulty])}</span>
        <span className="sd-count">{n}/{total}</span>
      </div>

      <Rich as="p" text={it.question} className="sd-qtext" />
      <Fig svg={it.fig} />

      {open ? (
        done ? (
          <div className={`sd-spr-res ${it.correct ? "ok" : "bad"}`}>
            <span>{t("sd.yours")}: <b>{it.response}</b></span>
            {!it.correct && <span>{t("sd.correctAns")}: <b><Rich text={it.answer} /></b></span>}
          </div>
        ) : <ExprInput value={val} onChange={setVal} onEnter={check} />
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
        {!done && <button className="sd-btn" onClick={check} disabled={!canCheck}>{busy ? t("sd.checking") : t("sd.check")}</button>}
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
          <Link className="sd-btn" to="/topics">{t("mdl.toTopics")}</Link>
        </div>
      </section>
      {showReview && (
        <ol className="sd-review">
          {items.map((x, i) => (
            <li key={x.pos} className={`sd-card ${x.correct ? "ok" : "bad"}`}>
              <div className="sd-q-top">
                <span className="sd-tag math">{t(`mdl.dom.${x.domain}`)}</span>
                <span className={`sd-verdict ${x.correct ? "ok" : "bad"}`}>{i + 1}. {x.correct ? t("sd.correct") : t("sd.wrong")}</span>
              </div>
              <Rich as="p" text={x.question} className="sd-qtext small" />
              <Fig svg={x.fig} />
              <p className="sd-line">{t("sd.yours")}: <b>{x.response}</b> · {t("sd.correctAns")}: <b><Rich text={x.answer || ""} /></b></p>
              {x.explanation && <Rich as="p" text={x.explanation} className="sd-expl" />}
            </li>
          ))}
        </ol>
      )}
    </>
  );
}
