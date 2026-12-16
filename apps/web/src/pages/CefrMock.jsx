// CEFR Full Mock: Listening → Reading → Writing → Speaking ketma-ket, bitta to'liq ekranda.
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard } from "../components/ExamCheck";
import { exitFs } from "../lib/fullscreen";
import Examiner from "../components/Examiner";
import { CefrPaper, CefrSpeaking, CefrWriting } from "./CefrTest";

const ORDER = ["listening", "reading", "writing", "speaking"];
const MIN = { listening: 45, reading: 60, writing: 60, speaking: 15 };
const lvl = (s) => (s >= 65 ? "C1" : s >= 51 ? "B2" : s >= 38 ? "B1" : "—");

export default function CefrMockList() {
  const { t } = useI18n();
  const [list, setList] = useState(null);
  const [open, setOpen] = useState(null);
  const load = () => supabase.rpc("cefr_mocks").then(({ data }) => setList(data || []));
  useEffect(() => { load(); }, []);
  if (open) return <MockRun mock={open} onClose={() => { setOpen(null); load(); }} />;
  return (
    <div className="practice cm">
      <header className="sp-head">
        <h1>CEFR Full Mock</h1>
        <p>{t("cm.sub")}</p>
        <Link to="/profile" className="sp-ws">CEFR (Multilevel) · {t("cf.change")}</Link>
      </header>
      <div className="cm-flow" aria-hidden="true">
        {ORDER.map((s, i) => <span key={s} className={`cm-step k-${s}`}><b>{i + 1}</b>{t(`sp.${s}`)}<small>{MIN[s]} {t("sp.min")}</small></span>)}
      </div>
      {!list && <div className="loader" />}
      {list && list.length === 0 && <div className="empty">{t("cm.none")}</div>}
      <div className="cm-grid">
        {list?.map((m) => (
          <button key={m.number} className="cm-card" onClick={() => setOpen(m)}>
            <span className="cm-num">Mock {m.number}</span>
            <b>{m.exams.listening?.title} · {m.exams.reading?.title}</b>
            <span className="cm-meta">~3 h · 4 {t("cf.parts")}{m.tries > 0 && <> · {t("cm.tries", { n: m.tries })}</>}</span>
            {m.best != null ? <span className={`cm-best l-${lvl(m.best)}`}>{m.best}/75 · {lvl(m.best)}</span> : <span className="cm-go">{t("cm.start")}</span>}
          </button>
        ))}
      </div>
    </div>
  );
}

function MockRun({ mock, onClose }) {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const [stage, setStage] = useState("check"); // check | <section> | break | done
  const [idx, setIdx] = useState(0);
  const [stream, setStream] = useState(null);
  const [got, setGot] = useState({});
  const [final, setFinal] = useState(null);
  const [err, setErr] = useState(null);
  useEffect(() => () => stream?.getTracks().forEach((tr) => tr.stop()), [stream]);

  const sec = ORDER[idx];
  const test = { id: mock.exams[sec]?.id, number: mock.number, title: mock.exams[sec]?.title, duration_min: MIN[sec], section: sec };

  const sectionDone = async (data) => {
    const next = { ...got, [sec]: data };
    setGot(next);
    if (idx + 1 < ORDER.length) { setIdx(idx + 1); setStage("break"); return; }
    setStage("saving");
    const ids = ORDER.map((s) => next[s]?.attempt_id).filter(Boolean);
    const { data: res, error } = await supabase.rpc("finish_cefr_mock", { p_number: mock.number, p_attempts: ids });
    exitFs();
    if (error) { setErr(error.message); setStage("done"); return; }
    refreshProfile();
    setFinal(res); setStage("done");
  };
  const quit = () => { exitFs(); onClose(); };

  if (stage === "check") return (
    <div className="practice pt">
      <button className="back-link" onClick={onClose}>← {t("cm.back")}</button>
      <h1>CEFR Full Mock {mock.number}</h1>
      <ExamCheck section="mock" stream={stream} setStream={setStream} startLabel={t("cm.startAll")} onStart={() => setStage("run")} info={<>
        <p>{t("cm.intro")}</p>
        <ol className="cf-wtasks">{ORDER.map((s) => <li key={s}><b>{t(`sp.${s}`)}</b><span>{MIN[s]} {t("sp.min")}</span></li>)}</ol>
      </>} />
    </div>
  );
  const guard = ["run", "break", "saving"].includes(stage);
  let body;
  if (stage === "break") body = (
    <div className="rt cm-break">
      <div className="cm-break-in">
        <Examiner state="speaking" level={0.3} size={110} />
        <p className="cm-done-tag">✓ {t(`sp.${ORDER[idx - 1]}`)} {t("cm.finished")}</p>
        <h2>{t("cm.next", { s: t(`sp.${sec}`) })}</h2>
        <p>{t("cm.nextText", { m: MIN[sec] })}</p>
        <div className="cm-progress">{ORDER.map((s, i) => <i key={s} className={i < idx ? "done" : i === idx ? "now" : ""} />)}</div>
        <button className="submit-btn" onClick={() => setStage("run")} autoFocus>{t("cm.continue")}</button>
      </div>
    </div>
  );
  else if (stage === "saving") body = <div className="rt cm-break"><div className="loader" /></div>;
  else if (stage === "run") body = sec === "listening" || sec === "reading"
    ? <CefrPaper key={sec} test={test} kind={sec} mock onDone={sectionDone} onExitMock={quit} />
    : sec === "writing"
      ? <CefrWriting key={sec} test={test} mock onDone={sectionDone} onExitMock={quit} />
      : <CefrSpeaking key={sec} test={test} mock mockStream={stream} onDone={sectionDone} onExitMock={quit} />;
  // FsGuard bitta joyda turadi, shunda bo'limlar almashganda to'liq ekran yopilmaydi
  if (guard) return <>{<FsGuard />}{body}</>;

  if (stage === "done") return (
    <div className="practice cm-result">
      {err && <div className="alert error">{err}</div>}
      {final && (
        <>
          <h1>CEFR Full Mock {mock.number}</h1>
          <div className="cm-overall">
            <div className={`cm-big l-${final.level}`}><b>{final.overall}</b><small>/75</small><span>{final.level}</span></div>
            <p>{t("cm.overallNote")}</p>
          </div>
          <div className="cm-secs">
            <div><small>{t("sp.listening")}</small><b>{final.scores.listening}/75</b><span>{lvl(final.scores.listening)}</span></div>
            <div><small>{t("sp.reading")}</small><b>{final.scores.reading}/75</b><span>{lvl(final.scores.reading)}</span></div>
            <div><small>{t("sp.writing")}</small><b>✓</b><span>{t("cm.submitted")}</span></div>
            <div><small>{t("sp.speaking")}</small><b>✓</b><span>{t("cm.submitted")}</span></div>
          </div>
          <div className="rt-scores">
            <div className="rt-score"><small>{t("rt.xp")}</small><b>+{final.xp}</b></div>
            {final.gems > 0 && <div className="rt-score gem"><small>{t("rt.gems")}</small><b>+{final.gems} 💎</b></div>}
          </div>
        </>
      )}
      <div className="rt-actions"><button className="submit-btn" onClick={onClose}>{t("cm.back")}</button></div>
    </div>
  );

}
