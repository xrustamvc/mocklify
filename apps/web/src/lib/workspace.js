// Imtihon yo'nalishi (workspace): IELTS, CEFR yoki SAT. Profilda tanlanadi.
import { supabase } from "./supabase";
import { useAuth } from "./auth";

export const WORKSPACES = ["ielts", "cefr", "sat"];
export function useWorkspace() {
  const { profile } = useAuth();
  return profile?.workspace === "cefr" || profile?.workspace === "sat" ? profile.workspace : "ielts";
}
export async function setWorkspace(ws) {
  const { error } = await supabase.rpc("set_workspace", { p_ws: ws });
  return !error;
}
