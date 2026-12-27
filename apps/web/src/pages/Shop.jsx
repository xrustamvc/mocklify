// Do'kon: streak himoyasi, XP kuchaytirgichlar, sirli sandiq, Premium va profil bezaklari.
// Narxlar, kunlik chegirma va tekshiruv serverda (shop_state / shop_buy / shop_equip / shop_wager_claim).
import { useEffect, useMemo, useState } from "react";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Avatar from "../components/Avatar";
import { useCountUp } from "../components/MockCards";

const PRICES = {
  freeze_1: 50, freeze_3: 130, repair: 200, amulet: 100, wager: 50, boost_15: 40, boost_30: 80, boost_60: 140, chest: 100,
  premium_week: 1200, premium_month: 4000,
  frame_gold: 150, frame_neon: 200, frame_fire: 250, frame_ice: 250, frame_aurora: 0, frame_crown: 600,
  banner_sunset: 120, banner_ocean: 120, banner_forest: 120, banner_galaxy: 250, banner_city: 250, banner_gold: 0,
  name_gold: 180, name_ocean: 150, name_sunset: 150, name_aurora: 0,
  title_scholar: 100, title_nightowl: 100, title_ielts: 150, title_polyglot: 200, title_legend: 500,
};
const RARITY = {
  freeze_1: "common", freeze_3: "rare", repair: "rare", amulet: "rare", wager: "epic", boost_15: "common", boost_30: "rare", boost_60: "epic", chest: "epic",
  frame_gold: "rare", frame_neon: "epic", frame_fire: "epic", frame_ice: "epic", frame_crown: "legendary", frame_aurora: "legendary",
  banner_sunset: "rare", banner_ocean: "rare", banner_forest: "rare", banner_galaxy: "epic", banner_city: "epic", banner_gold: "legendary",
  name_ocean: "rare", name_sunset: "rare", name_gold: "epic", name_aurora: "legendary",
  title_scholar: "common", title_nightowl: "common", title_ielts: "rare", title_polyglot: "epic", title_legend: "legendary",
};
const FRAMES = ["frame_gold", "frame_neon", "frame_fire", "frame_ice", "frame_crown", "frame_aurora"];
const BANNERS = ["banner_sunset", "banner_ocean", "banner_forest", "banner_galaxy", "banner_city", "banner_gold"];
const NAMES = ["name_ocean", "name_sunset", "name_gold", "name_aurora"];
const TITLES = ["title_scholar", "title_nightowl", "title_ielts", "title_polyglot", "title_legend"];
const PREMIUM_ONLY = new Set(["frame_aurora", "banner_gold", "name_aurora"]);
const slotOf = (id) => (id.startsWith("frame_") ? "frame" : id.startsWith("banner_") ? "banner" : id.startsWith("name_") ? "name_color" : id.startsWith("title_") ? "title" : null);

// Chiziqli belgilar (shisha sahnada yorug'lik bilan chiziladi)
const GLYPH = {
  freeze: <path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5M4 10.5l2.6 1.5L4 13.5M20 10.5l-2.6 1.5 2.6 1.5" />,
  repair: <><path d="M12 3c1.2 3-1.6 4.6-1.6 7.3 0 1.4 1 2.4 2.3 2.4 1.7 0 2.5-1.6 2.2-3.5 2 1.6 3.1 4 3.1 6.3A6 6 0 0 1 6 15.5C6 10.6 10.6 8.8 12 3z" /><path d="M9.5 16.5h5M12 14v5" /></>,
  amulet: <><path d="M8 3h8M12 3v3" /><circle cx="12" cy="14" r="7" /><path d="M14.5 11.2a3.6 3.6 0 1 0 0 5.6 3 3 0 1 1 0-5.6z" /></>,
  wager: <><rect x="3" y="7" width="10" height="10" rx="2.4" transform="rotate(-12 8 12)" /><rect x="11" y="7" width="10" height="10" rx="2.4" transform="rotate(10 16 12)" /><circle cx="7" cy="11" r=".9" /><circle cx="9" cy="13.4" r=".9" /><circle cx="16" cy="12" r=".9" /></>,
  bolt: <path d="M13 2L4.5 13.5H11l-1 8.5 8.5-11.5H12z" />,
  chest: <><path d="M3 10h18v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" /><path d="M3 10V8a5 5 0 0 1 5-5h8a5 5 0 0 1 5 5v2" /><path d="M10 10v4h4v-4M3 14h7M14 14h7" /></>,
  crown: <><path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 10H5z" /><path d="M5 21h14" /></>,
};

