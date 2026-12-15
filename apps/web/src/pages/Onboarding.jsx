import { useEffect, useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import AuthShell from "../components/AuthShell";
import GoalCards from "../components/GoalCards";
import { CERTS, CertSample, Flag, SubjectIcon, certOf } from "../components/PickVisuals";
import { Field } from "./Auth";
import { GOALS, groupsFor, maxFor, usernameIdeas } from "../lib/interests";

const SERVER_ERR = {
  username_taken: "ob.err.taken", invalid_username: "ob.err.username", invalid_age: "ob.err.age",
  invalid_name: "ob.err.name", pick_one: "ob.err.pick", dtm_max_two: "ob.err.dtm",
};
const RE_USER = /^[a-z0-9_.]{3,20}$/;

// Onboarding: 1) ism, familiya, yosh  2) username  3) yo'nalish  4) tanlov
export default function Onboarding() {
  const { session, profile, refreshProfile } = useAuth();
  const { t, lang } = useI18n();
  const navigate = useNavigate();
  const meta = session?.user?.user_metadata || {};
  const [step, setStep] = useState(profile?.username ? 3 : 1);
  const [form, setForm] = useState({
    first: profile?.first_name || meta.given_name || (meta.full_name || meta.name || "").split(" ")[0] || "",
    last: profile?.last_name || meta.family_name || (meta.full_name || meta.name || "").split(" ").slice(1).join(" ") || "",
    age: profile?.birth_year ? String(new Date().getFullYear() - profile.birth_year) : "",
    username: profile?.username || "",
  });
  const [goal, setGoal] = useState(profile?.main_goal || null);
  const [picked, setPicked] = useState([]);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);

  const errText = (e) => t(SERVER_ERR[e?.message] || "ob.err.generic");
  const go = (n) => { setErr(null); setStep(n); };

  async function saveProfile() {
    setBusy(true); setErr(null);
    const { error } = await supabase.rpc("save_profile", {
      p_first: form.first, p_last: form.last, p_age: Number(form.age), p_username: form.username,
    });
    setBusy(false);
    if (error) { setErr(errText(error)); if (error.message !== "username_taken" && error.message !== "invalid_username") setStep(1); return; }
    await refreshProfile();
    go(3);
  }

  async function finish() {
    setBusy(true); setErr(null);
    const { error } = await supabase.rpc("finish_onboarding", { p_goal: goal, p_items: picked });
    if (error) { setBusy(false); return setErr(errText(error)); }
    await refreshProfile();
    navigate(goal === "certificate" ? "/practice" : "/daily", { replace: true });
  }

  return (
    <AuthShell>
      <Progress step={step} />
      {step === 1 && <AboutStep form={form} setForm={setForm} onNext={() => go(2)} />}
      {step === 2 && <UsernameStep form={form} setForm={setForm} busy={busy} onBack={() => go(1)} onNext={saveProfile} />}
      {step === 3 && <GoalStep name={form.first} onBack={profile?.username ? null : () => go(2)}
                               onPick={(g) => { if (g !== goal) setPicked([]); setGoal(g); go(4); }} />}
      {step === 4 && <PickStep goal={goal} picked={picked} setPicked={setPicked} lang={lang} busy={busy}
                               onBack={() => go(3)} onNext={finish} />}
      {err && <div className="alert error" role="alert">{err}</div>}
    </AuthShell>
  );
}

function Progress({ step }) {
  const { t } = useI18n();
  return (
    <div className="ob-progress" aria-label={t("ob.step", { n: step, total: 4 })}>
      <span className="ob-progress-text">{t("ob.step", { n: step, total: 4 })}</span>
      <div className="ob-progress-bar">{[1, 2, 3, 4].map((n) => <i key={n} className={n <= step ? "on" : ""} />)}</div>
    </div>
  );
}

