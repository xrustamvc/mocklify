// Sozlamalar: hisob (email, parol), o'qish (yo'nalish, kunlik maqsad), ko'rinish va til, maxfiylik, xavfsizlik.
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../lib/auth";
import { LANGUAGES, useI18n } from "../lib/i18n";
import { useTheme } from "../lib/theme";
import { usePrefs } from "../lib/prefs";
import { supabase } from "../lib/supabase";
import { WorkspaceSwitch } from "../components/WorkspaceSwitch";

const GOALS = [5, 10, 15, 20, 30, 45, 60];

function Section({ id, title, children }) {
  return (
    <section className="set-sec" aria-labelledby={`st-${id}`}>
      <h2 id={`st-${id}`}>{title}</h2>
      <div className="set-card">{children}</div>
    </section>
  );
}
function Item({ title, sub, children, stack }) {
  return (
    <div className={`set-item${stack ? " stack" : ""}`}>
      <div className="set-txt"><b>{title}</b>{sub && <p>{sub}</p>}</div>
      <div className="set-ctl">{children}</div>
    </div>
  );
}
function Toggle({ on, onChange, label, busy }) {
  return (
    <button type="button" role="switch" aria-checked={on} aria-label={label} className={`set-sw${on ? " on" : ""}`} onClick={() => onChange(!on)} disabled={busy}>
      <i aria-hidden="true" />
    </button>
  );
}
function Seg({ value, options, onChange, label }) {
  return (
    <div className="set-seg" role="radiogroup" aria-label={label}>
      {options.map(([v, l]) => (
        <button key={v} type="button" role="radio" aria-checked={value === v} className={value === v ? "on" : ""} onClick={() => onChange(v)}>{l}</button>
      ))}
    </div>
  );
}

