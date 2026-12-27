// O'yinlar: real odam bilan 1v1. Raqib bir xil ligada va bir xil darajada topiladi.
// Savollar va javob tekshiruvi serverda (game_find / game_state / game_answer).
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import { NativePicker, NO_SPACE, saveNativeLang, useGlossary, useNativeLang } from "../lib/glossary";
import Avatar from "../components/Avatar";
import LeagueBadge, { division } from "../components/LeagueBadge";
import Examiner from "../components/Examiner";

export const GAMES = [
  { id: "word_rush", color: "#FF9600", c2: "#E8590C", icon: "⚡", native: true },
  { id: "true_false", color: "#1CB0F6", c2: "#0B6FC4", icon: "⚖️", native: true },
  { id: "sentence", color: "#58CC02", c2: "#16833A", icon: "🧩", native: true },
  { id: "paraphrase", color: "#CE82FF", c2: "#7C3AED", icon: "🔍", native: false },
  { id: "streak", color: "#FF4B4B", c2: "#C81E4E", icon: "🔥", native: true },
  { id: "duel", color: "#2B70C9", c2: "#1E3A8A", icon: "⚔️", native: true },
];
const gameOf = (id) => GAMES.find((g) => g.id === id) || GAMES[0];
const GL_TOTAL = 1366;

let audioEl = null;
const play = (url) => { if (!url) return; try { audioEl?.pause(); audioEl = new Audio(url); audioEl.play().catch(() => {}); } catch { /* */ } };
let actx = null;
function beep(ok) {
  try {
    actx = actx || new (window.AudioContext || window.webkitAudioContext)();
    const o = actx.createOscillator(), g = actx.createGain(), t0 = actx.currentTime;
    o.type = ok ? "sine" : "triangle"; o.frequency.setValueAtTime(ok ? 740 : 220, t0); if (ok) o.frequency.exponentialRampToValueAtTime(1100, t0 + .12);
    g.gain.setValueAtTime(.0001, t0); g.gain.exponentialRampToValueAtTime(.16, t0 + .02); g.gain.exponentialRampToValueAtTime(.0001, t0 + .2);
    o.connect(g).connect(actx.destination); o.start(t0); o.stop(t0 + .22);
  } catch { /* */ }
}

