// Do'kon: vitrina, toifalar, mahsulot oynasi va jonli profil ko'rinishi.
// Narxlar, kunlik chegirma va barcha tekshiruvlar serverda (shop_state / shop_buy / shop_equip / shop_wager_claim).
import { useEffect, useMemo, useState } from "react";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Avatar from "../components/Avatar";
import { useCountUp } from "../components/MockCards";
import { Icon, Gem, Token, Stack, MemberCard, Chest, BadgePin, BadgeMini } from "../components/ShopArt";

// Katalog: [id, toifa, narx, nodirlik, belgi]
const CATALOG = [
  ["premium_month", "premium", 4000, "legendary", "best"], ["premium_week", "premium", 1200, "epic"],
  ["bundle_start", "bundle", 260, "rare", "save"], ["bundle_exam", "bundle", 380, "epic", "save"], ["bundle_style", "bundle", 520, "epic", "save"],
  ["freeze_1", "streak", 50, "common", "hot"], ["freeze_3", "streak", 130, "rare"], ["repair", "streak", 200, "rare"], ["amulet", "streak", 100, "rare"], ["wager", "streak", 50, "epic"],
  ["boost_15", "xp", 40, "common"], ["boost_30", "xp", 80, "rare", "hot"], ["boost_60", "xp", 140, "epic"], ["boost_180", "xp", 340, "epic", "new"], ["chest", "xp", 100, "epic"],
  ["frame_mono", "frame", 120, "common", "new"], ["frame_gold", "frame", 150, "rare"], ["frame_neon", "frame", 200, "epic", "hot"], ["frame_fire", "frame", 250, "epic"], ["frame_ice", "frame", 250, "epic"],
  ["frame_emerald", "frame", 300, "epic", "new"], ["frame_ruby", "frame", 300, "epic", "new"], ["frame_orbit", "frame", 400, "epic", "new"], ["frame_crown", "frame", 600, "legendary"],
  ["frame_diamond", "frame", 900, "legendary", "new"], ["frame_aurora", "frame", 0, "legendary", "prem"],
  ["banner_mono", "banner", 100, "common", "new"], ["banner_sunset", "banner", 120, "rare"], ["banner_ocean", "banner", 120, "rare"], ["banner_forest", "banner", 120, "rare"],
  ["banner_mountains", "banner", 150, "rare", "new"], ["banner_dunes", "banner", 150, "rare", "new"], ["banner_galaxy", "banner", 250, "epic", "hot"], ["banner_city", "banner", 250, "epic"],
  ["banner_library", "banner", 250, "epic", "new"], ["banner_northern", "banner", 400, "epic", "new"], ["banner_gold", "banner", 0, "legendary", "prem"],
  ["name_silver", "name", 120, "common", "new"], ["name_ocean", "name", 150, "rare"], ["name_sunset", "name", 150, "rare"], ["name_gold", "name", 180, "epic"],
  ["name_ruby", "name", 200, "epic", "new"], ["name_emerald", "name", 200, "epic", "new"], ["name_fire", "name", 300, "epic", "new"], ["name_aurora", "name", 0, "legendary", "prem"],
  ["title_scholar", "title", 100, "common"], ["title_nightowl", "title", 100, "common"], ["title_early", "title", 100, "common", "new"], ["title_reader", "title", 120, "common", "new"],
  ["title_ielts", "title", 150, "rare", "hot"], ["title_speaker", "title", 150, "rare", "new"], ["title_grammar", "title", 150, "rare", "new"], ["title_polyglot", "title", 200, "epic"],
  ["title_marathon", "title", 250, "epic", "new"], ["title_mentor", "title", 300, "epic", "new"], ["title_legend", "title", 500, "legendary"],
  ["badge_book", "badge", 120, "rare", "new"], ["badge_pen", "badge", 120, "rare", "new"], ["badge_mic", "badge", 120, "rare", "new"], ["badge_headphones", "badge", 120, "rare", "new"],
  ["badge_flame", "badge", 200, "epic", "new"], ["badge_star", "badge", 200, "epic", "new"], ["badge_globe", "badge", 250, "epic", "new"], ["badge_trophy", "badge", 400, "legendary", "new"],
  ["badge_diamond", "badge", 0, "legendary", "prem"],
].map(([id, cat, price, rar, tag]) => ({ id, cat, price, rar, tag }));
const BY_ID = Object.fromEntries(CATALOG.map((x) => [x.id, x]));
const CATS = ["premium", "bundle", "streak", "xp", "frame", "banner", "name", "title", "badge"];
const BUNDLE = { bundle_start: ["freeze_3", "boost_30", "title_scholar"], bundle_exam: ["boost_180", "amulet", "freeze_1"], bundle_style: ["frame_ice", "banner_city", "name_ocean"] };
// Sahna ranglari (har bir narsa o'z rangida)
const STAGE = {
  freeze_1: ["rgb(58 112 178)", "rgb(32 66 120)"], freeze_3: ["rgb(58 112 178)", "rgb(32 66 120)"], repair: ["rgb(222 110 48)", "rgb(160 56 20)"],
  amulet: ["rgb(32 140 112)", "rgb(16 84 70)"], wager: ["rgb(112 82 200)", "rgb(64 42 130)"], chest: ["rgb(70 58 50)", "rgb(36 30 27)"],
  boost_15: ["rgb(196 140 30)", "rgb(132 84 12)"], boost_30: ["rgb(196 140 30)", "rgb(132 84 12)"], boost_60: ["rgb(204 120 28)", "rgb(140 70 12)"], boost_180: ["rgb(200 96 40)", "rgb(130 46 16)"],
  premium_month: ["rgb(78 64 34)", "rgb(30 24 12)"], premium_week: ["rgb(52 54 62)", "rgb(22 23 28)"],
  bundle_start: ["rgb(64 96 200)", "rgb(36 52 130)"], bundle_exam: ["rgb(30 128 96)", "rgb(16 74 58)"], bundle_style: ["rgb(70 70 150)", "rgb(34 32 86)"],
};
const RAR_STAGE = { common: ["rgb(74 82 96)", "rgb(40 44 54)"], rare: ["rgb(52 98 180)", "rgb(28 56 116)"], epic: ["rgb(108 74 190)", "rgb(58 36 118)"], legendary: ["rgb(150 108 36)", "rgb(84 56 14)"] };
const stageOf = (x) => STAGE[x.id] || RAR_STAGE[x.rar];
const CAP = { freeze_1: 1, freeze_3: 1, repair: 1, amulet: 1, wager: 1, chest: 1, boost_15: 1, boost_30: 1, boost_60: 1, boost_180: 1, premium_month: 1, premium_week: 1, bundle_start: 1, bundle_exam: 1, bundle_style: 1 };
const TH = {
  gold: ["rgb(74 52 16)", "rgb(16 11 4)", "rgb(232 190 100)"], violet: ["rgb(58 32 110)", "rgb(12 8 26)", "rgb(180 150 255)"],
  green: ["rgb(20 70 48)", "rgb(4 16 11)", "rgb(120 220 160)"], amber: ["rgb(84 46 14)", "rgb(18 10 4)", "rgb(250 190 90)"], ice: ["rgb(22 60 92)", "rgb(4 12 22)", "rgb(170 220 255)"],
};
const SLOT = { frame: "frame", banner: "banner", name: "name_color", title: "title", badge: "badge" };
const slotOf = (id) => SLOT[BY_ID[id]?.cat] || null;
const TOKEN = {
  freeze_1: { metal: "ice", glyph: "freeze" }, repair: { metal: "ember", glyph: "repair" }, amulet: { metal: "jade", glyph: "amulet" }, wager: { metal: "violet", glyph: "wager" },
  boost_15: { metal: "amber", text: "2×", sub: "15" }, boost_30: { metal: "amber", text: "2×", sub: "30" }, boost_60: { metal: "amber", text: "2×", sub: "60" }, boost_180: { metal: "gold", text: "2×", sub: "180" },
};

