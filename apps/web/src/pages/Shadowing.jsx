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

/* ───────────── Kutubxona ───────────── */
export function ShadowLibrary() {
  const { t } = useI18n();
  const { session } = useAuth();
  const [tab, setTab] = useState("foryou");
  const [videos, setVideos] = useState(null);
  const [saved, setSaved] = useState(new Set());
  const [adding, setAdding] = useState(false);
  const chips = useRef(null);

  const load = useCallback(async () => {
    const [{ data: v }, { data: s }] = await Promise.all([
      supabase.from("shadow_videos").select("id, youtube_id, title, channel, category, level, duration, status, error, featured, added_by, created_at, processing_at")
        .order("created_at", { ascending: false }).limit(300),
      supabase.from("shadow_saves").select("video_id"),
    ]);
    setVideos(v || []);
    setSaved(new Set((s || []).map((x) => x.video_id)));
  }, []);
  useEffect(() => { load(); }, [load]);

  // O'zim qo'shgan videolar tayyorlanayotgan bo'lsa, har 5 soniyada tekshiramiz
  const pending = (videos || []).some((v) => v.status === "processing");
  useEffect(() => {
    if (!pending) return;
    const a = setInterval(load, 5000);
    return () => clearInterval(a);
  }, [pending, load]);

  if (!videos) return <div className="loader" />;
  const ready = videos.filter((v) => v.status === "ready");
  const mine = videos.filter((v) => v.status !== "ready" && v.added_by === session.user.id);
  const used = new Set(ready.map((v) => v.category));
  const tabs = ["foryou", "saved", "all", ...CATS.filter((c) => used.has(c))];
  const list = tab === "foryou" ? [...ready].sort((a, b) => (b.featured - a.featured) || (a.duration || 0) - (b.duration || 0))
    : tab === "saved" ? ready.filter((v) => saved.has(v.id))
    : tab === "all" ? ready : ready.filter((v) => v.category === tab);
  const label = (k) => (k === "foryou" ? t("sh.forYou") : k === "saved" ? t("sh.saved") : k === "all" ? t("sh.all") : t(`sh.cat.${k}`));

  return (
    <div className="sh">
      <header className="sh-head">
        <div>
          <h1>Shadowing</h1>
          <p>{t("sh.sub")}</p>
        </div>
        <button className="sh-add" onClick={() => setAdding(true)}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><path d="M12 5v14M5 12h14" /></svg>
          {t("sh.add")}
        </button>
      </header>

      <div className="sh-chips-wrap">
        <div className="sh-chips" ref={chips} role="tablist">
          {tabs.map((k) => (
            <button key={k} role="tab" aria-selected={tab === k} className={tab === k ? "on" : ""} onClick={() => setTab(k)}>{label(k)}</button>
          ))}
        </div>
        <button className="sh-chips-more" aria-label="→" onClick={() => chips.current?.scrollBy({ left: 280, behavior: "smooth" })}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>
        </button>
      </div>

      {mine.length > 0 && (
        <div className="sh-mine">
          {mine.map((v) => <PendingRow key={v.id} v={v} onRetry={load} />)}
        </div>
      )}

      {list.length === 0 ? (
        <div className="sh-empty">
          <p>{tab === "saved" ? t("sh.emptySaved") : t("sh.empty")}</p>
          <button className="sh-add ghost" onClick={() => setAdding(true)}>{t("sh.add")}</button>
        </div>
      ) : (
        <div className="sh-grid">
          {list.map((v) => (
            <Link key={v.id} to={`/shadowing/${v.id}`} className="sh-card">
              <span className="sh-thumb">
                <img src={thumb(v.youtube_id)} alt="" loading="lazy" />
                {v.level && <span className="sh-level">{v.level}</span>}
                <span className="sh-dur">{fmt(v.duration)}</span>
              </span>
              <span className="sh-meta">
                <span className="sh-ch-av" aria-hidden="true">{(v.channel || "?").trim()[0]?.toUpperCase()}</span>
                <span>
                  <b className="sh-title">{v.title}</b>
                  <small>{v.channel}{saved.has(v.id) ? " · ★" : ""}</small>
                </span>
              </span>
            </Link>
          ))}
        </div>
      )}

      {adding && <AddVideo onClose={() => setAdding(false)} onAdded={(id, status) => { setAdding(false); load(); if (status === "ready") window.location.assign(`/shadowing/${id}`); }} />}
    </div>
  );
}

