// Milliy sertifikat · Ona tili va adabiyot (180 daqiqa, esse bilan), Tarix (90 daqiqa) va Biologiya (43 topshiriq, 180 daqiqa, 150 ball) to'liq mocklari.
// Ona tili: 1–32 test, 33–35 moslashtirish (4 band, A–F), 36–44 a/b ochiq, 45 esse. Tarix: 1–32 test, 33–35 umumiy A–F ro'yxat, 36–45 a/b ochiq.
// Yopiq topshiriqlar serverda (mso_mock_finish), ochiq javoblar va esse AI orqali (speaking-ai, mso_grade) baholanadi.
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { HeroDecor, MockCard, MockHero } from "../components/MockCards";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard } from "../components/ExamCheck";
import { exitFs } from "../lib/fullscreen";

const L4 = ["A", "B", "C", "D"];
const L6 = ["A", "B", "C", "D", "E", "F"];
const KIND = { ilmiy: "mso.k.ilmiy", badiiy: "mso.k.badiiy", gazal: "mso.k.gazal", sher: "mso.k.sher", matn: "mso.k.matn" };
const CRIT = ["uslub", "nuqtai", "dalil", "tuzilish", "mantiq", "izchil", "imlo", "punkt", "qoshim", "sozq", "leksik", "sheva"];

const fmtTime = (sec) => { sec = Math.max(0, Math.floor(sec)); const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60; return `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`; };
const words = (s) => (String(s || "").trim() ? String(s).trim().split(/\s+/).length : 0);
const answered = (q, a) => {
  if (q.t === "open") return !!(a && ((a.a || "").trim() || (a.b || "").trim()));
  if (q.t === "match") return !!(a && Object.keys(a).length);
  if (q.t === "essay") return words(a) > 0;
  if (q.t === "task") return !!(a && Object.values(a).some((v) => String(v || "").trim()));
  return !!a;
};
// Fanlar bo'yicha matnlar va format
const SUBJ = {
  ona: { ws: "mso.ws", title: "mso.title", lead: "mso.lead", rules: "mso.rules", tone: "ona", essay: true,
    steps: [["1–35", "mso.f1"], ["36–44", "mso.f2"], ["45", "mso.f3"], ["180", "mso.f4"]] },
  tarix: { legend: "mst.legend", ws: "mst.ws", title: "mso.title", lead: "mst.lead", rules: "mst.rules", tone: "ona", essay: false,
    steps: [["1–32", "mst.f1"], ["33–35", "mst.f2"], ["36–45", "mst.f3"], ["90", "mso.f4"]] },
  bio: { legend: "msb.legend", ws: "msb.ws", title: "mso.title", lead: "msb.lead", rules: "msb.rules", tone: "bio", essay: false, note: "msb.note", ai: "msb.aiBusy",
    steps: [["1–32", "msb.f1"], ["33–40", "msb.f2"], ["41–43", "msb.f3"], ["180", "mso.f4"]] },
};
SUBJ.huquq = { legend: "mst.legend", ws: "msh.ws", title: "mso.title", lead: "msh.lead", rules: "msh.rules", tone: "huquq", essay: false, note: "msh.note", ai: "mst.aiBusy",
  steps: [["1–32", "msh.f1"], ["33–35", "msh.f2"], ["36–45", "msh.f3"], ["90", "mso.f4"]] };
SUBJ.fizika = { legend: "mst.legend", ws: "msf.ws", title: "mso.title", lead: "msf.lead", rules: "msf.rules", tone: "fizika", essay: false, note: "msf.note", ai: "mst.aiBusy",
  steps: [["1–32", "msf.f1"], ["33–35", "msf.f2"], ["36–45", "msf.f3"], ["150", "mso.f4"]] };
const taskMax = (q) => (q.parts || []).reduce((a, p) => a + Number(p.pts || 0), 0);
const qMax = (q) => (q.t === "open" ? (q.pts?.[0] || 0) + (q.pts?.[1] || 0) : q.t === "essay" ? 24 : q.t === "task" ? taskMax(q) : q.pt);
const fmtB = (n) => (n == null ? "—" : String(Math.round(Number(n) * 10) / 10).replace(".", ","));