// Mahsulot ko'rinishi (sahna ichida)
function Product({ id, profile, big }) {
  const { t } = useI18n();
  const it = BY_ID[id];
  const s = big ? 1.35 : 1;
  if (id === "freeze_3") return <Stack n={3} metal="ice" glyph="freeze" size={96 * s} />;
  if (TOKEN[id]) return <Token {...TOKEN[id]} size={108 * s} />;
  if (id === "chest") return <Chest size={126 * s} />;
  if (it.cat === "premium") return <MemberCard tone={id === "premium_month" ? "gold" : "black"} period={id === "premium_month" ? "30" : "7"} />;
  if (it.cat === "bundle") return (
    <span className="pa-bundle">{BUNDLE[id].map((x, i) => <span key={x} style={{ "--k": i }}><Product id={x} profile={profile} /></span>)}</span>
  );
  if (it.cat === "badge") return <BadgePin id={id} size={88 * s} />;
  const name = profile?.full_name || profile?.username || "Mocklify";
  if (it.cat === "frame") return <span className="pa-frame"><Avatar user={{ ...profile, frame: id }} size={78 * s} /></span>;
  if (it.cat === "banner") return (
    <span className="pa-banner"><span className={`pb ${id}`}><span className="pb-fx" /></span><span className="pa-banner-av"><Avatar user={{ ...profile, frame: null }} size={34} /></span><i /><i /></span>
  );
  if (it.cat === "name") return <span className="pa-name"><Avatar user={{ ...profile, frame: null }} size={30} /><span className={`nc ${id}`}>{name}</span></span>;
  return <span className={`ut ${id} pa-title`}>{t(`sh.i.${id}`)}</span>;
}

