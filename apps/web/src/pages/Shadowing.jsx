import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";

// Shadowing: YouTube videolar kutubxonasi va gapma-gap takrorlash pleyeri.
export const CATS = ["music", "ted", "bbc", "ielts", "interviews", "podcasts", "cartoons", "movies", "news", "other"];
const SR = typeof window !== "undefined" ? window.SpeechRecognition || window.webkitSpeechRecognition : null;
const thumb = (id) => `https://i.ytimg.com/vi/${id}/hqdefault.jpg`;
const fmt = (s) => { s = Math.max(0, Math.round(s || 0)); const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), x = s % 60;
  return h ? `${h}:${String(m).padStart(2, "0")}:${String(x).padStart(2, "0")}` : `${m}:${String(x).padStart(2, "0")}`; };

/* ───────────── Kutubxona: YouTube lentasi, qidiruv, saqlanganlar ───────────── */
const TABS = ["foryou", "saved", "ready", "music", "ted", "bbc", "ielts", "interviews", "podcasts", "cartoons", "movies", "news"];
const ytCall = async (body) => {
  const { data, error } = await supabase.functions.invoke("shadowing", { body });
  if (error) { let e = "youtube"; try { e = (await error.context.json()).error || e; } catch { /* JSON emas */ } throw new Error(e); }
  return data;
};
function ago(iso, locale) {
  if (!iso) return "";
  const d = (Date.now() - new Date(iso).getTime()) / 1000, rtf = new Intl.RelativeTimeFormat(locale, { numeric: "auto", style: "short" });
  for (const [u, s] of [["year", 31536000], ["month", 2592000], ["week", 604800], ["day", 86400], ["hour", 3600]]) if (d >= s) return rtf.format(-Math.floor(d / s), u);
  return rtf.format(-Math.max(1, Math.floor(d / 60)), "minute");
}