function PendingRow({ v, onRetry }) {
  const { t } = useI18n();
  const [busy, setBusy] = useState(false);
  const retry = async () => {
    setBusy(true);
    await supabase.functions.invoke("shadowing", { body: { action: "retry", url: v.youtube_id, category: v.category } });
    setBusy(false); onRetry();
  };
  const stuck = v.status === "processing" && Date.now() - new Date(v.processing_at).getTime() > 8 * 60e3;
  return (
    <div className={`sh-pending ${stuck ? "failed" : v.status}`}>
      <img src={thumb(v.youtube_id)} alt="" />
      <div>
        <b>{v.title}</b>
        {v.status === "processing" && !stuck
          ? <small><span className="sh-dots" aria-hidden="true"><i /><i /><i /></span>{t("sh.processing")}</small>
          : <small>{t("sh.failedText")}</small>}
      </div>
      {(v.status === "failed" || stuck) && <button className="sh-btn small" onClick={retry} disabled={busy}>{t("sh.retry")}</button>}
    </div>
  );
}

function AddVideo({ onClose, onAdded }) {
  const { t } = useI18n();
  const [url, setUrl] = useState("");
  const [cat, setCat] = useState("ted");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);
  const submit = async (e) => {
    e.preventDefault();
    setBusy(true); setErr(null);
    const { data, error } = await supabase.functions.invoke("shadowing", { body: { action: "add", url, category: cat } });
    setBusy(false);
    if (error || data?.error) {
      let code = data?.error;
      try { code = code || (await error.context.json()).error; } catch { /* javob JSON emas */ }
      return setErr(t(["bad_url", "not_embeddable", "limit"].includes(code) ? `sh.e.${code}` : "sh.e.generic"));
    }
    onAdded(data.id, data.status);
  };
  return (
    <div className="pp-modal-bg" onClick={onClose}>
      <form className="pp-modal sh-addm" role="dialog" aria-modal="true" aria-label={t("sh.addTitle")} onClick={(e) => e.stopPropagation()} onSubmit={submit}>
        <h2>{t("sh.addTitle")}</h2>
        <p>{t("sh.addText")}</p>
        <label className="pp-field"><span>{t("sh.link")}</span>
          <input value={url} onChange={(e) => setUrl(e.target.value)} placeholder="https://www.youtube.com/watch?v=…" required autoFocus inputMode="url" />
        </label>
        <fieldset className="sh-cats">
          <legend>{t("sh.category")}</legend>
          {CATS.map((c) => (
            <button type="button" key={c} className={cat === c ? "on" : ""} aria-pressed={cat === c} onClick={() => setCat(c)}>{t(`sh.cat.${c}`)}</button>
          ))}
        </fieldset>
        {err && <p className="pp-err" role="alert">{err}</p>}
        <div className="sh-addm-foot">
          <button type="button" className="sh-btn" onClick={onClose}>{t("pf2.cancel")}</button>
          <button className="sh-btn primary" disabled={busy || !url.trim()}>{busy ? t("auth.wait") : t("sh.addBtn")}</button>
        </div>
      </form>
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

  useEffect(() => {
    setV(undefined);
    (async () => {
      const [{ data }, { data: s }, { data: pr }] = await Promise.all([
        supabase.from("shadow_videos").select("id, youtube_id, title, channel, category, level, duration, segments, status").eq("id", id).maybeSingle(),
        supabase.from("shadow_saves").select("video_id").eq("video_id", id),
        supabase.from("shadow_progress").select("reps").eq("video_id", id).maybeSingle(),
      ]);
      setV(data && data.status === "ready" ? data : null);
      setSaved(!!s?.length); setReps(pr?.reps || 0);
    })();
  }, [id]);

  const segs = v?.segments || [];
  st.current.segs = segs;
  st.current.repeat = repeat;
  st.current.autoPause = autoPause;

  // YouTube pleyerini yaratish va vaqtni kuzatish
  useEffect(() => {
    if (!v) return;
    let alive = true, timer;
    loadYT().then((YT) => {
      if (!alive || !box.current) return;
      player.current = new YT.Player(box.current, {
        videoId: v.youtube_id,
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
  }, [v]);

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
      const { data } = await supabase.rpc("shadow_record", { p_video: id, p_score: res.score });
      if (data) { setReps(data.reps); if (data.xp > 0) { flash(`+${data.xp} XP`); refreshProfile?.(); } }
    };
    r.start();
  }, [id, refreshProfile]);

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
          <h1 className="shp-title">{v.title}</h1>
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

      {showText && (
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
