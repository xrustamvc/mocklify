// Milliy sertifikat · Matematika: "Mavzular" bo'limi.
// Mavzular ro'yxati va mavzu sahifasi (tushuntirish, yechilgan misollar, darhol tekshiriladigan mashqlar).
// Kontent saytning o'zida: /msm/index.json va /msm/NN.json (supabase/content/msm/build_msm.py yasaydi).
import { useEffect, useMemo, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useI18n } from "../lib/i18n";
import { useAuth } from "../lib/auth";
import { Rich } from "./SatTest";

const LETTERS = ["A", "B", "C", "D"];
const cache = new Map();
async function getJSON(path) {
  if (!cache.has(path)) cache.set(path, fetch(path).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); }).catch((e) => { cache.delete(path); throw e; }));
  return cache.get(path);
}
export const loadIndex = () => getJSON("/msm/index.json");
const loadChapter = (n) => getJSON(`/msm/${String(n).padStart(2, "0")}.json`);
export async function loadProgress() {
  const { data } = await supabase.rpc("msm_progress");
  return data || {};
}
export const passed = (p) => p && p.best >= Math.ceil(p.total * 0.6);
export function flatTopics(index) {
  return index.chapters.flatMap((c) => c.topics.map((x) => ({ ...x, ch: c.n })));
}

export function TopicsList() {
  const { t } = useI18n();
  const [index, setIndex] = useState(null);
  const [prog, setProg] = useState({});
  const [err, setErr] = useState(false);
  const load = () => { setErr(false); loadIndex().then(setIndex).catch(() => setErr(true)); loadProgress().then(setProg); };
  useEffect(load, []);
  if (err) return <div className="msm"><div className="msm-card msm-center"><p>{t("msm.err")}</p><button className="msm-btn" onClick={load}>{t("msm.retry")}</button></div></div>;
  if (!index) return <div className="loader" />;
  const all = flatTopics(index);
  const done = all.filter((x) => passed(prog[x.code])).length;
  return (
    <div className="msm msm-wide">
      <header className="msm-head">
        <p className="msm-kicker">{t("msm.ws")}</p>
        <h1>{t("msm.title")}</h1>
        <p className="muted">{t("msm.sub")}</p>
        <div className="msm-total" aria-label={t("msm.progress")}>
          <div className="msm-bar"><i style={{ width: `${(done / Math.max(1, all.length)) * 100}%` }} /></div>
          <span>{t("msm.done", { a: done, b: all.length })}</span>
        </div>
      </header>
      <div className="msm-cols">
      {[index.chapters.slice(0, Math.ceil(index.chapters.length / 2)), index.chapters.slice(Math.ceil(index.chapters.length / 2))].map((col, ci) => (
      <ol className="msm-chapters" key={ci} start={col[0]?.n}>
        {col.map((c) => {
          const cd = c.topics.filter((x) => passed(prog[x.code])).length;
          let lastGroup = null;
          return (
            <li key={c.n} className="msm-card msm-ch">
              <details>
                <summary>
                  <span className="msm-chn">{t("msm.chapter", { n: c.n })}</span>
                  <b>{c.title}</b>
                  <span className="msm-chc">{cd}/{c.topics.length}</span>
                </summary>
                <ul className="msm-tlist">
                  {c.topics.map((x) => {
                    const head = x.group && x.group !== lastGroup ? c.groups[x.group] : null;
                    lastGroup = x.group;
                    const p = prog[x.code];
                    return (
                      <li key={x.code}>
                        {head && <p className="msm-group">{x.group} {head}</p>}
                        <Link to={`/topics/${x.code}`} className={`msm-trow ${passed(p) ? "ok" : p ? "tried" : ""}`}>
                          <span className="msm-code">{x.code}</span>
                          <span className="msm-tt">{x.title}</span>
                          {p && <span className="msm-best">{t("msm.best", { a: p.best, b: p.total })}</span>}
                          <span className="msm-st" aria-hidden="true">{passed(p) ? "✓" : ""}</span>
                        </Link>
                      </li>
                    );
                  })}
                </ul>
              </details>
            </li>
          );
        })}
      </ol>
      ))}
      </div>
      <p className="msm-note">{t("msm.note")}</p>
    </div>
  );
}