export function ShadowLibrary() {
  const { t, locale } = useI18n();
  const nav = useNavigate();
  const [tab, setTab] = useState("foryou");
  const [q, setQ] = useState("");
  const [query, setQuery] = useState("");          // yuborilgan qidiruv
  const [items, setItems] = useState(null);
  const [next, setNext] = useState(null);
  const [more, setMore] = useState(false);
  const [err, setErr] = useState(null);
  const [ready, setReady] = useState({});          // youtube_id -> tayyor video
  const chips = useRef(null);

  // Bazadagi videolar: qaysilarining gaplari tayyor, saqlanganlar
  const [saved, setSaved] = useState([]);
  useEffect(() => {
    (async () => {
      const [{ data: v }, { data: s }] = await Promise.all([
        supabase.from("shadow_videos").select("id, youtube_id, title, channel, level, duration, status, created_at").eq("status", "ready").order("created_at", { ascending: false }).limit(500),
        supabase.from("shadow_saves").select("video_id, created_at").order("created_at", { ascending: false }),
      ]);
      const map = Object.fromEntries((v || []).map((x) => [x.youtube_id, x]));
      setReady(map);
      const byId = Object.fromEntries((v || []).map((x) => [x.id, x]));
      setSaved((s || []).map((x) => byId[x.video_id]).filter(Boolean));
    })();
  }, []);

  const load = useCallback(async (page = "") => {
    setErr(null);
    if (!page) { setItems(null); setNext(null); }
    try {
      const d = query ? await ytCall({ action: "search", q: query, page }) : await ytCall({ action: "feed", cat: tab, page });
      setItems((x) => (page ? [...(x || []), ...d.items] : d.items));
      setNext(d.next);
    } catch (e) { setErr(e.message); if (!page) setItems([]); }
  }, [tab, query]);
  useEffect(() => { if (tab !== "saved" && tab !== "ready") load(); }, [load, tab]);

  const submit = (e) => {
    e.preventDefault();
    const v = q.trim();
    const m = v.match(/(?:youtu\.be\/|v=|shorts\/|embed\/)([\w-]{11})/) || (/^[\w-]{11}$/.test(v) ? [0, v] : null);
    if (m) return nav(`/shadowing/v/${m[1]}`);          // havola qo'yilsa, to'g'ridan-to'g'ri ochamiz
    setQuery(v);
    if (v && (tab === "saved" || tab === "ready")) setTab("foryou");
  };
  const pick = (k) => { setTab(k); setQuery(""); setQ(""); };
  const label = (k) => ({ foryou: t("sh.forYou"), saved: t("sh.saved"), ready: t("sh.ready") }[k] || t(`sh.cat.${k}`));

  const list = query ? items : tab === "saved" ? saved : tab === "ready" ? Object.values(ready) : items;
  const views = (n) => new Intl.NumberFormat(locale, { notation: "compact", maximumFractionDigits: 1 }).format(n || 0);

  return (
    <div className="sh">
      <header className="sh-head">
        <div>
          <h1>Shadowing</h1>
          <p>{t("sh.sub")}</p>
        </div>
        <form className="sh-search" onSubmit={submit} role="search">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><circle cx="11" cy="11" r="7" /><path d="M20 20l-3.5-3.5" /></svg>
          <input value={q} onChange={(e) => setQ(e.target.value)} placeholder={t("sh.searchPh")} aria-label={t("sh.searchPh")} enterKeyHint="search" />
          {q && <button type="button" className="sh-search-x" aria-label="×" onClick={() => { setQ(""); setQuery(""); }}>×</button>}
        </form>
      </header>

      <div className="sh-chips-wrap">
        <div className="sh-chips" ref={chips} role="tablist">
          {TABS.map((k) => (
            <button key={k} role="tab" aria-selected={!query && tab === k} className={!query && tab === k ? "on" : ""} onClick={() => pick(k)}>{label(k)}</button>
          ))}
        </div>
        <button className="sh-chips-more" aria-label="→" onClick={() => chips.current?.scrollBy({ left: 280, behavior: "smooth" })}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>
        </button>
      </div>

      {query && <p className="sh-results">{t("sh.resultsFor", { q: query })}</p>}
      {err && <p className="sh-err">{t(err === "quota" ? "sh.e.quota" : "sh.e.youtube")}</p>}

      {list === null ? <SkeletonGrid /> : list.length === 0 ? (
        !err && <div className="sh-empty"><p>{tab === "saved" && !query ? t("sh.emptySaved") : t("sh.empty")}</p></div>
      ) : (
        <div className="sh-grid">
          {list.map((v) => {
            const r = ready[v.youtube_id];
            return (
              <Link key={v.youtube_id} to={`/shadowing/v/${v.youtube_id}${query || tab === "saved" || tab === "ready" ? "" : `?c=${tab}`}`} className="sh-card">
                <span className="sh-thumb">
                  <img src={thumb(v.youtube_id)} alt="" loading="lazy" />
                  {(r?.level || v.level) && <span className="sh-level">{r?.level || v.level}</span>}
                  {r && <span className="sh-ok" title={t("sh.readyHint")}>✓</span>}
                  <span className="sh-dur">{fmt(v.duration)}</span>
                </span>
                <span className="sh-meta">
                  <span className="sh-ch-av" aria-hidden="true">{(v.channel || "?").trim()[0]?.toUpperCase()}</span>
                  <span>
                    <b className="sh-title">{v.title}</b>
                    <small>{v.channel}{v.views ? <> · ▷ {views(v.views)}</> : null}{v.published ? ` · ${ago(v.published, locale)}` : ""}</small>
                  </span>
                </span>
              </Link>
            );
          })}
        </div>
      )}
      {next && list?.length > 0 && !(tab === "saved" || tab === "ready") && (
        <div className="sh-more">
          <button className="sh-btn" disabled={more} onClick={async () => { setMore(true); await load(next); setMore(false); }}>{more ? t("auth.wait") : t("sh.more")}</button>
        </div>
      )}
    </div>
  );
}

function SkeletonGrid() {
  return (
    <div className="sh-grid" aria-hidden="true">
      {Array.from({ length: 9 }, (_, i) => (
        <div key={i} className="sh-card sk"><span className="sh-thumb" /><span className="sh-meta"><span className="sh-ch-av" /><span><i /><i /></span></span></div>
      ))}
    </div>
  );
}

/* ───────────── Pleyer ───────────── */
let ytPromise;
function loadYT() {
  if (window.YT?.Player) return Promise.resolve(window.YT);
  if (!ytPromise) ytPromise = new Promise((res) => {
    const prev = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = () => { prev?.(); res(window.YT); };
    const s = document.createElement("script");
    s.src = "https://www.youtube.com/iframe_api";
    document.head.appendChild(s);
  });
  return ytPromise;
}

