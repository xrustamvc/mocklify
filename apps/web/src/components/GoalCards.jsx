import { useState } from "react";
import { useI18n } from "../lib/i18n";
import { ObIcon } from "./ObIcons";

// "Nima qilmoqchisiz?" — har bir yo'nalish uchun toza kartochka: belgi, nom, izoh va misollar.

const ICON = { language: "globe", certificate: "doc", subject: "calc", dtm: "building", teacher: "board" };
const EXAMPLES = {
  language: () => ["English", "Русский", "한국어", "Türkçe"],
  certificate: () => ["IELTS", "SAT", "CEFR", "Milliy sertifikat"],
  subject: (t) => [t("ob.ex.math"), t("ob.ex.physics"), t("ob.ex.chem")],
  dtm: (t) => [t("ob.ex.dtm1"), t("ob.ex.dtm2")],
  teacher: (t) => [t("ob.ex.t1"), t("ob.ex.t2")],
};

function Card({ g, i, onPick, picking }) {
  const { t } = useI18n();
  return (
    <button type="button" className={`gk gk-${g}${picking === g ? " picking" : ""}${picking && picking !== g ? " away" : ""}`}
      style={{ "--i": i }} onClick={() => onPick(g)} disabled={!!picking}>
      <span className="gk-top">
        <span className="gk-ico"><ObIcon name={ICON[g]} size={24} /></span>
        <span className="gk-arrow" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
        </span>
      </span>
      <span className="gk-text">
        <b className="gk-title">{t(`ob.g.${g}`)}</b>
        <span className="gk-sub">{t(`ob.g.${g}.text`)}</span>
      </span>
      <span className="gk-tags">{EXAMPLES[g](t).map((x) => <span key={x}>{x}</span>)}</span>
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
