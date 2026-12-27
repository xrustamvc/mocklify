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
import { HeroDecor, MockCard, MockHero } from "../components/MockCards";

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
    <div className="practice spx cm">
      <MockHero tone="rw" ws={`CEFR (Multilevel) · ${t("cf.change")}`} title="CEFR Full Mock" sub={t("cm.sub")}
        steps={ORDER.map((s) => ({ label: t(`sp.${s}`), meta: `${MIN[s]} ${t("sp.min")}` }))} />
      {!list && <ul className="spx-grid">{Array.from({ length: 6 }, (_, i) => <li key={i}><div className="spx-card skel" /></li>)}</ul>}
      {list && list.length === 0 && <div className="empty">{t("cm.none")}</div>}
      {list?.length > 0 && (
        <ul className="spx-grid">
          {list.map((m, i) => (
            <MockCard key={m.number} i={i} label={`Mock ${m.number}`} title={`${m.exams.listening?.title || ""} · ${m.exams.reading?.title || ""}`}
              meta={`~3 h · 4 ${t("cf.parts")}${m.tries > 0 ? ` · ${t("cm.tries", { n: m.tries })}` : ""}`}
              done={m.best != null ? lvl(m.best) : null} best={m.best != null ? <><b>{m.best}</b>/75</> : null}
              action={m.best != null ? t("sp.again") : t("sp.go")} onClick={() => setOpen(m)} />
          ))}
        </ul>
      )}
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
    <div className="practice pt pt-listening">
      <header className="spx-hero t-all pt-hero">
        <HeroDecor tone="all" mark="CEFR" />
        <div className="spx-hero-txt">
          <button type="button" className="spx-ws" onClick={onClose}>← {t("cm.back")}</button>
          <h1>CEFR Full Mock {mock.number}</h1>
        </div>
      </header>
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