const norm = (s) => s.toLowerCase().replace(/[’']/g, "'").replace(/[^a-z0-9' ]+/g, " ").split(/\s+/).filter(Boolean);
function compare(target, heard) {
  const pool = norm(heard);
  const words = target.split(/\s+/).map((w) => {
    const k = norm(w)[0];
    const i = k ? pool.indexOf(k) : -1;
    if (i >= 0) pool.splice(i, 1);
    return { w, ok: !k || i >= 0 };
  });
  const n = words.filter((x) => norm(x.w).length).length || 1;
  return { words, score: words.filter((x) => x.ok && norm(x.w).length).length / n };
}

export function ShadowPlayer() {
  const { id } = useParams();
  const { t } = useI18n();
  const nav = useNavigate();
  const { refreshProfile } = useAuth();
  const [v, setV] = useState(undefined);
  const [saved, setSaved] = useState(false);
  const [idx, setIdx] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [repeat, setRepeat] = useState(false);
  const [autoPause, setAutoPause] = useState(() => localStorage.getItem("mocklify.sh.autopause") === "1");
  const [hideText, setHideText] = useState(false);
  const [showText, setShowText] = useState(true);
  const [speed, setSpeed] = useState(1);
  const [menu, setMenu] = useState(false);
  const [toast, setToast] = useState(null);
  const [mic, setMic] = useState(null); // { state: "listening" | "done", heard, result }
  const [reps, setReps] = useState(0);
  const box = useRef(null), player = useRef(null), list = useRef(null);
  const st = useRef({ idx: 0, repeat: false, autoPause: false, pausedFor: -1, segs: [] });

  // Video YouTube ID bo'yicha: bazada bo'lmasa ochamiz (gaplar fonda tayyorlanadi), tayyor bo'lguncha kuzatamiz
  const cat = new URLSearchParams(window.location.search).get("c") || "other";
  const [prep, setPrep] = useState(null); // null | "processing" | "failed" | "limit" | "error"
  const fetchRow = useCallback(async () => {
    const col = /^[\w-]{11}$/.test(id) ? "youtube_id" : "id";
    const { data } = await supabase.from("shadow_videos").select("id, youtube_id, title, channel, category, level, duration, segments, status, error").eq(col, id).maybeSingle();
    return data;
  }, [id]);
  const openVideo = useCallback(async (retry = false) => {
    setPrep("processing");
    try {
      const d = await ytCall({ action: "open", youtube_id: id, category: cat, ...(retry ? {} : {}) });
      if (d.status === "failed") setPrep("failed");
    } catch (e) { setPrep(e.message === "limit" ? "limit" : e.message === "not_embeddable" ? "embed" : "error"); }
  }, [id, cat]);
  useEffect(() => {
    let alive = true, timer;
    setV(undefined); setPrep(null);
    (async () => {
      let row = await fetchRow();
      if (!alive) return;
      if (!row || row.status === "failed") {
        if (/^[\w-]{11}$/.test(id)) {
          setV({ youtube_id: id, title: row?.title || "", segments: null, status: "processing" });
          await openVideo();
          row = await fetchRow();
        } else { setV(null); return; }
      }
      if (!alive) return;
      if (row) setV(row);
      const [{ data: s }, { data: pr }] = row ? await Promise.all([
        supabase.from("shadow_saves").select("video_id").eq("video_id", row.id),
        supabase.from("shadow_progress").select("reps").eq("video_id", row.id).maybeSingle(),
      ]) : [{}, {}];
      if (!alive) return;
      setSaved(!!s?.length); setReps(pr?.reps || 0);
      // Gaplar tayyorlanayotgan bo'lsa har 4 soniyada tekshiramiz
      const poll = async () => {
        const r = await fetchRow();
        if (!alive) return;
        if (r?.status === "ready") { setV(r); setPrep(null); return; }
        if (r?.status === "failed") { setV((x) => ({ ...(x || {}), ...r })); setPrep("failed"); return; }
        if (r) setV((x) => ({ ...(x || {}), ...r }));
        timer = setTimeout(poll, 4000);
      };
      if (row?.status === "processing") { setPrep("processing"); poll(); }
    })();
    return () => { alive = false; clearTimeout(timer); };
  }, [id, fetchRow, openVideo]);

  const segs = v?.segments || [];
  st.current.segs = segs;
  st.current.repeat = repeat;
  st.current.autoPause = autoPause;

  // YouTube pleyerini yaratish va vaqtni kuzatish
  const ytId = v?.youtube_id;
  useEffect(() => {
    if (!ytId) return;
    let alive = true, timer;
    loadYT().then((YT) => {
      if (!alive || !box.current) return;
      player.current = new YT.Player(box.current, {
        videoId: ytId,
        playerVars: { playsinline: 1, rel: 0, modestbranding: 1, cc_load_policy: 0, iv_load_policy: 3 },
        events: {
          onStateChange: (e) => setPlaying(e.data === 1 || e.data === 3),
        },
      });
      timer = setInterval(() => {
        const p = player.current;
        if (!p?.getCurrentTime) return;
        const now = p.getCurrentTime(), s = st.current, list = s.segs;
        if (!list.length) return;
        const cur = list[s.idx];
        if (p.getPlayerState?.() === 1 && cur && now >= cur.e - 0.05 && now < cur.e + 1.5) {
          if (s.repeat) { p.seekTo(cur.s, true); return; }
          if (s.autoPause && s.pausedFor !== s.idx) { s.pausedFor = s.idx; p.pauseVideo(); return; }
        }
        let k = list.findIndex((x) => now >= x.s && now < x.e);
        if (k < 0) { k = 0; for (let i = 0; i < list.length; i++) if (list[i].s <= now) k = i; }
        if (k !== s.idx && !(s.repeat && cur && now >= cur.s - 0.3 && now < cur.e + 1.5)) {
          s.idx = k; s.pausedFor = -1; setIdx(k); setMic(null);
        }
      }, 100);
    });
    return () => { alive = false; clearInterval(timer); try { player.current?.destroy(); } catch { /* yo'q */ } player.current = null; };
  }, [ytId]);

  // Joriy gapni ro'yxatning o'rtasiga suramiz
  useEffect(() => {
    const el = list.current?.querySelector(`[data-i="${idx}"]`);
    if (el && list.current) list.current.scrollTo({ top: el.offsetTop - list.current.clientHeight / 2 + el.clientHeight / 2, behavior: "smooth" });
  }, [idx]);

  const go = useCallback((k, play = true) => {
    const list = st.current.segs, p = player.current;
    if (!list.length || !p?.seekTo) return;
    k = Math.max(0, Math.min(list.length - 1, k));
    st.current.idx = k; st.current.pausedFor = -1; setIdx(k); setMic(null);
    p.seekTo(list[k].s, true);
    if (play) p.playVideo();
  }, []);
  const toggle = useCallback(() => {
    const p = player.current; if (!p?.getPlayerState) return;
    if (p.getPlayerState() === 1) p.pauseVideo();
    else {
      const s = st.current, cur = s.segs[s.idx];
      if (s.pausedFor === s.idx && cur) { go(s.idx + 1); return; } // gapdan keyin to'xtagan: keyingisiga o'tamiz
      p.playVideo();
    }
  }, [go]);

  const flash = (m) => { setToast(m); setTimeout(() => setToast(null), 1800); };
  const share = async () => {
    const url = window.location.href;
    try { if (navigator.share) await navigator.share({ title: v.title, url }); else { await navigator.clipboard.writeText(url); flash(t("sh.copied")); } }
    catch { /* bekor qilindi */ }
  };
  const save = async () => {
    if (!v?.id) return;
    const on = !saved; setSaved(on);
    const { error } = on ? await supabase.from("shadow_saves").insert({ video_id: v.id, user_id: (await supabase.auth.getUser()).data.user.id })
      : await supabase.from("shadow_saves").delete().eq("video_id", v.id);
    if (error) setSaved(!on);
  };
  const setRate = (r) => { setSpeed(r); player.current?.setPlaybackRate?.(r); };
  const setAP = (on) => { setAutoPause(on); localStorage.setItem("mocklify.sh.autopause", on ? "1" : "0"); };

  // Gapni takrorlash: mikrofon orqali tinglab, matn bilan solishtiramiz
  const recRef = useRef(null);
  const speak = useCallback(() => {
    if (!SR) return setMic({ state: "nomic" });
    const seg = st.current.segs[st.current.idx]; if (!seg) return;
    player.current?.pauseVideo?.();
    try { recRef.current?.abort(); } catch { /* yo'q */ }
    const r = new SR(); recRef.current = r;
    r.lang = "en-US"; r.interimResults = true; r.continuous = false; r.maxAlternatives = 1;
    let heard = "";
    setMic({ state: "listening", heard: "" });
    r.onresult = (e) => { heard = [...e.results].map((x) => x[0].transcript).join(" "); setMic({ state: "listening", heard }); };
    r.onerror = () => {};
    r.onend = async () => {
      if (!heard.trim()) return setMic(null);
      const res = compare(seg.t, heard);
      setMic({ state: "done", heard, res });
      if (!v?.id) return;
      const { data } = await supabase.rpc("shadow_record", { p_video: v.id, p_score: res.score });
      if (data) { setReps(data.reps); if (data.xp > 0) { flash(`+${data.xp} XP`); refreshProfile?.(); } }
    };
    r.start();
  }, [v?.id, refreshProfile]);

  // Klaviatura: Space, ←/→, R, M
  useEffect(() => {
    const h = (e) => {
      if (/input|textarea|select/i.test(e.target.tagName)) return;
      if (e.code === "Space") { e.preventDefault(); toggle(); }
      else if (e.key === "ArrowRight") go(st.current.idx + 1);
      else if (e.key === "ArrowLeft") go(st.current.idx - 1);
      else if (e.key.toLowerCase() === "r") setRepeat((x) => !x);
      else if (e.key.toLowerCase() === "m") speak();
    };
    window.addEventListener("keydown", h);
    return () => window.removeEventListener("keydown", h);
  }, [toggle, go, speak]);

  const cur = segs[idx];
  const pct = useMemo(() => (mic?.res ? Math.round(mic.res.score * 100) : 0), [mic]);

  if (v === undefined) return <div className="loader" />;
  if (v === null) return (
    <div className="sh-empty"><p>{t("sh.notFound")}</p><Link className="sh-btn" to="/explore/shadowing">{t("sh.back")}</Link></div>
  );

  return (
    <div className={`shp${showText ? "" : " notext"}`}>
      <div className="shp-main">
        <button className="shp-back" onClick={() => nav("/explore/shadowing")}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg>
          {t("sh.back")}
        </button>
        <div className="shp-video"><div ref={box} /></div>
        <div className="shp-titlerow">
          <h1 className="shp-title">{v.title || "\u00A0"}</h1>
          <span className="shp-count"><i style={{ "--p": `${segs.length ? ((idx + 1) / segs.length) * 100 : 0}%` }} />{idx + 1} / {segs.length}</span>
        </div>

        <div className="shp-bar">
          <div className="shp-ctrls">
            <button className="shp-ic" onClick={() => go(idx - 1)} aria-label={t("sh.prev")} title={t("sh.prev")}>
              <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg>
            </button>
            <button className={`shp-pill${repeat ? " on" : ""}`} onClick={() => setRepeat((x) => !x)} aria-pressed={repeat}>
              <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M3 12a9 9 0 1 0 3-6.7L3 8" /><path d="M3 3v5h5" /></svg>
              {t("sh.repeat")}
            </button>
            <button className="shp-pill shp-play" onClick={toggle}>
              {playing
                ? <svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><rect x="6" y="5" width="4" height="14" rx="1" /><rect x="14" y="5" width="4" height="14" rx="1" /></svg>
                : <svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7 4.5v15l13-7.5z" /></svg>}
              {playing ? t("sh.pause") : t("sh.play")}
            </button>
            <button className="shp-ic" onClick={() => go(idx + 1)} aria-label={t("sh.next")} title={t("sh.next")}>
              <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>
            </button>
            <button className={`shp-pill mic${mic?.state === "listening" ? " rec" : ""}`} onClick={speak}>
              <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" /></svg>
              {mic?.state === "listening" ? t("sh.listening") : t("sh.speak")}
            </button>
            <button className="shp-ic" onClick={share} aria-label={t("sh.share")} title={t("sh.share")}>
              <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><circle cx="18" cy="5" r="3" /><circle cx="6" cy="12" r="3" /><circle cx="18" cy="19" r="3" /><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4" /></svg>
            </button>
            <button className={`shp-ic${saved ? " on" : ""}`} onClick={save} aria-pressed={saved} aria-label={saved ? t("sh.savedBtn") : t("sh.save")} title={saved ? t("sh.savedBtn") : t("sh.save")}>
              <svg viewBox="0 0 24 24" width="17" height="17" fill={saved ? "currentColor" : "none"} stroke="currentColor" strokeWidth="2.2" strokeLinejoin="round"><path d="M6 3h12v18l-6-4-6 4z" /></svg>
            </button>
            <button className={`shp-ic${showText ? " on" : ""}`} onClick={() => setShowText((x) => !x)} aria-pressed={showText} aria-label={t("sh.text")} title={t("sh.text")}>
              <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><path d="M5 7h14M7 12h10M9 17h6" /></svg>
            </button>
            <div className="shp-menu-wrap">
              <button className={`shp-ic${menu ? " on" : ""}`} onClick={() => setMenu((x) => !x)} aria-expanded={menu} aria-label={t("sh.settings")} title={t("sh.settings")}>
                <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><path d="M4 7h10M18 7h2M4 17h4M12 17h8" /><circle cx="16" cy="7" r="2" /><circle cx="10" cy="17" r="2" /></svg>
              </button>
              {menu && (
                <div className="shp-menu" role="menu">
                  <b>{t("sh.speed")}</b>
                  <div className="shp-speeds">
                    {[0.5, 0.75, 1, 1.25].map((r) => <button key={r} className={speed === r ? "on" : ""} onClick={() => setRate(r)}>{r}×</button>)}
                  </div>
                  <label className="shp-switch"><input type="checkbox" checked={autoPause} onChange={(e) => setAP(e.target.checked)} /><span />{t("sh.autoPause")}</label>
                  <label className="shp-switch"><input type="checkbox" checked={hideText} onChange={(e) => setHideText(e.target.checked)} /><span />{t("sh.hideText")}</label>
                  <small className="shp-keys">{t("sh.keys")}</small>
                </div>
              )}
            </div>
          </div>
        </div>

        {mic && (
          <div className={`shp-result ${mic.state}`} role="status">
            {mic.state === "nomic" && <p>{t("sh.noMic")}</p>}
            {mic.state === "listening" && <p className="shp-heard"><span className="shp-wave" aria-hidden="true"><i /><i /><i /><i /></span>{mic.heard || t("sh.listening")}</p>}
            {mic.state === "done" && (
              <>
                <span className={`shp-score ${pct >= 85 ? "good" : pct >= 60 ? "ok" : "low"}`}>{t("sh.score", { n: pct })}</span>
                <p className="shp-words">{mic.res.words.map((w, i) => <span key={i} className={w.ok ? "ok" : "miss"}>{w.w} </span>)}</p>
                <button className="shp-pill" onClick={speak}>{t("sh.tryAgain")}</button>
              </>
            )}
          </div>
        )}
        {reps > 0 && <p className="shp-reps">{t("sh.reps", { n: reps })}</p>}
      </div>

      {showText && !segs.length && (
        <aside className="shp-text shp-prep">
          {prep === "failed" || prep === "error" ? (
            <div className="shp-prep-box">
              <b>{t("sh.prepFailed")}</b>
              <p>{t("sh.failedText")}</p>
              <button className="sh-btn primary" onClick={async () => { await openVideo(true); const r = await fetchRow(); if (r) setV(r); if (r?.status === "processing") window.location.reload(); }}>{t("sh.retry")}</button>
            </div>
          ) : prep === "limit" ? (
            <div className="shp-prep-box"><b>{t("sh.e.limit")}</b><p>{t("sh.limitText")}</p></div>
          ) : prep === "embed" ? (
            <div className="shp-prep-box"><b>{t("sh.e.not_embeddable")}</b></div>
          ) : (
            <div className="shp-prep-box">
              <span className="sh-dots" aria-hidden="true"><i /><i /><i /></span>
              <b>{t("sh.processing")}</b>
              <p>{t("sh.prepText")}</p>
              <div className="shp-skel" aria-hidden="true">{[86, 64, 92, 58, 78, 70].map((w, i) => <i key={i} style={{ width: `${w}%` }} />)}</div>
            </div>
          )}
        </aside>
      )}
      {showText && segs.length > 0 && (
        <aside className="shp-text" ref={list}>
          {segs.map((s, i) => (
            <button key={i} data-i={i} onClick={() => go(i)}
              className={`shp-line${i === idx ? " on" : i < idx ? " past" : ""}${hideText && i > idx ? " blur" : ""}`}>
              {s.t}
            </button>
          ))}
        </aside>
      )}
      {toast && <div className="shp-toast" role="status">{toast}</div>}
      {cur && null}
    </div>
  );
}