export function TopicPage() {
  const { code } = useParams();
  const { t } = useI18n();
  const [index, setIndex] = useState(null);
  const [topic, setTopic] = useState(null);
  const [chapter, setChapter] = useState(null);
  const [err, setErr] = useState(false);
  const [prog, setProg] = useState(null);

  const load = () => {
    setErr(false); setTopic(null);
    const n = Number(code.split(".")[0]);
    Promise.all([loadIndex(), loadChapter(n)]).then(([ix, ch]) => {
      setIndex(ix); setChapter(ch);
      const tp = ch.topics.find((x) => x.code === code);
      if (!tp) setErr(true); else setTopic(tp);
    }).catch(() => setErr(true));
    loadProgress().then((p) => setProg(p[code] || null));
  };
  useEffect(() => { load(); window.scrollTo(0, 0); }, [code]); // eslint-disable-line react-hooks/exhaustive-deps

  const nav = useMemo(() => {
    if (!index) return {};
    const all = flatTopics(index); const i = all.findIndex((x) => x.code === code);
    return { prev: all[i - 1], next: all[i + 1] };
  }, [index, code]);

  if (err) return <div className="msm"><div className="msm-card msm-center"><p>{t("msm.err")}</p><button className="msm-btn" onClick={load}>{t("msm.retry")}</button> <Link to="/topics" className="msm-btn ghost">{t("msm.back")}</Link></div></div>;
  if (!topic) return <div className="loader" />;

  return (
    <article className="msm msm-topic">
      <nav className="msm-crumbs" aria-label="breadcrumb">
        <Link to="/topics">{t("msm.title")}</Link><span aria-hidden="true">/</span>
        <span>{t("msm.chapter", { n: chapter.n })}. {chapter.title}</span>
        {topic.group && <><span aria-hidden="true">/</span><span>{chapter.groups[topic.group]}</span></>}
      </nav>
      <h1><span className="msm-code">{topic.code}</span> {topic.title}</h1>

      <section className="msm-card msm-theory" aria-labelledby="th">
        <h2 id="th">{t("msm.theory")}</h2>
        {topic.theory.map((b, i) => <Block key={i} b={b} />)}
      </section>

      {topic.examples.length > 0 && (
        <section className="msm-sec" aria-labelledby="ex">
          <h2 id="ex">{t("msm.examples")}</h2>
          {topic.examples.map((e, i) => <Example key={i} e={e} n={i + 1} />)}
        </section>
      )}

      <Practice key={topic.code} topic={topic} prog={prog} onSaved={(p) => setProg(p)} />

      <nav className="msm-pn">
        {nav.prev ? <Link to={`/topics/${nav.prev.code}`} className="msm-pn-l"><small>{t("msm.prev")}</small><b>{nav.prev.code} {nav.prev.title}</b></Link> : <span />}
        {nav.next ? <Link to={`/topics/${nav.next.code}`} className="msm-pn-r"><small>{t("msm.next")}</small><b>{nav.next.code} {nav.next.title}</b></Link> : <Link to="/topics" className="msm-pn-r"><small>{t("msm.back")}</small><b>{t("msm.title")}</b></Link>}
      </nav>
    </article>
  );
}

function Block({ b }) {
  if (b.k === "f") return <Rich as="div" className="msm-f" text={`$$${b.v}$$`} />;
  if (b.k === "ul") return <ul className="msm-ul">{b.v.map((x, i) => <li key={i}><Rich text={x} /></li>)}</ul>;
  if (b.k === "rule") return <Rich as="div" className="msm-rule" text={b.v} />;
  return <Rich as="p" className="msm-p" text={b.v} />;
}

