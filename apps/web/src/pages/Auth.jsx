import { useState } from "react";
import { Navigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import AuthShell, { TrackStrip } from "../components/AuthShell";

const ERRORS = {
  "Invalid login credentials": "err.credentials",
  "Email not confirmed": "err.unconfirmed",
  "User already registered": "err.exists",
};

export default function Auth() {
  const { session } = useAuth();
  const { t } = useI18n();
  const [mode, setMode] = useState("signin");
  const [role, setRole] = useState("student");
  const [form, setForm] = useState({ name: "", email: "", password: "" });
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState(null);

  if (session) return <Navigate to="/" replace />;

  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });
  const go = (m) => { setMode(m); setMsg(null); };
  const errText = (e) => (ERRORS[e.message] ? t(ERRORS[e.message]) : e.message);

  async function submit(e) {
    e.preventDefault();
    setBusy(true);
    setMsg(null);
    const { email, password, name } = form;

    if (mode === "reset") {
      const { error } = await supabase.auth.resetPasswordForEmail(email, {
        redirectTo: `${window.location.origin}/reset-password`,
      });
      setBusy(false);
      return setMsg(error ? { type: "error", text: errText(error) } : { type: "ok", text: t("auth.sent.reset") });
    }

    const res = mode === "signin"
      ? await supabase.auth.signInWithPassword({ email, password })
      : await supabase.auth.signUp({
          email, password,
          options: { data: { full_name: name, role }, emailRedirectTo: window.location.origin },
        });
    setBusy(false);
    if (res.error) {
      return setMsg({ type: "error", text: errText(res.error), resend: res.error.message === "Email not confirmed" });
    }
    if (mode === "signup" && !res.data.session) setMsg({ type: "ok", text: t("auth.sent.confirm", { email }) });
  }

  async function google() {
    setMsg(null);
    const { error } = await supabase.auth.signInWithOAuth({
      provider: "google",
      options: { redirectTo: window.location.origin },
    });
    if (error) setMsg({ type: "error", text: errText(error) });
  }

  async function resend() {
    setBusy(true);
    const { error } = await supabase.auth.resend({ type: "signup", email: form.email,
      options: { emailRedirectTo: window.location.origin } });
    setBusy(false);
    setMsg(error ? { type: "error", text: errText(error) } : { type: "ok", text: t("auth.resent") });
  }

  return (
    <AuthShell>
      <h2 className="auth-title">{t(`auth.${mode}.title`)}</h2>
      <p className="auth-sub">{t(`auth.${mode}.sub`)}</p>
      {mode === "signin" && <TrackStrip />}

      {mode !== "reset" && (
        <>
          <button type="button" className="google-btn" onClick={google}>
            <GoogleLogo /> {t("auth.google")}
          </button>
          <div className="or"><span>{t("auth.or")}</span></div>
        </>
      )}

      <form onSubmit={submit} className="auth-form">
        {mode === "signup" && (
          <>
            <fieldset className="role">
              <legend>{t("auth.role")}</legend>
              <RoleOption value="student" current={role} onPick={setRole} title={t("auth.student")} text={t("auth.student.text")} />
              <RoleOption value="teacher" current={role} onPick={setRole} title={t("auth.teacher")} text={t("auth.teacher.text")} />
            </fieldset>
            <Field label={t("auth.name")}>
              <input required autoComplete="name" value={form.name} onChange={set("name")} placeholder="Ali Valiyev" />
            </Field>
          </>
        )}
        <Field label={t("auth.email")}>
          <input required type="email" autoComplete="email" inputMode="email" value={form.email}
                 onChange={set("email")} placeholder="you@gmail.com" />
        </Field>
        {mode !== "reset" && (
          <Field label={t("auth.password")} aside={mode === "signin" && (
            <button type="button" className="text-link" onClick={() => go("reset")}>{t("auth.forgot")}</button>
          )}>
            <input required type="password" minLength={6}
                   autoComplete={mode === "signin" ? "current-password" : "new-password"}
                   value={form.password} onChange={set("password")} placeholder={t("auth.password.ph")} />
          </Field>
        )}

        {msg && (
          <div className={`alert ${msg.type}`} role={msg.type === "error" ? "alert" : "status"}>
            {msg.text}
            {msg.resend && <button type="button" className="text-link" onClick={resend}>{t("auth.resend")}</button>}
          </div>
        )}

        <button className="submit-btn" disabled={busy}>{busy ? t("auth.wait") : t(`auth.${mode}.cta`)}</button>
      </form>

      <p className="switch">
        {mode === "signin" && <>{t("auth.toSignup")} <button className="text-link" onClick={() => go("signup")}>{t("auth.toSignup.link")}</button></>}
        {mode === "signup" && <>{t("auth.toSignin")} <button className="text-link" onClick={() => go("signin")}>{t("auth.toSignin.link")}</button></>}
        {mode === "reset" && <button className="text-link" onClick={() => go("signin")}>{t("auth.back")}</button>}
      </p>
    </AuthShell>
  );
}

export function Field({ label, aside, children }) {
  return (
    <label className="field">
      <span className="field-top"><span>{label}</span>{aside}</span>
      {children}
    </label>
  );
}

export function RoleOption({ value, current, onPick, title, text, disabled }) {
  const on = value === current;
  return (
    <label className={`role-opt ${on ? "on" : ""} ${disabled ? "off" : ""}`}>
      <input type="radio" name="role" value={value} checked={on} disabled={disabled} onChange={() => onPick(value)} />
      <span className="radio" aria-hidden="true" />
      <span><b>{title}</b><small>{text}</small></span>
    </label>
  );
}

function GoogleLogo() {
  return (
    <svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true">
      <path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/>
      <path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/>
      <path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/>
      <path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/>
    </svg>
  );
}
