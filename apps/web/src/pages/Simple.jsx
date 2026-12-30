import IeltsMockList from "./IeltsMock";
import AiTalk from "./AiTalk";
import { ShadowLibrary } from "./Shadowing";
import League from "./League";
import Games from "./Games";
import Shop from "./Shop";
import CefrMockList from "./CefrMock";
import SatMockList from "./SatMock";
import { useWorkspace } from "../lib/workspace";
import { Link, useParams } from "react-router-dom";
import { Icons } from "../components/Icons";
import { useI18n } from "../lib/i18n";
import { MsmMockList } from "./MsmMock";
import { MsoMockList } from "./MsoMock";
import { SoonCard } from "../components/MockCards";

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

export function ComingSoon({ title, text, icon = "mock", tone = "all" }) {
  const { t } = useI18n();
  return <SoonCard icon={icon} tone={tone} title={title} text={text || t("ex.soon")} badge={t("soon.badge")} back={t("soon.back")} />;
}

export function ExploreFeature() {
  const { slug } = useParams();
  const { t } = useI18n();
  if (slug === "leaderboard") return <League />;
  if (slug === "ai-talk") return <AiTalk />;
  if (slug === "shadowing") return <ShadowLibrary />;
  if (slug === "games") return <Games />;
  if (slug === "shop") return <Shop />;
  const f = EXPLORE.find((e) => e.slug === slug);
  return <ComingSoon title={f ? t(f.title) : t("ex.notFound")} icon={f?.icon} tone={slug === "shop" ? "rw" : "speaking"} text={f && `${t(`ex.${f.slug}`)}. ${t("ex.soonShort")}`} />;
}

export function SectionPractice() {
  const { t } = useI18n();
  return <ComingSoon title="Section Practice" text={t("ex.section")} />;
}

export function FullMock() {
  const { t } = useI18n();
  const ws = useWorkspace();
  if (ws === "cefr") return <CefrMockList />;
  if (ws === "sat") return <SatMockList />;
  if (ws === "msmath") return <MsmMockList />;
  if (ws === "msona") return <MsoMockList />;
  if (ws === "mstarix") return <MsoMockList subject="tarix" />;
  if (ws === "msbio") return <MsoMockList subject="bio" />;
  if (ws === "mshuquq") return <MsoMockList subject="huquq" />;
  if (ws === "msfizika") return <MsoMockList subject="fizika" />;
  return <IeltsMockList />;
}


