import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { supabase } from "../lib/supabase";
import { useAuth } from "../lib/auth";
import { useI18n } from "../lib/i18n";
import AuthShell from "../components/AuthShell";
import { Field } from "./Auth";

// Pochtadagi "parolni tiklash" havolasi shu sahifaga olib keladi
export default function ResetPassword() {
  const { session, loading } = useAuth();
  const { t } = useI18n();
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
      <h2 className="auth-title">{t("rp.title")}</h2>
      {loading ? <div className="loader" /> : !session ? (
        <>
          <p className="auth-sub">{t("rp.expired")}</p>
          <a className="submit-btn as-link" href="/auth">{t("rp.again")}</a>
        </>
      ) : (
        <form onSubmit={submit} className="auth-form">
          <p className="auth-sub">{t("rp.sub")}</p>
          <Field label={t("rp.new")}>
            <input required type="password" minLength={6} autoComplete="new-password" value={password}
                   onChange={(e) => setPassword(e.target.value)} placeholder={t("auth.password.ph")} />
          </Field>
          {msg && <div className={`alert ${msg.type}`} role="alert">{msg.text}</div>}
          <button className="submit-btn" disabled={busy}>{busy ? t("ob.saving") : t("rp.save")}</button>
        </form>
      )}
    </AuthShell>
  );
}