export default function Games() {
  const { t } = useI18n();
  const { profile, refreshProfile } = useAuth();
  const native = useNativeLang();
  const { dict: gl, ready } = useGlossary(native);
  const [lobby, setLobby] = useState(null);
  const [room, setRoom] = useState(null); // game_state natijasi
  const [picker, setPicker] = useState(false);
  const [err, setErr] = useState(null);

  const loadLobby = useCallback(() => supabase.rpc("game_lobby").then(({ data }) => data && setLobby(data)), []);
  useEffect(() => { loadLobby(); const id = setInterval(loadLobby, 8000); return () => clearInterval(id); }, [loadLobby]);

  const glOk = !!native && ready && Object.keys(gl).length / GL_TOTAL >= 0.98;
  const canPlay = (g) => !g.native || glOk;

  const start = async (game) => {
    setErr(null);
    const { data, error } = await supabase.rpc("game_find", { p_game: game });
    if (error) return setErr(error.message);
    setRoom(data);
  };
  const leave = () => { setRoom(null); loadLobby(); refreshProfile(); };

  if (room) return <Match key={room.id} initial={room} gl={gl} native={native} onLeave={leave} onAgain={() => start(room.game)} />;

  const div = division(lobby?.division);
  return (
    <div className="gm">
      {(picker || (!native && ready)) && <NativePicker current={native} onPick={async (c) => { setPicker(false); if (await saveNativeLang(c)) refreshProfile(); }} onClose={native ? () => setPicker(false) : null} />}
      <section className="gm-hero">
        <div className="gm-hero-txt">
          <h1>{t("gm.title")}</h1>
          <p>{t("gm.sub")}</p>
          {lobby?.today && (
            <div className="gm-stats">
              <span className="gm-st"><b>{lobby.today.played}</b><small>{t("gm.played")}</small></span>
              <span className="gm-st"><b>{lobby.today.won}</b><small>{t("gm.won")}</small></span>
              <span className="gm-st wide">
                <b>{lobby.today.xp}<em>/50 XP</em></b>
                <span className="gm-xpbar"><i style={{ width: `${Math.min(100, lobby.today.xp * 2)}%` }} /></span>
              </span>
              <span className="gm-st">
                <span className="gm-gems">{[0, 1, 2].map((i) => <i key={i} className={i < lobby.today.gems ? "on" : ""} />)}</span>
                <small>{lobby.today.gems}/3 {t("gm.gems")}</small>
              </span>
            </div>
          )}
        </div>
        <div className="gm-arena" aria-hidden="true">
          <span className="gm-ar-me"><Avatar user={profile} size={84} /></span>
          <span className="gm-ar-vs"><i /><i /><b>VS</b></span>
          <span className="gm-ar-opp"><span className="gm-ar-q">?</span><Avatar user={{ id: "x1", full_name: "A" }} size={84} /><Avatar user={{ id: "y7", full_name: "M" }} size={84} /><Avatar user={{ id: "z3", full_name: "S" }} size={84} /></span>
          {lobby && (
            <span className="gm-ar-league" title={t("gm.bucketHint")}>
              <LeagueBadge n={lobby.division} size={22} /> {div.name} · {lobby.level}
            </span>
          )}
        </div>
      </section>

      {native && ready && !glOk && (
        <div className="de-prep" role="status">
          <b>{t("gm.noGl")}</b>
          <button type="button" onClick={() => setPicker(true)}>{t("de.prepPick")}</button>
        </div>
      )}
      {err && <div className="alert error">{err}</div>}

      <div className="gm-grid">
        {GAMES.map((g, i) => {
          const waiting = lobby?.waiting?.[g.id] || 0;
          const ok = canPlay(g);
          return (
            <button key={g.id} type="button" className={`gm-card${ok ? "" : " off"}`} style={{ "--gc": g.color, "--gc2": g.c2, "--i": i }} disabled={!ok} onClick={() => start(g.id)}>
              <GameArt id={g.id} />
              <span className="gm-card-body">
                <b>{t(`gm.${g.id}`)}</b>
                <p>{t(`gm.${g.id}.d`)}</p>
              </span>
              <span className="gm-card-foot">
                <span className="gm-time">
                  <svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><circle cx="12" cy="13" r="8" /><path d="M12 9v4l2 2M9 2h6" /></svg>
                  {t(`gm.${g.id}.t`)}
                </span>
                {waiting > 0 && <span className="gm-wait" title={t("gm.waiting", { n: waiting })}><i />{t("gm.waitShort", { n: waiting })}</span>}
                <span className="gm-go">{ok ? t("gm.play") : <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><rect x="5" y="11" width="14" height="10" rx="2" /><path d="M8 11V7a4 4 0 0 1 8 0v4" /></svg>}</span>
              </span>
            </button>
          );
        })}
      </div>
    </div>
  );
}

// Har bir o'yin kartasidagi kichik jonli sahna (o'yin qanday o'ynalishini ko'rsatadi)
function GameArt({ id }) {
  if (id === "word_rush") return (
    <span className="ga ga-rush" aria-hidden="true">
      <span className="ga-word">brave<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15" /></svg></span>
      <span className="ga-opts"><i>jasur</i><i>tez</i><i>sokin</i></span>
    </span>
  );
  if (id === "true_false") return (
    <span className="ga ga-tf" aria-hidden="true">
      <span className="ga-pair"><b>apple</b><em>olma</em></span>
      <span className="ga-btns"><i className="y">✓</i><i className="n">✕</i></span>
    </span>
  );
  if (id === "sentence") return (
    <span className="ga ga-sent" aria-hidden="true">
      <span className="ga-slot" />
      <i style={{ "--from": 2, "--to": 0 }}>I</i><i style={{ "--from": 0, "--to": 1 }}>love</i><i style={{ "--from": 3, "--to": 2 }}>my</i><i style={{ "--from": 1, "--to": 3 }}>city</i>
    </span>
  );
  if (id === "paraphrase") return (
    <span className="ga ga-para" aria-hidden="true">
      <span className="ga-lines"><i /><i className="hit" /><i /><i /></span>
      <span className="ga-lens" />
    </span>
  );
  if (id === "streak") return (
    <span className="ga ga-streak" aria-hidden="true">
      <span className="ga-flame"><svg viewBox="0 0 40 52"><path d="M20 52C7 52 1 42 3 31c2-9 9-12 8-24 7 5 8 11 7 16 3-5 4-9 3-16 9 7 13 17 11 28-2 10-6 17-12 17z" /></svg></span>
      <span className="ga-num"><span><i>1</i><i>2</i><i>3</i><i>4</i><i>5</i><i>6</i><i>7</i></span></span>
    </span>
  );
  return (
    <span className="ga ga-duel" aria-hidden="true">
      <span className="ga-race"><i className="me" /><em>8</em></span>
      <span className="ga-race"><i className="op" /><em>6</em></span>
    </span>
  );
}