function AboutStep({ form, setForm, onNext }) {
  const { t } = useI18n();
  const set = (k) => (e) => setForm((f) => ({ ...f, [k]: e.target.value }));
  const age = Number(form.age);
  const ok = form.first.trim() && form.last.trim() && age >= 7 && age <= 99;
  return (
    <form className="auth-form" onSubmit={(e) => { e.preventDefault(); if (ok) onNext(); }}>
      <h2 className="auth-title">{t("ob.about.title")}</h2>
      <p className="auth-sub">{t("ob.about.sub")}</p>
      <div className="ob-row">
        <Field label={t("ob.first")}>
          <input required autoComplete="given-name" maxLength={50} value={form.first} onChange={set("first")} placeholder="Ali" />
        </Field>
        <Field label={t("ob.last")}>
          <input required autoComplete="family-name" maxLength={50} value={form.last} onChange={set("last")} placeholder="Valiyev" />
        </Field>
      </div>
      <Field label={t("ob.age")}>
        <input required type="number" inputMode="numeric" min={7} max={99} value={form.age} onChange={set("age")}
               placeholder="18" className="ob-age" />
      </Field>
      {form.age && (age < 7 || age > 99) && <p className="ob-hint bad">{t("ob.err.age")}</p>}
      <button className="submit-btn" disabled={!ok}>{t("ob.continue")}</button>
    </form>
  );
}

function UsernameStep({ form, setForm, busy, onBack, onNext }) {
  const { t } = useI18n();
  const [state, setState] = useState("idle"); // idle | checking | ok | taken | invalid
  const u = form.username.toLowerCase();
  const ideas = useMemo(() => usernameIdeas(form.first, form.last), [form.first, form.last]);

  useEffect(() => {
    if (!u) return setState("idle");
    if (!RE_USER.test(u)) return setState("invalid");
    setState("checking");
    const id = setTimeout(async () => {
      const { data, error } = await supabase.rpc("username_available", { p_username: u });
      setState(error ? "idle" : data ? "ok" : "taken");
    }, 400);
    return () => clearTimeout(id);
  }, [u]);

  const set = (v) => setForm((f) => ({ ...f, username: v.toLowerCase().replace(/[^a-z0-9_.]/g, "").slice(0, 20) }));

  return (
    <form className="auth-form" onSubmit={(e) => { e.preventDefault(); if (state === "ok") onNext(); }}>
      <h2 className="auth-title">{t("ob.user.title")}</h2>
      <p className="auth-sub">{t("ob.user.sub")}</p>
      <Field label={t("ob.username")}>
        <div className={`ob-user ${state}`}>
          <span aria-hidden="true">@</span>
          <input required autoFocus autoComplete="username" autoCapitalize="none" spellCheck="false"
                 value={form.username} onChange={(e) => set(e.target.value)} placeholder="ali.valiyev" aria-describedby="ob-user-hint" />
        </div>
      </Field>
      <p id="ob-user-hint" className={`ob-hint ${state === "ok" ? "good" : state === "taken" || state === "invalid" ? "bad" : ""}`} aria-live="polite">
        {state === "ok" && t("ob.user.ok")}
        {state === "taken" && t("ob.err.taken")}
        {state === "invalid" && t("ob.err.username")}
        {state === "checking" && t("ob.user.checking")}
        {state === "idle" && t("ob.user.rules")}
      </p>
      {ideas.length > 0 && (
        <div className="ob-ideas">
          <span>{t("ob.user.ideas")}</span>
          {ideas.map((x) => <button type="button" key={x} className="ob-idea" onClick={() => set(x)}>@{x}</button>)}
        </div>
      )}
      <div className="ob-actions">
        <button type="button" className="btn-quiet" onClick={onBack}>{t("ob.back")}</button>
        <button className="submit-btn" disabled={state !== "ok" || busy}>{busy ? t("ob.saving") : t("ob.continue")}</button>
      </div>
    </form>
  );
}


function GoalStep({ name, onBack, onPick }) {
  const { t } = useI18n();
  return (
    <div className="auth-form ob-goalstep">
      <h2 className="auth-title">{name ? t("ob.goal.title", { name }) : t("ob.goal.title.anon")}</h2>
      <p className="auth-sub">{t("ob.goal.sub")}</p>
      <GoalCards goals={GOALS} onPick={onPick} />
      {onBack && <div className="ob-actions"><button type="button" className="btn-quiet" onClick={onBack}>{t("ob.back")}</button></div>}
    </div>
  );
}

function PickStep({ goal, picked, setPicked, lang, busy, onBack, onNext }) {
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
      <div className="ob-actions pk-bar">
        <button type="button" className="btn-quiet" onClick={onBack}>{t("ob.back")}</button>
        {picked.length > 0 && <span className="pk-count" key={picked.length}>{t("ob.selected", { n: picked.length })}</span>}
        <button className="submit-btn" disabled={!picked.length || busy} onClick={onNext}>
          {busy ? t("ob.saving") : t("ob.cta")}
        </button>
      </div>
    </div>
  );
}