// Kunlik taklif yangilanishigacha qolgan vaqt (Toshkent yarim tuni). Faqat o'zi har soniya yangilanadi.
function Countdown() {
  const [n, setN] = useState(Date.now());
  useEffect(() => { const id = setInterval(() => setN(Date.now()), 1000); return () => clearInterval(id); }, []);
  const tz = n + 5 * 3600e3, next = Math.ceil(tz / 864e5) * 864e5, sec = Math.max(0, Math.floor((next - tz) / 1000));
  return <span className="st-timer">{[Math.floor(sec / 3600), Math.floor((sec % 3600) / 60), sec % 60].map((x) => String(x).padStart(2, "0")).join(":")}</span>;
}

export default function Shop() {
  const { t, locale } = useI18n();
  const { profile, refreshProfile } = useAuth();
  const [st, setSt] = useState(null);
  const [cat, setCat] = useState("all");
  const [sort, setSort] = useState("rec");
  const [q, setQ] = useState("");
  const [view, setView] = useState(null);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(null);
  const [err, setErr] = useState(null);
  const [now, setNow] = useState(Date.now());
  const [slide, setSlide] = useState(0);

  useEffect(() => { supabase.rpc("shop_state").then(({ data }) => data && setSt(data)); }, []);
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 30000); return () => clearInterval(id); }, []);
  useEffect(() => { const id = setInterval(() => setSlide((s) => (s + 1) % 5), 7000); return () => clearInterval(id); }, [slide]);
  useEffect(() => {
    if (!view) return;
    const k = (e) => e.key === "Escape" && !busy && setView(null);
    window.addEventListener("keydown", k); return () => window.removeEventListener("keydown", k);
  }, [view, busy]);

  const gems = useCountUp(st?.gems ?? 0);
  const premium = st?.premium_until && new Date(st.premium_until).getTime() > now;
  const boostMin = st?.xp_boost_until ? Math.max(0, Math.ceil((new Date(st.xp_boost_until).getTime() - now) / 60000)) : 0;
  const owned = useMemo(() => new Set(st?.owned || []), [st]);
  const has = (id) => owned.has(id) || (BY_ID[id]?.tag === "prem" && premium);
  const priceOf = (id) => (st?.deal === id ? Math.round(BY_ID[id].price * 0.7) : BY_ID[id].price);
  const can = (id) => (st?.gems ?? 0) >= priceOf(id);
  const UZ_ML = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"];
  const fmtDate = (d) => {
    const x = new Date(d);
    return locale?.startsWith("uz") ? `${x.getDate()}-${UZ_ML[x.getMonth()]}` : new Intl.DateTimeFormat(locale, { day: "numeric", month: "long" }).format(x);
  };
  const today = new Date().toISOString().slice(0, 10);
  const amuletOn = st?.amulet_until && st.amulet_until >= today;
  const nameOf = (id) => t(`sh.i.${id}`);
  const descOf = (id) => {
    const c = BY_ID[id].cat;
    return ["frame", "banner", "name", "title", "badge"].includes(c) ? t(`sh.d.${c}`) : t(`sh.d.${id}`);
  };

  const buy = async (id) => {
    setBusy(true); setErr(null);
    const { data, error } = await supabase.rpc("shop_buy", { p_item: id });
    setBusy(false);
    if (error) {
      const code = ["not_enough_gems", "freeze_max", "premium_only", "owned", "nothing_to_repair", "amulet_active", "wager_active"].find((c) => error.message.includes(c));
      setErr(t(code ? `sh.err.${code}` : "sh.err.generic"));
      return;
    }
    setSt(data); setView(null); setDone({ id, reward: data.reward }); refreshProfile();
  };
  const equip = async (id, on) => {
    const { data } = await supabase.rpc("shop_equip", { p_slot: slotOf(id), p_item: on ? null : id });
    if (data) { setSt(data); refreshProfile(); }
  };
  const claim = async () => {
    const { data } = await supabase.rpc("shop_wager_claim");
    if (data) { setSt(data); setView(null); setDone({ id: "wager", reward: { type: "gems", n: 100 } }); refreshProfile(); }
  };
  const open = (id) => { setErr(null); setView(id); };

  const list = useMemo(() => {
    let l = CATALOG.filter((x) => (cat === "all" || x.cat === cat) && (!q.trim() || t(`sh.i.${x.id}`).toLowerCase().includes(q.trim().toLowerCase())));
    if (sort === "asc") l = [...l].sort((a, b) => a.price - b.price);
    if (sort === "desc") l = [...l].sort((a, b) => b.price - a.price);
    return l;
  }, [cat, q, sort, t]);

  if (!st) return <div className="loader" />;
  const equippedOf = (id) => slotOf(id) && st[slotOf(id)] === id;
  const counts = Object.fromEntries(CATS.map((c) => [c, CATALOG.filter((x) => x.cat === c).length]));

  // Holat (karta pastida va oynada)
  const stateOf = (id) => {
    if (slotOf(id)) {
      if (equippedOf(id)) return "on";
      if (has(id)) return "own";
      if (BY_ID[id].tag === "prem") return "prem";
    }
    if (id === "repair" && !(st.repair_available > 0)) return "na";
    if (id === "amulet" && amuletOn) return "active";
    if (id === "wager" && st.wager) return st.wager.ready ? "claim" : "active";
    if (id.startsWith("freeze") && st.streak_freezes >= 5) return "full";
    if (id === "premium_month" || id === "premium_week") return premium ? "renew" : "buy";
    return "buy";
  };

  const Price = ({ id }) => (
    <span className="stp-price">
      <Gem size={15} />
      {st.deal === id && <s>{BY_ID[id].price}</s>}
      <b>{priceOf(id).toLocaleString("en-US")}</b>
    </span>
  );
  const Tag = ({ id }) => {
    if (st.deal === id) return <span className="stp-tag deal">-30%</span>;
    const tg = BY_ID[id].tag;
    return tg && tg !== "prem" ? <span className={`stp-tag ${tg}`}>{t(`sh.tag.${tg}`)}</span> : tg === "prem" ? <span className="stp-tag prem"><Icon k="crown" size={12} w={2.2} />Premium</span> : null;
  };

  // Karta: tashqi qorong'i karta, ichida o'z rangidagi sahna, pastda nom, tavsif va narx tugmasi
  const badgeOf = (id) => {
    if (id.startsWith("freeze")) return t("sh.have", { n: st.streak_freezes, m: 5 });
    if (id === "repair" && st.repair_available > 0) return t("sh.repair.can", { n: st.repair_available });
    if (id === "wager" && st.wager) return t("sh.wager.on", { n: Math.min(7, st.wager.progress) });
    if (id.startsWith("boost") && boostMin > 0) return `${t("sh.boostOn")} · ${boostMin} ${t("sh.min")}`;
    return null;
  };
  const Tile = ({ x, i }) => {
    const s = stateOf(x.id);
    const [g1, g2] = stageOf(x);
    const badge = badgeOf(x.id);
    const pill = s === "on" ? <span className="stp-pill ok"><Icon k="check" size={14} w={2.6} />{t("sh.equipped")}</span>
      : s === "own" ? <span className="stp-pill soft">{t("sh.equip")}</span>
      : s === "prem" ? <span className="stp-pill gold"><Icon k="crown" size={14} w={2.2} />Premium</span>
      : s === "active" ? <span className="stp-pill ok">{t("sh.active")}</span>
      : s === "claim" ? <span className="stp-pill ok"><Gem size={15} />{t("sh.wager.claim")}</span>
      : s === "full" ? <span className="stp-pill mute">{t("sh.full")}</span>
      : s === "na" ? <span className="stp-pill mute">{t("sh.na")}</span>
      : <span className={`stp-pill${can(x.id) ? "" : " mute"}`}>{st.deal === x.id && <s>{x.price}</s>}{priceOf(x.id).toLocaleString("en-US")}<Gem size={16} /></span>;
    return (
      <button key={x.id} type="button" className={`stp c-${x.cat}${s === "on" ? " is-on" : ""}`} style={{ "--i": i, "--g1": g1, "--g2": g2 }} onClick={() => open(x.id)}>
        <span className="stp-stage">
          {badge ? <span className="stp-badge">{badge}</span> : Tag({ id: x.id })}
          {st.deal === x.id && badge && <span className="stp-tag deal stp-tag-r">-30%</span>}
          <span className="stp-obj"><Product id={x.id} profile={profile} /></span>
          <span className="stp-cap">{t(`sh.cap.${CAP[x.id] ? x.id : x.cat}`)}</span>
        </span>
        <span className="stp-info">
          <span className="stp-txt"><b className="stp-name">{nameOf(x.id)}</b><small className="stp-desc">{descOf(x.id)}</small></span>
          {pill}
        </span>
      </button>
    );
  };

  const slides = [
    { id: "premium_month", th: "gold", part: "gem", k: t("sh.f1.k"), h: t("sh.f1.h"), p: t("sh.f1.p") },
    { id: st.deal, th: "violet", part: "star", k: <>{t("sh.f2.k")} · <Countdown /></>, h: t("sh.f2.h", { name: nameOf(st.deal) }), p: t("sh.f2.p") },
    { id: "bundle_exam", th: "green", part: "bolt", k: t("sh.f3.k"), h: t("sh.f3.h"), p: t("sh.f3.p") },
    { id: "chest", th: "amber", part: "gem", k: t("sh.mystery"), h: t("sh.f4.h"), p: t("sh.d.chest") },
    { id: "frame_diamond", th: "ice", part: "diamond", k: t("sh.tag.new"), h: t("sh.f5.h"), p: t("sh.d.frame") },
  ];
  const cur = slides[slide];

  return (
    <div className="st">
      <header className="st-head">
        <div>
          <h1>{t("sh.title")}</h1>
          <p>{t("sh.sub")}</p>
        </div>
        <div className="st-tools">
          <label className="st-search">
            <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><circle cx="11" cy="11" r="7" /><path d="M20 20l-3.5-3.5" /></svg>
            <input value={q} onChange={(e) => { setQ(e.target.value); if (e.target.value) setCat("all"); }} placeholder={t("sh.search")} />
          </label>
          <div className="st-wallet" title={t("sh.earn")}>
            <Gem size={20} /><b>{Math.round(gems).toLocaleString("en-US")}</b>
          </div>
        </div>
      </header>

      {premium && <div className="st-pro"><Icon k="crown" size={17} w={2.2} />{t("sh.proOn", { date: fmtDate(st.premium_until) })}</div>}
      <div className="st-status">
        <span><Icon k="freeze" size={14} w={2} />{t("sh.freezes")} <b>{st.streak_freezes}/5</b></span>
        {boostMin > 0 && <span className="live"><Icon k="bolt" size={14} w={2} />{t("sh.boostOn")} <b>{boostMin} {t("sh.min")}</b></span>}
        {amuletOn && <span><Icon k="amulet" size={14} w={2} />{t("sh.i.amulet")}</span>}
        {!premium && <span><Icon k="crown" size={14} w={2} />{t("sh.premiumOff")}</span>}
        <span className="muted">{t("sh.earn")}</span>
      </div>

      {!q && cat === "all" && (
        <section className={`st-show th-${cur.th}`} style={{ "--a": TH[cur.th][0], "--b": TH[cur.th][1], "--c": TH[cur.th][2] }}>
          <span className="st-show-bg" aria-hidden="true" />
          <span className="st-gridlines" aria-hidden="true">{[1, 2, 3].map((k) => <i key={k} style={{ "--x": `${k * 25}%` }} />)}<b /><b /></span>
          <span className="st-marq" aria-hidden="true" key={`m${slide}`}><span>{Array.from({ length: 4 }, () => `${nameOf(cur.id)} · `).join("")}</span><span>{Array.from({ length: 4 }, () => `${nameOf(cur.id)} · `).join("")}</span></span>
          <span className="st-parts" aria-hidden="true" key={`p${slide}`}>
            {Array.from({ length: 12 }, (_, k) => <i key={k} style={{ "--x": `${(k * 37) % 100}%`, "--d": `${7 + (k % 5) * 1.6}s`, "--dl": `${-k * 1.1}s`, "--s": `${.6 + (k % 3) * .3}`, "--r": `${(k % 2 ? 1 : -1) * (40 + k * 12)}deg` }}>
              {cur.part === "gem" ? <Gem size={18} /> : <Icon k={cur.part} size={18} w={1.8} />}
            </i>)}
          </span>
          <div className="st-show-txt" key={`t${slide}`}>
            <span className="st-kick">{cur.k}</span>
            <h2>{cur.h}</h2>
            <p>{cur.p}</p>
            <div className="st-hero-act">
              <button type="button" className="st-btn light" onClick={() => open(cur.id)}>{t("sh.view")}</button>
              <span className="st-hero-price"><Gem size={18} />{st.deal === cur.id && <s>{BY_ID[cur.id].price}</s>}{priceOf(cur.id).toLocaleString("en-US")}</span>
            </div>
          </div>
          <div className="st-show-obj" key={`o${slide}`}><span className="st-hero-glow" /><Product id={cur.id} profile={profile} big /></div>
          <div className="st-thumbs" role="tablist">
            {slides.map((x, k) => (
              <button key={x.id + k} type="button" role="tab" aria-selected={k === slide} className={k === slide ? "on" : ""} onClick={() => setSlide(k)} title={nameOf(x.id)}>
                <span><Product id={x.id} profile={profile} /></span>
                {k === slide && <i className="st-thumb-bar" />}
              </button>
            ))}
          </div>
        </section>
      )}

      {!q && cat === "all" && (
        <section className="st-stats">
          {[
            [CATALOG.length, t("sh.st.items"), 78], [CATS.length, t("sh.st.cats"), 46], ["-30%", <>{t("sh.st.deal")} · <Countdown /></>, 92],
            [Math.round(gems).toLocaleString("en-US"), t("sh.balance"), 62],
          ].map(([v, l, h], k) => (
            <div key={k} className="st-stat" style={{ "--h": `${h}%`, "--k": k }}>
              <b>{v}</b><small>{l}</small><i aria-hidden="true" />
            </div>
          ))}
        </section>
      )}

      {!q && cat === "all" && (
        <div className="st-ticker" aria-hidden="true">
          <span>{CATS.map((c) => `${t(`sh.cat.${c}`)} ✦ `).join("")}</span><span>{CATS.map((c) => `${t(`sh.cat.${c}`)} ✦ `).join("")}</span>
        </div>
      )}

      <nav className="st-cats" role="tablist">
        <div className="st-cats-l">
          {["all", ...CATS].map((c) => (
            <button key={c} type="button" role="tab" aria-selected={cat === c} className={cat === c ? "on" : ""} onClick={() => { setCat(c); setQ(""); }}>
              {t(`sh.cat.${c}`)}<small>{c === "all" ? CATALOG.length : counts[c]}</small>
            </button>
          ))}
        </div>
        <label className="st-sort">
          <span>{t("sh.sort")}</span>
          <select value={sort} onChange={(e) => setSort(e.target.value)}>
            <option value="rec">{t("sh.sort.rec")}</option><option value="asc">{t("sh.sort.asc")}</option><option value="desc">{t("sh.sort.desc")}</option>
          </select>
        </label>
      </nav>

      <div className="st-list" key={`l${cat}${sort}${q ? 1 : 0}`}>
      <span className="st-cells" key={`c${cat}${sort}`} aria-hidden="true">{Array.from({ length: 24 }, (_, k) => <i key={k} style={{ "--k": (k % 6) + Math.floor(k / 6) }} />)}</span>
      {cat === "all" && !q && sort === "rec" ? CATS.map((c) => (
        <section key={c} className="st-shelf">
          <div className="st-shelf-h">
            <h2>{t(`sh.cat.${c}`)}</h2>
            <p>{t(`sh.catd.${c}`)}</p>
            <button type="button" onClick={() => setCat(c)}>{t("sh.seeAll", { n: counts[c] })}</button>
          </div>
          <div className={`st-grid g-${c}`}>{CATALOG.filter((x) => x.cat === c).slice(0, c === "premium" ? 2 : 3).map((x, i) => Tile({ x, i }))}</div>
        </section>
      )) : (
        <section className="st-shelf">
          {list.length ? <div className={`st-grid g-${cat}`}>{list.map((x, i) => Tile({ x, i }))}</div>
            : <p className="st-empty">{t("sh.empty")}</p>}
        </section>
      )}
      </div>

      {view && (() => {
        const x = BY_ID[view], s = stateOf(view), cos = !!slotOf(view);
        const after = (st.gems ?? 0) - priceOf(view);
        const pv = { ...profile, frame: st.frame, banner: st.banner, name_color: st.name_color, title: st.title, badge: st.badge };
        if (cos) pv[slotOf(view)] = view;
        return (
          <div className="lgx-modal-bg st-bg" onClick={() => !busy && setView(null)}>
            <div className="st-pd" role="dialog" aria-modal="true" aria-label={nameOf(view)} onClick={(e) => e.stopPropagation()}>
              <button type="button" className="st-x" onClick={() => setView(null)} aria-label={t("sh.cancel")}><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><path d="M6 6l12 12M18 6L6 18" /></svg></button>
              <div className="st-pd-stage">
                {Tag({ id: view })}
                <span className="stp-obj"><Product id={view} profile={profile} big /></span>
                <span className="stp-floor" aria-hidden="true" />
              </div>
              <div className="st-pd-info">
                <span className="stp-meta"><i className={`rd r-${x.rar}`} />{t(`sh.r.${x.rar}`)} · {t(`sh.cat1.${x.cat}`)}</span>
                <h2>{nameOf(view)}</h2>
                <p>{descOf(view)}</p>
                {x.cat === "bundle" && (
                  <ul className="st-inc">{BUNDLE[view].map((b) => <li key={b}><span className="st-inc-obj"><Product id={b} profile={profile} /></span>{nameOf(b)}<span className="stp-price"><Gem size={12} />{BY_ID[b].price}</span></li>)}
                    <li className="sum">{t("sh.saveN", { n: BUNDLE[view].reduce((a, b) => a + BY_ID[b].price, 0) - x.price })}</li></ul>
                )}
                {x.cat === "premium" && (
                  <ul className="st-perks">{["sh.p1", "sh.p2", "sh.p3", view === "premium_month" ? "sh.p4m" : "sh.p4w"].map((p) => <li key={p}><Icon k="check" size={15} w={2.6} />{t(p)}</li>)}</ul>
                )}
                {cos && (
                  <div className="st-prev">
                    <small>{t("sh.onProfile")}</small>
                    <div className="st-prev-card">
                      <div className={`st-prev-ban${pv.banner ? ` pb ${pv.banner}` : ""}`}>{pv.banner && <span className="pb-fx" />}</div>
                      <div className="st-prev-row">
                        <Avatar user={pv} size={56} />
                        <div>
                          <b className={pv.name_color ? `nc ${pv.name_color}` : ""}>{profile?.full_name || profile?.username}</b><BadgeMini id={pv.badge} size={18} />
                          {pv.title && <span className={`ut ${pv.title} sm`}>{t(`sh.i.${pv.title}`)}</span>}
                        </div>
                      </div>
                    </div>
                  </div>
                )}
                {view === "wager" && st.wager && (
                  <div className="st-prog"><i><em style={{ width: `${(Math.min(7, st.wager.progress) / 7) * 100}%` }} /></i><small>{t("sh.wager.on", { n: Math.min(7, st.wager.progress) })}</small></div>
                )}
                {err && <p className="sh-err">{err}</p>}
                <div className="st-pd-buy">
                  {s === "on" ? <button type="button" className="st-btn ghost" onClick={() => equip(view, true)}>{t("sh.remove")}</button>
                    : s === "own" ? <button type="button" className="st-btn" onClick={() => equip(view, false)}>{t("sh.equip")}</button>
                    : s === "prem" ? <button type="button" className="st-btn gold" onClick={() => open("premium_month")}>{t("sh.getPremium")}</button>
                    : s === "claim" ? <button type="button" className="st-btn" onClick={claim}><Gem size={16} />{t("sh.wager.claim")}</button>
                    : s === "active" ? <span className="stp-st ok big">{view === "amulet" ? t("sh.amulet.on") : t("sh.active")}</span>
                    : s === "na" ? <span className="stp-st big">{t("sh.repair.none")}</span>
                    : s === "full" ? <span className="stp-st big">{t("sh.err.freeze_max")}</span>
                    : <>
                        <button type="button" className="st-btn" disabled={!can(view) || busy} onClick={() => buy(view)}>
                          {busy ? "…" : <>{s === "renew" ? t("sh.renew") : t("sh.buy")} · <Gem size={16} />{priceOf(view).toLocaleString("en-US")}</>}
                        </button>
                        <small className={`st-after${can(view) ? "" : " no"}`}>{can(view) ? t("sh.after", { n: after.toLocaleString("en-US") }) : t("sh.need", { n: (-after).toLocaleString("en-US") })}</small>
                      </>}
                </div>
              </div>
            </div>
          </div>
        );
      })()}

      {done && (
        <div className="lgx-modal-bg" onClick={() => setDone(null)}>
          <div className={`lgx-modal sh-modal sh-done${done.id === "chest" ? " chest" : ""}`} role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <span className="sh-rays" aria-hidden="true" />
            <span className="sh-burst" aria-hidden="true">{Array.from({ length: 18 }, (_, k) => <i key={k} style={{ "--a": `${k * 20}deg`, "--d": `${80 + (k % 3) * 26}px` }} />)}</span>
            <div className="st-done-obj"><Product id={done.reward?.type === "item" ? done.reward.item : done.id} profile={profile} /></div>
            <h2>{done.reward ? t("sh.chestOpen") : t("sh.done")}</h2>
            <p className="sh-reward">{done.reward
              ? (done.reward.type === "gems" ? t("sh.reward.gems", { n: done.reward.n }) : done.reward.type === "freeze" ? t("sh.reward.freeze")
                : done.reward.type === "boost" ? t("sh.reward.boost") : t("sh.reward.item", { name: nameOf(done.reward.item) }))
              : nameOf(done.id)}</p>
            <button type="button" className="st-btn" onClick={() => setDone(null)}>{t("sh.ok")}</button>
          </div>
        </div>
      )}
    </div>
  );
}
