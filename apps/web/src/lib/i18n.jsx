import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import { supabase } from "./supabase";

// Matnlar. Asosiy til — ingliz, ikkinchisi — o'zbek. Yangi til qo'shish: shu obyektga yangi kalit.
import { DICT } from "./i18n-dict";

// Ilova tillari. en va uz ilova ichida, qolganlari Supabase'dagi ui_translations jadvalidan yuklanadi.
export const LANGUAGES = [
  { code: "en", name: "English", en: "English" },
  { code: "uz", name: "O'zbekcha", en: "Uzbek" },
  { code: "uz-Cyrl", name: "Ўзбекча", en: "Uzbek (Cyrillic)" },
  { code: "ru", name: "Русский", en: "Russian" },
  { code: "kk", name: "Қазақша", en: "Kazakh" },
  { code: "ky", name: "Кыргызча", en: "Kyrgyz" },
  { code: "tg", name: "Тоҷикӣ", en: "Tajik" },
  { code: "tk", name: "Türkmençe", en: "Turkmen" },
  { code: "az", name: "Azərbaycanca", en: "Azerbaijani" },
  { code: "tr", name: "Türkçe", en: "Turkish" },
  { code: "ar", name: "العربية", en: "Arabic", rtl: true },
  { code: "fa", name: "فارسی", en: "Persian", rtl: true },
  { code: "ur", name: "اردو", en: "Urdu", rtl: true },
  { code: "hi", name: "हिन्दी", en: "Hindi" },
  { code: "bn", name: "বাংলা", en: "Bengali" },
  { code: "zh", name: "中文", en: "Chinese" },
  { code: "ja", name: "日本語", en: "Japanese" },
  { code: "ko", name: "한국어", en: "Korean" },
  { code: "id", name: "Bahasa Indonesia", en: "Indonesian" },
  { code: "ms", name: "Bahasa Melayu", en: "Malay" },
  { code: "vi", name: "Tiếng Việt", en: "Vietnamese" },
  { code: "th", name: "ไทย", en: "Thai" },
  { code: "es", name: "Español", en: "Spanish" },
  { code: "pt", name: "Português", en: "Portuguese" },
  { code: "fr", name: "Français", en: "French" },
  { code: "de", name: "Deutsch", en: "German" },
  { code: "it", name: "Italiano", en: "Italian" },
  { code: "pl", name: "Polski", en: "Polish" },
  { code: "uk", name: "Українська", en: "Ukrainian" },
  { code: "nl", name: "Nederlands", en: "Dutch" },
];
export const langInfo = (code) => LANGUAGES.find((l) => l.code === code) || LANGUAGES[0];
export const hasChosenLang = () => { try { return !!localStorage.getItem("mocklify.lang"); } catch { return true; } };

function initialLang() {
  try {
    const saved = localStorage.getItem("mocklify.lang");
    if (saved && LANGUAGES.some((l) => l.code === saved)) return saved;
  } catch { /* brauzer xotirasi yopiq bo'lishi mumkin */ }
  return "en";
}
function cachedDict(code) {
  if (DICT[code]) return DICT[code];
  try { return JSON.parse(localStorage.getItem(`mocklify.dict.${code}`)) || null; } catch { return null; }
}

const I18nContext = createContext(null);

export function I18nProvider({ children }) {
  const [lang, setLangState] = useState(initialLang);
  const [remote, setRemote] = useState(() => cachedDict(lang));

  useEffect(() => {
    document.documentElement.lang = lang;
    if (DICT[lang]) { setRemote(DICT[lang]); return; }
    setRemote(cachedDict(lang));
    let off = false;
    supabase.from("ui_translations").select("dict, updated_at").eq("lang", lang).maybeSingle().then(({ data }) => {
      if (off || !data?.dict) return;
      setRemote(data.dict);
      try { localStorage.setItem(`mocklify.dict.${lang}`, JSON.stringify(data.dict)); } catch { /* */ }
    });
    return () => { off = true; };
  }, [lang]);

  const setLang = useCallback((l) => {
    setLangState(l);
    try { localStorage.setItem("mocklify.lang", l); } catch { /* e'tiborsiz */ }
    supabase.auth.getSession().then(({ data }) => {
      const id = data?.session?.user?.id;
      if (id) supabase.from("profiles").update({ locale: l }).eq("id", id).then(() => {});
    });
  }, []);

  const t = useCallback((key, vars) => {
    let s = remote?.[key] ?? DICT.en[key] ?? key;
    if (vars && typeof s === "string") Object.entries(vars).forEach(([k, v]) => { s = s.split(`{${k}}`).join(v); });
    return s;
  }, [remote]);

  // Sana va raqamlar uchun brauzerga mos til kodi
  const locale = lang === "uz" ? "uz-Latn-UZ" : lang === "uz-Cyrl" ? "uz-Cyrl-UZ" : lang;
  const value = useMemo(() => ({ lang, setLang, t, locale }), [lang, setLang, t, locale]);
  return <I18nContext.Provider value={value}>{children}</I18nContext.Provider>;
}

export const useI18n = () => useContext(I18nContext);

// Til tanlash oynasi: qidiruv va barcha tillar ro'yxati
export function LanguagePicker({ onDone, title }) {
  const { lang, setLang } = useI18n();
  const [q, setQ] = useState("");
  const list = LANGUAGES.filter((l) => !q || `${l.name} ${l.en}`.toLowerCase().includes(q.toLowerCase()));
  return (
    <div className="lp">
      <h1 className="lp-title">{title || "Choose your language"}</h1>
      <p className="lp-sub">The app will use this language. You can change it any time.</p>
      <input className="lp-search" type="search" placeholder="Search · Qidirish · Поиск" value={q} onChange={(e) => setQ(e.target.value)} aria-label="Search languages" />
      <ul className="lp-list" role="listbox" aria-label="Languages">
        {list.map((l) => (
          <li key={l.code}>
            <button type="button" role="option" aria-selected={lang === l.code} className={`lp-item ${lang === l.code ? "on" : ""}`}
                    onClick={() => { setLang(l.code); onDone?.(l.code); }}>
              <span className="lp-code">{l.code.slice(0, 2).toUpperCase()}</span>
              <span className="lp-names"><b dir="auto">{l.name}</b><small>{l.en}</small></span>
              {lang === l.code && <span className="lp-check" aria-hidden="true">✓</span>}
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}

// Sarlavhadagi tugma: joriy til, bosilsa tanlash oynasi ochiladi
export function LangSwitch() {
  const { lang } = useI18n();
  const [open, setOpen] = useState(false);
  return (
    <>
      <button type="button" className="lang-btn" onClick={() => setOpen(true)} aria-haspopup="dialog">
        <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="1.8"><circle cx="12" cy="12" r="9" /><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z" /></svg>
        <span dir="auto">{langInfo(lang).name}</span>
      </button>
      {open && (
        <div className="lp-modal-bg" onClick={() => setOpen(false)}>
          <div className="lp-modal" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
            <button className="lp-close" onClick={() => setOpen(false)} aria-label="Close">✕</button>
            <LanguagePicker onDone={() => setOpen(false)} />
          </div>
        </div>
      )}
    </>
  );
}
