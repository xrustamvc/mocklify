// Imtihon yo'nalishi (workspace): IELTS, CEFR yoki SAT. Profilda tanlanadi.
import { supabase } from "./supabase";
import { useAuth } from "./auth";

export const WORKSPACES = ["ielts", "cefr", "sat", "msmath", "msona", "mstarix", "msbio", "mshuquq", "msfizika", "lang-en", "lang-ru", "lang-ko", "lang-zh", "lang-tr", "lang-de", "lang-ar", "lang-ja", "lang-fr", "lang-es"];
export function useWorkspace() {
  const { profile } = useAuth();
  return WORKSPACES.includes(profile?.workspace) ? profile.workspace : "ielts";
}
// Til o'rganish yo'nalishlari: kurs (track) va nomi
export const LANG_WS = {
  "lang-en": { code: "en", track: "english", name: "English", native: "English" },
  "lang-ru": { code: "ru", track: "russian", name: "Russian", native: "Русский" },
  "lang-ko": { code: "ko", track: "korean", name: "Korean", native: "한국어" },
  "lang-zh": { code: "zh", track: "chinese", name: "Chinese", native: "中文" },
  "lang-ja": { code: "ja", track: "japanese", name: "Japanese", native: "日本語" },
  "lang-tr": { code: "tr", track: "turkish", name: "Turkish", native: "Türkçe" },
  "lang-de": { code: "de", track: "german", name: "German", native: "Deutsch" },
  "lang-fr": { code: "fr", track: "french", name: "French", native: "Français" },
  "lang-es": { code: "es", track: "spanish", name: "Spanish", native: "Español" },
  "lang-ar": { code: "ar", track: "arabic", name: "Arabic", native: "العربية", rtl: true },
};
export const isLangWs = (ws) => !!LANG_WS[ws];
export async function setWorkspace(ws) {
  const { error } = await supabase.rpc("set_workspace", { p_ws: ws });
  return !error;
}
