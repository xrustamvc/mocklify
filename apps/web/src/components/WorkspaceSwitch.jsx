// Profilda: qaysi imtihonga tayyorlanish (Section Practice va Full Mock shunga qarab o'zgaradi)
import { useEffect, useRef, useState } from "react";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import { setWorkspace, useWorkspace } from "../lib/workspace";

export const OPTS = [
  { id: "ielts", name: "IELTS", color: "#E5484D", d: "ws.ielts" },
  { id: "cefr", name: "CEFR (Multilevel)", color: "#2F5BEA", d: "ws.cefr" },
  { id: "sat", name: "Digital SAT", color: "#0F766E", d: "ws.sat" },
  { id: "msmath", name: "Milliy sertifikat · Matematika", color: "#1E3A8A", d: "ws.msmath" },
  { id: "msona", name: "Milliy sertifikat · Ona tili", color: "#9F1D4A", d: "ws.msona" },
  { id: "mstarix", name: "Milliy sertifikat · Tarix", color: "#8A5A16", d: "ws.mstarix" },
  { id: "msbio", name: "Milliy sertifikat · Biologiya", color: "#2E7D4F", d: "ws.msbio" },
  { id: "mshuquq", name: "Milliy sertifikat · Huquq", color: "#1F3A6B", d: "ws.mshuquq" },
  { id: "msfizika", name: "Milliy sertifikat · Fizika", color: "#0E6E8C", d: "ws.msfizika" },
];

export function WorkspaceSwitch() {
  const { t } = useI18n();
  const { refreshProfile } = useAuth();
  const ws = useWorkspace();
  const [busy, setBusy] = useState(null);
  const box = useRef(null);
  useEffect(() => { if (window.location.hash === "#ws") box.current?.scrollIntoView({ behavior: "smooth", block: "center" }); }, []);
  const pick = async (id) => {
    if (id === ws || busy) return;
    setBusy(id);
    if (await setWorkspace(id)) await refreshProfile();
    setBusy(null);
  };
  return (
    <section className="ws-box" id="ws" ref={box} aria-labelledby="ws-title">
      <div className="ws-head">
        <h2 id="ws-title">{t("ws.title")}</h2>
        <p>{t("ws.sub")}</p>
      </div>
      <div className="ws-opts" role="radiogroup">
        {OPTS.map((o) => (
          <button key={o.id} type="button" role="radio" aria-checked={ws === o.id} className={`ws-opt${ws === o.id ? " on" : ""}`} style={{ "--wc": o.color }} onClick={() => pick(o.id)} disabled={!!busy}>
            <span className="ws-dot" aria-hidden="true">{ws === o.id ? "✓" : ""}</span>
            <b>{o.name}</b>
            <small>{t(o.d)}</small>
            {busy === o.id && <span className="ws-spin" aria-hidden="true" />}
          </button>
        ))}
      </div>
    </section>
  );
}
