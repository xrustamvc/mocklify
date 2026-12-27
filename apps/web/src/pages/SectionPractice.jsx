import { useEffect, useMemo, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import ReadingTest from "./ReadingTest";
import WritingTest from "./WritingTest";
import ListeningTest from "./ListeningTest";
import SpeakingTest from "./SpeakingTest";
import { CefrPaper, CefrSpeaking, CefrWriting } from "./CefrTest";
import { useWorkspace } from "../lib/workspace";
import SatTest from "./SatTest";
import { Icons } from "../components/Icons";
import { HeroDecor, useCountUp } from "../components/MockCards";

const SEC_ICON = { all: "practice", listening: "headphones", reading: "reading", writing: "pen", speaking: "speaking", rw: "reading", math: "calc" };

const IELTS_SECTIONS = ["listening", "reading", "writing", "speaking"];
const SAT_SECTIONS = ["rw", "math"];
const LEVEL_RANK = { intermediate: 1, upper: 2, advanced: 3 };
const SORTS = ["number", "duration", "level", "hard"];

// IELTS Section Practice: bo'limlar bo'yicha testlar ro'yxati
export default function SectionPractice() {
  const { t } = useI18n();
  const { session } = useAuth();
  const navigate = useNavigate();
  const [tests, setTests] = useState(null);
  const [error, setError] = useState(null);
  const [tab, setTab] = useState("all");
  const [q, setQ] = useState("");
  const [sort, setSort] = useState("number");
  const [filters, setFilters] = useState({ level: "any", status: "any", fav: false });
  const [open, setOpen] = useState(null); // "sort" | "filter" | null
  const ws = useWorkspace();
  const cefr = ws === "cefr";
  const sat = ws === "sat";
  const SECTIONS = sat ? SAT_SECTIONS : IELTS_SECTIONS;

  useEffect(() => {
    setTests(null); setTab("all");
    supabase.rpc("practice_tests", { p_track: ws }).then(({ data, error: e }) => {
      if (e) setError(e.message);
      else setTests(data || []);
    });
  }, [ws]);

  const counts = useMemo(() => {
    const c = { all: tests?.length || 0 };
    SECTIONS.forEach((s) => { c[s] = (tests || []).filter((x) => x.section === s).length; });
    return c;
  }, [tests, SECTIONS]);

  const visible = useMemo(() => {
    if (!tests) return [];
    const needle = q.trim().toLowerCase();
    let list = tests.filter((x) =>
      (tab === "all" || x.section === tab) &&
      (!needle || x.title.toLowerCase().includes(needle) || String(x.number) === needle) &&
      (filters.level === "any" || x.level === filters.level) &&
      (filters.status === "any" || (filters.status === "solved" ? x.solved : !x.solved)) &&
      (!filters.fav || x.favorite));
    const by = {
      number: (a, b) => a.number - b.number,
      duration: (a, b) => a.duration_min - b.duration_min || a.number - b.number,
      level: (a, b) => a.target_band - b.target_band || a.number - b.number,
      hard: (a, b) => b.target_band - a.target_band || a.number - b.number,
    }[sort];
    return [...list].sort(by);
  }, [tests, tab, q, sort, filters]);

  const solved = (tests || []).filter((x) => x.solved).length;
  const filtersOn = filters.level !== "any" || filters.status !== "any" || filters.fav;

  async function toggleFav(e, test) {
    e.preventDefault();
    e.stopPropagation();
    const next = !test.favorite;
    setTests((all) => all.map((x) => (x.id === test.id ? { ...x, favorite: next } : x)));
    const res = next
      ? await supabase.from("exam_favorites").insert({ user_id: session.user.id, exam_id: test.id })
      : await supabase.from("exam_favorites").delete().eq("exam_id", test.id).eq("user_id", session.user.id);
    if (res.error) setTests((all) => all.map((x) => (x.id === test.id ? { ...x, favorite: !next } : x)));
  }

  function randomTest() {
    const pool = visible.filter((x) => !x.solved);
    const from = pool.length ? pool : visible;
    if (from.length) navigate(`/practice/${from[Math.floor(Math.random() * from.length)].id}`);
  }

  const pct = tests?.length ? solved / tests.length : 0;
  const shownSolved = Math.round(useCountUp(solved));
  const [ringPct, setRingPct] = useState(0);
  useEffect(() => { const id = requestAnimationFrame(() => setRingPct(pct)); return () => cancelAnimationFrame(id); }, [pct]);
  const tone = tab === "all" ? "all" : tab;
  const scoreOf = (x) => (sat ? `${Math.round(x.best_score)}` : cefr ? `${Math.round(x.best_score)}` : Number(x.best_score).toFixed(1));

  return (
    <div className="practice spx">
      <header className={`spx-hero t-${tone}`}>
        <HeroDecor tone={tone} mark={tab === "all" ? (sat ? "SAT" : cefr ? "CEFR" : "IELTS") : t(`sp.${tab}`)} />
        <div className="spx-hero-txt" key={`txt-${tone}`}>
          <Link to="/profile#ws" className="spx-ws">{sat ? "Digital SAT" : cefr ? "CEFR (Multilevel)" : "IELTS"} · {t("cf.change")}</Link>
          <h1>{sat ? "SAT Section Practice" : cefr ? "CEFR Section Practice" : t("sp.title")}</h1>
          <p>{sat ? t("sat.sub") : cefr ? t("cf.sub") : t("sp.sub")}</p>
          <button type="button" className="spx-random" onClick={randomTest}><ShuffleIcon />{t("sp.random")}</button>
        </div>
        <div className="spx-ring" aria-label={`${solved}/${tests?.length ?? 0} ${t("sp.solved")}`}>
          <BigRing value={ringPct} />
          <span><b>{shownSolved}</b><small>/{tests?.length ?? 0}</small><em>{t("sp.solved")}</em></span>
        </div>
      </header>

      <div className="spx-tabs" role="tablist">
        {["all", ...SECTIONS].map((s) => {
          const Icon = Icons[SEC_ICON[s]] || Icons.practice;
          return (
            <button key={s} role="tab" aria-selected={tab === s} className={`spx-tab s-${s}`} onClick={() => setTab(s)}>
              <i className="spx-tab-ico" aria-hidden="true"><Icon /></i>{t(`sp.${s}`)}<span className="count">{counts[s] ?? 0}</span>
            </button>
          );
        })}
      </div>

      <div className="spx-toolbar">
        <label className="spx-search">
          <SearchIcon />
          <input value={q} onChange={(e) => setQ(e.target.value)} placeholder={t("sp.search")} />
        </label>
        <Menu open={open === "sort"} onToggle={() => setOpen(open === "sort" ? null : "sort")} onClose={() => setOpen(null)}
              label={t("sp.sort")} icon={<SortIcon />} active={sort !== "number"} text={t("sp.sort")}>
          {SORTS.map((s) => (
            <button key={s} className={`menu-item ${sort === s ? "on" : ""}`} onClick={() => { setSort(s); setOpen(null); }}>
              {t(`sp.sort.${s}`)}
            </button>
          ))}
        </Menu>
        <Menu open={open === "filter"} onToggle={() => setOpen(open === "filter" ? null : "filter")} onClose={() => setOpen(null)}
              label={t("sp.filter")} icon={<FilterIcon />} active={filtersOn} text={t("sp.filter")}>
          {!cefr && !sat && (
          <div className="menu-group">
            <span>{t("sp.f.level")}</span>
            <div className="seg">
              {["any", "intermediate", "upper", "advanced"].map((l) => (
                <button key={l} aria-pressed={filters.level === l} onClick={() => setFilters({ ...filters, level: l })}>
                  {l === "any" ? t("sp.f.any") : t(`sp.lvl.${l}`)}
                </button>
              ))}
            </div>
          </div>
          )}
          <div className="menu-group">
            <span>{t("sp.f.status")}</span>
            <div className="seg">
              {["any", "solved", "unsolved"].map((st) => (
                <button key={st} aria-pressed={filters.status === st} onClick={() => setFilters({ ...filters, status: st })}>
                  {t(`sp.f.${st}`)}
                </button>
              ))}
            </div>
          </div>
          <label className="menu-check">
            <input type="checkbox" checked={filters.fav} onChange={(e) => setFilters({ ...filters, fav: e.target.checked })} />
            {t("sp.f.fav")}
          </label>
          {filtersOn && (
            <button className="menu-reset" onClick={() => setFilters({ level: "any", status: "any", fav: false })}>{t("sp.f.reset")}</button>
          )}
        </Menu>
        <span className="spx-shown">{visible.length} {t("sp.tests")}</span>
      </div>

      {error && <div className="alert error">{error}</div>}
      {!tests && !error && <div className="spx-grid">{Array.from({ length: 6 }, (_, i) => <div key={i} className="spx-card skel" />)}</div>}
      {tests && visible.length === 0 && <div className="empty">{t("sp.empty")}</div>}

      {visible.length > 0 && (
        <ul className="spx-grid">
          {visible.map((x, i) => {
            const Icon = Icons[SEC_ICON[x.section]] || Icons.practice;
            return (
              <li key={x.id} style={{ "--i": Math.min(i, 12) }}>
                <Link to={`/practice/${x.id}`} className={`spx-card s-${x.section}${x.solved ? " solved" : ""}`}>
                  <span className="spx-band">
                    <i className="spx-ico" aria-hidden="true"><Icon /></i>
                    <span className="spx-num" aria-hidden="true">{String(x.number).padStart(2, "0")}</span>
                    <button className={`fav ${x.favorite ? "on" : ""}`} onClick={(e) => toggleFav(e, x)}
                            aria-label={x.favorite ? t("sp.unsave") : t("sp.save")} aria-pressed={x.favorite}>
                      <StarIcon />
                    </button>
                    {x.solved && <span className="spx-badge"><CheckIcon />{t("sp.f.solved")}</span>}
                  </span>
                  <span className="spx-body">
                    <span className="spx-sec">{t(`sp.${x.section}`)} {x.number}</span>
                    <b className="spx-title">{x.title}</b>
                    <span className="spx-meta">
                      <ClockIcon />{x.duration_min} {t("sp.min")}
                      <span className="sep">·</span>
                      {sat ? t("sat.adaptive") : cefr ? "B1–C1" : <>{t(`sp.lvl.${x.level}`)} {Number(x.target_band).toFixed(1)}</>}
                    </span>
                    <span className="spx-foot">
                      <span className="spx-btn">{x.solved ? t("sp.again") : t("sp.go")}</span>
                      {x.best_score != null && <span className="spx-best">{t("sp.best")} <b>{scoreOf(x)}</b></span>}
                    </span>
                  </span>
                </Link>
              </li>
            );
          })}
        </ul>
      )}
    </div>
  );
}

// Bitta test sahifasi (mazmun qo'shilguncha — ma'lumot va "tayyorlanmoqda")
export function PracticeTest() {
  const { id } = useParams();
  const { t } = useI18n();
  const [test, setTest] = useState(null);
  const ws = useWorkspace();
  const cefr = ws === "cefr";
  const sat = ws === "sat";

  useEffect(() => {
    supabase.rpc("practice_tests", { p_track: ws }).then(({ data }) => setTest((data || []).find((x) => x.id === id) || false));
  }, [id, ws]);

  if (test === null) return <div className="loader" />;
  if (!test) return <div className="empty">404</div>;
  if (sat && test.has_content) return <SatTest test={test} />;

  return (
    <div className={`practice pt pt-${test.section}`}>
      <header className={`spx-hero t-${test.section} pt-hero`}>
        <HeroDecor tone={test.section} mark={t(`sp.${test.section}`)} />
        <div className="spx-hero-txt">
          <Link to="/practice" className="spx-ws">← {t("pt.back")}</Link>
          <h1>{test.number}. {test.title}</h1>
          <div className="pt-chips">
            <span><small>{t("pt.duration")}</small>{test.duration_min} {t("sp.min")}</span>
            <span><small>{t("pt.level")}</small>{cefr ? "B1–C1" : t(`sp.lvl.${test.level}`)}</span>
            <span><small>{cefr ? t("cf.scale") : t("pt.target")}</small>{cefr ? "0–75" : Number(test.target_band).toFixed(1)}</span>
          </div>
        </div>
      </header>
      {cefr ? (
        <>
          {test.has_content && (test.section === "reading" || test.section === "listening") && <CefrPaper test={test} kind={test.section} />}
          {test.has_content && test.section === "writing" && <CefrWriting test={test} />}
          {test.has_content && test.section === "speaking" && <CefrSpeaking test={test} />}
        </>
      ) : (
        <>
          {test.has_content && test.section === "reading" && <ReadingTest test={test} />}
          {test.has_content && test.section === "writing" && <WritingTest test={test} />}
          {test.has_content && test.section === "listening" && <ListeningTest test={test} />}
          {test.has_content && test.section === "speaking" && <SpeakingTest test={test} />}
        </>
      )}
      {!test.has_content && (
        <div className="pt-soon">
          <b>{t("pt.soon.title")}</b>
          <p>{t("pt.soon.text")}</p>
        </div>
      )}
    </div>
  );
}

function Menu({ open, onToggle, onClose, label, icon, active, children, text }) {
  const ref = useRef(null);
  useEffect(() => {
    if (!open) return;
    const off = (e) => { if (ref.current && !ref.current.contains(e.target)) onClose(); };
    const esc = (e) => { if (e.key === "Escape") onClose(); };
    document.addEventListener("mousedown", off);
    document.addEventListener("keydown", esc);
    return () => { document.removeEventListener("mousedown", off); document.removeEventListener("keydown", esc); };
  }, [open, onClose]);
  return (
    <div className="menu" ref={ref}>
      <button className={`icon-tool${text ? " with-text" : ""} ${active ? "active" : ""}`} onClick={onToggle} aria-expanded={open} aria-label={label} title={label}>
        {icon}{text && <span>{text}</span>}
      </button>
      {open && <div className="menu-pop" role="menu">{children}</div>}
    </div>
  );
}

function BigRing({ value }) {
  const r = 42, c = 2 * Math.PI * r;
  return (
    <svg width="104" height="104" viewBox="0 0 104 104" aria-hidden="true">
      <circle cx="52" cy="52" r={r} fill="none" stroke="rgba(255,255,255,.22)" strokeWidth="9" />
      <circle cx="52" cy="52" r={r} fill="none" stroke="#FFFFFF" strokeWidth="9" strokeLinecap="round" className="spx-ring-fg"
              strokeDasharray={`${c * value} ${c}`} transform="rotate(-90 52 52)" />
    </svg>
  );
}

// eslint-disable-next-line no-unused-vars
function Ring({ value }) {
  const r = 8, c = 2 * Math.PI * r;
  return (
    <svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true">
      <circle cx="11" cy="11" r={r} fill="none" stroke="#E4E6EB" strokeWidth="3" />
      <circle cx="11" cy="11" r={r} fill="none" stroke="#12A150" strokeWidth="3" strokeLinecap="round"
              strokeDasharray={`${c * value} ${c}`} transform="rotate(-90 11 11)" />
    </svg>
  );
}

const svg = { width: 18, height: 18, viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", strokeWidth: 2,
  strokeLinecap: "round", strokeLinejoin: "round", "aria-hidden": true };
const SearchIcon = () => <svg {...svg}><circle cx="11" cy="11" r="7" /><path d="M20 20l-3.5-3.5" /></svg>;
const SortIcon = () => <svg {...svg}><path d="M7 4v16M3 8l4-4 4 4M17 20V4M13 16l4 4 4-4" /></svg>;
const FilterIcon = () => <svg {...svg}><path d="M3 5h18l-7 8v6l-4 2v-8z" /></svg>;
const ShuffleIcon = () => <svg {...svg}><path d="M16 3h5v5M4 20L21 3M21 16v5h-5M15 15l6 6M4 4l5 5" /></svg>;
const CheckIcon = () => <svg {...svg} width="16" height="16" strokeWidth="2.6"><path d="M5 12.5l4.5 4.5L19 7" /></svg>;
const ClockIcon = () => <svg {...svg} width="15" height="15"><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></svg>;
const StarIcon = () => <svg {...svg}><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z" /></svg>;
