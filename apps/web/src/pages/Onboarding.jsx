import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import AuthShell from "../components/AuthShell";
import { RoleOption } from "./Auth";

const GOALS = ["exam", "language", "subject"];

export default function Onboarding() {
  const { session, profile, refreshProfile } = useAuth();
  const { t } = useI18n();
  const [picked, setPicked] = useState(["exam"]);
  const [role, setRole] = useState(profile?.role === "teacher" ? "teacher" : "student");
  const [busy, setBusy] = useState(false);
  const navigate = useNavigate();

  const toggle = (id) => setPicked((p) => (p.includes(id) ? p.filter((x) => x !== id) : [...p, id]));
  const firstName = profile?.full_name?.split(" ")[0];

  async function finish() {
    setBusy(true);
    const uid = session.user.id;
    // Google orqali kirganlar rolni shu yerda tanlaydi
    if (role === "teacher" && profile?.role === "student") await supabase.rpc("request_teacher_role");
    await supabase.from("user_goals").delete().eq("user_id", uid);
    if (picked.length) await supabase.from("user_goals").insert(picked.map((goal) => ({ user_id: uid, goal })));
    await supabase.from("profiles").update({ onboarded: true }).eq("id", uid);
    await refreshProfile();
    navigate("/daily", { replace: true });
  }

  return (
    <AuthShell>
      <h2 className="auth-title">{firstName ? t("ob.hi", { name: firstName }) : t("ob.hi.anon")}</h2>
      <p className="auth-sub">{t("ob.sub")}</p>

      <fieldset className="role">
        <legend>{t("auth.role")}</legend>
        <RoleOption value="student" current={role} onPick={setRole} title={t("auth.student")}
                    text={t("auth.student.text")} disabled={profile?.role === "teacher"} />
        <RoleOption value="teacher" current={role} onPick={setRole} title={t("auth.teacher")} text={t("auth.teacher.text")} />
      </fieldset>
      {role === "teacher" && <div className="alert ok note">{t("ob.teacher.note")}</div>}

      <fieldset className="goals">
        <legend>{t("ob.goals")} <small>{t("ob.goals.hint")}</small></legend>
        {GOALS.map((g) => {
          const on = picked.includes(g);
          return (
            <label key={g} className={`goal-opt ${on ? "on" : ""}`}>
              <input type="checkbox" checked={on} onChange={() => toggle(g)} />
              <span className="check" aria-hidden="true" />
              <span><b>{t(`ob.${g}`)}</b><small>{t(`ob.${g}.text`)}</small></span>
            </label>
          );
        })}
      </fieldset>

      <button className="submit-btn" disabled={!picked.length || busy} onClick={finish}>
        {busy ? t("ob.saving") : t("ob.cta")}
      </button>
    </AuthShell>
  );
}
