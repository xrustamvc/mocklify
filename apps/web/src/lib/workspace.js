// Imtihon yo'nalishi (workspace): IELTS yoki CEFR. Profilda tanlanadi.
import { supabase } from "./supabase";
import { useAuth } from "./auth";

export const WORKSPACES = ["ielts", "cefr"];
export function useWorkspace() {
  const { profile } = useAuth();
  return profile?.workspace === "cefr" ? "cefr" : "ielts";
}
export async function setWorkspace(ws) {
  const { error } = await supabase.rpc("set_workspace", { p_ws: ws });
  return !error;
}
