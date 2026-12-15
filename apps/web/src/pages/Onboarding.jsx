import { useCallback, useEffect, useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { LangSwitch, useI18n } from "../lib/i18n";
import { Logo } from "../components/AuthShell";
import GoalCards from "../components/GoalCards";
import { CERTS, CertSample, Flag, SubjectIcon, certOf } from "../components/PickVisuals";
import {
  ChipsStep, ChoiceStep, CommitStep, CountStep, DeadlineStep, FeelingStep, LevelStep, MultiStep, ProjectionStep, ScoreStep, ShowcaseStep, TimeStep, Head,
} from "../components/ObSteps";
import { Field } from "./Auth";
import { CERT_GROUPS, GOALS, LANGUAGES, SUBJECTS, DTM_SUBJECTS, groupsFor, maxFor, usernameIdeas } from "../lib/interests";
import { buildSteps } from "../lib/onboarding";

const SERVER_ERR = {
  username_taken: "ob.err.taken", invalid_username: "ob.err.username", invalid_age: "ob.err.age",
  invalid_name: "ob.err.name", pick_one: "ob.err.pick", dtm_max_two: "ob.err.dtm",
};
const RE_USER = /^[a-z0-9_.]{3,20}$/;
const SAVE = "mocklify.ob";
const ALL_ITEMS = [...LANGUAGES, ...CERT_GROUPS.flatMap((g) => g.items), ...SUBJECTS, ...DTM_SUBJECTS];

// Kirgandan keyin: yo'nalish → tanlov → yo'nalishga mos savollar → ism va username → o'qish boshlanadi
export default function Onboarding() {
  const { session, profile, refreshProfile } = useAuth();
  const { t, lang } = useI18n();
  const navigate = useNavigate();
  const meta = session?.user?.user_metadata || {};
  const saved = useMemo(() => { try { return JSON.parse(sessionStorage.getItem(SAVE) || "null"); } catch { return null; } }, []);
  const [answers, setAnswers] = useState(saved?.answers || { goal: profile?.main_goal || null, picks: [] });
  const [i, setI] = useState(saved?.i || 0);
  const [dir, setDir] = useState(1);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);
  const [form, setForm] = useState(() => ({
    first: profile?.first_name || meta.given_name || (meta.full_name || meta.name || "").split(" ")[0] || "",
    last: profile?.last_name || meta.family_name || (meta.full_name || meta.name || "").split(" ").slice(1).join(" ") || "",
    age: profile?.birth_year ? String(new Date().getFullYear() - profile.birth_year) : "",
    username: profile?.username || "",
  }));

  const steps = useMemo(() => buildSteps(answers.goal, answers.picks || []), [answers.goal, answers.picks]);
  const step = steps[Math.min(i, steps.length - 1)];
  useEffect(() => { try { sessionStorage.setItem(SAVE, JSON.stringify({ answers, i })); } catch { /* yo'q */ } }, [answers, i]);

  const set = useCallback((k, v) => setAnswers((a) => ({ ...a, [k]: v })), []);
  const go = useCallback(() => { setDir(1); setErr(null); setI((x) => Math.min(x + 1, steps.length - 1)); window.scrollTo({ top: 0 }); }, [steps.length]);
  const back = () => { setDir(-1); setErr(null); setI((x) => Math.max(0, x - 1)); window.scrollTo({ top: 0 }); };

  const nameOf = (id) => { const it = ALL_ITEMS.find((x) => x.id === id); return it ? (lang === "uz" ? it.uz : it.en).replace(/ \(.*\)$/, "") : id; };
  const x = nameOf(answers.picks?.[0]);

  async function finish() {
    setBusy(true); setErr(null);
    const { error: e1 } = await supabase.rpc("save_profile", { p_first: form.first, p_last: form.last, p_age: Number(form.age), p_username: form.username });
    if (e1) { setBusy(false); return setErr(t(SERVER_ERR[e1.message] || "ob.err.generic")); }
    const a = { ...answers, cert: answers.goal === "certificate" ? certOf(answers.picks[0]) : undefined };
    delete a.picks; delete a.goal;
    const { error: e2 } = await supabase.rpc("finish_onboarding", { p_goal: answers.goal, p_items: answers.picks, p_answers: a });
    if (e2) { setBusy(false); return setErr(t(SERVER_ERR[e2.message] || "ob.err.generic")); }
    try { sessionStorage.removeItem(SAVE); } catch { /* yo'q */ }
    await refreshProfile();
    navigate("/", { replace: true });
  }

  // Har bir qadamning sarlavhasi, javobi va "Davom etish" tugmasi kerakmi
  const v = answers[step.key];
  const q = step.title;
  const common = { step, value: v, set: (val) => set(step.key, val), go, answers, picks: answers.picks,
    title: q && t(q, { x }), sub: q && (t(`${q}.sub`) !== `${q}.sub` ? t(`${q}.sub`) : undefined) };
  let body, footer = null;
  switch (step.type) {
    case "goal":
      body = (<div className="ob-goalstep"><Head title={form.first ? t("ob.goal.title", { name: form.first }) : t("ob.goal.title.anon")} sub={t("ob.goal.sub")} />
        <GoalCards goals={GOALS} onPick={(g) => { setAnswers((a) => (a.goal === g ? a : { goal: g, picks: [] })); go(); }} /></div>);
      break;
    case "pick":
      body = <PickStep goal={answers.goal} picked={answers.picks || []} setPicked={(f) => setAnswers((a) => ({ ...a, picks: typeof f === "function" ? f(a.picks || []) : f }))} lang={lang} />;
      footer = { ok: (answers.picks || []).length > 0, count: (answers.picks || []).length };
      break;
    case "choice": {
      const st = step.subjects
        ? { ...step, options: [...new Set([...(answers.picks || []), "mother-tongue", "math", "history"])].map((k) => ({ k, subject: true })) }
        : step;
      body = <ChoiceStep {...common} step={st} label={step.subjects ? nameOf : step.sections ? (k) => t(`ob.sec.${k}`) : undefined} />;
      break;
    }
    case "multi": body = <MultiStep {...common} />; footer = { ok: (v || []).length > 0 }; break;
    case "chips": body = <ChipsStep {...common} />; footer = { ok: (v || []).length > 0 }; break;
    case "level": body = <LevelStep {...common} />; break;
    case "score": body = <ScoreStep {...common} />; break;
    case "deadline": body = <DeadlineStep {...common} prefix={answers.goal === "dtm" ? "ob.dw" : "ob.dl"} />; break;
    case "feeling": body = <FeelingStep {...common} />; footer = { ok: true, onNext: () => { if (!v) set("feeling", 3); go(); } }; break;
    case "count": body = <CountStep {...common} />; footer = { ok: true, onNext: () => { if (!v) set("students", 20); go(); } }; break;
    case "projection": {
      const lv = (k) => (answers[k] || "").toUpperCase();
      body = <ProjectionStep {...common}
        title={step.variant === "language" ? t("ob.pj.lang.title") : t("ob.pj.score.title", { to: answers.target === "?" ? "" : (answers.goal === "dtm" ? t(`ob.dtm.${answers.target}`) : answers.target || "") })}
        sub={step.variant === "language" ? t("ob.pj.lang.sub", { from: lv("level"), to: lv("target") }) : t("ob.pj.score.sub")} />;
      footer = { ok: true };
      break;
    }
    case "showcase":
      body = <ShowcaseStep {...common} answers={{ ...answers, cert: certOf(answers.picks?.[0] || "") }}
        title={t({ talk: "ob.sc.talk.title", mock: "ob.sc.mock.title", solve: "ob.sc.solve.title", teacher: "ob.sc.teacher.title" }[step.variant])} />;
      footer = { ok: true };
      break;
    case "time": body = <TimeStep {...common} title={t("ob.q.time")} sub={t("ob.q.time.sub")} />; footer = { ok: !!v }; break;
    case "commit": body = <CommitStep answers={answers} go={go} />; break;
    case "profile":
      body = <ProfileStep form={form} setForm={setForm} own={profile?.username} />;
      footer = { ok: profileOk(form), onNext: finish, label: busy ? t("ob.saving") : t("ob.cta") };
      break;
    default: body = null;
  }

  const total = steps.length;
  return (
    <div className={`os${step.type === "commit" ? " os-warm" : ""}`}>
      <header className="os-top">
        <div className="os-top-in">
          <span className="os-nav">
            {i > 0 && <button type="button" className="os-back" onClick={back} aria-label={t("ob.f.back")}>
              <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg>
            </button>}
            {answers.goal && <span className="os-count-txt"><b>{i + 1}</b> / {total}</span>}
          </span>
          <a href="/" className="os-brand"><Logo size={28} /><span className="wordmark">Mocklify</span></a>
          <span className="os-lang"><LangSwitch /></span>
        </div>
        <span className="os-progress" style={{ "--p": answers.goal ? (i + 1) / total : 0.04 }} />
      </header>

      <main className={`os-main os-t-${step.type}`}>
        <div className={`os-step ${dir > 0 ? "fwd" : "bwd"}`} key={`${step.type}-${step.key}-${i}`}>{body}</div>
        {err && <div className="alert error" role="alert">{err}</div>}
      </main>

      {footer && (
        <footer className="os-foot">
          <div className="os-foot-in">
            {footer.count > 0 && <span className="pk-count" key={footer.count}>{t("ob.selected", { n: footer.count })}</span>}
            <button className="submit-btn os-next" disabled={!footer.ok || busy} onClick={footer.onNext || go}>{footer.label || t("ob.continue")}</button>
          </div>
        </footer>
      )}
    </div>
  );
}

