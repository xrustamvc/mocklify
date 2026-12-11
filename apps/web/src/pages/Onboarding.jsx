import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import AuthShell from "../components/AuthShell";
import { RoleOption } from "./Auth";

const GOALS = [
  { id: "exam", title: "Sertifikatga tayyorlanish", text: "IELTS, CEFR, Milliy sertifikat, SAT, DTM" },
  { id: "language", title: "Til o'rganish", text: "Ingliz, rus va koreys tillari" },
  { id: "subject", title: "Fanlarni o'rganish", text: "Matematika, fizika, kimyo va boshqalar" },
];

export default function Onboarding() {
  const { session, profile, refreshProfile } = useAuth();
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
      <h2 className="auth-title">{firstName ? `Salom, ${firstName}` : "Salom"}</h2>
      <p className="auth-sub">Ikki savol, keyin darslarni boshlaysiz.</p>

      <fieldset className="role">
        <legend>Siz kimsiz?</legend>
        <RoleOption value="student" current={role} onPick={setRole} title="O'quvchi"
                    text="O'rganaman va imtihonga tayyorlanaman" disabled={profile?.role === "teacher"} />
        <RoleOption value="teacher" current={role} onPick={setRole} title="O'qituvchi"
                    text="Guruh ochaman va vazifa beraman" />
      </fieldset>
      {role === "teacher" && (
        <div className="alert ok">
          O'qituvchi hisobi admin tasdiqlagach faollashadi. Ungacha platformadan o'quvchi sifatida foydalanasiz.
        </div>
      )}

      <fieldset className="goals">
        <legend>Nimaga tayyorlanyapsiz? <small>Bir nechtasini tanlash mumkin</small></legend>
        {GOALS.map((g) => {
          const on = picked.includes(g.id);
          return (
            <label key={g.id} className={`goal-opt ${on ? "on" : ""}`}>
              <input type="checkbox" checked={on} onChange={() => toggle(g.id)} />
              <span className="check" aria-hidden="true" />
              <span><b>{g.title}</b><small>{g.text}</small></span>
            </label>
          );
        })}
      </fieldset>

      <button className="submit-btn" disabled={!picked.length || busy} onClick={finish}>
        {busy ? "Saqlanmoqda..." : "Boshlash"}
      </button>
    </AuthShell>
  );
}
