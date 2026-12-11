import { useEffect, useState } from "react";
import AiTalk from "./AiTalk";
import { Link, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { Icons } from "../components/Icons";

export const EXPLORE = [
  { slug: "shadowing", title: "Shadowing", icon: "shadowing", color: "#ff8a3d", text: "Eshiting va ortidan takrorlang — talaffuz va ravonlik" },
  { slug: "ai-talk", title: "AI Talk", icon: "aiTalk", color: "#5b4cf0", text: "AI bilan ingliz tilida suhbat" },
  { slug: "games", title: "Games", icon: "games", color: "#1cb0f6", text: "So'z va grammatika o'yinlari" },
  { slug: "speaking", title: "Speaking Online", icon: "speaking", color: "#ff4b91", text: "Boshqa o'quvchilar bilan jonli Speaking" },
  { slug: "leaderboard", title: "Leaderboard", icon: "leaderboard", color: "#ffc800", text: "Haftalik XP reytingi" },
  { slug: "shop", title: "Shop", icon: "shop", color: "#58cc02", text: "Tangalarga foydali narsalar" },
];

export function Explore() {
  return (
    <div>
      <h1 className="page-title">Explore</h1>
      <div className="explore-grid">
        {EXPLORE.map((e) => {
          const Icon = Icons[e.icon];
          return (
            <Link key={e.slug} to={`/explore/${e.slug}`} className="explore-card">
              <span className="ex-icon" style={{ background: e.color }}><Icon /></span>
              <b>{e.title}</b>
              <small>{e.text}</small>
            </Link>
          );
        })}
      </div>
    </div>
  );
}

export function ComingSoon({ title, text }) {
  return (
    <div className="coming">
      <div className="big-emoji">🚧</div>
      <h1>{title}</h1>
      <p className="muted">{text || "Bu bo'lim ustida ishlayapmiz. Tez orada ochiladi!"}</p>
    </div>
  );
}

export function ExploreFeature() {
  const { slug } = useParams();
  if (slug === "leaderboard") return <Leaderboard />;
  if (slug === "ai-talk") return <AiTalk />;
  const f = EXPLORE.find((e) => e.slug === slug);
  return <ComingSoon title={f?.title || "Topilmadi"} text={f?.text && `${f.text}. Tez orada ochiladi!`} />;
}

export function SectionPractice() {
  return <ComingSoon title="Section Practice" text="Reading, Listening, Writing va Speaking'ni alohida mashq qilish. Tez orada!" />;
}

export function FullMock() {
  return <ComingSoon title="Full Mock" text="Real IELTS imtihonidek to'liq test: vaqt bilan, band ball bilan. Tez orada!" />;
}

function Leaderboard() {
  const { session } = useAuth();
  const [rows, setRows] = useState(null);
  useEffect(() => {
    supabase.rpc("weekly_leaderboard", { p_limit: 50 }).then(({ data }) => setRows(data || []));
  }, []);
  return (
    <div>
      <h1 className="page-title">Leaderboard</h1>
      <p className="muted">Shu haftadagi XP bo'yicha. Har dushanba yangilanadi.</p>
      {!rows ? <div className="loader" /> : rows.length === 0 ? (
        <div className="empty">Bu hafta hali hech kim XP to'plamadi. Birinchi bo'ling! 🚀</div>
      ) : (
        <ol className="board">
          {rows.map((r, i) => (
            <li key={r.user_id} className={r.user_id === session.user.id ? "me" : ""}>
              <span className="rank">{["🥇", "🥈", "🥉"][i] || i + 1}</span>
              <span className="avatar">{(r.full_name || "?")[0].toUpperCase()}</span>
              <span className="name">{r.full_name || "Foydalanuvchi"}</span>
              <span className="pts">{r.xp} XP</span>
            </li>
          ))}
        </ol>
      )}
    </div>
  );
}

const GOAL_NAMES = { exam: "Sertifikatga tayyorlanish", language: "Til o'rganish", subject: "Fanlarni o'rganish" };
const ROLE_NAMES = { student: "O'quvchi", teacher: "O'qituvchi", admin: "Admin" };

export function Profile() {
  const { session, profile } = useAuth();
  const [goals, setGoals] = useState([]);
  useEffect(() => {
    supabase.from("user_goals").select("goal").eq("user_id", session.user.id)
      .then(({ data }) => setGoals((data || []).map((g) => g.goal)));
  }, [session.user.id]);

  if (!profile) return <div className="loader" />;
  return (
    <div className="profile">
      <div className="profile-head">
        <span className="avatar xl">{(profile.full_name || session.user.email)[0].toUpperCase()}</span>
        <div>
          <h1>{profile.full_name || "Ismsiz"}</h1>
          <p className="muted">{session.user.email}</p>
          <span className="badge">{ROLE_NAMES[profile.role]}
            {profile.role === "teacher" && profile.teacher_status === "pending" && " · tasdiq kutilmoqda"}</span>
        </div>
      </div>
      <div className="summary-cards">
        <div className="s-card fl"><small>Streak</small><b>🔥 {profile.streak_days}</b></div>
        <div className="s-card xp"><small>Jami XP</small><b>⚡ {profile.xp}</b></div>
      </div>
      <h3>Maqsadlarim</h3>
      <div className="tags">{goals.map((g) => <span key={g} className="tag">{GOAL_NAMES[g]}</span>)}</div>
      <button className="btn outline" onClick={() => supabase.auth.signOut()}>Chiqish</button>
    </div>
  );
}
