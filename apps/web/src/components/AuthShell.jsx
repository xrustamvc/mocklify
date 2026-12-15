// Kirish, ro'yxatdan o'tish va onboarding uchun umumiy karkas.
// Noutbuk: chapda forma, o'ngda platformaning namunasi. Telefon: ixcham sarlavha + forma, ortiqcha narsasiz.
import { useState } from "react";
import { LangSwitch, LanguagePicker, hasChosenLang, useI18n } from "../lib/i18n";
import AuthShowcase, { TrackMarquee } from "./AuthShowcase";

export function Logo({ size = 40 }) {
  return <img src="/logo.svg" alt="" width={size} height={size} className="logo-mark" />;
}

export default function AuthShell({ children }) {
  const { t } = useI18n();
  const [picked, setPicked] = useState(hasChosenLang);
  return (
    <div className="auth">
      <main className="auth-main">
        <header className="auth-head">
          <a href="/" className="auth-brand">
            <Logo size={32} />
            <span className="wordmark">Mocklify</span>
          </a>
          {picked && <LangSwitch />}
        </header>
        <div className="auth-panel">
          {picked ? (
            <>
              {children}
              <p className="auth-legal">{t("auth.legal")}</p>
            </>
          ) : <LanguagePicker onDone={() => setPicked(true)} />}
        </div>
      </main>
      <aside className="auth-side"><AuthShowcase /></aside>
    </div>
  );
}

// Telefonda sarlavha ostida aylanib turadigan yo'nalishlar qatori
export function TrackStrip() {
  return <TrackMarquee />;
}
