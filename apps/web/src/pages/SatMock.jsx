// SAT Full Mock: Reading and Writing (2 modul) → 10 daqiqa tanaffus → Math (2 modul) → 400–1600 ball.
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ExamCheck, { FsGuard } from "../components/ExamCheck";
import { exitFs } from "../lib/fullscreen";
import SatTest from "./SatTest";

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
    <div className="practice cm">
      <header className="sp-head">
        <h1>SAT Full Mock</h1>
        <p>{t("satm.sub")}</p>
        <Link to="/profile" className="sp-ws">Digital SAT · {t("cf.change")}</Link>
      </header>
      <div className="cm-flow" aria-hidden="true">
        <span className="cm-step k-rw"><b>1</b>Reading and Writing<small>2 × 32 {t("sp.min")}</small></span>
        <span className="cm-step k-break"><b>⏸</b>{t("satm.break")}<small>10 {t("sp.min")}</small></span>
        <span className="cm-step k-math"><b>2</b>Math<small>2 × 35 {t("sp.min")}</small></span>
      </div>
      {!list && <div className="loader" />}
      {list && list.length === 0 && <div className="empty">{t("cm.none")}</div>}
      <div className="cm-grid">
        {list?.map((m) => (
          <button key={m.number} className="cm-card" onClick={() => setOpen(m)}>
            <span className="cm-num">Mock {m.number}</span>
            <b>{m.exams.rw?.title}</b>
            <span className="cm-meta">~2 h 15 min · 4 {t("sat.modules")}{m.tries > 0 && <> · {t("cm.tries", { n: m.tries })}</>}</span>
            {m.best != null ? <span className="cm-best sat-best">{m.best}/1600</span> : <span className="cm-go">{t("cm.start")}</span>}
          </button>
        ))}
      </div>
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
    <div className="practice pt">
      <button className="back-link" onClick={onClose}>← {t("cm.back")}</button>
      <h1>SAT Full Mock {mock.number}</h1>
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