const profileOk = (f) => f.first.trim() && f.last.trim() && Number(f.age) >= 7 && Number(f.age) <= 99 && RE_USER.test(f.username);

function ProfileStep({ form, setForm, own }) {
  const { t } = useI18n();
  const [state, setState] = useState("idle");
  const u = form.username.toLowerCase();
  const ideas = useMemo(() => usernameIdeas(form.first, form.last), [form.first, form.last]);
  const set = (k) => (e) => setForm((f) => ({ ...f, [k]: e.target.value }));
  const setU = (val) => setForm((f) => ({ ...f, username: val.toLowerCase().replace(/[^a-z0-9_.]/g, "").slice(0, 20) }));
  useEffect(() => {
    if (!u) return setState("idle");
    if (!RE_USER.test(u)) return setState("invalid");
    if (u === own) return setState("ok");
    setState("checking");
    const id = setTimeout(async () => {
      const { data, error } = await supabase.rpc("username_available", { p_username: u });
      setState(error ? "idle" : data ? "ok" : "taken");
    }, 400);
    return () => clearTimeout(id);
  }, [u, own]);
  const age = Number(form.age);
  return (
    <div className="os-profile">
      <Head title={t("ob.pf.title")} sub={t("ob.pf.sub")} />
      <div className="os-card">
        <div className="ob-row">
          <Field label={t("ob.first")}><input required autoComplete="given-name" maxLength={50} value={form.first} onChange={set("first")} placeholder="Ali" /></Field>
          <Field label={t("ob.last")}><input required autoComplete="family-name" maxLength={50} value={form.last} onChange={set("last")} placeholder="Valiyev" /></Field>
        </div>
        <Field label={t("ob.age")}><input required type="number" inputMode="numeric" min={7} max={99} value={form.age} onChange={set("age")} placeholder="18" className="ob-age" /></Field>
        {form.age && (age < 7 || age > 99) && <p className="ob-hint bad">{t("ob.err.age")}</p>}
        <Field label={t("ob.username")}>
          <div className={`ob-user ${state}`}>
            <span aria-hidden="true">@</span>
            <input required autoComplete="username" autoCapitalize="none" spellCheck="false" value={form.username} onChange={(e) => setU(e.target.value)} placeholder="ali.valiyev" aria-describedby="ob-user-hint" />
          </div>
        </Field>
        <p id="ob-user-hint" className={`ob-hint ${state === "ok" ? "good" : state === "taken" || state === "invalid" ? "bad" : ""}`} aria-live="polite">
          {state === "ok" && t("ob.user.ok")}{state === "taken" && t("ob.err.taken")}{state === "invalid" && t("ob.err.username")}
          {state === "checking" && t("ob.user.checking")}{state === "idle" && t("ob.user.rules")}
        </p>
        {ideas.length > 0 && (
          <div className="ob-ideas"><span>{t("ob.user.ideas")}</span>
            {ideas.map((x) => <button type="button" key={x} className="ob-idea" onClick={() => setU(x)}>@{x}</button>)}
          </div>
        )}
      </div>
    </div>
  );
}

