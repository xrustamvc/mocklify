import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import AuthShell from "../components/AuthShell";
import { Field } from "./Auth";

// Pochtadagi "parolni tiklash" havolasi shu sahifaga olib keladi
export default function ResetPassword() {
  const { session, loading } = useAuth();
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState(null);
  const [busy, setBusy] = useState(false);
  const navigate = useNavigate();

  async function submit(e) {
    e.preventDefault();
    setBusy(true);
    const { error } = await supabase.auth.updateUser({ password });
    setBusy(false);
    if (error) return setMsg({ type: "error", text: error.message });
    navigate("/", { replace: true });
  }

  return (
    <AuthShell>
      <h2 className="auth-title">Yangi parol</h2>
      {loading ? <div className="loader" /> : !session ? (
        <>
          <p className="auth-sub">Havola eskirgan yoki noto'g'ri.</p>
          <a className="submit-btn as-link" href="/auth">Qaytadan so'rash</a>
        </>
      ) : (
        <form onSubmit={submit} className="auth-form">
          <p className="auth-sub">Yangi parolni kiriting, keyin hisobingizga kirasiz.</p>
          <Field label="Yangi parol">
            <input required type="password" minLength={6} autoComplete="new-password" value={password}
                   onChange={(e) => setPassword(e.target.value)} placeholder="Kamida 6 ta belgi" />
          </Field>
          {msg && <div className={`alert ${msg.type}`} role="alert">{msg.text}</div>}
          <button className="submit-btn" disabled={busy}>{busy ? "Saqlanmoqda..." : "Parolni saqlash"}</button>
        </form>
      )}
    </AuthShell>
  );
}
