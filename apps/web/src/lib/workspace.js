// Imtihon yo'nalishi (workspace): IELTS, CEFR yoki SAT. Profilda tanlanadi.
import { supabase } from "./supabase";
import { useAuth } from "./auth";

export const WORKSPACES = ["ielts", "cefr", "sat", "msmath"];
export function useWorkspace() {
  const { profile } = useAuth();
  return ["cefr", "sat", "msmath"].includes(profile?.workspace) ? profile.workspace : "ielts";
}
export async function setWorkspace(ws) {
  const { error } = await supabase.rpc("set_workspace", { p_ws: ws });
  return !error;
}
