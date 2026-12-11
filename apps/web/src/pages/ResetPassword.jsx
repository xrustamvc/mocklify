import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";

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
    <div className="auth-page">
      <div className="auth-card">
        <h2 className="center">Yangi parol</h2>
        {loading ? <div className="loader" /> : !session ? (
          <div className="notice error">Havola eskirgan yoki noto'g'ri. Parolni tiklashni qaytadan so'rang.</div>
        ) : (
          <form onSubmit={submit} className="form">
            <label>Yangi parol</label>
            <input required type="password" minLength={6} value={password}
                   onChange={(e) => setPassword(e.target.value)} placeholder="Kamida 6 ta belgi" />
            {msg && <div className={`notice ${msg.type}`}>{msg.text}</div>}
            <button className="btn primary big" disabled={busy}>{busy ? "Kuting..." : "Saqlash"}</button>
          </form>
        )}
      </div>
    </div>
  );
}