// Bitta o'yin: qidirish → sanoq → o'yin → natija
function Match({ initial, gl, native, onLeave, onAgain }) {
  const { t } = useI18n();
  const [st, setSt] = useState(initial);
  const offset = useRef(0); // server - mijoz vaqti
  const [now, setNow] = useState(Date.now());
  const sync = (s) => { offset.current = new Date(s.now).getTime() - Date.now(); setSt(s); };
  useEffect(() => { sync(initial); }, []); // eslint-disable-line react-hooks/exhaustive-deps

  const poll = useCallback(async () => {
    const { data } = await supabase.rpc("game_state", { p_room: st.id });
    if (data) sync(data);
  }, [st.id]);
  useEffect(() => {
    if (st.status === "done" || st.status === "cancelled") return;
    const id = setInterval(poll, st.status === "waiting" ? 1500 : 1000);
    return () => clearInterval(id);
  }, [st.status, poll]);
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 200); return () => clearInterval(id); }, []);

  // 55 soniyada raqib topilmasa — qidiruvni yangilaymiz (eski xona 60 soniyada yopiladi)
  const searchStart = useRef(Date.now());
  useEffect(() => {
    if (st.status !== "waiting") return;
    if (Date.now() - searchStart.current > 55000) {
      searchStart.current = Date.now();
      supabase.rpc("game_cancel", { p_room: st.id }).then(() => supabase.rpc("game_find", { p_game: st.game })).then(({ data }) => data && sync(data));
    }
  }, [now, st.status, st.id, st.game]);

  const server = now + offset.current;
  const me = st.players?.find((p) => p.me);
  const opp = st.players?.find((p) => !p.me);
  const g = gameOf(st.game);
  const cancel = async () => { await supabase.rpc("game_cancel", { p_room: st.id }); onLeave(); };

  if (st.status === "waiting") return <Searching st={st} me={me} g={g} since={searchStart.current} now={now} onCancel={cancel} />;
  if (st.status === "cancelled") return <div className="gm-over"><p>{t("gm.cancelled")}</p><button className="ls-btn" onClick={onLeave}>{t("gm.lobby")}</button></div>;
  if (st.status === "done") return <Result st={st} me={me} opp={opp} g={g} onLeave={onLeave} onAgain={onAgain} />;

  const startAt = new Date(st.started_at).getTime();
  if (server < startAt || !st.questions) return <Countdown left={Math.ceil((startAt - server) / 1000)} me={me} opp={opp} g={g} st={st} />;
  return <Play st={st} me={me} opp={opp} g={g} gl={gl} native={native} server={server} onState={sync} onQuit={cancel} />;
}

function PlayerChip({ p, right, big }) {
  const { t } = useI18n();
  if (!p) return null;
  return (
    <div className={`gm-pc${right ? " right" : ""}${big ? " big" : ""}`}>
      <Avatar user={p} size={big ? 64 : 36} />
      <div>
        <b dir="auto">{p.me ? t("gm.you") : (p.full_name || p.username)}</b>
        <small><LeagueBadge n={p.division} size={14} /> {division(p.division).name} · {p.level}</small>
      </div>
    </div>
  );
}

