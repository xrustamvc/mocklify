import { Link } from "react-router-dom";
import { useI18n } from "../lib/i18n";
import { Icons } from "./Icons";
import { useWorkspace } from "../lib/workspace";

// Dashboard tepasidagi tezkor kirish: to'rtta asosiy bo'lim, o'zi aylanmaydi.
export default function Highlights({ day }) {
  const { t } = useI18n();
  const ws = useWorkspace();
  const items = ws === "msmath"
    ? [
        { to: "/topics", title: t("msm.title"), text: t("msm.hl"), icon: "practice", tone: "blue" },
        { to: "/daily", title: t("mdl.nav"), text: t("db.mdlSub"), icon: "daily", tone: "orange" },
        { to: "/mock", title: t("msm.nav.mock"), text: t("db.msmMockSub"), icon: "mock", tone: "ink" },
        { to: "/explore/leaderboard", title: t("nav.leaderboard"), text: t("hl.board"), icon: "leaderboard", tone: "teal" },
      ]
    : ws === "sat"
    ? [
        { to: "/daily", title: t("sd.title"), text: t("sd.hl"), icon: "daily", tone: "orange" },
        { to: "/practice", title: "Section Practice", text: t("hl.section"), icon: "practice", tone: "blue" },
        { to: "/mock", title: "Full Mock", text: t("hl.mock"), icon: "mock", tone: "ink", meta: "1600" },
        { to: "/vocab#translate", title: t("sat.nav.tr"), text: t("sat.hl.tr"), icon: "vocab", tone: "teal" },
      ]
    : [
        { to: "/daily", title: "Daily English", text: t("hl.daily"), icon: "daily", tone: "orange", meta: `${t("db.day")} ${day}` },
        { to: "/explore/ai-talk", title: "AI Talk", text: t("hl.talk"), icon: "aiTalk", tone: "violet" },
        { to: "/practice", title: "Section Practice", text: t("hl.section"), icon: "practice", tone: "blue" },
        { to: "/mock", title: "Full Mock", text: t("hl.mock"), icon: "mock", tone: "ink", meta: "9.0" },
      ];
  return (
    <nav className="qk" aria-label="Quick access">
      {items.map((x, i) => {
        const Icon = Icons[x.icon] || Icons.practice;
        return (
          <Link key={x.to} to={x.to} className={`qk-card t-${x.tone}`} style={{ "--i": i }}>
            <span className="qk-top">
              <span className="qk-ico"><Icon /></span>
              {x.meta && <span className="qk-meta">{x.meta}</span>}
            </span>
            <b>{x.title}</b>
            <small>{x.text}</small>
          </Link>
        );
      })}
    </nav>
  );
}
