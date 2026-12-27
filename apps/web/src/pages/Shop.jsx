// Do'kon: olmoslarga streak muzlatish, 2× XP, Premium va profil bezaklari (ramka, fon).
// Narxlar va tekshiruv serverda (shop_buy / shop_equip / shop_state).
import { useEffect, useMemo, useState } from "react";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import Avatar from "../components/Avatar";
import { useCountUp } from "../components/MockCards";

const PRICES = {
  freeze_1: 50, freeze_3: 130, boost_30: 80, boost_60: 140, premium_week: 350, premium_month: 1000,
  frame_gold: 150, frame_neon: 200, frame_fire: 250, frame_ice: 250, frame_aurora: 0, frame_crown: 600,
  banner_sunset: 120, banner_ocean: 120, banner_forest: 120, banner_galaxy: 250, banner_city: 250, banner_gold: 0,
};
const FRAMES = ["frame_gold", "frame_neon", "frame_fire", "frame_ice", "frame_crown", "frame_aurora"];
const BANNERS = ["banner_sunset", "banner_ocean", "banner_forest", "banner_galaxy", "banner_city", "banner_gold"];
const PREMIUM_ONLY = new Set(["frame_aurora", "banner_gold"]);

function Gem({ size = 18 }) {
  return (
    <svg className="sh-gem" viewBox="0 0 24 24" width={size} height={size} aria-hidden="true">
      <path d="M7 3h10l5 6-10 12L2 9z" fill="#38BDF8" />
      <path d="M7 3h10l5 6H2z" fill="#7DD3FC" />
      <path d="M2 9h20L12 21z" fill="#0EA5E9" />
      <path d="M7 3l5 6 5-6M2 9l10 12L22 9" fill="none" stroke="#E0F2FE" strokeWidth=".9" strokeLinejoin="round" opacity=".8" />
    </svg>
  );
}

