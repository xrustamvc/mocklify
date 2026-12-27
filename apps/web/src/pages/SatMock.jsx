// SAT Full Mock: Reading and Writing (2 modul) → 10 daqiqa tanaffus → Math (2 modul) → 400–1600 ball.
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard } from "../components/ExamCheck";
import { exitFs } from "../lib/fullscreen";
import SatTest from "./SatTest";
import { HeroDecor, MockCard, MockHero } from "../components/MockCards";

const ORDER = ["rw", "math"];
const MIN = { rw: 64, math: 70 };

export default function SatMockList() {
  const { t } = useI18n();
  const [list, setList] = useState(null);
  const [open, setOpen] = useState(null);
  const load = () => supabase.rpc("sat_mocks").then(({ data }) => setList(data || []));
  useEffect(() => { load(); }, []);
  if (open) return <MockRun mock={open} onClose={() => { setOpen(null); load(); }} />;
  return (
    <div className="practice spx cm">
      <MockHero tone="all" ws={`Digital SAT · ${t("cf.change")}`} title="SAT Full Mock" sub={t("satm.sub")}
        steps={[{ label: "Reading and Writing", meta: `2 × 32 ${t("sp.min")}` }, { n: "⏸", label: t("satm.break"), meta: `10 ${t("sp.min")}` }, { n: 2, label: "Math", meta: `2 × 35 ${t("sp.min")}` }]} />
      {!list && <ul className="spx-grid">{Array.from({ length: 6 }, (_, i) => <li key={i}><div className="spx-card skel" /></li>)}</ul>}
      {list && list.length === 0 && <div className="empty">{t("cm.none")}</div>}
      {list?.length > 0 && (
        <ul className="spx-grid">
          {list.map((m, i) => (
            <MockCard key={m.number} i={i} label={`Mock ${m.number}`} title={m.exams.rw?.title || `Practice Test ${m.number}`}
              meta={`~2 h 15 min · 4 ${t("sat.modules")}${m.tries > 0 ? ` · ${t("cm.tries", { n: m.tries })}` : ""}`}
              done={m.best != null ? t("sp.f.solved") : null} best={m.best != null ? <>{t("sp.best")} <b>{m.best}</b>/1600</> : null}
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
  const [stage, setStage] = useState("check"); // check | rw | break | math | saving | done
  const [got, setGot] = useState({});
  const [final, setFinal] = useState(null);
  const [err, setErr] = useState(null);
  const [brk, setBrk] = useState(600);

  useEffect(() => {
    if (stage !== "break") return;
    const id = setInterval(() => setBrk((b) => (b <= 1 ? 0 : b - 1)), 1000);
    return () => clearInterval(id);
  }, [stage]);
  useEffect(() => { if (stage === "break" && brk === 0) setStage("math"); }, [brk, stage]);

  const testOf = (sec) => ({ id: mock.exams[sec]?.id, number: mock.number, title: mock.exams[sec]?.title, duration_min: MIN[sec], section: sec });
  const done = async (sec, data) => {
    const next = { ...got, [sec]: data }; setGot(next);
    if (sec === "rw") { setBrk(600); setStage("break"); return; }
    setStage("saving");
    const { data: res, error } = await supabase.rpc("finish_sat_mock", { p_number: mock.number, p_attempts: ORDER.map((s) => next[s]?.attempt_id).filter(Boolean) });
    exitFs();
    if (error) { setErr(error.message); setStage("done"); return; }
    refreshProfile(); setFinal(res); setStage("done");
  };
  const quit = () => { exitFs(); onClose(); };

  if (stage === "check") return (
    <div className="practice pt pt-rw">
      <header className="spx-hero t-rw pt-hero">
        <HeroDecor tone="rw" mark="SAT" />
        <div className="spx-hero-txt">
          <button type="button" className="spx-ws" onClick={onClose}>← {t("cm.back")}</button>
          <h1>SAT Full Mock {mock.number}</h1>
        </div>
      </header>
      <ExamCheck section="reading" onStart={() => setStage("rw")} startLabel={t("cm.go")} info={<p>{t("satm.intro")}</p>} />
    </div>
  );
  // Bitta FsGuard butun imtihon davomida (u yopilsa to'liq ekrandan chiqadi)
  const exam = stage === "rw" || stage === "math" || stage === "break" || stage === "saving";
  if (exam) return (
    <>
      <FsGuard />
      {(stage === "rw" || stage === "math") && <SatTest key={stage} test={testOf(stage)} mock onMockDone={(d) => done(stage, d)} onExitMock={quit} />}
      {stage === "break" && (
        <div className="sat-break">
          <h2>{t("satm.breakTitle")}</h2>
          <p>{t("satm.breakText")}</p>
          <div className="sat-break-clock" role="timer">{Math.floor(brk / 60)}:{String(brk % 60).padStart(2, "0")}</div>
          <p className="sat-break-rw">Reading and Writing: <b>{got.rw?.score}</b>/800</p>
          <button className="btn big primary" onClick={() => setStage("math")}>{t("satm.resume")}</button>
        </div>
      )}
      {stage === "saving" && <div className="sat-wait" role="status"><div className="sat-wait-ring" aria-hidden="true" /><h2>{t("sat.scoring")}</h2></div>}
    </>
  );
  return (
    <div className="practice sat-mock-done">
      {err ? <div className="alert error">{err}</div> : (
        <>
          <p className="sat-mock-label">SAT Full Mock {mock.number}</p>
          <div className="sat-total"><b>{final?.overall}</b><span>400–1600</span></div>
          <div className="sat-res-stats">
            <div><b>{final?.scores?.rw}</b><span>Reading and Writing</span></div>
            <div><b>{final?.scores?.math}</b><span>Math</span></div>
            {(final?.xp > 0 || final?.gems > 0) && <div><b>+{final.xp} XP{final.gems ? ` · +${final.gems} 💎` : ""}</b><span>{t("sat.reward")}</span></div>}
          </div>
          <p className="sat-mock-note">{t("satm.note")}</p>
        </>
      )}
      <button className="btn big primary" onClick={onClose}>{t("cm.back")}</button>
    </div>
  );
}