function Searching({ st, me, g, since, now, onCancel }) {
  const { t } = useI18n();
  const secs = Math.floor((now - since) / 1000);
  return (
    <div className="gm-search" style={{ "--gc": g.color }}>
      <div className="gm-radar" aria-hidden="true">
        <i /><i /><i />
        <span className="gm-radar-me"><Avatar user={me} size={84} /></span>
        <span className="gm-radar-sweep" />
      </div>
      <h2>{t("gm.searching")}</h2>
      <p>{t("gm.searchingFor", { game: t(`gm.${g.id}`) })}</p>
      <div className="gm-search-tags">
        <span><LeagueBadge n={st.division} size={18} /> {division(st.division).name}</span>
        <span>{st.level}</span>
        <span>{Math.floor(secs / 60)}:{String(secs % 60).padStart(2, "0")}</span>
      </div>
      <p className="gm-search-note">{t("gm.searchNote")}</p>
      <button className="ls-btn ghost" onClick={onCancel}>{t("gm.cancel")}</button>
    </div>
  );
}

function Countdown({ left, me, opp, g, st }) {
  const { t } = useI18n();
  return (
    <div className="gm-vs" style={{ "--gc": g.color }}>
      <p className="gm-vs-game">{g.icon} {t(`gm.${g.id}`)} · {st.level}</p>
      <div className="gm-vs-row">
        <PlayerChip p={me} big />
        <span className="gm-vs-x">VS</span>
        <PlayerChip p={opp} big right />
      </div>
      <div className="gm-count" key={left}>{Math.max(1, left)}</div>
      <p className="gm-vs-rule">{t(`gm.${g.id}.d`)}</p>
    </div>
  );
}

function Play({ st, me, opp, g, gl, native, server, onState, onQuit }) {
  const { t } = useI18n();
  const conf = st.conf;
  const start = new Date(st.started_at).getTime();
  const end = new Date(st.ends_at).getTime();
  const duel = st.game === "duel";
  const step = (conf.step || 12) * 1000;
  const duelIdx = Math.floor((server - start) / step);
  const [idx, setIdx] = useState(me?.answered || 0); // poyga o'yinlarida navbatdagi savol
  const [fb, setFb] = useState(null); // {ok, answer}
  const [busy, setBusy] = useState(false);
  const [answeredDuel, setAnsweredDuel] = useState({});
  const [score, setScore] = useState(me?.score || 0);
  const [streak, setStreak] = useState(me?.streak || 0);
  const [quit, setQuit] = useState(false);

  const qi = duel ? duelIdx : idx;
  const q = st.questions[qi];
  const finished = !me?.alive || (!duel && idx >= st.questions.length) || me?.finished;
  const left = Math.max(0, end - server);

  const submit = async (ans) => {
    if (busy || fb || finished || !q) return;
    if (duel && answeredDuel[qi]) return;
    setBusy(true);
    const { data, error } = await supabase.rpc("game_answer", { p_room: st.id, p_idx: qi, p_answer: ans });
    setBusy(false);
    if (error) { if (!duel) setIdx((i) => i + 1); return; }
    beep(data.correct);
    setScore(data.score); setStreak(data.streak);
    setFb({ ok: data.correct, answer: data.answer, given: ans });
    if (duel) setAnsweredDuel((m) => ({ ...m, [qi]: data.correct }));
    setTimeout(() => {
      setFb(null);
      if (!duel) setIdx((i) => i + 1);
      if (!data.alive) supabase.rpc("game_state", { p_room: st.id }).then(({ data: s }) => s && onState(s));
    }, data.correct ? 350 : 900);
  };
  useEffect(() => { if (duel) setFb(null); }, [duelIdx, duel]);

  const oppLabel = opp ? (opp.full_name || opp.username) : "";
  const total = st.questions.length;
  const bar = duel ? Math.max(0, 1 - ((server - start) % step) / step) : left / (end - start);

  return (
    <div className="gm-play" style={{ "--gc": g.color }}>
      <header className="gm-bar">
        <button className="ls-x" onClick={() => setQuit(true)} aria-label={t("gm.quit")}>
          <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><path d="M6 6l12 12M18 6 6 18" /></svg>
        </button>
        <div className="gm-score me"><Avatar user={me} size={30} /><b>{score}</b>{st.game === "streak" && <span className="gm-flame">🔥{streak}</span>}</div>
        <div className="gm-clock">
          <span>{duel ? `${Math.min(qi + 1, total)}/${total}` : `${Math.floor(left / 60000)}:${String(Math.floor(left / 1000) % 60).padStart(2, "0")}`}</span>
          <div className="gm-clock-bar"><i style={{ transform: `scaleX(${bar})` }} /></div>
        </div>
        <div className="gm-score opp" title={oppLabel}>
          <b>{opp?.score ?? 0}</b><Avatar user={opp} size={30} />
          {opp && !opp.alive && <span className="gm-out">✕</span>}
        </div>
      </header>

      <main className="gm-stage">
        {finished ? (
          <div className="gm-wait-end">
            <Examiner state="idle" size={110} />
            <h2>{!me?.alive ? t("gm.streakOver", { n: me?.best_streak ?? streak }) : t("gm.doneWait")}</h2>
            <p>{t("gm.oppProgress", { name: oppLabel, n: opp?.score ?? 0 })}</p>
          </div>
        ) : !q || (duel && qi >= total) ? (
          <div className="gm-wait-end"><div className="loader" /></div>
        ) : duel && answeredDuel[qi] !== undefined && !fb ? (
          <div className="gm-wait-end"><p className="gm-next">{t("gm.nextSoon")}</p></div>
        ) : (
          <Question key={`${qi}`} q={q} gl={gl} native={native} fb={fb} onAnswer={submit} disabled={busy || !!fb} />
        )}
      </main>

      {quit && (
        <div className="ls-modal-bg" onClick={() => setQuit(false)}>
          <div className="ls-modal" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <h2>{t("gm.quitTitle")}</h2>
            <p>{t("gm.quitText")}</p>
            <button className="ls-btn" onClick={() => setQuit(false)}>{t("gm.keep")}</button>
            <button className="ls-link danger" onClick={onQuit}>{t("gm.quitYes")}</button>
          </div>
        </div>
      )}
    </div>
  );
}