function Example({ e, n }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(false);
  return (
    <div className="msm-card msm-ex">
      <p className="msm-exn">{t("msm.example", { n })}</p>
      <Rich as="p" className="msm-q" text={e.q} />
      <button className="msm-link" onClick={() => setOpen(!open)} aria-expanded={open}>{open ? t("msm.hideSol") : t("msm.showSol")}</button>
      {open && (
        <div className="msm-sol">
          <ol>{e.steps.map((s, i) => <li key={i}><Rich text={s} /></li>)}</ol>
          <p className="msm-ans"><b>{t("msm.answer")}:</b> <Rich text={e.a} /></p>
        </div>
      )}
    </div>
  );
}

function Practice({ topic, prog, onSaved }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const items = topic.practice;
  const [pick, setPick] = useState({});
  const [checked, setChecked] = useState({});
  const [saved, setSaved] = useState(null);
  const [busy, setBusy] = useState(false);
  const nChecked = Object.keys(checked).length;
  const correct = items.filter((x, i) => checked[i] && pick[i] === x.a).length;
  const need = Math.ceil(items.length * 0.6);

  const finish = async () => {
    setBusy(true);
    const { data, error } = await supabase.rpc("msm_topic_finish", { p_topic: topic.code, p_correct: correct, p_total: items.length });
    setBusy(false);
    if (!error) { setSaved(data); onSaved({ best: data.best, total: data.total }); if (data.xp) refreshProfile?.(); }
  };
  const reset = () => { setPick({}); setChecked({}); setSaved(null); };

  return (
    <section className="msm-sec" aria-labelledby="pr">
      <h2 id="pr">{t("msm.practice")}</h2>
      <p className="muted msm-prs">{t("msm.practiceSub")} {t("msm.passHint", { n: need })}</p>
      <ol className="msm-plist">
        {items.map((x, i) => {
          const done = !!checked[i];
          return (
            <li key={i} className={`msm-card msm-pq ${done ? (pick[i] === x.a ? "ok" : "bad") : ""}`}>
              <div className="msm-pqh"><span className="msm-pqn">{i + 1}</span><Rich as="p" className="msm-q" text={x.q} /></div>
              <div className="msm-opts" role="radiogroup" aria-label={`${t("msm.practice")} ${i + 1}`}>
                {x.o.map((o, j) => {
                  const L = LETTERS[j];
                  const cls = !done ? (pick[i] === L ? "on" : "") : L === x.a ? "right" : pick[i] === L ? "wrongpick" : "dim";
                  return (
                    <button key={L} role="radio" aria-checked={pick[i] === L} disabled={done} className={`msm-opt ${cls}`}
                      onClick={() => setPick({ ...pick, [i]: L })}>
                      <span className="msm-letter">{L}</span><Rich text={o} />
                    </button>
                  );
                })}
              </div>
              {!done && <button className="msm-btn sm" disabled={!pick[i]} onClick={() => setChecked({ ...checked, [i]: true })}>{t("msm.check")}</button>}
              {done && (
                <div className={`msm-fb ${pick[i] === x.a ? "ok" : "bad"}`} aria-live="polite">
                  <b>{pick[i] === x.a ? t("msm.correct") : t("msm.wrong", { a: x.a })}</b>
                  <Rich as="p" text={x.s} />
                </div>
              )}
            </li>
          );
        })}
      </ol>
      <div className="msm-card msm-sum">
        <p className="msm-score"><b>{correct}</b> / {items.length} <span className="muted">· {t("msm.score", { a: correct, b: items.length })}</span></p>
        {saved ? (
          <>
            <p className="msm-saved">{t("msm.saved")}{saved.xp ? ` · ${t("msm.reward", { xp: saved.xp, gems: saved.gems })}` : ""}</p>
            <button className="msm-btn ghost" onClick={reset}>{t("msm.retryTopic")}</button>
          </>
        ) : (
          <button className="msm-btn" disabled={nChecked < items.length || busy} onClick={finish}>{t("msm.save")}</button>
        )}
        {prog && !saved && <p className="muted msm-prev">{t("msm.best", { a: prog.best, b: prog.total })}</p>}
      </div>
    </section>
  );
}
