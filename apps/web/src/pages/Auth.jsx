import { useState } from "react";
import { Navigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import AuthShell from "../components/AuthShell";

const ERRORS = {
  "Invalid login credentials": "Email yoki parol noto'g'ri. Qaytadan tekshirib ko'ring.",
  "Email not confirmed": "Email hali tasdiqlanmagan. Pochtangizdagi xatni oching va havolani bosing.",
  "User already registered": "Bu email bilan hisob bor. Kirish orqali davom eting.",
};

const COPY = {
  signin: { title: "Xush kelibsiz", sub: "Hisobingizga kiring va davom eting.", cta: "Kirish" },
  signup: { title: "Hisob yaratish", sub: "Bepul, bir daqiqa vaqt oladi.", cta: "Hisob yaratish" },
  reset: { title: "Parolni tiklash", sub: "Emailingizni yozing, yangi parol o'rnatish havolasini yuboramiz.", cta: "Havolani yuborish" },
};

export default function Auth() {
  const { session } = useAuth();
  const [mode, setMode] = useState("signin");
  const [role, setRole] = useState("student");
  const [form, setForm] = useState({ name: "", email: "", password: "" });
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState(null);

  if (session) return <Navigate to="/" replace />;

  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });
  const go = (m) => { setMode(m); setMsg(null); };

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
      return setMsg(error
        ? { type: "error", text: error.message }
        : { type: "ok", text: "Havola yuborildi. Pochtangizni tekshiring." });
    }

    const res = mode === "signin"
      ? await supabase.auth.signInWithPassword({ email, password })
      : await supabase.auth.signUp({
          email, password,
          options: { data: { full_name: name, role }, emailRedirectTo: window.location.origin },
        });
    setBusy(false);
    if (res.error) {
      return setMsg({ type: "error", text: ERRORS[res.error.message] || res.error.message,
                      resend: res.error.message === "Email not confirmed" });
    }
    if (mode === "signup" && !res.data.session) {
      setMsg({ type: "ok", text: `Tasdiqlash xati ${email} manziliga yuborildi. Havolani bosing va shu yerga qayting.` });
    }
  }

  async function google() {
    setMsg(null);
    const { error } = await supabase.auth.signInWithOAuth({
      provider: "google",
      options: { redirectTo: window.location.origin },
    });
    if (error) setMsg({ type: "error", text: error.message });
  }

  async function resend() {
    setBusy(true);
    const { error } = await supabase.auth.resend({ type: "signup", email: form.email,
      options: { emailRedirectTo: window.location.origin } });
    setBusy(false);
    setMsg(error ? { type: "error", text: error.message } : { type: "ok", text: "Xat qayta yuborildi." });
  }

  const c = COPY[mode];

  return (
    <AuthShell>
      <h2 className="auth-title">{c.title}</h2>
      <p className="auth-sub">{c.sub}</p>

      {mode !== "reset" && (
        <>
          <button type="button" className="google-btn" onClick={google}>
            <GoogleLogo /> Google bilan davom etish
          </button>
          <div className="or"><span>yoki email orqali</span></div>
        </>
      )}

      <form onSubmit={submit} className="auth-form">
        {mode === "signup" && (
          <>
            <fieldset className="role">
              <legend>Siz kimsiz?</legend>
              <RoleOption value="student" current={role} onPick={setRole} title="O'quvchi"
                          text="O'rganaman va imtihonga tayyorlanaman" />
              <RoleOption value="teacher" current={role} onPick={setRole} title="O'qituvchi"
                          text="Guruh ochaman va vazifa beraman" />
            </fieldset>
            <Field label="Ism va familiya">
              <input required autoComplete="name" value={form.name} onChange={set("name")} placeholder="Ali Valiyev" />
            </Field>
          </>
        )}
        <Field label="Email">
          <input required type="email" autoComplete="email" inputMode="email" value={form.email}
                 onChange={set("email")} placeholder="siz@gmail.com" />
        </Field>
        {mode !== "reset" && (
          <Field label="Parol" aside={mode === "signin" && (
            <button type="button" className="text-link" onClick={() => go("reset")}>Unutdingizmi?</button>
          )}>
            <input required type="password" minLength={6}
                   autoComplete={mode === "signin" ? "current-password" : "new-password"}
                   value={form.password} onChange={set("password")} placeholder="Kamida 6 ta belgi" />
          </Field>
        )}

        {msg && (
          <div className={`alert ${msg.type}`} role={msg.type === "error" ? "alert" : "status"}>
            {msg.text}
            {msg.resend && <button type="button" className="text-link" onClick={resend}>Xatni qayta yuborish</button>}
          </div>
        )}

        <button className="submit-btn" disabled={busy}>{busy ? "Kuting..." : c.cta}</button>
      </form>

      <p className="switch">
        {mode === "signin" && <>Hisobingiz yo'qmi? <button className="text-link" onClick={() => go("signup")}>Ro'yxatdan o'ting</button></>}
        {mode === "signup" && <>Hisobingiz bormi? <button className="text-link" onClick={() => go("signin")}>Kiring</button></>}
        {mode === "reset" && <button className="text-link" onClick={() => go("signin")}>Kirish sahifasiga qaytish</button>}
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