// Matnda **qalin** va _qiya_ belgilash, qatorlar saqlanadi
function Txt({ text, as: Tag = "span", className }) {
  const parts = String(text ?? "").split(/(\*\*[^*]+\*\*|__[^_]+__)/g);
  return (
    <Tag className={className}>
      {parts.map((p, i) => (p.startsWith("**") ? <b key={i}>{p.slice(2, -2)}</b> : p.startsWith("__") ? <u key={i}>{p.slice(2, -2)}</u> : p))}
    </Tag>
  );
}

// ---------- Ro'yxat
export function MsoMockList({ subject = "ona" }) {
  const { t } = useI18n();
  const S = SUBJ[subject];
  const [list, setList] = useState(null);
  const [err, setErr] = useState(null);
  useEffect(() => {
    supabase.rpc("mso_mocks", { p_subject: subject }).then(({ data, error }) => (error ? setErr(error.message) : setList(data || [])));
  }, [subject]);
  return (
    <div className={`practice spx mmk mso s-${subject}`}>
      <MockHero tone={S.tone} ws={t(S.ws)} title={t(S.title)} sub={t(S.lead)}
        steps={S.steps.map(([n, l]) => ({ n, label: t(l) }))} />
      <ul className="mso-scale" aria-label={t("mso.scale")}>
        {[["A+", "70+"], ["A", "65–69,9"], ["B+", "60–64,9"], ["B", "55–59,9"], ["C+", "50–54,9"], ["C", "46–49,9"]].map(([l, r]) => (
          <li key={l}><b>{l}</b><span>{r}</span></li>
        ))}
      </ul>
      {err && <p className="err">{err}</p>}
      {!list && !err && <ul className="spx-grid">{Array.from({ length: 6 }, (_, i) => <li key={i}><div className="spx-card skel" /></li>)}</ul>}
      {list && (
        <ul className="spx-grid">
          {list.map((m, i) => (
            <MockCard key={m.number} i={i} tone={S.tone} label={`${i + 1}-variant`} title={m.title} meta={t("mmk.meta", { q: m.nq || 45, m: m.minutes })}
              done={m.tries > 0 ? t("sp.f.solved") : null}
              best={m.tries > 0 ? <>{t("mso.best", { p: m.best, m: m.max || 100 })}</> : null}
              action={m.open ? t("mmk.resume") : m.tries ? t("mmk.again") : t("mmk.start")} to={`/mock/mso/${m.number}`}
              extra={m.last ? <Link className="mkc-review" to={`/mock/mso/r/${m.last}`}>{t("mmk.review")}</Link> : null} />
          ))}
        </ul>
      )}
    </div>
  );
}

// ---------- Savollar
function Options({ letters, opts, value, onPick, review }) {
  return (
    <div className={`msm-opts ${letters.length === 6 ? "six" : ""}`} role="radiogroup">
      {opts.map((o, j) => {
        const L = letters[j];
        let cls = value === L ? "on" : "";
        if (review) cls = L === review ? "right" : value === L ? "wrongpick" : "dim";
        return (
          <button key={L} type="button" role="radio" aria-checked={value === L} disabled={!!review} className={`msm-opt ${cls}`} onClick={() => onPick?.(L)}>
            <span className="msm-letter">{L}</span><Txt text={o} />
          </button>
        );
      })}
    </div>
  );
}

