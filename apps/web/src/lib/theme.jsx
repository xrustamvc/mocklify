import { useEffect, useState } from "react";
import { useI18n } from "./i18n";

// Mavzu: yorug' (light), qorong'i (dark) yoki tizimga mos (system). Tanlov brauzerda saqlanadi.
const KEY = "mocklify.theme";
const media = () => window.matchMedia?.("(prefers-color-scheme: dark)");
export function getTheme() { try { return localStorage.getItem(KEY) || "system"; } catch { return "system"; } }
export function applyTheme(mode = getTheme()) {
  const dark = mode === "dark" || (mode === "system" && media()?.matches);
  document.documentElement.dataset.theme = dark ? "dark" : "light";
  document.querySelector('meta[name="theme-color"]')?.setAttribute("content", dark ? "#0F1115" : "#FFFFFF");
}

export function useTheme() {
  const [mode, setMode] = useState(getTheme);
  useEffect(() => {
    applyTheme(mode);
    try { localStorage.setItem(KEY, mode); } catch { /* */ }
    const m = media();
    if (mode !== "system" || !m) return;
    const on = () => applyTheme("system");
    m.addEventListener?.("change", on);
    return () => m.removeEventListener?.("change", on);
  }, [mode]);
  return [mode, setMode];
}

const ICONS = {
  light: <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><circle cx="12" cy="12" r="4" /><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" /></svg>,
  dark: <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" /></svg>,
  system: <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><rect x="3" y="4" width="18" height="12" rx="2" /><path d="M8 20h8M12 16v4" /></svg>,
};

export function ThemeSwitch() {
  const { t } = useI18n();
  const [mode, setMode] = useTheme();
  return (
    <div className="theme-sw" role="radiogroup" aria-label={t("th.label")}>
      {["light", "dark", "system"].map((m) => (
        <button key={m} type="button" role="radio" aria-checked={mode === m} className={mode === m ? "on" : ""}
                onClick={() => setMode(m)} title={t(`th.${m}`)}>
          {ICONS[m]}<span>{t(`th.${m}`)}</span>
        </button>
      ))}
    </div>
  );
}
