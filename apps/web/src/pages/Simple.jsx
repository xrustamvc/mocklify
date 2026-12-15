import { useEffect, useState } from "react";
import AiTalk from "./AiTalk";
import { Link, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { Icons } from "../components/Icons";
import { useI18n } from "../lib/i18n";

export const EXPLORE = [
  { slug: "shadowing", title: "Shadowing", icon: "shadowing", color: "#ff8a3d" },
  { slug: "ai-talk", title: "AI Talk", icon: "aiTalk", color: "#5b4cf0" },
  { slug: "games", title: "nav.games", icon: "games", color: "#1cb0f6" },
  { slug: "speaking", title: "Speaking Online", icon: "speaking", color: "#ff4b91" },
  { slug: "leaderboard", title: "nav.leaderboard", icon: "leaderboard", color: "#ffc800" },
  { slug: "shop", title: "nav.shop", icon: "shop", color: "#58cc02" },
];

export function Explore() {
  const { t } = useI18n();
  return (
    <div>
      <h1 className="page-title">{t("ex.title")}</h1>
      <div className="explore-grid">
        {EXPLORE.map((e) => {
          const Icon = Icons[e.icon];
          return (
            <Link key={e.slug} to={`/explore/${e.slug}`} className="explore-card">
              <span className="ex-icon" style={{ background: e.color }}><Icon /></span>
              <b>{t(e.title)}</b>
              <small>{t(`ex.${e.slug}`)}</small>
            </Link>
          );
        })}
      </div>
    </div>
  );
}

export function ComingSoon({ title, text }) {
  const { t } = useI18n();
  return (
    <div className="coming">
      <div className="big-emoji">🚧</div>
      <h1>{title}</h1>
      <p className="muted">{text || t("ex.soon")}</p>
    </div>
  );
}

export function ExploreFeature() {
  const { slug } = useParams();
  const { t } = useI18n();
  if (slug === "leaderboard") return <Leaderboard />;
  if (slug === "ai-talk") return <AiTalk />;
  const f = EXPLORE.find((e) => e.slug === slug);
  return <ComingSoon title={f ? t(f.title) : t("ex.notFound")} text={f && `${t(`ex.${f.slug}`)}. ${t("ex.soonShort")}`} />;
}

export function SectionPractice() {
  const { t } = useI18n();
  return <ComingSoon title="Section Practice" text={t("ex.section")} />;
}

export function FullMock() {
  const { t } = useI18n();
  return <ComingSoon title="Full Mock" text={t("ex.mock")} />;
}

function Leaderboard() {
  const { session } = useAuth();
  const { t } = useI18n();
  const [rows, setRows] = useState(null);
  useEffect(() => {
    supabase.rpc("weekly_leaderboard", { p_limit: 50 }).then(({ data }) => setRows(data || []));
  }, []);
  return (
    <div>
      <h1 className="page-title">{t("nav.leaderboard")}</h1>
      <p className="muted">{t("lb.sub")}</p>
      {!rows ? <div className="loader" /> : rows.length === 0 ? (
        <div className="empty">{t("db.board.empty")} 🚀</div>
      ) : (
        <ol className="board">
          {rows.map((r, i) => (
            <li key={r.user_id} className={r.user_id === session.user.id ? "me" : ""}>
              <span className="rank">{["🥇", "🥈", "🥉"][i] || i + 1}</span>
              <span className="avatar">{(r.full_name || "?")[0].toUpperCase()}</span>
              <span className="name">{r.full_name || t("lb.user")}</span>
              <span className="pts">{r.xp} XP</span>
            </li>
          ))}
        </ol>
      )}
    </div>
  );
}

export function Profile() {
  const { session, profile } = useAuth();
  const { t } = useI18n();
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
          <h1>{profile.full_name || t("pf.noName")}</h1>
          <p className="muted">{session.user.email}</p>
          <span className="badge">{t(`pf.role.${profile.role}`)}
            {profile.role === "teacher" && profile.teacher_status === "pending" && ` · ${t("pf.pending")}`}</span>
        </div>
      </div>
      <div className="summary-cards">
        <div className="s-card fl"><small>{t("stat.streak")}</small><b>🔥 {profile.streak_days}</b></div>
        <div className="s-card xp"><small>{t("pf.totalXp")}</small><b>⚡ {profile.xp}</b></div>
      </div>
      <h3>{t("pf.goals")}</h3>
      <div className="tags">{goals.map((g) => <span key={g} className="tag">{t(`pf.goal.${g}`)}</span>)}</div>
      <button className="btn outline" onClick={() => supabase.auth.signOut()}>{t("nav.signout")}</button>
    </div>
  );
}