function Match({ q, value, onChange, review }) {
  const { t } = useI18n();
  const v = value || {};
  return (
    <div className="mso-match">
      <ol className="mso-mopts" type="A">
        {q.o.map((o, j) => <li key={j}><span className="msm-letter">{L6[j]}</span><Txt text={o} /></li>)}
      </ol>
      <div className="mso-mrows">
        {q.items.map((it, i) => {
          const k = String(i + 1); const right = review?.[k];
          return (
            <div key={k} className={`mso-mrow ${review ? (v[k] === right ? "ok" : "bad") : ""}`}>
              <p><b>{k}.</b> <Txt text={it} /></p>
              <div className="mso-mpick" role="radiogroup" aria-label={`${k}`}>
                {L6.slice(0, q.o.length).map((L) => {
                  let cls = v[k] === L ? "on" : "";
                  if (review) cls = L === right ? "right" : v[k] === L ? "wrongpick" : "dim";
                  return <button key={L} type="button" role="radio" aria-checked={v[k] === L} disabled={!!review} className={cls}
                                 onClick={() => onChange({ ...v, [k]: v[k] === L ? undefined : L })}>{L}</button>;
                })}
              </div>
            </div>
          );
        })}
      </div>
      {!review && <p className="muted mmk-small">{t("mso.matchHint")}</p>}
    </div>
  );
}

function OpenAns({ label, pts, value, onChange, review }) {
  const { t } = useI18n();
  const full = review && Number(review.s) >= Number(pts) - 1e-9;
  const zero = review && !(Number(review.s) > 0);
  return (
    <div className={`mmk-part ${review ? (full ? "ok" : zero ? "bad" : "half") : ""}`}>
      <div className="mso-ph"><Txt as="p" className="mmk-pq" text={label} /><span className="mso-pts">{fmtB(pts)} {t("mso.b")}</span></div>
      {review ? (
        <div className="mso-rev">
          <p><small>{t("mmk.yours")}</small>{value?.trim() ? <Txt text={value} /> : "—"}</p>
          <p><small>{t("mso.model")}</small><Txt text={review.k} /></p>
          <p className="mso-got"><b>{fmtB(review.s)} / {fmtB(pts)}</b>{review.f ? <span> · {review.f}</span> : null}</p>
        </div>
      ) : (
        <textarea className="mso-ta sm" rows={2} value={value || ""} maxLength={600} placeholder={t("mso.ph")} aria-label={label}
          onChange={(e) => onChange(e.target.value)} />
      )}
    </div>
  );
}

function Essay({ q, value, onChange, review, fb }) {
  const { t } = useI18n();
  const n = words(value);
  return (
    <div className="mso-essay">
      <div className="mso-sit"><Txt as="div" text={q.q} /></div>
      <ul className="mso-rules">
        {["r1", "r2", "r3", "r4"].map((r) => <li key={r}>{t(`mso.e.${r}`)}</li>)}
      </ul>
      {review ? (
        <div className="mso-etext"><Txt as="div" text={value || "—"} /></div>
      ) : (
        <textarea className="mso-ta" rows={16} value={value || ""} maxLength={8000} placeholder={t("mso.ePh")} aria-label={t("mso.e.title")}
          onChange={(e) => onChange(e.target.value)} />
      )}
      <p className={`mso-wc ${n > 0 && n < 100 ? "low" : ""}`}>{t("mso.wc", { n })}{n > 0 && n < 100 ? ` · ${t("mso.wcLow")}` : ""}</p>
      {fb && <EssayFb fb={fb} total={review?.essay} />}
    </div>
  );
}

function EssayFb({ fb, total }) {
  const { t } = useI18n();
  return (
    <div className="mso-efb">
      <div className="mso-efb-h"><b>{fmtB(total)} / 24</b><span>{t("mso.e.score")}</span></div>
      {fb.offtopic && <p className="err">{t("mso.e.off")}</p>}
      {fb.summary && <p>{fb.summary}</p>}
      {fb.c?.length === 12 && (
        <ol className="mso-crit">
          {CRIT.map((c, i) => (
            <li key={c}><span>{t(`mso.c.${c}`)}</span><i aria-hidden="true"><em style={{ width: `${(fb.c[i] / 2) * 100}%` }} /></i><b>{fmtB(fb.c[i])}</b></li>
          ))}
        </ol>
      )}
      <div className="mso-efb-cols">
        {fb.strengths?.length > 0 && <div><h4>{t("mso.e.good")}</h4><ul>{fb.strengths.map((s, i) => <li key={i}>{s}</li>)}</ul></div>}
        {fb.improvements?.length > 0 && <div><h4>{t("mso.e.better")}</h4><ul>{fb.improvements.map((s, i) => <li key={i}>{s}</li>)}</ul></div>}
      </div>
      {fb.fixes?.length > 0 && (
        <div className="mso-fixes"><h4>{t("mso.e.fixes")}</h4>
          {fb.fixes.map((x, i) => <p key={i}><s>{x.from}</s> → <b>{x.to}</b></p>)}
        </div>
      )}
    </div>
  );
}