export default function Shop() {
  const { t, locale } = useI18n();
  const { profile, refreshProfile } = useAuth();
  const [st, setSt] = useState(null);
  const [tab, setTab] = useState("all");
  const [ask, setAsk] = useState(null); // { id, name }
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(null); // { id, name }
  const [err, setErr] = useState(null);
  const [now, setNow] = useState(Date.now());

  useEffect(() => { supabase.rpc("shop_state").then(({ data }) => data && setSt(data)); }, []);
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 20000); return () => clearInterval(id); }, []);

  const gems = useCountUp(st?.gems ?? 0);
  const premium = st?.premium_until && new Date(st.premium_until).getTime() > now;
  const boostMin = st?.xp_boost_until ? Math.max(0, Math.ceil((new Date(st.xp_boost_until).getTime() - now) / 60000)) : 0;
  const owned = useMemo(() => new Set(st?.owned || []), [st]);
  const has = (id) => owned.has(id) || (PREMIUM_ONLY.has(id) && premium);
  const fmtDate = (d) => new Intl.DateTimeFormat(locale, { day: "numeric", month: "short" }).format(new Date(d));

  const nameOf = (id) => (id.startsWith("frame_") ? t(`sh.f.${id}`) : id.startsWith("banner_") ? t(`sh.b.${id}`)
    : { freeze_1: t("sh.freeze1"), freeze_3: t("sh.freeze3"), boost_30: t("sh.boost30"), boost_60: t("sh.boost60"), premium_week: t("sh.pw"), premium_month: t("sh.pm") }[id]);

  const buy = async () => {
    if (!ask) return;
    setBusy(true); setErr(null);
    const { data, error } = await supabase.rpc("shop_buy", { p_item: ask.id });
    setBusy(false);
    if (error) {
      const code = ["not_enough_gems", "freeze_max", "premium_only", "owned"].find((c) => error.message.includes(c));
      setErr(t(code ? `sh.err.${code}` : "sh.err.generic"));
      return;
    }
    setSt(data); setDone(ask); setAsk(null); refreshProfile();
  };
  const equip = async (slot, id) => {
    const { data } = await supabase.rpc("shop_equip", { p_slot: slot, p_item: id });
    if (data) { setSt(data); refreshProfile(); }
  };
  const open = (id) => { setErr(null); setAsk({ id, name: nameOf(id) }); };
  const can = (id) => (st?.gems ?? 0) >= PRICES[id];

  if (!st) return <div className="loader" />;
  const show = (k) => tab === "all" || tab === k;
  const me = { ...profile, frame: null };

  const BuyBtn = ({ id, wide }) => (
    <button type="button" className={`sh-buy${wide ? " wide" : ""}`} disabled={!can(id)} onClick={() => open(id)} title={can(id) ? "" : t("sh.notEnough")}>
      <Gem size={15} />{PRICES[id]}
    </button>
  );

  return (
    <div className="sh">
      <section className="sh-hero">
        <span className="sh-hero-wipe" aria-hidden="true" />
        <div className="sh-hero-l">
          <h1>{t("sh.title")}</h1>
          <p>{t("sh.sub")}</p>
          <div className="sh-status">
            <span className="sh-pill"><i className="ice" />{t("sh.freezes")}: <b>{st.streak_freezes}/5</b></span>
            {boostMin > 0 && <span className="sh-pill boost"><i className="bolt" />{t("sh.boostOn")}: <b>{boostMin} {t("sh.min")}</b></span>}
            <span className={`sh-pill${premium ? " prem" : ""}`}><i className="star" />{premium ? t("sh.premiumOn", { date: fmtDate(st.premium_until) }) : t("sh.premiumOff")}</span>
          </div>
        </div>
        <div className="sh-wallet">
          <div className="sh-bigGem" aria-hidden="true"><Gem size={92} /><span className="sh-spark s1" /><span className="sh-spark s2" /><span className="sh-spark s3" /></div>
          <small>{t("sh.balance")}</small>
          <b>{Math.round(gems)}</b>
          <p>{t("sh.earn")}</p>
        </div>
      </section>

      <nav className="sh-tabs" role="tablist">
        {["all", "premium", "boost", "style"].map((k) => (
          <button key={k} type="button" role="tab" aria-selected={tab === k} className={tab === k ? "on" : ""} onClick={() => setTab(k)}>{t(`sh.tab.${k}`)}</button>
        ))}
      </nav>

      {show("premium") && (
        <section className="sh-sec">
          <h2>{t("sh.sec.premium")}</h2>
          <div className="sh-prem">
            {[["premium_week", "sh.pw", "sh.perWeek", "sh.p4w"], ["premium_month", "sh.pm", "sh.perMonth", "sh.p4m"]].map(([id, nk, pk, fk], i) => (
              <article key={id} className={`sh-plan${i ? " best" : ""}`} style={{ "--i": i }}>
                {i === 1 && <span className="sh-best">{t("sh.best")}</span>}
                <div className="sh-plan-top">
                  <span className="sh-crown" aria-hidden="true">
                    <svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M3 8l4.5 3.5L12 5l4.5 6.5L21 8l-2 10H5z" /><rect x="5" y="19" width="14" height="2" rx="1" /></svg>
                  </span>
                  <div><b>{t(nk)}</b><small>{t(pk)}</small></div>
                </div>
                <ul>
                  {["sh.p1", "sh.p2", "sh.p3", fk].map((p) => <li key={p}><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>{t(p)}</li>)}
                </ul>
                <BuyBtn id={id} wide />
              </article>
            ))}
          </div>
        </section>
      )}

      {show("boost") && (
        <section className="sh-sec">
          <h2>{t("sh.sec.boost")}</h2>
          <div className="sh-boosts">
            {[["freeze_1", "sh.freeze1", "ice", 1], ["freeze_3", "sh.freeze3", "ice", 3], ["boost_30", "sh.boost30", "bolt", 30], ["boost_60", "sh.boost60", "bolt", 60]].map(([id, nk, kind, n], i) => (
              <article key={id} className={`sh-item ${kind}`} style={{ "--i": i }}>
                <div className="sh-art">
                  {kind === "ice" ? (
                    <div className="sh-ice">{Array.from({ length: n === 3 ? 3 : 1 }, (_, k) => <span key={k} className="cube" style={{ "--k": k }}><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 4l3 2 3-2M9 20l3-2 3 2" /></svg></span>)}
                      <i className="flake f1" /><i className="flake f2" /><i className="flake f3" /></div>
                  ) : (
                    <div className="sh-bolt"><svg viewBox="0 0 24 24" width="54" height="54"><path d="M13 2L4 14h7l-1 8 9-12h-7z" fill="currentColor" /></svg><span className="sh-x2">2×</span><em>{n}′</em></div>
                  )}
                </div>
                <b>{t(nk)}</b>
                <p>{t(`${nk}.d`)}</p>
                <BuyBtn id={id} />
              </article>
            ))}
          </div>
        </section>
      )}

      {show("style") && (
        <>
          <section className="sh-sec">
            <h2>{t("sh.sec.frames")}</h2>
            <div className="sh-frames">
              {FRAMES.map((id, i) => {
                const own = has(id), on = st.frame === id;
                return (
                  <article key={id} className={`sh-style${on ? " on" : ""}`} style={{ "--i": i }}>
                    <div className="sh-frame-prev"><Avatar user={{ ...me, frame: id }} size={84} /></div>
                    <b>{t(`sh.f.${id}`)}</b>
                    {PREMIUM_ONLY.has(id) && !own && <small className="sh-ponly">{t("sh.premiumOnly")}</small>}
                    {own
                      ? <button type="button" className={`sh-equip${on ? " on" : ""}`} onClick={() => equip("frame", on ? null : id)}>{on ? t("sh.remove") : t("sh.equip")}</button>
                      : PREMIUM_ONLY.has(id) ? <button type="button" className="sh-equip ghost" onClick={() => setTab("premium")}>{t("sh.premium")}</button> : <BuyBtn id={id} />}
                  </article>
                );
              })}
            </div>
          </section>

          <section className="sh-sec">
            <h2>{t("sh.sec.banners")}</h2>
            <div className="sh-banners">
              {BANNERS.map((id, i) => {
                const own = has(id), on = st.banner === id;
                return (
                  <article key={id} className={`sh-style wide${on ? " on" : ""}`} style={{ "--i": i }}>
                    <div className={`sh-banner-prev pb ${id}`}>
                      <span className="pb-fx" aria-hidden="true" />
                      <span className="sh-banner-av"><Avatar user={profile} size={46} /></span>
                    </div>
                    <div className="sh-banner-row">
                      <b>{t(`sh.b.${id}`)}</b>
                      {own
                        ? <button type="button" className={`sh-equip${on ? " on" : ""}`} onClick={() => equip("banner", on ? null : id)}>{on ? t("sh.remove") : t("sh.equip")}</button>
                        : PREMIUM_ONLY.has(id) ? <button type="button" className="sh-equip ghost" onClick={() => setTab("premium")}>{t("sh.premium")}</button> : <BuyBtn id={id} />}
                    </div>
                  </article>
                );
              })}
            </div>
          </section>
        </>
      )}

      {ask && (
        <div className="lgx-modal-bg" onClick={() => !busy && setAsk(null)}>
          <div className="lgx-modal sh-modal" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <div className="sh-modal-gem" aria-hidden="true"><Gem size={56} /></div>
            <h2>{t("sh.confirm", { name: ask.name, price: PRICES[ask.id] })}</h2>
            {err && <p className="sh-err">{err}</p>}
            <div className="sh-modal-btns">
              <button type="button" className="pd-btn ghost" onClick={() => setAsk(null)} disabled={busy}>{t("sh.cancel")}</button>
              <button type="button" className="pd-btn" onClick={buy} disabled={busy}><Gem size={15} />{PRICES[ask.id]} · {t("sh.buy")}</button>
            </div>
          </div>
        </div>
      )}

      {done && (
        <div className="lgx-modal-bg" onClick={() => setDone(null)}>
          <div className="lgx-modal sh-modal sh-done" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <span className="sh-burst" aria-hidden="true">{Array.from({ length: 16 }, (_, k) => <i key={k} style={{ "--a": `${k * 22.5}deg`, "--d": `${70 + (k % 3) * 24}px` }} />)}</span>
            <div className="sh-done-ico" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>
            </div>
            <h2>{t("sh.done")}</h2>
            <p>{done.name}</p>
            <button type="button" className="pd-btn lgx-ok" onClick={() => setDone(null)}>{t("sh.ok")}</button>
          </div>
        </div>
      )}
    </div>
  );
}