export default function Settings() {
  const { t, lang, setLang } = useI18n();
  const { session, profile, refreshProfile } = useAuth();
  const [mode, setMode] = useTheme();
  const [prefs, setPref] = usePrefs();
  const nav = useNavigate();
  const user = session?.user;
  const viaGoogle = (user?.identities || []).some((i) => i.provider === "google");
  const hasPassword = (user?.identities || []).some((i) => i.provider === "email");

  const [flash, setFlash] = useState(null); // { ok, text }
  useEffect(() => { if (!flash) return; const id = setTimeout(() => setFlash(null), 2400); return () => clearTimeout(id); }, [flash]);
  const say = (ok, text) => setFlash({ ok, text: text || t(ok ? "st.saved" : "st.err") });

  const save = async (patch) => {
    const { error } = await supabase.rpc("save_settings", { p: patch });
    if (error) { say(false); return false; }
    await refreshProfile(); say(true); return true;
  };
  const [busy, setBusy] = useState("");
  const setGoal = async (m) => { setBusy("goal"); await save({ daily_minutes: m }); setBusy(""); };
  const setPrivate = async (v) => { setBusy("private"); await save({ private: v }); setBusy(""); };
  const pickLang = (code) => setLang(code);

  // Parol
  const [pw, setPw] = useState({ a: "", b: "" });
  const [pwMsg, setPwMsg] = useState(null);
  const changePw = async (e) => {
    e.preventDefault();
    if (pw.a.length < 8) { setPwMsg({ ok: false, text: t("st.pw.short") }); return; }
    if (pw.a !== pw.b) { setPwMsg({ ok: false, text: t("st.pw.mismatch") }); return; }
    setBusy("pw");
    const { error } = await supabase.auth.updateUser({ password: pw.a });
    setBusy("");
    if (error) { setPwMsg({ ok: false, text: error.message }); return; }
    setPw({ a: "", b: "" }); setPwMsg({ ok: true, text: t("st.pw.ok") });
  };

  // Xavfsizlik
  const outAll = async () => { setBusy("out"); await supabase.auth.signOut({ scope: "global" }); nav("/auth"); };
  const [del, setDel] = useState({ open: false, text: "", err: "" });
  const deleteAccount = async () => {
    setBusy("del"); setDel((d) => ({ ...d, err: "" }));
    const { data, error } = await supabase.functions.invoke("account-delete", { body: { confirm: "DELETE" } });
    if (error || !data?.ok) { setBusy(""); setDel((d) => ({ ...d, err: t("st.del.err") })); return; }
    await supabase.auth.signOut({ scope: "local" });
    nav("/auth");
  };

  const priv = !!profile?.settings?.private;
  const goal = profile?.daily_minutes || null;

  return (
    <div className="st">
      <header className="set-hero">
        <h1>{t("st.title")}</h1>
        <p>{t("st.sub")}</p>
      </header>

      <Section id="account" title={t("st.account")}>
        <Item title={t("st.email")}><span className="set-val">{user?.email || "—"}</span></Item>
        <Item title={t("st.signin")}>
          <span className="set-chips">
            {viaGoogle && <span className="set-chip">{t("st.google")}</span>}
            {(hasPassword || !viaGoogle) && <span className="set-chip">{t("st.password")}</span>}
          </span>
        </Item>
        <Item title={t("st.pw")} sub={!hasPassword && viaGoogle ? t("st.pw.google") : null} stack>
          <form className="set-pw" onSubmit={changePw}>
            <input type="password" autoComplete="new-password" placeholder={t("st.pw.new")} value={pw.a} onChange={(e) => setPw({ ...pw, a: e.target.value })} aria-label={t("st.pw.new")} />
            <input type="password" autoComplete="new-password" placeholder={t("st.pw.again")} value={pw.b} onChange={(e) => setPw({ ...pw, b: e.target.value })} aria-label={t("st.pw.again")} />
            <button type="submit" className="set-btn" disabled={busy === "pw" || !pw.a}>{t("st.pw.save")}</button>
          </form>
          {pwMsg && <p className={`set-note ${pwMsg.ok ? "ok" : "bad"}`} role="status">{pwMsg.text}</p>}
        </Item>
      </Section>

      <Section id="study" title={t("st.study")}>
        <Item title={t("st.goal")} sub={t("st.goal.sub")} stack>
          <div className="set-goals" role="radiogroup" aria-label={t("st.goal")}>
            {GOALS.map((m) => (
              <button key={m} type="button" role="radio" aria-checked={goal === m} className={goal === m ? "on" : ""} disabled={busy === "goal"} onClick={() => setGoal(m)}>
                {t("st.min", { n: m })}
              </button>
            ))}
          </div>
        </Item>
        <div className="set-ws"><WorkspaceSwitch /></div>
      </Section>

      <Section id="look" title={t("st.look")}>
        <Item title={t("st.lang")}>
          <select className="set-select" value={lang} onChange={(e) => pickLang(e.target.value)} aria-label={t("st.lang")}>
            {LANGUAGES.map((l) => <option key={l.code} value={l.code}>{l.name}</option>)}
          </select>
        </Item>
        <Item title={t("st.theme")}>
          <Seg label={t("st.theme")} value={mode} onChange={setMode} options={[["light", t("th.light")], ["dark", t("th.dark")], ["system", t("th.system")]]} />
        </Item>
        <Item title={t("st.motion")} sub={t("st.motion.sub")}>
          <Toggle label={t("st.motion")} on={prefs.reduceMotion} onChange={(v) => setPref("reduceMotion", v)} />
        </Item>
        <Item title={t("st.sound")} sub={t("st.sound.sub")}>
          <Toggle label={t("st.sound")} on={prefs.sound} onChange={(v) => setPref("sound", v)} />
        </Item>
      </Section>

      <Section id="privacy" title={t("st.privacy")}>
        <Item title={t("st.private")} sub={t("st.private.sub")}>
          <Toggle label={t("st.private")} on={priv} busy={busy === "private"} onChange={setPrivate} />
        </Item>
      </Section>

      <Section id="security" title={t("st.security")}>
        <Item title={t("st.out")} sub={t("st.out.sub")}>
          <button type="button" className="set-btn" onClick={outAll} disabled={busy === "out"}>{t("st.out.btn")}</button>
        </Item>
        <Item title={t("st.del")} sub={t("st.del.sub")} stack={del.open}>
          {!del.open ? (
            <button type="button" className="set-btn danger" onClick={() => setDel({ open: true, text: "", err: "" })}>{t("st.del.btn")}</button>
          ) : (
            <div className="set-del">
              <label htmlFor="set-del-in">{t("st.del.confirm")}</label>
              <div className="set-del-row">
                <input id="set-del-in" value={del.text} onChange={(e) => setDel({ ...del, text: e.target.value })} autoComplete="off" spellCheck="false" />
                <button type="button" className="set-btn danger solid" disabled={del.text !== "DELETE" || busy === "del"} onClick={deleteAccount}>{t("st.del.go")}</button>
              </div>
              {del.err && <p className="set-note bad" role="alert">{del.err}</p>}
            </div>
          )}
        </Item>
      </Section>

      {flash && <div className={`set-flash ${flash.ok ? "ok" : "bad"}`} role="status">{flash.text}</div>}
    </div>
  );
}