function PickStep({ goal, picked, setPicked, lang }) {
  const { t } = useI18n();
  const max = maxFor(goal);
  const toggle = (id) => setPicked((p) => (p.includes(id) ? p.filter((x) => x !== id) : p.length >= max ? p : [...p, id]));
  const name = (it) => (lang === "uz" ? it.uz : it.en);
  // Har bir guruh o'z ko'rinishida: tillar bayroq bilan, sertifikatlar namuna bilan, fanlar belgi bilan
  const kindOf = (g) => (goal === "language" || g.key === "langs" ? "flag" : goal === "certificate" || g.key === "exams" ? "cert" : "subject");
  return (
    <div className="auth-form ob-pickstep">
      <h2 className="auth-title">{t(`ob.pick.${goal}`)}</h2>
      <p className="auth-sub">{t(`ob.pick.${goal}.sub`)}</p>
      {goal === "dtm" && <div className="alert ok note">{t("ob.dtm.note")}</div>}
      {groupsFor(goal).map((g) => {
        const kind = kindOf(g);
        return (
          <fieldset key={g.key || "all"} className="ob-group">
            {g.key && <legend>{t(`ob.grp.${g.key}`)}</legend>}
            <div className={`pk-grid ${kind}`}>
              {g.items.map((it, i) => {
                const on = picked.includes(it.id);
                const full = !on && picked.length >= max;
                return (
                  <button type="button" key={it.id} className={`pk ${kind}${on ? " on" : ""}`} aria-pressed={on} disabled={full}
                          onClick={() => toggle(it.id)} style={{ "--i": i }}>
                    <span className="pk-check" aria-hidden="true">
                      <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="3.2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7" /></svg>
                    </span>
                    {kind === "flag" && (<>
                      <Flag code={it.id} />
                      <span className="pk-name">{name(it)}{it.native && it.native !== name(it) && <small lang={it.id}>{it.native}</small>}</span>
                    </>)}
                    {kind === "cert" && (<>
                      <span className="pk-cert-wrap"><CertSample id={it.id} name={g.key === "ms" ? name(it) : it.en.replace(/ \(.*\)$/, "")} /><i className="pk-sample">{t("ob.sample")}</i></span>
                      <span className="pk-name">{name(it)}</span>
                      <span className="pk-meta">
                        <span className="pk-scale">{t("ob.scale")}: <b>{CERTS[certOf(it.id)]?.scale}</b></span>
                        <small>{t(`ob.ct.${certOf(it.id)}`)}</small>
                      </span>
                    </>)}
                    {kind === "subject" && (<>
                      <SubjectIcon id={it.id} />
                      <span className="pk-name">{name(it)}</span>
                    </>)}
                  </button>
                );
              })}
            </div>
          </fieldset>
        );
      })}
      {goal === "teacher" && <div className="alert ok note">{t("ob.teacher.note")}</div>}
    </div>
  );
}
