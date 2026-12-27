// Do'kon: streak himoyasi, XP kuchaytirgichlar, sirli sandiq, Premium va profil bezaklari.
// Narxlar, kunlik chegirma va tekshiruv serverda (shop_state / shop_buy / shop_equip / shop_wager_claim).
import { useEffect, useMemo, useRef, useState } from "react";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Avatar from "../components/Avatar";
import { useCountUp } from "../components/MockCards";

const PRICES = {
  freeze_1: 50, freeze_3: 130, repair: 200, amulet: 100, wager: 50, boost_15: 40, boost_30: 80, boost_60: 140, chest: 100,
  premium_week: 350, premium_month: 1000,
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

// Kartaga sichqoncha ergashadigan yorug'lik va yengil 3D og'ish
function useTilt() {
  const ref = useRef(null);
  useEffect(() => {
    const root = ref.current;
    if (!root || window.matchMedia?.("(hover: none)").matches) return;
    const move = (e) => {
      const card = e.target.closest?.(".si");
      if (!card || !root.contains(card)) return;
      const r = card.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      card.style.setProperty("--mx", `${x * 100}%`); card.style.setProperty("--my", `${y * 100}%`);
      card.style.setProperty("--rx", `${(0.5 - y) * 7}deg`); card.style.setProperty("--ry", `${(x - 0.5) * 9}deg`);
    };
    const leave = (e) => { const card = e.target.closest?.(".si"); if (card) { card.style.removeProperty("--rx"); card.style.removeProperty("--ry"); } };
    root.addEventListener("pointermove", move);
    root.addEventListener("pointerout", leave);
    return () => { root.removeEventListener("pointermove", move); root.removeEventListener("pointerout", leave); };
  }, []);
  return ref;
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
  const tilt = useTilt();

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

  const Price = ({ id, wide, label }) => (
    <button type="button" className={`sh-buy${wide ? " wide" : ""}`} disabled={!can(id)} onClick={() => open(id)} title={can(id) ? "" : t("sh.notEnough")}>
      {label && <span>{label}</span>}
      <Gem size={15} />
      {st.deal === id && <s>{PRICES[id]}</s>}
      {priceOf(id)}
    </button>
  );

  // Bitta mahsulot kartasi: qorong'i sahna + nom + tavsif + narx
  const Item = ({ id, glyph, desc, children, action, note, i = 0 }) => (
    <article className={`si r-${RARITY[id]}${st.deal === id ? " deal" : ""}`} style={{ "--i": i }}>
      <div className="si-stage">
        <span className="si-spot" aria-hidden="true" />
        <span className="si-grid" aria-hidden="true" />
        <span className="si-rar">{t(`sh.r.${RARITY[id]}`)}</span>
        {st.deal === id && <span className="si-off">{t("sh.off")}</span>}
        {children || (
          <svg className="si-glyph" viewBox="0 0 24 24" width="64" height="64" fill="none" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{GLYPH[glyph]}</svg>
        )}
        <span className="si-floor" aria-hidden="true" />
      </div>
      <div className="si-body">
        <b>{nameOf(id)}</b>
        {desc && <p>{desc}</p>}
        {note && <small className="si-note">{note}</small>}
        <div className="si-act">{action || <Price id={id} />}</div>
      </div>
    </article>
  );

  const styleAction = (id) => {
    const own = has(id), on = equippedOf(id);
    if (own) return <button type="button" className={`sh-equip${on ? " on" : ""}`} onClick={() => equip(id, on)}>{on ? t("sh.equipped") : t("sh.equip")}</button>;
    if (PREMIUM_ONLY.has(id)) return <button type="button" className="sh-equip prem" onClick={() => setTab("premium")}>{t("sh.premium")}</button>;
    return <Price id={id} />;
  };

  return (
    <div className="sh" ref={tilt}>
      <section className="sh-hero">
        <span className="sh-hero-fx" aria-hidden="true" />
        <div className="sh-hero-l">
          <h1>{t("sh.title")}</h1>
          <p>{t("sh.sub")}</p>
          <div className="sh-status">
            <span className="sh-pill"><i className="c-ice" />{t("sh.freezes")} <b>{st.streak_freezes}/5</b></span>
            {boostMin > 0 && <span className="sh-pill live"><i className="c-amber" />{t("sh.boostOn")} <b>{boostMin} {t("sh.min")}</b></span>}
            {amuletOn && <span className="sh-pill"><i className="c-violet" />{t("sh.amulet")}</span>}
            <span className={`sh-pill${premium ? " prem" : ""}`}><i className="c-gold" />{premium ? t("sh.premiumOn", { date: fmtDate(st.premium_until) }) : t("sh.premiumOff")}</span>
          </div>
        </div>
        <div className="sh-wallet">
          <div className="sh-bigGem" aria-hidden="true"><Gem size={78} /><span className="sh-ring" /></div>
          <div>
            <small>{t("sh.balance")}</small>
            <b>{Math.round(gems)}</b>
          </div>
          <p>{t("sh.earn")}</p>
        </div>
      </section>

      <nav className="sh-tabs" role="tablist">
        {["all", "premium", "boost", "style"].map((k) => (
          <button key={k} type="button" role="tab" aria-selected={tab === k} className={tab === k ? "on" : ""} onClick={() => setTab(k)}>{t(`sh.tab.${k}`)}</button>
        ))}
      </nav>

      {tab === "all" && st.deal && (
        <section className="sh-sec">
          <div className="sh-sec-h"><h2>{t("sh.sec.deal")}</h2><small>{t("sh.dealEnds")}</small></div>
          <div className="sh-deal">
            <Item id={st.deal} glyph={st.deal.startsWith("boost") ? "bolt" : st.deal.startsWith("freeze") ? "freeze" : st.deal === "chest" ? "chest" : "crown"}
              action={slotOf(st.deal) ? styleAction(st.deal) : <Price id={st.deal} />}>
              {slotOf(st.deal) && <StylePreview id={st.deal} profile={profile} t={t} />}
            </Item>
            <Item id="chest" glyph="chest" desc={t("sh.chest.d")} i={1} />
          </div>
        </section>
      )}

      {show("premium") && (
        <section className="sh-sec">
          <h2>{t("sh.sec.premium")}</h2>
          <div className="sh-prem">
            {[["premium_week", "sh.pw", "sh.perWeek", "sh.p4w"], ["premium_month", "sh.pm", "sh.perMonth", "sh.p4m"]].map(([id, nk, pk, fk], i) => (
              <article key={id} className={`sh-plan si${i ? " best" : ""}`} style={{ "--i": i }}>
                <span className="si-holo" aria-hidden="true" />
                {i === 1 && <span className="sh-best">{t("sh.best")}</span>}
                <div className="sh-plan-top">
                  <span className="sh-crown" aria-hidden="true"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round">{GLYPH.crown}</svg></span>
                  <div><b>{t(nk)}</b><small>{t(pk)}</small></div>
                </div>
                <ul>
                  {["sh.p1", "sh.p2", "sh.p3", fk].map((p) => <li key={p}><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>{t(p)}</li>)}
                </ul>
                <Price id={id} wide />
              </article>
            ))}
          </div>
        </section>
      )}

      {show("boost") && (
        <>
          <section className="sh-sec">
            <h2>{t("sh.sec.streak")}</h2>
            <div className="sh-row4">
              <Item id="freeze_1" glyph="freeze" desc={t("sh.freeze1.d")} note={`${st.streak_freezes}/5`} />
              <Item id="freeze_3" glyph="freeze" desc={t("sh.freeze3.d")} i={1}><svg className="si-glyph" viewBox="0 0 24 24" width="64" height="64" fill="none" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" strokeLinejoin="round">{GLYPH.freeze}</svg><span className="si-x">×3</span></Item>
              <Item id="repair" glyph="repair" i={2} desc={t("sh.repair.d")}
                action={st.repair_available > 0 ? <Price id="repair" label={t("sh.repair.can", { n: st.repair_available })} /> : <span className="si-muted">{t("sh.repair.none")}</span>} />
              <Item id="amulet" glyph="amulet" i={3} desc={t("sh.amulet.d")} action={amuletOn ? <span className="si-muted ok">{t("sh.amulet.on")}</span> : null} />
              <Item id="wager" glyph="wager" i={4} desc={t("sh.wager.d")}
                action={st.wager ? (st.wager.ready
                  ? <button type="button" className="sh-equip" onClick={claim}><Gem size={14} /> {t("sh.wager.claim")}</button>
                  : <span className="si-prog"><i><em style={{ width: `${(Math.min(7, st.wager.progress) / 7) * 100}%` }} /></i><small>{t("sh.wager.on", { n: Math.min(7, st.wager.progress) })}</small></span>) : null} />
            </div>
          </section>
          <section className="sh-sec">
            <h2>{t("sh.sec.xp")}</h2>
            <div className="sh-row4">
              {[["boost_15", 15], ["boost_30", 30], ["boost_60", 60]].map(([id, n], i) => (
                <Item key={id} id={id} glyph="bolt" desc={t(`sh.boost${n}.d`)} i={i}>
                  <svg className="si-glyph" viewBox="0 0 24 24" width="64" height="64" fill="none" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" strokeLinejoin="round">{GLYPH.bolt}</svg>
                  <span className="si-x">{n}′</span>
                </Item>
              ))}
              <Item id="chest" glyph="chest" desc={t("sh.chest.d")} i={3} />
            </div>
          </section>
        </>
      )}

      {show("style") && (
        <>
          <section className="sh-sec">
            <h2>{t("sh.sec.frames")}</h2>
            <div className="sh-row6">
              {FRAMES.map((id, i) => (
                <Item key={id} id={id} i={i} action={styleAction(id)} note={equippedOf(id) ? "" : PREMIUM_ONLY.has(id) && !has(id) ? t("sh.premiumOnly") : ""}>
                  <StylePreview id={id} profile={profile} t={t} />
                </Item>
              ))}
            </div>
          </section>
          <section className="sh-sec">
            <h2>{t("sh.sec.banners")}</h2>
            <div className="sh-row3">
              {BANNERS.map((id, i) => <Item key={id} id={id} i={i} action={styleAction(id)}><StylePreview id={id} profile={profile} t={t} /></Item>)}
            </div>
          </section>
          <section className="sh-sec">
            <h2>{t("sh.sec.names")}</h2>
            <div className="sh-row4">
              {NAMES.map((id, i) => <Item key={id} id={id} i={i} action={styleAction(id)}><StylePreview id={id} profile={profile} t={t} /></Item>)}
            </div>
          </section>
          <section className="sh-sec">
            <h2>{t("sh.sec.titles")}</h2>
            <div className="sh-row5">
              {TITLES.map((id, i) => <Item key={id} id={id} i={i} action={styleAction(id)}><StylePreview id={id} profile={profile} t={t} /></Item>)}
            </div>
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
  if (id.startsWith("frame_")) return <div className="sp-frame"><Avatar user={{ ...profile, frame: id }} size={76} /></div>;
  if (id.startsWith("banner_")) return (
    <div className={`sp-banner pb ${id}`}><span className="pb-fx" /><span className="sp-banner-av"><Avatar user={{ ...profile, frame: null }} size={38} /></span></div>
  );
  if (id.startsWith("name_")) return <div className="sp-name"><span className={`nc ${id}`}>{name}</span></div>;
  return <div className="sp-title"><span className={`ut ${id}`}>{t(`sh.t.${id}`)}</span></div>;
}