// Yozma masala (Biologiya 41–43): har bir band uchun yechim yoziladi, AI usul va hisob bo'yicha baholaydi
function Task({ q, value, onChange, it }) {
  const { t } = useI18n();
  const v = value || {};
  return (
    <div className="msb-task">
      <Txt as="div" className="mso-ctx msb-stmt" text={q.q} />
      {(q.parts || []).map((p, i) => {
        const k = String(i + 1);
        const got = it ? Number(it.ps?.[i] || 0) : null;
        const cls = it ? (got >= Number(p.pts) - 1e-9 ? "ok" : got > 0 ? "half" : "bad") : "";
        return (
          <div key={k} className={`mmk-part msb-part ${it?.ai ? cls : ""}`}>
            <div className="mso-ph"><Txt as="p" className="mmk-pq" text={`${k}) ${p.q}`} /><span className="mso-pts">{fmtB(p.pts)} {t("mso.b")}</span></div>
            {it ? (
              <div className="mso-rev">
                <p><small>{t("mmk.yours")}</small>{String(v[k] || "").trim() ? <Txt as="span" className="msb-sol" text={v[k]} /> : "—"}</p>
                <p><small>{t("mso.model")}</small><Txt text={it.ks?.[i]} /></p>
                {it.ai && <p className="mso-got"><b>{fmtB(got)} / {fmtB(p.pts)}</b>{it.fs?.[i] ? <span> · {it.fs[i]}</span> : null}</p>}
              </div>
            ) : (
              <textarea className="mso-ta msb-ta" rows={5} value={v[k] || ""} maxLength={1500} placeholder={t("msb.ph")} aria-label={`${t("msb.part")} ${k}`}
                onChange={(e) => onChange({ ...v, [k]: e.target.value })} />
            )}
          </div>
        );
      })}
    </div>
  );
}

function Passage({ p }) {
  const { t } = useI18n();
  if (!p) return null;
  return (
    <article className={`mso-pass k-${p.kind}`}>
      <p className="mso-pk">{t(KIND[p.kind] || "mso.k.matn")}</p>
      {p.title && <h3>{p.title}</h3>}
      <Txt as="div" className={p.kind === "gazal" || p.kind === "sher" ? "mso-verse" : "mso-prose"} text={p.text} />
      {p.src && <p className="mso-src">{p.src}</p>}
    </article>
  );
}

function Question({ q, ans, setAns, it, essayFb, result }) {
  if (q.t === "essay") return <Essay q={q} value={ans} onChange={setAns} review={it ? result : null} fb={essayFb} />;
  if (q.t === "task") return <div className="mmk-q"><Task q={q} value={ans} onChange={setAns} it={it} /></div>;
  return (
    <div className="mmk-q">
      <Txt as="p" className="msm-q" text={q.q} />
      {q.ctx && <Txt as="div" className="mso-ctx" text={q.ctx} />}
      {q.t === "mc" && <Options letters={q.o.length === 6 ? L6 : L4} opts={q.o} value={ans} onPick={setAns} review={it?.a} />}
      {q.t === "match" && <Match q={q} value={ans} onChange={setAns} review={it?.a} />}
      {q.t === "open" && (
        <>
          <OpenAns label={`a) ${q.pa}`} pts={q.pts?.[0]} value={ans?.a} onChange={(v) => setAns({ ...(ans || {}), a: v })}
            review={it && { s: it.sa, k: it.ka, f: it.fa }} />
          <OpenAns label={`b) ${q.pb}`} pts={q.pts?.[1]} value={ans?.b} onChange={(v) => setAns({ ...(ans || {}), b: v })}
            review={it && { s: it.sb, k: it.kb, f: it.fb }} />
        </>
      )}
    </div>
  );
}

