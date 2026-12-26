import { useState } from "react";
import { useI18n } from "../lib/i18n";
import { CertSample, Flag, SubjectIcon } from "./PickVisuals";

// "Nima qilmoqchisiz?" — har bir yo'nalish kartochkasi tepasida o'z ko'rinishi:
// tillar — bayroqlar, sertifikat — namuna shablonlar, fanlar — belgilar, DTM — natija varaqasi, o'qituvchi — guruh ro'yxati.

const GREET = [["en", "Hello"], ["ru", "Привет"], ["ko", "안녕하세요"], ["tr", "Merhaba"], ["de", "Hallo"], ["fr", "Bonjour"]];

function Visual({ g, t }) {
  if (g === "language") return (
    <div className="gv gv-lang">
      {GREET.map(([c, w], i) => <span key={c} className="gv-greet" style={{ "--k": i }}><Flag code={c} />{w}</span>)}
    </div>
  );
  if (g === "certificate") return (
    <div className="gv gv-cert">
      <span className="gv-sheet back"><CertSample id="sat" name="SAT" /></span>
      <span className="gv-sheet mid"><CertSample id="cefr" name="CEFR" /></span>
      <span className="gv-sheet front"><CertSample id="ielts" name="IELTS" /></span>
    </div>
  );
  if (g === "subject") return (
    <div className="gv gv-subj">
      {[["math", "ob.ex.math"], ["physics", "ob.ex.physics"], ["chemistry", "ob.ex.chem"], ["biology", "ob.ex.bio"]].map(([k, key], i) => (
        <span key={k} className="gv-tile" style={{ "--k": i }}><SubjectIcon id={k} /><small>{t(key)}</small></span>
      ))}
    </div>
  );
  if (g === "dtm") return (
    <div className="gv gv-sheetcard">
      <div className="gv-paper">
        <div className="gv-paper-hd"><small>{t("ob.ex.total")}</small><b>189.4</b></div>
        {[["ob.ex.math", 92], ["ob.ex.mt", 84], ["ob.ex.hist", 71]].map(([key, p], i) => (
          <div key={key} className="gv-row" style={{ "--k": i, "--p": `${p}%` }}><span>{t(key)}</span><i><u /></i><em>{p}%</em></div>
        ))}
      </div>
    </div>
  );
  return (
    <div className="gv gv-sheetcard">
      <div className="gv-paper">
        <div className="gv-paper-hd"><small>{t("ob.ex.group")}</small><b>24</b></div>
        {[["Aziza", 92], ["Bekzod", 76], ["Dilnoza", 64]].map(([n, p], i) => (
          <div key={n} className="gv-row stu" style={{ "--k": i, "--p": `${p}%` }}><span><b className="gv-av">{n[0]}</b>{n}</span><i><u /></i><em>{p}%</em></div>
        ))}
      </div>
    </div>
  );
}

function Card({ g, i, onPick, picking }) {
  const { t } = useI18n();
  return (
    <button type="button" className={`gk gk-${g}${picking === g ? " picking" : ""}${picking && picking !== g ? " away" : ""}`}
      style={{ "--i": i }} onClick={() => onPick(g)} disabled={!!picking}>
      <Visual g={g} t={t} />
      <span className="gk-body">
        <span className="gk-text">
          <b className="gk-title">{t(`ob.g.${g}`)}</b>
          <span className="gk-sub">{t(`ob.g.${g}.text`)}</span>
        </span>
        <span className="gk-arrow" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
        </span>
      </span>
    </button>
  );
}

export default function GoalCards({ goals, onPick }) {
  const [picking, setPicking] = useState(null);
  const pick = (g) => {
    setPicking(g);
    const still = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
    setTimeout(() => onPick(g), still ? 0 : 320);
  };
  return (
    <div className="gk-list">
      {goals.map((g, i) => <Card key={g} g={g} i={i} onPick={pick} picking={picking} />)}
    </div>
  );
}
