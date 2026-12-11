import { useState } from "react";
import { Navigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";

const ERRORS = {
  "Invalid login credentials": "Email yoki parol noto'g'ri.",
  "Email not confirmed": "Emailingizni tasdiqlang: pochtangizga xat yuborilgan.",
  "User already registered": "Bu email bilan allaqachon ro'yxatdan o'tilgan. Kirish bo'limidan foydalaning.",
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
        : { type: "ok", text: "Parolni tiklash havolasi pochtangizga yuborildi." });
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
      setMsg({ type: "ok", text: "Pochtangizga tasdiqlash xati yuborildi. Havolani bosing va qaytib kiring." });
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
    setMsg(error ? { type: "error", text: error.message } : { type: "ok", text: "Tasdiqlash xati qayta yuborildi." });
  }

  return (
    <div className="auth-page">
      <div className="auth-card">
        <div className="brand center">
          <img src="/logo.svg" alt="" width="44" height="44" />
          <span>Mocklify</span>
        </div>
        <p className="muted center">IELTS, tillar va fanlarni har kuni oz-ozdan o'rganing</p>

        {mode !== "reset" && <div className="tabs">
          <button className={mode === "signin" ? "active" : ""} onClick={() => setMode("signin")}>Kirish</button>
          <button className={mode === "signup" ? "active" : ""} onClick={() => setMode("signup")}>Ro'yxatdan o'tish</button>
        </div>}
        {mode === "reset" && <h2 className="center reset-title">Parolni tiklash</h2>}
        {mode !== "reset" && (
          <>
            <button type="button" className="btn google big" onClick={google}>
              <GoogleLogo /> Google orqali {mode === "signin" ? "kirish" : "ro'yxatdan o'tish"}
            </button>
            <div className="divider"><span>yoki email bilan</span></div>
          </>
        )}

        <form onSubmit={submit} className="form">
          {mode === "signup" && (
            <>
              <label>Siz kimsiz?</label>
              <div className="role-pick">
                <button type="button" className={role === "student" ? "picked" : ""} onClick={() => setRole("student")}>
                  🎓 <b>O'quvchi</b><small>O'rganaman va imtihonga tayyorlanaman</small>
                </button>
                <button type="button" className={role === "teacher" ? "picked" : ""} onClick={() => setRole("teacher")}>
                  👩‍🏫 <b>O'qituvchi</b><small>Guruh ochaman, vazifa beraman</small>
                </button>
              </div>
              <label>Ism-familiya</label>
              <input required value={form.name} onChange={set("name")} placeholder="Ali Valiyev" />
            </>
          )}
          <label>Email</label>
          <input required type="email" value={form.email} onChange={set("email")} placeholder="siz@gmail.com" />
          {mode !== "reset" && (
            <>
              <label>Parol</label>
              <input required type="password" minLength={6} value={form.password} onChange={set("password")} placeholder="Kamida 6 ta belgi" />
            </>
          )}
          {mode === "signin" && (
            <button type="button" className="link-btn" onClick={() => { setMode("reset"); setMsg(null); }}>
              Parolni unutdingizmi?
            </button>
          )}

          {msg && (
            <div className={`notice ${msg.type}`}>
              {msg.text}
              {msg.resend && <button type="button" className="link-btn" onClick={resend}>Xatni qayta yuborish</button>}
            </div>
          )}
          <button className="btn primary big" disabled={busy}>
            {busy ? "Kuting..." : { signin: "Kirish", signup: "Ro'yxatdan o'tish", reset: "Havola yuborish" }[mode]}
          </button>
          {mode === "reset" && (
            <button type="button" className="link-btn center" onClick={() => { setMode("signin"); setMsg(null); }}>
              ← Kirishga qaytish
            </button>
          )}
        </form>
      </div>
    </div>
  );
}

function GoogleLogo() {
  return (
    <svg width="20" height="20" viewBox="0 0 48 48" aria-hidden="true">
      <path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/>
      <path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/>
      <path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/>
      <path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/>
    </svg>
  );
}
