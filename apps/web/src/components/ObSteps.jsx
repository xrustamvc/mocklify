import { useEffect, useMemo, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { useI18n } from "../lib/i18n";
import { LEVELS, SCALES, SECTIONS, TOPICS } from "../lib/onboarding";
import { SubjectIcon } from "./PickVisuals";
import Examiner from "./Examiner";

// Onboarding qadamlari: har bir turdagi savol o'z ko'rinishi va animatsiyasi bilan.
// Har bir komponent: value (joriy javob), set(v) va go() (keyingi qadamga o'tish).

const later = (fn, ms = 380) => setTimeout(fn, ms);
export const Head = ({ title, sub }) => (
  <header className="os-head"><h1>{title}</h1>{sub && <p>{sub}</p>}</header>
);

/* Bitta tanlov: belgili plitkalar. Tanlansa belgi sakraydi va keyingi qadam o'zi ochiladi */
export function ChoiceStep({ step, value, set, go, title, sub, label }) {
  const { t } = useI18n();
  return (
    <>
      <Head title={title} sub={sub} />
      <div className={`os-choices${step.grid ? " grid" : ""}`} role="radiogroup">
        {step.options.map((o, i) => (
          <button key={o.k} type="button" role="radio" aria-checked={value === o.k} style={{ "--i": i }}
            className={`os-choice${value === o.k ? " on" : ""}`} onClick={() => { set(o.k); later(go); }}>
            {o.subject ? <SubjectIcon id={o.k} /> : o.icon && <span className="os-emo" aria-hidden="true">{o.icon}</span>}
            <span>{label ? label(o.k) : t(`ob.o.${step.key}.${o.k}`)}</span>
            <span className="os-radio" aria-hidden="true" />
          </button>
        ))}
      </div>
    </>
  );
}

/* Bir nechta tanlov: belgilanadigan ro'yxat, belgi chizilib chiqadi */
export function MultiStep({ step, value = [], set, title }) {
  const { t } = useI18n();
  const toggle = (k) => set(value.includes(k) ? value.filter((x) => x !== k) : [...value, k]);
  return (
    <>
      <Head title={title} sub={t("ob.f.many")} />
      <div className="os-multi">
        {step.options.map((o, i) => {
          const on = value.includes(o.k);
          return (
            <button key={o.k} type="button" aria-pressed={on} style={{ "--i": i }} className={`os-check${on ? " on" : ""}`} onClick={() => toggle(o.k)}>
              <span className="os-emo" aria-hidden="true">{o.icon}</span>
              <span>{t(`ob.o.${step.key}.${o.k}`)}</span>
              <span className="os-box" aria-hidden="true"><svg viewBox="0 0 24 24" width="16" height="16"><path d="M5 12.5l4.5 4.5L19 7" /></svg></span>
            </button>
          );
        })}
      </div>
    </>
  );
}

/* Qiziqishlar va mavzular: chiplar buluti */
export function ChipsStep({ step, value = [], set, title, sub }) {
  const { t } = useI18n();
  const list = step.topics ? (TOPICS[step.topics.replace(/^ms-/, "")] || TOPICS.math).map((k) => [k, `ob.tp.${k}`]) : step.options.map((k) => [k, `ob.it.${k}`]);
  const toggle = (k) => set(value.includes(k) ? value.filter((x) => x !== k) : [...value, k]);
  return (
    <>
      <Head title={title} sub={sub || t("ob.f.many")} />
      <div className="os-chips">
        {list.map(([k, key], i) => (
          <button key={k} type="button" aria-pressed={value.includes(k)} style={{ "--i": i }}
            className={`os-chip${value.includes(k) ? " on" : ""}`} onClick={() => toggle(k)}>{t(key)}</button>
        ))}
      </div>
    </>
  );
}

/* Daraja: signal ustunlari to'lib boradi */
export function LevelStep({ step, value, set, go, title, sub, answers }) {
  const { t } = useI18n();
  const from = step.above ? LEVELS.indexOf(answers[step.above]) + 1 : 0;
  const list = LEVELS.slice(Math.max(0, from)).filter((l) => step.above || l !== "c2");
  return (
    <>
      <Head title={title} sub={sub} />
      <div className="os-levels">
        {list.map((l, i) => {
          const n = LEVELS.indexOf(l) + 1;
          return (
            <button key={l} type="button" style={{ "--i": i }} className={`os-level${value === l ? " on" : ""}`} onClick={() => { set(l); later(go, 450); }}>
              <span className="os-bars" aria-hidden="true">{[1, 2, 3, 4, 5, 6].map((b) => <i key={b} className={b <= n ? "f" : ""} style={{ "--b": b }} />)}</span>
              <span className="os-level-text">
                <b>{t(step.above ? `ob.lvt.${l}` : `ob.lv.${l}`)}</b>
                <small>{l.toUpperCase()} · {t(`ob.lvn.${l}`)}</small>
              </span>
            </button>
          );
        })}
      </div>
    </>
  );
}

/* Ball: yarim doira o'lchagich to'ladi, raqam katta bo'lib chiqadi */
export function ScoreStep({ step, value, set, go, title, sub, answers }) {
  const { t } = useI18n();
  const sc = SCALES[step.scale] || SCALES.ielts;
  const lowIdx = step.above ? sc.values.indexOf(answers[step.above]) + 1 : 0;
  const values = sc.values.slice(Math.max(0, lowIdx));
  const shown = (v) => (step.scale === "dtm" ? t(`ob.dtm.${v}`) : v);
  const idx = sc.values.indexOf(value);
  const pct = idx < 0 ? 0 : (idx + 1) / sc.values.length;
  return (
    <>
      <Head title={title} sub={sub} />
      <div className="os-score">
        <div className="os-gauge" style={{ "--p": pct }}>
          <svg viewBox="0 0 200 110" aria-hidden="true">
            <path d="M14 100a86 86 0 0 1 172 0" className="os-gauge-bg" />
            <path d="M14 100a86 86 0 0 1 172 0" className="os-gauge-fg" pathLength="1" />
          </svg>
          <b key={value || "q"} className="os-gauge-num">{value ? (value === "?" ? "?" : shown(value)) : "–"}</b>
        </div>
        <div className="os-score-opts">
          {values.map((v, i) => (
            <button key={v} type="button" style={{ "--i": i }} className={`os-pill${value === v ? " on" : ""}`} onClick={() => { set(v); later(go, 600); }}>{shown(v)}</button>
          ))}
        </div>
        {step.allowUnknown && (
          <button type="button" className={`os-unknown${value === "?" ? " on" : ""}`} onClick={() => { set("?"); later(go, 500); }}>
            {t("ob.f.unknown")}<small>{t("ob.f.unknownHint")}</small>
          </button>
        )}
      </div>
    </>
  );
}

/* Muddat: vaqt chizig'i bo'ylab maskot tanlangan nuqtaga yuguradi */
export function DeadlineStep({ step, value, set, go, title, sub, prefix = "ob.dl" }) {
  const { t } = useI18n();
  const pos = { m1: 0.18, m3: 0.42, m6: 0.66, m12: 0.9, none: 0.98, unbooked: 0.98 }[value] ?? 0.04;
  return (
    <>
      <Head title={title} sub={sub} />
      <div className="os-timeline" aria-hidden="true">
        <span className="os-tl-line"><i style={{ width: `${pos * 100}%` }} /></span>
        <span className="os-tl-runner" style={{ left: `${pos * 100}%` }}><Examiner size={54} state={value ? "speaking" : "idle"} level={0.5} /></span>
        <span className="os-tl-flag" style={{ left: `${pos * 100}%` }}>🚩</span>
        <small className="os-tl-today">{t("ob.f.today")}</small>
      </div>
      <div className="os-choices">
        {step.options.map((k, i) => (
          <button key={k} type="button" style={{ "--i": i }} className={`os-choice${value === k ? " on" : ""}`} onClick={() => { set(k); later(go, 650); }}>
            <span className="os-emo" aria-hidden="true">{{ m1: "⚡", m3: "🏃", m6: "🚶", m12: "🧭", none: "🌿", unbooked: "📅" }[k]}</span>
            <span>{t(`${prefix}.${k}`)}</span><span className="os-radio" aria-hidden="true" />
          </button>
        ))}
      </div>
    </>
  );
}

/* His-tuyg'u: emoji shkalasi (sudraladigan) */
export function FeelingStep({ value, set, title, sub }) {
  const { t } = useI18n();
  const faces = ["😣", "😕", "😐", "🙂", "😎"];
  const v = value || 3;
  return (
    <>
      <Head title={title} sub={sub} />
      <div className="os-feel">
        <span className="os-feel-face" key={v} aria-hidden="true">{faces[v - 1]}</span>
        <b className="os-feel-label">{t(`ob.fl.${v}`)}</b>
        <input type="range" min="1" max="5" step="1" value={v} onChange={(e) => set(+e.target.value)} aria-label={t(`ob.fl.${v}`)} style={{ "--p": (v - 1) / 4 }} />
        <div className="os-feel-ends"><span>{faces[0]}</span><span>{faces[4]}</span></div>
      </div>
    </>
  );
}

/* O'quvchilar soni: avatarlar ko'payib boradi */
export function CountStep({ value, set, title, sub }) {
  const { t } = useI18n();
  const v = value || 20;
  const dots = Math.min(40, Math.round(v / 5) + 1);
  const colors = ["#2F5BEA", "#12A150", "#E5484D", "#F59E0B", "#7C4DDB", "#0E9384"];
  return (
    <>
      <Head title={title} sub={sub} />
      <div className="os-count">
        <div className="os-crowd" aria-hidden="true">
          {Array.from({ length: dots }, (_, i) => <i key={i} style={{ "--c": colors[i % 6], "--i": i }} />)}
        </div>
        <b className="os-count-num">{v}{v >= 200 ? "+" : ""} <small>{t("ob.st.unit")}</small></b>
        <input type="range" min="1" max="200" value={v} onChange={(e) => set(+e.target.value)} aria-label={t("ob.st.unit")} style={{ "--p": (v - 1) / 199 }} />
      </div>
    </>
  );
}

/* Grafik: bugundan maqsadgacha — Mocklify bilan va mustaqil (chiziq chiziladi) */
export function ProjectionStep({ step, answers, title, sub }) {
  const { t } = useI18n();
  return (
    <>
      <Head title={title} sub={sub} />
      <div className="os-proj">
        <svg viewBox="0 0 340 210" aria-hidden="true">
          {[50, 95, 140].map((y) => <line key={y} x1="40" x2="320" y1={y} y2={y} className="os-grid" />)}
          <path d="M40 185 C120 182 160 150 200 110 S280 45 312 38 L312 190 L40 190Z" className="os-area" />
          <path d="M40 185 C140 182 220 170 312 150" className="os-alone" pathLength="1" />
          <path d="M40 185 C120 182 160 150 200 110 S280 45 312 38" className="os-with" pathLength="1" />
          <circle cx="40" cy="185" r="7" className="os-dot" /><circle cx="160" cy="152" r="6" className="os-dot d2" /><circle cx="312" cy="38" r="8" className="os-dot d3" />
          <line x1="270" x2="270" y1="62" y2="158" className="os-gap" />
          <text x="276" y="114" className="os-gap-t">{t("ob.pj.diff")}</text>
          <text x="40" y="205" className="os-axis">{t("ob.pj.now")}</text>
          <text x="312" y="205" textAnchor="end" className="os-axis">{t("ob.f.goal")}</text>
        </svg>
        <span className="os-proj-badge">{step.variant === "language" ? (answers.target || "").toUpperCase() : answers.target === "?" ? "" : answers.target}</span>
        <div className="os-proj-legend"><span className="w">{t("ob.pj.with")}</span><span className="a">{t("ob.pj.alone")}</span></div>
        <span className="os-proj-mascot" aria-hidden="true"><Examiner size={64} /></span>
      </div>
    </>
  );
}

/* Namoyish: ilovadan jonli parcha */
export function ShowcaseStep({ step, answers, picks, title }) {
  const { t } = useI18n();
  return (
    <>
      <Head title={title} />
      <div className={`os-demo ${step.variant}`}>
        <span className="os-demo-tag">{t("ob.sample")}</span>
        {step.variant === "talk" && (
          <div className="os-talk">
            <div className="os-msg ai" style={{ "--d": "0s" }}><Examiner size={34} state="speaking" level={0.6} /><p>What did you do last weekend?</p></div>
            <div className="os-msg me" style={{ "--d": ".9s" }}><p>I <s>goed</s> to the mountains with my friends.</p></div>
            <div className="os-fix" style={{ "--d": "1.8s" }}><b>{t("ob.sc.fix")}:</b> goed → <mark>went</mark></div>
            <div className="os-msg ai" style={{ "--d": "2.6s" }}><Examiner size={34} state="speaking" level={0.4} /><p>Nice! You <u>went</u> to the mountains. What was the best part?</p></div>
          </div>
        )}
        {step.variant === "mock" && <MockDemo cert={answers.cert} target={answers.target} />}
        {step.variant === "solve" && (
          <div className="os-solve">
            {[["2x + 6 = 14", ""], ["2x = 14 − 6", t("ob.sc.solve.h1")], ["2x = 8", ""], ["x = 8 : 2 = 4", t("ob.sc.solve.h2")]].map(([l, h], i) => (
              <div key={l} className={`os-line${i === 3 ? " last" : ""}`} style={{ "--d": `${i * 0.7}s` }}><code>{l}</code>{h && <small>{h}</small>}</div>
            ))}
          </div>
        )}
        {step.variant === "teacher" && (
          <div className="os-class">
            {[["Aziza", 92, "#12A150"], ["Bekzod", 74, "#2F5BEA"], ["Dilnoza", 86, "#7C4DDB"], ["Jasur", 58, "#F59E0B"]].map(([n, p, c], i) => (
              <div key={n} className="os-stu" style={{ "--d": `${i * 0.25}s`, "--p": `${p}%`, "--c": c }}>
                <span className="os-av" style={{ background: c }}>{n[0]}</span><b>{n}</b><span className="os-bar"><i /></span><em>{p}%</em>
              </div>
            ))}
            <div className="os-hw" style={{ "--d": "1.4s" }}>✅ {t("ob.sc.teacher.hw")} · 24/26</div>
          </div>
        )}
        {picks && null}
      </div>
    </>
  );
}

function MockDemo({ cert }) {
  const { t } = useI18n();
  const secs = SECTIONS[cert] || SECTIONS.ielts;
  const big = { ielts: "7.0", sat: "1380", cefr: "B2", toefl: "98", duolingo: "120", topik: "4", goethe: "B1", ms: "B+" }[cert] || "7.0";
  return (
    <div className="os-mock">
      <div className="os-mock-top"><small>{t("ob.sc.overall")}</small><b>{big}</b></div>
      {secs.map(([k, icon], i) => {
        const p = [82, 74, 58, 69][i % 4];
        return (
          <div key={k} className={`os-mrow${p < 60 ? " weak" : ""}`} style={{ "--d": `${0.2 + i * 0.25}s`, "--p": `${p}%` }}>
            <span>{icon} {t(`ob.sec.${k}`)}</span><span className="os-bar"><i /></span>
          </div>
        );
      })}
      <p className="os-mock-tip" style={{ "--d": "1.4s" }}>💡 {t("ob.sc.mock.tip")}</p>
    </div>
  );
}

/* Kunlik vaqt: to'rtta o'sish egri chizig'i, tanlangani ajralib turadi */
export function TimeStep({ step, value, set, title, sub }) {
  const { t } = useI18n();
  const ys = { 5: 150, 15: 115, 30: 78, 60: 42 };
  const v = value || null;
  return (
    <>
      <Head title={title} sub={sub} />
      <div className="os-time">
        <svg viewBox="0 0 340 190" aria-hidden="true">
          {[0, 1, 2, 3, 4].map((i) => <line key={i} x1={30 + i * 70} x2={30 + i * 70} y1="20" y2="170" className="os-vgrid" />)}
          {step.options.map((m) => (
            <path key={m} className={`os-curve${v === m ? " on" : ""}`} pathLength="1"
              d={`M30 172 C120 170 170 ${ys[m] + 40} 230 ${ys[m] + 8} S300 ${ys[m]} 320 ${ys[m]}`} />
          ))}
          {v && <circle cx="320" cy={ys[v]} r="7" className="os-curve-dot" key={v} />}
        </svg>
        {v && <div className="os-time-note" key={v}><b>{t(`ob.tm.${v}`)}</b><small>{t("ob.tm.month", { h: Math.round((v * 30) / 60) })}</small></div>}
      </div>
      <div className="os-times">
        {step.options.map((m, i) => (
          <button key={m} type="button" style={{ "--i": i }} className={`os-tbtn${v === m ? " on" : ""}`} onClick={() => set(m)}>
            <b>{m}</b> <small>{t("ob.tm.min")}</small>
          </button>
        ))}
      </div>
    </>
  );
}

/* Va'da: maskotni bosib turish, halqa to'ladi, keyin konfetti */
export function CommitStep({ answers, go }) {
  const { t } = useI18n();
  const [p, setP] = useState(0);
  const [done, setDone] = useState(false);
  const [rect, setRect] = useState(null);
  const raf = useRef(0), last = useRef(0), holding = useRef(false), pv = useRef(0), btn = useRef(null), buzz = useRef(0);
  const HOLD = 2200, BACK = 520;
  const tick = (ts) => {
    const dt = last.current ? ts - last.current : 16;
    last.current = ts;
    let x = pv.current + (holding.current ? dt / HOLD : -dt / BACK);
    x = Math.max(0, Math.min(1, x));
    pv.current = x; setP(x);
    const step = Math.floor(x * 4);
    if (holding.current && step > buzz.current) { buzz.current = step; navigator.vibrate?.(12); }
    if (x >= 1) { holding.current = false; setDone(true); navigator.vibrate?.(40); later(go, 1700); return; }
    if (x <= 0 && !holding.current) { setRect(null); buzz.current = 0; return; }
    raf.current = requestAnimationFrame(tick);
  };
  const run = () => { cancelAnimationFrame(raf.current); last.current = 0; raf.current = requestAnimationFrame(tick); };
  const down = (e) => {
    if (done) return; e.preventDefault();
    if (e.pointerId != null) btn.current?.setPointerCapture?.(e.pointerId);
    const r = btn.current?.getBoundingClientRect();
    if (r) setRect({ x: r.left + r.width / 2, y: r.top + r.height / 2, w: r.width });
    holding.current = true; run();
  };
  const up = () => { if (done || !holding.current) return; holding.current = false; run(); };
  useEffect(() => () => cancelAnimationFrame(raf.current), []);
  const confetti = useMemo(() => Array.from({ length: 28 }, (_, i) => ({
    x: Math.cos((i / 28) * Math.PI * 2) * (90 + (i % 4) * 30), y: Math.sin((i / 28) * Math.PI * 2) * (90 + (i % 3) * 34),
    c: ["#2F5BEA", "#12A150", "#F59E0B", "#E5484D", "#7C4DDB"][i % 5], r: (i * 47) % 360,
  })), []);
  if (done) return createPortal(
    <div className="os-done" role="status">
      <div className="os-burst" aria-hidden="true">{confetti.map((c, i) => <i key={i} style={{ "--x": `${c.x}px`, "--y": `${c.y}px`, "--c": c.c, "--r": `${c.r}deg` }} />)}</div>
      <Examiner size={150} state="speaking" level={0.8} />
      <h1>{t("ob.cm.done")}</h1>
    </div>, document.body
  );
  // ko'k doira tugmadan boshlanib, sekin butun ekranni egallaydi
  const e = p * p * (3 - 2 * p);
  const far = rect ? Math.hypot(Math.max(rect.x, innerWidth - rect.x), Math.max(rect.y, innerHeight - rect.y)) : 0;
  const rad = rect ? rect.w / 2 + (far - rect.w / 2 + 40) * Math.pow(e, 1.35) : 0;
  const scale = 1 + 0.14 * e;
  const mascot = <Examiner size={120} state={p > 0 ? "listening" : "idle"} level={p} />;
  return (
    <div className="os-commit">
      <Head title={t("ob.cm.title", { n: answers.time || 15 })} sub={t("ob.cm.sub")} />
      <button type="button" ref={btn} className="os-hold" style={{ "--p": p, transform: `scale(${scale})` }} onPointerDown={down} onPointerUp={up} onPointerCancel={up} onLostPointerCapture={up}
        onKeyDown={(ev) => { if ((ev.key === " " || ev.key === "Enter") && !ev.repeat) down(ev); }} onKeyUp={up} onContextMenu={(ev) => ev.preventDefault()}
        aria-label={t("ob.cm.hold")}>
        <span className="os-hold-ring" />
        <span className="os-hold-mascot">{mascot}</span>
      </button>
      <p className="os-hold-text" style={p > 0 ? { opacity: Math.max(0, 1 - e * 6), animation: "none" } : undefined}>{t("ob.cm.hold")}</p>
      {rect && p > 0 && createPortal(
        <div className="os-flood" aria-hidden="true">
          <div className="os-flood-fill" style={{ clipPath: `circle(${rad}px at ${rect.x}px ${rect.y}px)` }} />
          <div className="os-flood-btn" style={{ left: rect.x, top: rect.y, width: rect.w, height: rect.w, transform: `translate(-50%,-50%) scale(${scale})`, "--p": p }}>
            <span className="os-hold-ring" />
            <span className="os-hold-mascot">{mascot}</span>
          </div>
          <div className="os-flood-pct" style={{ left: rect.x, top: rect.y + rect.w / 2 * scale + 34, opacity: Math.max(0, Math.min(1, (e - 0.18) * 4)) }}>{Math.round(p * 100)}%</div>
        </div>, document.body)}
    </div>
  );
}
