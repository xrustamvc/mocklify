// Daily English tarjima tili (ona tili) va kurs lug'ati.
// Mashqlarda ona tilidagi matn o'rniga {"k": kalit} turadi; matn daily_glossary jadvalidan shu til uchun olinadi.
import { useEffect, useState } from "react";
import { supabase } from "./supabase";
import { useAuth } from "./auth";
import { LANGUAGES, langInfo, useI18n } from "./i18n";

export const NATIVE_LANGS = LANGUAGES.filter((l) => l.code !== "en");
// Bu tillarda so'zlar bo'sh joy bilan ajralmaydi: "so'zlardan yig'ish" mashqi ular uchun chiqmaydi
export const NO_SPACE = new Set(["zh", "ja", "th"]);

// Tarjima tili: profil sozlamasi, bo'lmasa ilova tili (ingliz emas bo'lsa)
export function useNativeLang() {
  const { profile } = useAuth();
  const { lang } = useI18n();
  return profile?.native_lang || (lang !== "en" ? lang : null);
}

const mem = {};
export function useGlossary(code) {
  const [state, setState] = useState(() => (code && mem[code]) ? { dict: mem[code], ready: true } : { dict: cached(code), ready: false });
  useEffect(() => {
    if (!code) { setState({ dict: {}, ready: true }); return; }
    if (mem[code]) { setState({ dict: mem[code], ready: true }); return; }
    let off = false;
    setState({ dict: cached(code), ready: false });
    supabase.from("daily_glossary").select("dict").eq("lang", code).maybeSingle().then(({ data }) => {
      if (off) return;
      const dict = data?.dict || {};
      mem[code] = dict;
      try { localStorage.setItem(`mocklify.gl.${code}`, JSON.stringify(dict)); } catch { /* xotira to'la */ }
      setState({ dict, ready: true });
    });
    return () => { off = true; };
  }, [code]);
  return state;
}
function cached(code) {
  if (!code) return {};
  try { return JSON.parse(localStorage.getItem(`mocklify.gl.${code}`)) || {}; } catch { return {}; }
}

// {"k": kalit} yoki oddiy matn → ko'rsatiladigan matn (topilmasa null)
export const tr = (dict, x) => (x && typeof x === "object" && "k" in x ? dict[x.k] ?? null : x ?? null);

export async function saveNativeLang(code) {
  const { error } = await supabase.rpc("set_native_lang", { p_lang: code });
  return !error;
}

// Tarjima tilini tanlash oynasi
export function NativePicker({ current, onPick, onClose }) {
  const { t } = useI18n();
  const [q, setQ] = useState("");
  const list = NATIVE_LANGS.filter((l) => !q || `${l.name} ${l.en}`.toLowerCase().includes(q.toLowerCase()));
  return (
    <div className="lp-modal-bg" onClick={onClose || undefined}>
      <div className="lp-modal" role="dialog" aria-modal="true" onClick={(e) => e.stopPropagation()}>
        {onClose && <button className="lp-close" onClick={onClose} aria-label={t("de.close")}>✕</button>}
        <div className="lp">
          <h1 className="lp-title">{t("de.nativeTitle")}</h1>
          <p className="lp-sub">{t("de.nativeSub")}</p>
          <input className="lp-search" type="search" placeholder={t("de.nativeSearch")} value={q} onChange={(e) => setQ(e.target.value)} aria-label={t("de.nativeSearch")} />
          <ul className="lp-list" role="listbox">
            {list.map((l) => (
              <li key={l.code}>
                <button type="button" role="option" aria-selected={current === l.code} className={`lp-item ${current === l.code ? "on" : ""}`} onClick={() => onPick(l.code)}>
                  <span className="lp-code">{l.code.slice(0, 2).toUpperCase()}</span>
                  <span className="lp-names"><b dir="auto">{l.name}</b><small>{l.en}</small></span>
                  {current === l.code && <span className="lp-check" aria-hidden="true">✓</span>}
                </button>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}

export { langInfo };
