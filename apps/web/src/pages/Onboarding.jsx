import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";

const GOALS = [
  { id: "exam", emoji: "🏆", title: "Sertifikatga tayyorlanish", text: "IELTS, CEFR, Milliy sertifikat, SAT, DTM" },
  { id: "language", emoji: "🌍", title: "Til o'rganish", text: "Ingliz, rus, koreys tillari" },
  { id: "subject", emoji: "📚", title: "Fanlarni o'rganish", text: "Matematika, fizika, kimyo va boshqalar" },
];

export default function Onboarding() {
  const { session, profile, refreshProfile } = useAuth();
  const [picked, setPicked] = useState(["exam"]);
  const [role, setRole] = useState(profile?.role === "teacher" ? "teacher" : "student");
  const [busy, setBusy] = useState(false);
  const navigate = useNavigate();

  const toggle = (id) => setPicked((p) => (p.includes(id) ? p.filter((x) => x !== id) : [...p, id]));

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
    <div className="auth-page">
      <div className="auth-card wide">
        <h1>Salom{profile?.full_name ? `, ${profile.full_name.split(" ")[0]}` : ""}! 👋</h1>
        <p className="muted">Siz kimsiz?</p>
        <div className="role-pick">
          <button type="button" className={role === "student" ? "picked" : ""} onClick={() => setRole("student")}
                  disabled={profile?.role === "teacher"}>
            🎓 <b>O'quvchi</b><small>O'rganaman va imtihonga tayyorlanaman</small>
          </button>
          <button type="button" className={role === "teacher" ? "picked" : ""} onClick={() => setRole("teacher")}>
            👩‍🏫 <b>O'qituvchi</b><small>Guruh ochaman, vazifa beraman</small>
          </button>
        </div>
        {role === "teacher" && (
          <div className="notice ok">
            O'qituvchi akkaunti admin tasdig'idan keyin faollashadi va guruh ocha olasiz. Ungacha platformadan o'quvchi sifatida foydalanasiz.
          </div>
        )}
        <p className="muted">Nima qilmoqchisiz? Bir nechtasini tanlashingiz mumkin, keyin sozlamalardan o'zgartirasiz.</p>
        <div className="goal-list">
          {GOALS.map((g) => (
            <button key={g.id} className={`goal ${picked.includes(g.id) ? "picked" : ""}`} onClick={() => toggle(g.id)}>
              <span className="emoji">{g.emoji}</span>
              <span><b>{g.title}</b><small>{g.text}</small></span>
              <span className="tick">{picked.includes(g.id) ? "✓" : ""}</span>
            </button>
          ))}
        </div>
        <button className="btn primary big" disabled={!picked.length || busy} onClick={finish}>
          {busy ? "Saqlanmoqda..." : "Davom etish"}
        </button>
      </div>
    </div>
  );
}