// Savol turlari: wr — so'z → tarjima, tf — to'g'rimi?, pp — ma'nosi bir xil gap, sb — gap yig'ish
function Question({ q, gl, native, fb, onAnswer, disabled }) {
  const { t } = useI18n();
  useEffect(() => { if ((q.t === "wr" || q.t === "tf") && q.a) play(q.a); }, [q]);
  const mark = (v) => (fb ? (JSON.stringify(v) === JSON.stringify(fb.answer) ? " right" : JSON.stringify(v) === JSON.stringify(fb.given) ? " wrong" : "") : "");

  // klaviatura: 1–4 variantlar, ← → to'g'ri/noto'g'ri
  useEffect(() => {
    const on = (e) => {
      if (disabled) return;
      if (q.t === "tf" && (e.key === "ArrowLeft" || e.key === "ArrowRight")) onAnswer(e.key === "ArrowRight");
      const n = Number(e.key);
      if ((q.t === "wr" || q.t === "pp") && n >= 1 && n <= q.o.length) onAnswer(q.t === "wr" ? q.o[n - 1] : n - 1);
    };
    window.addEventListener("keydown", on); return () => window.removeEventListener("keydown", on);
  }, [q, disabled, onAnswer]);

  if (q.t === "wr") return (
    <div className="gm-q">
      <p className="gm-q-label">{t("gm.q.wr")}</p>
      <button className="gm-word" onClick={() => play(q.a)} lang="en">🔊 {q.en}</button>
      <div className="gm-opts">
        {q.o.map((k, i) => (
          <button key={k} className={`gm-opt${mark(k)}`} disabled={disabled} onClick={() => onAnswer(k)} dir="auto">
            <span className="gm-n">{i + 1}</span>{gl[k] || "—"}
          </button>
        ))}
      </div>
    </div>
  );
  if (q.t === "tf") return (
    <div className="gm-q">
      <p className="gm-q-label">{t("gm.q.tf")}</p>
      <div className={`gm-pair${fb ? (fb.ok ? " ok" : " bad") : ""}`}>
        <button className="gm-word" onClick={() => play(q.a)} lang="en">🔊 {q.en}</button>
        <span className="gm-eq">=</span>
        <b dir="auto">{gl[q.k] || "—"}</b>
      </div>
      <div className="gm-tf">
        <button className={`gm-no${mark(false)}`} disabled={disabled} onClick={() => onAnswer(false)}>✕ <span>{t("gm.false")}</span></button>
        <button className={`gm-yes${mark(true)}`} disabled={disabled} onClick={() => onAnswer(true)}>✓ <span>{t("gm.true")}</span></button>
      </div>
    </div>
  );
  if (q.t === "pp") return (
    <div className="gm-q">
      <p className="gm-q-label">{t("gm.q.pp")}</p>
      <p className="gm-sent" lang="en">{q.s}</p>
      <div className="gm-opts col">
        {q.o.map((o, i) => (
          <button key={o} className={`gm-opt${mark(i)}`} disabled={disabled} onClick={() => onAnswer(i)} lang="en">
            <span className="gm-n">{i + 1}</span>{o}
          </button>
        ))}
      </div>
    </div>
  );
  return <Builder q={q} gl={gl} native={native} fb={fb} onAnswer={onAnswer} disabled={disabled} />;
}

