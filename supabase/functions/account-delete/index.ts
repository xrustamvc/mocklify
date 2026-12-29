// Hisobni o'chirish: foydalanuvchi o'z tokeni bilan chaqiradi, "DELETE" tasdig'ini yuboradi.
// auth.users dagi yozuv o'chiriladi; profiles va unga bog'liq jadvallar "on delete cascade / set null" bilan tozalanadi.
import { createClient } from "jsr:@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (d: unknown, status = 200) =>
  new Response(JSON.stringify(d), { status, headers: { ...cors, "Content-Type": "application/json" } });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return json({ error: "method" }, 405);
  const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const token = (req.headers.get("Authorization") ?? "").replace("Bearer ", "");
  const { data: { user } } = await admin.auth.getUser(token);
  if (!user) return json({ error: "unauthorized" }, 401);
  const p = await req.json().catch(() => ({}));
  if (p.confirm !== "DELETE") return json({ error: "confirm" }, 400);
  // Profil rasmlarini o'chiramiz (avatars/<uid>/...)
  try {
    const { data: files } = await admin.storage.from("avatars").list(user.id, { limit: 100 });
    if (files?.length) await admin.storage.from("avatars").remove(files.map((f) => `${user.id}/${f.name}`));
  } catch (_) { /* rasm bo'lmasa ham davom etamiz */ }
  const { error } = await admin.auth.admin.deleteUser(user.id);
  if (error) { console.error(error); return json({ error: "delete_failed" }, 500); }
  return json({ ok: true });
});