function Gem({ size = 18 }) {
  return (
    <svg className="sh-gem" viewBox="0 0 24 24" width={size} height={size} aria-hidden="true">
      <path d="M7 3h10l5 6-10 12L2 9z" fill="#5AB8F0" />
      <path d="M7 3h10l5 6H2z" fill="#9BD6F7" />
      <path d="M2 9h20L12 21z" fill="#2C93D6" />
      <path d="M7 3l5 6 5-6M2 9l10 12L22 9" fill="none" stroke="#E6F5FE" strokeWidth=".8" strokeLinejoin="round" opacity=".7" />
    </svg>
  );
}

// Har bir narsaning rangi ilovadagi bo'lim ranglaridan olinadi (Section Practice bilan bir xil tizim)
const TONE = {
  freeze_1: "listening", freeze_3: "listening", repair: "math", amulet: "rw", wager: "reading",
  boost_15: "speaking", boost_30: "speaking", boost_60: "speaking", chest: "writing",
};
const RAR_TONE = { common: "slate", rare: "listening", epic: "writing", legendary: "gold" };
const toneOf = (id) => TONE[id] || RAR_TONE[RARITY[id]] || "listening";
const GLYPH_OF = (id) => (id.startsWith("freeze") ? "freeze" : id.startsWith("boost") ? "bolt" : GLYPH[id] ? id : id === "chest" ? "chest" : "crown");
const NUM = { freeze_1: "×1", freeze_3: "×3", repair: "+2", amulet: "2d", wager: "×2", boost_15: "15′", boost_30: "30′", boost_60: "60′", chest: "?" };

const Glyph = ({ k, size = 22, w = 1.9 }) => (
  <svg viewBox="0 0 24 24" width={size} height={size} fill="none" stroke="currentColor" strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{GLYPH[k]}</svg>
);

// Banner bezagi: Section Practice'dagi kabi shisha varaqlar, faqat olmos va tangalar bilan
function ShopArt() {
  return (
    <span className="spx-art sh-art" aria-hidden="true">
      <svg viewBox="0 0 170 150">
        <g className="a3"><rect x="92" y="10" width="70" height="92" rx="14" fill="rgba(255,255,255,.14)" stroke="rgba(255,255,255,.35)" transform="rotate(12 127 56)" /></g>
        <g className="a2">
          <circle cx="132" cy="118" r="22" fill="rgba(255,255,255,.2)" stroke="rgba(255,255,255,.55)" />
          <circle cx="132" cy="118" r="13" fill="none" stroke="rgba(255,255,255,.8)" strokeWidth="2" />
        </g>
        <g className="a1">
          <rect x="18" y="20" width="100" height="112" rx="18" fill="rgba(255,255,255,.26)" stroke="rgba(255,255,255,.6)" transform="rotate(-6 68 76)" />
          <g transform="rotate(-6 68 76)">
            <path d="M48 52h40l16 18-36 40-36-40z" fill="rgba(255,255,255,.9)" />
            <path d="M48 52l20 18 20-18M32 70h72M68 70v40" fill="none" stroke="rgba(120,140,200,.45)" strokeWidth="1.6" strokeLinejoin="round" />
          </g>
        </g>
      </svg>
    </span>
  );
}