function Builder({ q, gl, fb, onAnswer, disabled }) {
  const { t } = useI18n();
  const [sel, setSel] = useState([]);
  const used = new Set(sel);
  const done = sel.length === q.w.length;
  useEffect(() => { if (done && !disabled && !fb) onAnswer(sel.map((i) => q.w[i])); }, [done]); // eslint-disable-line react-hooks/exhaustive-deps
  return (
    <div className="gm-q">
      <p className="gm-q-label">{t("gm.q.sb")}</p>
      <p className="gm-hint" dir="auto">{gl[q.k] || ""}</p>
      <div className={`gm-line${fb ? (fb.ok ? " ok" : " bad") : ""}`}>
        {sel.map((i) => <button key={i} className="ls-tile" lang="en" disabled={disabled} onClick={() => setSel(sel.filter((x) => x !== i))}>{q.w[i]}</button>)}
      </div>
      {fb && !fb.ok && <p className="gm-correct" lang="en">{String(fb.answer)}</p>}
      <div className="gm-bank">
        {q.w.map((w, i) => (
          <span key={i} className="ls-tile-slot">
            <button className={`ls-tile${used.has(i) ? " used" : ""}`} lang="en" disabled={disabled || used.has(i)} onClick={() => setSel([...sel, i])}>{w}</button>
          </span>
        ))}
      </div>
    </div>
  );
}

function Result({ st, me, opp, g, onLeave, onAgain }) {
  const { t } = useI18n();
  const outcome = !st.winner ? "draw" : st.winner === me?.id ? "win" : "lose";
  useEffect(() => { beep(outcome !== "lose"); }, [outcome]);
  const confetti = useMemo(() => Array.from({ length: 24 }, (_, i) => ({ x: (i * 37) % 100, d: (i % 6) * 0.12, c: ["#FF9600", "#1CB0F6", "#58CC02", "#CE82FF", "#FF4B4B"][i % 5] })), []);
  return (
    <div className={`gm-result ${outcome}`} style={{ "--gc": g.color }}>
      {outcome === "win" && <div className="gm-confetti" aria-hidden="true">{confetti.map((c, i) => <i key={i} style={{ left: `${c.x}%`, animationDelay: `${c.d}s`, background: c.c }} />)}</div>}
      <Examiner state={outcome === "lose" ? "idle" : "speaking"} level={outcome === "win" ? 0.8 : 0.3} size={120} />
      <h1>{t(`gm.${outcome}`)}</h1>
      <div className="gm-final">
        <div className={`gm-final-p${outcome === "win" ? " best" : ""}`}><Avatar user={me} size={56} /><b>{me?.score ?? 0}</b><small>{t("gm.you")}</small></div>
        <span>:</span>
        <div className={`gm-final-p${outcome === "lose" ? " best" : ""}`}><Avatar user={opp} size={56} /><b>{opp?.score ?? 0}</b><small dir="auto">{opp?.full_name || opp?.username}</small></div>
      </div>
      <div className="ls-stats">
        <div className="xp"><small>XP</small><b>+{me?.xp ?? 0}</b></div>
        <div className="gem"><small>{t("ls.gems")}</small><b>+{me?.gems ?? 0}</b></div>
        {st.game === "streak" && <div className="acc"><small>{t("gm.best")}</small><b>{me?.best_streak ?? 0}</b></div>}
      </div>
      {me?.xp === 0 && me?.correct > 0 && <p className="gm-cap">{t("gm.capReached")}</p>}
      <div className="gm-result-actions">
        <button className="ls-btn" onClick={onAgain} autoFocus>{t("gm.again")}</button>
        <button className="ls-link" onClick={onLeave}>{t("gm.lobby")}</button>
      </div>
    </div>
  );
}

export { NO_SPACE };
