// Imtihon yo'nalishi (workspace): IELTS, CEFR yoki SAT. Profilda tanlanadi.
import { supabase } from "./supabase";
import { useAuth } from "./auth";

export const WORKSPACES = ["ielts", "cefr", "sat", "msmath", "lang-en", "lang-ru", "lang-ko"];
export function useWorkspace() {
  const { profile } = useAuth();
  return WORKSPACES.includes(profile?.workspace) ? profile.workspace : "ielts";
}
// Til o'rganish yo'nalishlari: kurs (track) va nomi
export const LANG_WS = {
  "lang-en": { code: "en", track: "english", name: "English", native: "English" },
  "lang-ru": { code: "ru", track: "russian", name: "Russian", native: "Русский" },
  "lang-ko": { code: "ko", track: "korean", name: "Korean", native: "한국어" },
};
export const isLangWs = (ws) => !!LANG_WS[ws];
export async function setWorkspace(ws) {
  const { error } = await supabase.rpc("set_workspace", { p_ws: ws });
  return !error;
}
