import { NavLink, Outlet } from "react-router-dom";
import { Icons } from "./Icons";
import { useAuth } from "../lib/auth";

// Noutbukda: chap panelda hamma bo'limlar ketma-ket.
export const SIDEBAR = [
  { to: "/daily", label: "Daily English", icon: "daily" },
  { to: "/practice", label: "Section Practice", icon: "practice" },
  { to: "/mock", label: "Full Mock", icon: "mock" },
  { to: "/explore/shadowing", label: "Shadowing", icon: "shadowing" },
  { to: "/explore/ai-talk", label: "AI Talk", icon: "aiTalk" },
  { to: "/explore/games", label: "Games", icon: "games" },
  { to: "/explore/speaking", label: "Speaking Online", icon: "speaking" },
  { to: "/explore/leaderboard", label: "Leaderboard", icon: "leaderboard" },
  { to: "/explore/shop", label: "Shop", icon: "shop" },
  { to: "/profile", label: "Profile", icon: "profile" },
];

// Telefonda: pastda 5 ta tugma, qolganlari Explore ichida.
const BOTTOM = [
  { to: "/daily", label: "Daily", icon: "daily" },
  { to: "/practice", label: "Practice", icon: "practice" },
  { to: "/mock", label: "Mock", icon: "mock" },
  { to: "/explore", label: "Explore", icon: "explore", end: true },
  { to: "/profile", label: "Profile", icon: "profile" },
];

export default function Layout() {
  const { profile } = useAuth();
  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <img src="/logo.svg" alt="" width="36" height="36" />
          <span>Mocklify</span>
        </div>
        <nav>
          {SIDEBAR.map((i) => {
            const Icon = Icons[i.icon];
            return (
              <NavLink key={i.to} to={i.to} className="side-link">
                <Icon /> <span>{i.label}</span>
              </NavLink>
            );
          })}
        </nav>
      </aside>

      <div className="main">
        <header className="topbar">
          <div className="brand mobile-only">
            <img src="/logo.svg" alt="" width="30" height="30" />
            <span>Mocklify</span>
          </div>
          <div className="stats">
            <span className="stat flame" title="Streak"><Icons.flame /> {profile?.streak_days ?? 0}</span>
            <span className="stat xp" title="XP"><Icons.bolt /> {profile?.xp ?? 0}</span>
          </div>
        </header>
        <main className="content">
          <Outlet />
        </main>
      </div>

      <nav className="bottom-nav">
        {BOTTOM.map((i) => {
          const Icon = Icons[i.icon];
          return (
            <NavLink key={i.to} to={i.to} end={i.end} className="bottom-link">
              <Icon /> <span>{i.label}</span>
            </NavLink>
          );
        })}
      </nav>
    </div>
  );
}