// ---------- Imtihon
export function MsoMockPlayer() {
  const { n } = useParams();
  const nav = useNavigate();
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [st, setSt] = useState(null);
  const [err, setErr] = useState(null);
  const [stage, setStage] = useState("check"); // check | exam | sending
  const [answers, setAnswers] = useState({});
  const [cur, setCur] = useState(0);
  const [left, setLeft] = useState(null);
  const [confirm, setConfirm] = useState(false);
  const [saveState, setSaveState] = useState("");
  const offset = useRef(0);
  const dirty = useRef(false);
  const ansRef = useRef({});
  const paneRef = useRef(null);
  ansRef.current = answers;

  useEffect(() => {
    supabase.rpc("mso_mock_start", { p_number: Number(n) }).then(({ data, error }) => {
      if (error) { setErr(error.message); return; }
      offset.current = new Date(data.now).getTime() - Date.now();
      setSt(data); setAnswers(data.answers || {});
      if (data.answers && Object.keys(data.answers).length) setStage("exam");
    });
  }, [n]);

  const save = useCallback(async () => {
    if (!st || !dirty.current) return;
    dirty.current = false; setSaveState("saving");
    const { error } = await supabase.rpc("mso_mock_save", { p_attempt: st.attempt, p_answers: ansRef.current });
    setSaveState(error ? "error" : "saved");
    if (error) dirty.current = true;
  }, [st]);
  useEffect(() => { const id = setInterval(save, 5000); return () => clearInterval(id); }, [save]);

  const finish = useCallback(async () => {
    if (!st) return;
    setStage("sending"); setConfirm(false);
    const { data, error } = await supabase.rpc("mso_mock_finish", { p_attempt: st.attempt, p_answers: ansRef.current });
    exitFs();
    if (error) { setErr(error.message); setStage("exam"); return; }
    if (data?.xp) refreshProfile?.();
    nav(`/mock/mso/r/${st.attempt}`, { replace: true, state: { fresh: true } });
  }, [st, nav, refreshProfile]);

  useEffect(() => {
    if (!st || stage !== "exam") return;
    const tick = () => {
      const s = (new Date(st.deadline).getTime() - (Date.now() + offset.current)) / 1000;
      setLeft(s);
      if (s <= 0) finish();
    };
    tick(); const id = setInterval(tick, 1000); return () => clearInterval(id);
  }, [st, stage, finish]);

  useEffect(() => {
    const before = (e) => { if (stage === "exam") { save(); e.preventDefault(); e.returnValue = ""; } };
    window.addEventListener("beforeunload", before); return () => window.removeEventListener("beforeunload", before);
  }, [stage, save]);

  const qs = st?.questions || [];
  const q = qs[cur];
  // Bir matnga oid savollarga o'tganda matn o'rni saqlanadi, yangi matnda boshiga qaytadi
  const pid = q?.p || null;
  useEffect(() => { paneRef.current?.scrollTo?.({ top: 0 }); }, [pid]);

  const setAns = (key) => (v) => { dirty.current = true; setSaveState(""); setAnswers((a) => ({ ...a, [key]: v })); };
  const done = useMemo(() => qs.filter((x) => answered(x, answers[String(x.n)])).length, [qs, answers]);
  const go = (i) => { save(); setCur(i); window.scrollTo({ top: 0 }); };

  if (err && !st) return <div className="mmk-page"><p className="err">{err}</p><Link to="/mock" className="msm-btn ghost">{t("mmk.back")}</Link></div>;
  if (!st) return <div className="mmk-page"><div className="loader" /></div>;
  const S = SUBJ[st.subject] || SUBJ.ona;

  if (stage === "check") {
    return (
      <div className="practice pt pt-reading mmk-check">
        <header className={`spx-hero t-${S.tone} pt-hero`}>
          <HeroDecor tone={S.tone} mark="MOCK" />
          <div className="spx-hero-txt">
            <Link to="/mock" className="spx-ws">← {t("mmk.back")}</Link>
            <h1>{st.title} · {t(S.ws)}</h1>
            <div className="pt-chips">
              <span><small>{t("rt.questions")}</small>{qs.length}</span>
              <span><small>{t("sp.min")}</small>{Math.max(0, Math.round((new Date(st.deadline) - new Date(st.now)) / 60000))}</span>
              <span><small>{t("mso.max")}</small>{st.max || 100}</span>
            </div>
          </div>
        </header>
        <ExamCheck section="reading" startLabel={t("mmk.go")} onStart={() => setStage("exam")} info={<p>{t(S.rules)}</p>} />
      </div>
    );
  }

  const passage = pid ? st.passages?.[pid] : null;
  const warn = left != null && left < 900;
  const typeLabel = q.t === "mc" ? (q.o.length === 6 ? t("mst.t2") : t("mmk.t1")) : q.t === "match" ? t("mso.t2") : q.t === "open" ? t("mso.t3") : q.t === "task" ? t("msb.t5") : t("mso.t4");
  return (
    <div className={`mmk-exam mso-exam s-${S.tone}`}>
      <FsGuard />
      <header className="mmk-top">
        <div className="mmk-title"><b>{st.title}</b><span className="muted">{t("mmk.progress", { a: done, n: qs.length })}</span></div>
        <div className={`mmk-timer ${warn ? "warn" : ""}`} role="timer" aria-live={warn ? "polite" : "off"}>{left == null ? "…" : fmtTime(left)}</div>
        <div className="mmk-topr">
          <span className={`mmk-save ${saveState}`}>{saveState === "saving" ? t("mmk.saving") : saveState === "saved" ? t("mmk.saved") : saveState === "error" ? t("mmk.saveErr") : ""}</span>
          <button className="msm-btn" onClick={() => { save(); setConfirm(true); }} disabled={stage === "sending"}>{t("mmk.finish")}</button>
        </div>
      </header>
      <div className={`mmk-main ${passage ? "with-pass" : ""}`}>
        {passage && <aside className="msm-card mso-pane" ref={paneRef} aria-label={t("mso.text")}><Passage p={passage} /></aside>}
        <section className="msm-card mmk-card-q" aria-live="polite">
          <div className="mmk-qhead">
            <span className="msm-pqn">{q.n}</span>
            <span className="muted">{typeLabel}</span>
            <span className="mso-pts">{fmtB(qMax(q))} {t("mso.b")}</span>
          </div>
          <Question key={q.n} q={q} ans={answers[String(q.n)]} setAns={setAns(String(q.n))} />
          <div className="mmk-nav">
            <button className="msm-btn ghost" disabled={cur === 0} onClick={() => go(cur - 1)}>{t("mmk.prev")}</button>
            {cur < qs.length - 1
              ? <button className="msm-btn" onClick={() => go(cur + 1)}>{t("mmk.next")}</button>
              : <button className="msm-btn" onClick={() => { save(); setConfirm(true); }}>{t("mmk.finish")}</button>}
          </div>
        </section>
        <aside className="msm-card mmk-side" aria-label={t("mmk.map")}>
          <p className="mmk-side-h">{t("mmk.map")}</p>
          <div className="mmk-dots">
            {qs.map((x, i) => (
              <button key={x.n} className={`mmk-dot ${i === cur ? "cur" : ""} ${answered(x, answers[String(x.n)]) ? "done" : ""} ${x.t !== "mc" ? "alt" : ""}`}
                onClick={() => go(i)} aria-label={`${x.n}`} aria-current={i === cur}>{x.n}</button>
            ))}
          </div>
          <p className="muted mmk-small">{t(S.legend || "mso.legend")}</p>
        </aside>
      </div>
      {err && <p className="err">{err}</p>}
      {(confirm || stage === "sending") && (
        <div className="rt-modal" role="dialog" aria-modal="true">
          <div className="rt-modal-box">
            <h3>{t("mmk.confirmT")}</h3>
            <p>{t("mmk.confirmX", { a: done, n: qs.length })}</p>
            <div className="rt-modal-actions">
              <button className="msm-btn ghost" onClick={() => setConfirm(false)} disabled={stage === "sending"}>{t("mmk.keep")}</button>
              <button className="msm-btn" onClick={finish} disabled={stage === "sending"}>{stage === "sending" ? t("mmk.sending") : t("mmk.finish")}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

// ---------- Natija va tahlil
export function MsoMockReview() {
  const { id } = useParams();
  const { t } = useI18n();
  const [d, setD] = useState(null);
  const [err, setErr] = useState(null);
  const [only, setOnly] = useState(false);
  const [ai, setAi] = useState("idle"); // idle | busy | failed | limit
  const asked = useRef(false);

  const load = useCallback(() => supabase.rpc("mso_mock_review", { p_attempt: id })
    .then(({ data, error }) => (error ? setErr(error.message) : data ? setD(data) : setErr(t("mmk.notFound")))), [id, t]);
  useEffect(() => { load(); }, [load]);

  const grade = useCallback(async () => {
    setAi("busy");
    const { data, error } = await supabase.functions.invoke("speaking-ai", { body: { action: "mso_grade", attempt_id: id } });
    if (error || data?.error) {
      let code = data?.error;
      try { code = code || (await error?.context?.json?.())?.error; } catch { /* */ }
      setAi(code === "daily_limit" ? "limit" : "failed");
      return;
    }
    setAi("idle"); load();
  }, [id, load]);

  useEffect(() => {
    if (d?.result?.ai === "pending" && !asked.current) { asked.current = true; grade(); }
  }, [d, grade]);

  if (err) return <div className="msm"><p className="err">{err}</p><Link to="/mock" className="msm-btn ghost">{t("mmk.back")}</Link></div>;
  if (!d) return <div className="msm"><div className="loader" /></div>;
  const r = d.result; const items = r.items || {};
  const S = SUBJ[d.subject] || SUBJ.ona;
  const max = Number(r.max) || 100;
  const cmax = Number(r.cmax) || 59.9;
  const wmax = d.questions.filter((q) => q.t === "task").reduce((a, q) => a + taskMax(q), 0);
  const omax = Math.round((max - cmax - wmax - (S.essay ? 24 : 0)) * 10) / 10;
  const okQ = (q) => {
    const it = items[String(q.n)];
    if (q.t === "essay") return (r.essay ?? 0) >= 18;
    if (q.t === "open") return it && Number(it.sa) + Number(it.sb) >= Number(it.pa) + Number(it.pb) - 1e-9;
    if (q.t === "task") return it && (it.ps || []).reduce((a, x) => a + Number(x), 0) >= taskMax(q) - 1e-9;
    return it?.ok;
  };
  const list = d.questions.filter((q) => !only || !okQ(q));
  const mins = Math.round((r.seconds || 0) / 60);
  const pending = r.ai === "pending" || r.ai === "failed";
  const pct = Math.min(100, Math.max(0, ((Number(r.total) || 0) / max) * 100));
  return (
    <div className={`msm mmk mso s-${d.subject || "ona"}`}>
      <p className="msm-kicker"><Link to="/mock">{t(S.title)}</Link> · {d.title}</p>
      <h1 className="msm-h1">{t("mmk.result")}</h1>
      <div className="msm-card mmk-score mso-score">
        <div className="mso-score-top">
          <div className="mmk-big"><b>{fmtB(r.total)}</b><span>/ {max}</span></div>
          <div className={`mso-level ${r.level ? "" : "none"}`}>
            <b>{r.level || "—"}</b>
            <span>{r.level ? t("mso.levelEst", { p: fmtB(r.p75) }) : t("mso.noLevel", { p: fmtB(r.p75) })}</span>
          </div>
        </div>
        <div className="mmk-bar" aria-hidden="true"><i style={{ width: `${pct}%` }} /></div>
        <div className="mmk-stats">
          <span><b>{fmtB(r.closed)}</b> / {fmtB(cmax)} {t("mso.sClosed")}</span>
          <span><b>{pending ? "…" : fmtB(r.open)}</b> / {fmtB(omax)} {t("mso.sOpen")}</span>
          {wmax > 0 && <span><b>{pending ? "…" : fmtB(r.written)}</b> / {fmtB(wmax)} {t("msb.sWritten")}</span>}
          {S.essay && <span><b>{pending && r.essay == null ? "…" : fmtB(r.essay)}</b> / 24 {t("mso.sEssay")}</span>}
          <span><b>{mins}</b> {t("mmk.min")}</span>
        </div>
        {pending && (
          <div className={`mso-ai ${ai}`} role="status">
            {ai === "busy" ? <><span className="mso-spin" aria-hidden="true" />{t(S.ai || (S.essay ? "mso.aiBusy" : "mst.aiBusy"))}</>
              : ai === "limit" ? t("mso.aiLimit")
              : <>{t("mso.aiFail")} <button className="msm-btn sm" onClick={grade}>{t("mso.aiRetry")}</button></>}
          </div>
        )}
        {(r.xp > 0 || r.gems > 0) && <p className="mmk-reward">+{r.xp} XP{r.gems ? ` · +${r.gems} 💎` : ""}</p>}
        <p className="muted mmk-small">{t(S.note || "mso.note")}</p>
      </div>
      <div className="mmk-revbar">
        <h2>{t("mmk.analysis")}</h2>
        <label className="mmk-only"><input type="checkbox" checked={only} onChange={(e) => setOnly(e.target.checked)} /> {t("mmk.onlyWrong")}</label>
      </div>
      <ol className="mmk-revlist">
        {list.map((q, i) => {
          const it = items[String(q.n)] || (q.t === "essay" ? {} : null);
          const ok = okQ(q);
          const prev = list[i - 1];
          const showPass = q.p && (!prev || prev.p !== q.p);
          const got = q.t === "open" ? Number(it?.sa || 0) + Number(it?.sb || 0) : q.t === "essay" ? r.essay
            : q.t === "task" ? (it?.ps || []).reduce((a, x) => a + Number(x), 0) : it?.got;
          const qmax = qMax(q);
          const waiting = ((q.t === "open" || q.t === "task") && !it?.ai && pending) || (q.t === "essay" && r.essay == null);
          return (
            <li key={q.n} className={`msm-card msm-pq ${waiting ? "wait" : ok ? "ok" : Number(got) > 0 ? "half" : "bad"}`}>
              {showPass && <details className="mso-revpass"><summary>{t("mso.showText")}</summary><Passage p={d.passages?.[q.p]} /></details>}
              <div className="mmk-qhead">
                <span className="msm-pqn">{q.n}</span>
                <span className={`mmk-tag ${waiting ? "" : ok ? "ok" : "bad"}`}>{waiting ? t("mso.checking") : `${fmtB(got)} / ${fmtB(qmax)} ${t("mso.b")}`}</span>
              </div>
              <Question q={q} ans={d.answers?.[String(q.n)]} it={it} essayFb={q.t === "essay" ? r.essay_fb : null} result={r} />
              {it?.s && (
                <details className="msm-sol" open={!ok}>
                  <summary>{t("mmk.solution")}</summary>
                  <Txt as="div" className="mmk-soltext" text={it.s} />
                </details>
              )}
            </li>
          );
        })}
      </ol>
      <p><Link className="msm-btn" to="/mock">{t("mmk.back")}</Link></p>
    </div>
  );
}