export default function Shop() {
  const { t, locale } = useI18n();
  const { profile, refreshProfile } = useAuth();
  const [st, setSt] = useState(null);
  const [tab, setTab] = useState("all");
  const [ask, setAsk] = useState(null);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(null);
  const [err, setErr] = useState(null);
  const [now, setNow] = useState(Date.now());

  useEffect(() => { supabase.rpc("shop_state").then(({ data }) => data && setSt(data)); }, []);
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 20000); return () => clearInterval(id); }, []);

  const gems = useCountUp(st?.gems ?? 0);
  const premium = st?.premium_until && new Date(st.premium_until).getTime() > now;
  const boostMin = st?.xp_boost_until ? Math.max(0, Math.ceil((new Date(st.xp_boost_until).getTime() - now) / 60000)) : 0;
  const owned = useMemo(() => new Set(st?.owned || []), [st]);
  const has = (id) => owned.has(id) || (PREMIUM_ONLY.has(id) && premium);
  const priceOf = (id) => (st?.deal === id ? Math.round(PRICES[id] * 0.7) : PRICES[id]);
  const fmtDate = (d) => new Intl.DateTimeFormat(locale, { day: "numeric", month: "short" }).format(new Date(d));
  const today = new Date().toISOString().slice(0, 10);
  const amuletOn = st?.amulet_until && st.amulet_until >= today;

  const nameOf = (id) => {
    if (id.startsWith("frame_")) return t(`sh.f.${id}`);
    if (id.startsWith("banner_")) return t(`sh.b.${id}`);
    if (id.startsWith("name_")) return t(`sh.n.${id}`);
    if (id.startsWith("title_")) return t(`sh.t.${id}`);
    return t({ freeze_1: "sh.freeze1", freeze_3: "sh.freeze3", repair: "sh.repair", amulet: "sh.amulet", wager: "sh.wager", boost_15: "sh.boost15",
      boost_30: "sh.boost30", boost_60: "sh.boost60", chest: "sh.chest", premium_week: "sh.pw", premium_month: "sh.pm" }[id]);
  };

  const buy = async () => {
    if (!ask) return;
    setBusy(true); setErr(null);
    const { data, error } = await supabase.rpc("shop_buy", { p_item: ask.id });
    setBusy(false);
    if (error) {
      const code = ["not_enough_gems", "freeze_max", "premium_only", "owned", "nothing_to_repair", "amulet_active", "wager_active"].find((c) => error.message.includes(c));
      setErr(t(code ? `sh.err.${code}` : "sh.err.generic"));
      return;
    }
    setSt(data); setDone({ ...ask, reward: data.reward }); setAsk(null); refreshProfile();
  };
  const equip = async (id, on) => {
    const { data } = await supabase.rpc("shop_equip", { p_slot: slotOf(id), p_item: on ? null : id });
    if (data) { setSt(data); refreshProfile(); }
  };
  const claim = async () => {
    const { data } = await supabase.rpc("shop_wager_claim");
    if (data) { setSt(data); setDone({ id: "wager", name: t("sh.wager"), reward: { type: "gems", n: 100 } }); refreshProfile(); }
  };
  const open = (id) => { setErr(null); setAsk({ id, name: nameOf(id) }); };
  const can = (id) => (st?.gems ?? 0) >= priceOf(id);

  if (!st) return <div className="loader" />;
  const show = (k) => tab === "all" || tab === k;
  const equippedOf = (id) => st[slotOf(id)] === id;
  const heroTone = { all: "all", premium: "gold", boost: "speaking", style: "writing" }[tab];
  const counts = { all: 9 + 2 + FRAMES.length + BANNERS.length + NAMES.length + TITLES.length, premium: 2, boost: 9, style: FRAMES.length + BANNERS.length + NAMES.length + TITLES.length };
  const TAB_ICO = { all: "chest", premium: "crown", boost: "bolt", style: "frame" };

  const Price = ({ id, label }) => (
    <button type="button" className="shc-buy" disabled={!can(id)} onClick={() => open(id)} title={can(id) ? "" : t("sh.notEnough")}>
      {label && <span>{label}</span>}
      <Gem size={15} />
      {st.deal === id && <s>{PRICES[id]}</s>}
      {priceOf(id)}
    </button>
  );

  const styleAction = (id) => {
    const own = has(id), on = equippedOf(id);
    if (own) return (
      <button type="button" className={`shc-eq${on ? " on" : ""}`} onClick={() => equip(id, on)}>
        {on && <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>}
        {on ? t("sh.equipped") : t("sh.equip")}
      </button>
    );
    if (PREMIUM_ONLY.has(id)) return <button type="button" className="shc-eq prem" onClick={() => setTab("premium")}><Glyph k="crown" size={14} w={2.2} />{t("sh.premium")}</button>;
    return <Price id={id} />;
  };

  // Karta: tepada rangli tasma (shisha belgi, katta xira yozuv), pastda nom, tavsif va narx
  const Card = ({ id, desc, preview, action, note, i = 0 }) => {
    const cos = !!slotOf(id);
    return (
      <article className={`spx-card shc s-${toneOf(id)}${cos ? " cos" : ""}${st.deal === id ? " deal" : ""}`} style={{ "--i": i }}>
        <div className="spx-band shc-band">
          {!cos && <i className="spx-ico shc-ico"><Glyph k={GLYPH_OF(id)} /></i>}
          {!cos && <span className="spx-num">{NUM[id]}</span>}
          {cos && preview}
          {st.deal === id && <span className="shc-off">{t("sh.off")}</span>}
        </div>
        <div className="spx-body">
          <span className="spx-sec">{t(`sh.r.${RARITY[id] || "rare"}`)}</span>
          <b className="spx-title">{nameOf(id)}</b>
          {desc && <p className="shc-desc">{desc}</p>}
          <div className="spx-foot">{action || <Price id={id} />}{note && <span className="spx-best">{note}</span>}</div>
        </div>
      </article>
    );
  };
  const Cos = ({ id, i }) => (
    <Card id={id} i={i} action={styleAction(id)} preview={<StylePreview id={id} profile={profile} t={t} />}
      note={PREMIUM_ONLY.has(id) && !has(id) ? t("sh.premiumOnly") : null} />
  );
  const SecHead = ({ k, s }) => (
    <div className="shs-h"><h2>{t(`sh.sec.${k}`)}</h2>{s && <p>{t(`sh.sec.${s}.s`)}</p>}</div>
  );

  const deal = st.deal;
  return (
    <div className="practice spx sh2">
      <header className={`spx-hero t-${heroTone} sh2-hero`}>
        <span key={`w-${heroTone}`} className="spx-wipe" aria-hidden="true" />
        <span key={`m-${tab}`} className="spx-mark" aria-hidden="true">{tab === "all" ? "SHOP" : t(`sh.tab.${tab}`)}</span>
        <ShopArt />
        <div className="spx-hero-txt">
          <div className="sh2-chips">
            <span className="spx-ws"><Glyph k="freeze" size={13} w={2.2} />{t("sh.freezes")} {st.streak_freezes}/5</span>
            {boostMin > 0 && <span className="spx-ws live"><Glyph k="bolt" size={13} w={2.2} />{t("sh.boostOn")} · {boostMin} {t("sh.min")}</span>}
            {amuletOn && <span className="spx-ws"><Glyph k="amulet" size={13} w={2.2} />{t("sh.amulet")}</span>}
            <span className="spx-ws"><Glyph k="crown" size={13} w={2.2} />{premium ? t("sh.premiumOn", { date: fmtDate(st.premium_until) }) : t("sh.premiumOff")}</span>
          </div>
          <h1>{t("sh.title")}</h1>
          <p>{t("sh.sub")} {t("sh.earn")}</p>
          <button type="button" className="spx-random" onClick={() => open("chest")} disabled={!can("chest")}>
            <Glyph k="chest" size={18} w={2} />{t("sh.chestBtn")}<span className="sh2-cost"><Gem size={14} />{PRICES.chest}</span>
          </button>
        </div>
        <div className="spx-ring sh2-wallet" aria-label={`${st.gems} ${t("sh.gems")}`}>
          <svg width="128" height="128" viewBox="0 0 128 128" aria-hidden="true">
            <circle cx="64" cy="64" r="56" fill="rgba(255,255,255,.14)" stroke="rgba(255,255,255,.3)" strokeWidth="1.5" />
            <circle cx="64" cy="64" r="56" fill="none" stroke="#FFFFFF" strokeWidth="3" strokeLinecap="round" strokeDasharray="60 292" className="sh2-orbit" />
          </svg>
          <span><Gem size={26} /><b>{Math.round(gems)}</b><em>{t("sh.gems")}</em></span>
        </div>
      </header>

      <div className="spx-tabs" role="tablist">
        {["all", "premium", "boost", "style"].map((k) => (
          <button key={k} type="button" role="tab" aria-selected={tab === k} className={`spx-tab s-${{ all: "all", premium: "gold", boost: "speaking", style: "writing" }[k]}`} onClick={() => setTab(k)}>
            <i className="spx-tab-ico" aria-hidden="true">{TAB_ICO[k] === "frame"
              ? <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><circle cx="12" cy="12" r="8.5" /><circle cx="12" cy="10" r="3" /><path d="M6.8 18.2c1.2-2 3-3 5.2-3s4 1 5.2 3" /></svg>
              : <Glyph k={TAB_ICO[k]} size={17} w={2} />}</i>
            {t(`sh.tab.${k}`)}<span className="count">{counts[k]}</span>
          </button>
        ))}
      </div>

      {tab === "all" && deal && (
        <section className={`sh2-deal s-${toneOf(deal)}`}>
          <span className="spx-mark" aria-hidden="true">-30%</span>
          <div className="sh2-deal-txt">
            <span className="spx-ws">{t("sh.sec.deal")} · {t("sh.dealEnds")}</span>
            <h2>{nameOf(deal)}</h2>
            <p>{t("sh.deal.t")} · {t(`sh.r.${RARITY[deal] || "rare"}`)}</p>
            {slotOf(deal) && has(deal) ? styleAction(deal) : (
              <button type="button" className="spx-random" disabled={!can(deal)} onClick={() => open(deal)}>
                <Gem size={16} /><s>{PRICES[deal]}</s>{priceOf(deal)}
              </button>
            )}
          </div>
          <div className="sh2-deal-art">
            {slotOf(deal) ? <StylePreview id={deal} profile={profile} t={t} /> : <i className="spx-ico"><Glyph k={GLYPH_OF(deal)} size={44} w={1.6} /></i>}
          </div>
        </section>
      )}

      {show("premium") && (
        <section className="shs">
          <SecHead k="premium" s="premium" />
          <div className="sh2-prem">
            {[["premium_week", "sh.pw", "sh.perWeek", "sh.p4w", "writing"], ["premium_month", "sh.pm", "sh.perMonth", "sh.p4m", "gold"]].map(([id, nk, pk, fk, tone], i) => (
              <article key={id} className={`sh2-plan t-${tone}`} style={{ "--i": i }}>
                <span className="spx-mark" aria-hidden="true">PRO</span>
                {i === 1 && <span className="sh2-best">{t("sh.best")}</span>}
                <div className="sh2-plan-top">
                  <i className="spx-ico"><Glyph k="crown" /></i>
                  <div><b>{t(nk)}</b><small>{t(pk)}</small></div>
                </div>
                <ul>
                  {["sh.p1", "sh.p2", "sh.p3", fk].map((p) => <li key={p}><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" strokeWidth="2.8" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>{t(p)}</li>)}
                </ul>
                <button type="button" className="spx-random" disabled={!can(id)} onClick={() => open(id)}><Gem size={16} />{priceOf(id)}</button>
              </article>
            ))}
          </div>
        </section>
      )}

      {show("boost") && (
        <>
          <section className="shs">
            <SecHead k="streak" s="streak" />
            <div className="shg n5">
              <Card id="freeze_1" desc={t("sh.freeze1.d")} note={`${st.streak_freezes}/5`} />
              <Card id="freeze_3" desc={t("sh.freeze3.d")} i={1} />
              <Card id="repair" i={2} desc={t("sh.repair.d")}
                action={st.repair_available > 0 ? <Price id="repair" label={t("sh.repair.can", { n: st.repair_available })} /> : <span className="shc-muted">{t("sh.repair.none")}</span>} />
              <Card id="amulet" i={3} desc={t("sh.amulet.d")} action={amuletOn ? <span className="shc-muted ok">{t("sh.amulet.on")}</span> : null} />
              <Card id="wager" i={4} desc={t("sh.wager.d")}
                action={st.wager ? (st.wager.ready
                  ? <button type="button" className="shc-buy" onClick={claim}><Gem size={14} />{t("sh.wager.claim")}</button>
                  : <span className="shc-prog"><i><em style={{ width: `${(Math.min(7, st.wager.progress) / 7) * 100}%` }} /></i><small>{t("sh.wager.on", { n: Math.min(7, st.wager.progress) })}</small></span>) : null} />
            </div>
          </section>
          <section className="shs">
            <SecHead k="xp" s="xp" />
            <div className="shg n4">
              {["boost_15", "boost_30", "boost_60"].map((id, i) => <Card key={id} id={id} desc={t(`sh.${id.replace("_", "")}.d`)} i={i} />)}
              <Card id="chest" desc={t("sh.chest.d")} i={3} />
            </div>
          </section>
        </>
      )}

      {show("style") && (
        <>
          <section className="shs">
            <SecHead k="frames" s="style" />
            <div className="shg n6">{FRAMES.map((id, i) => <Cos key={id} id={id} i={i} />)}</div>
          </section>
          <section className="shs">
            <SecHead k="banners" />
            <div className="shg n3">{BANNERS.map((id, i) => <Cos key={id} id={id} i={i} />)}</div>
          </section>
          <section className="shs">
            <SecHead k="names" />
            <div className="shg n4">{NAMES.map((id, i) => <Cos key={id} id={id} i={i} />)}</div>
          </section>
          <section className="shs">
            <SecHead k="titles" />
            <div className="shg n5">{TITLES.map((id, i) => <Cos key={id} id={id} i={i} />)}</div>
          </section>
        </>
      )}

      {ask && (
        <div className="lgx-modal-bg" onClick={() => !busy && setAsk(null)}>
          <div className="lgx-modal sh-modal" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <div className="sh-modal-gem" aria-hidden="true"><Gem size={52} /></div>
            <h2>{t("sh.confirm", { name: ask.name, price: priceOf(ask.id) })}</h2>
            {err && <p className="sh-err">{err}</p>}
            <div className="sh-modal-btns">
              <button type="button" className="pd-btn ghost" onClick={() => setAsk(null)} disabled={busy}>{t("sh.cancel")}</button>
              <button type="button" className="pd-btn" onClick={buy} disabled={busy}><Gem size={15} />{priceOf(ask.id)}</button>
            </div>
          </div>
        </div>
      )}

      {done && (
        <div className="lgx-modal-bg" onClick={() => setDone(null)}>
          <div className={`lgx-modal sh-modal sh-done${done.id === "chest" ? " chest" : ""}`} role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <span className="sh-rays" aria-hidden="true" />
            <span className="sh-burst" aria-hidden="true">{Array.from({ length: 18 }, (_, k) => <i key={k} style={{ "--a": `${k * 20}deg`, "--d": `${80 + (k % 3) * 26}px` }} />)}</span>
            <div className="sh-done-ico" aria-hidden="true">
              {done.id === "chest"
                ? <svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round">{GLYPH.chest}</svg>
                : <svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>}
            </div>
            <h2>{done.reward ? t("sh.chestOpen") : t("sh.done")}</h2>
            <p className="sh-reward">{done.reward
              ? (done.reward.type === "gems" ? t("sh.reward.gems", { n: done.reward.n }) : done.reward.type === "freeze" ? t("sh.reward.freeze")
                : done.reward.type === "boost" ? t("sh.reward.boost") : t("sh.reward.item", { name: t(`sh.f.${done.reward.item}`) }))
              : done.name}</p>
            <button type="button" className="pd-btn lgx-ok" onClick={() => setDone(null)}>{t("sh.ok")}</button>
          </div>
        </div>
      )}
    </div>
  );
}

// Bezaklarning jonli ko'rinishi: ramka avatarda, fon kichik profilda, ism rangi va unvon
function StylePreview({ id, profile, t }) {
  const name = profile?.full_name || profile?.username || "Mocklify";
  if (id.startsWith("frame_")) return <div className="sp-frame"><Avatar user={{ ...profile, frame: id }} size={62} /></div>;
  if (id.startsWith("banner_")) return (
    <div className={`sp-banner pb ${id}`}><span className="pb-fx" /><span className="sp-banner-av"><Avatar user={{ ...profile, frame: null }} size={34} /></span></div>
  );
  if (id.startsWith("name_")) return <div className="sp-name"><Avatar user={{ ...profile, frame: null }} size={26} /><span className={`nc ${id}`}>{name}</span></div>;
  return <div className="sp-title"><span className={`ut ${id}`}>{t(`sh.t.${id}`)}</span></div>;
}
