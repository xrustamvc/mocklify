// Mocklify Shadowing: YouTube videoni kutubxonaga qo'shadi va Gemini orqali vaqt belgili transkript yasaydi.
// Video yuklab olinmaydi: Gemini ochiq YouTube havolasini o'zi o'qiydi; saytda video YouTube pleyeri orqali o'ynaydi.
import { createClient } from "jsr:@supabase/supabase-js@2";

const KEY = Deno.env.get("GEMINI_API_KEY") ?? "";
const MODELS = (Deno.env.get("GEMINI_SHADOW_MODEL") ?? "gemini-3.5-flash,gemini-3.5-flash-lite,gemini-3.8-flash,gemini-flash-latest,gemini-flash-lite-latest").split(",");
const API = "https://generativelanguage.googleapis.com/v1beta/models";
const CATS = ["music", "ted", "bbc", "ielts", "interviews", "podcasts", "cartoons", "movies", "news", "other"];
const MAX_SECONDS = 20 * 60;
const DAILY = 10;

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type, x-admin",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (d: unknown, status = 200) =>
  new Response(JSON.stringify(d), { status, headers: { ...cors, "Content-Type": "application/json" } });

function youtubeId(s: string): string | null {
  s = (s ?? "").trim();
  if (/^[\w-]{11}$/.test(s)) return s;
  try {
    const u = new URL(s);
    const h = u.hostname.replace(/^www\.|^m\.|^music\./, "");
    if (h === "youtu.be") return u.pathname.slice(1, 12) || null;
    if (h === "youtube.com" || h === "youtube-nocookie.com") {
      if (u.searchParams.get("v")) return u.searchParams.get("v")!.slice(0, 11);
      const m = u.pathname.match(/^\/(?:shorts|embed|live|v)\/([\w-]{11})/);
      if (m) return m[1];
    }
  } catch { /* havola emas */ }
  return null;
}

const PROMPT = `You are making a shadowing transcript for English learners from this YouTube video.
Transcribe ONLY the spoken English (or sung words if it is a song) exactly as said, split into short natural sentences or phrases
of 3 to 18 words that a learner can repeat in one breath. Give each piece its start and end time in seconds (one decimal)
measured from the start of the video, as precisely as you can from the audio. Pieces must be in order and must not overlap.
Skip music-only parts, sound effects and on-screen text that is not spoken. Also estimate the CEFR level of the speech
(A2, B1, B2, C1 or C2) and the total video length in seconds. If there is no spoken English, return an empty list.`;

const SCHEMA = {
  type: "OBJECT",
  properties: {
    duration: { type: "NUMBER" },
    level: { type: "STRING", enum: ["A2", "B1", "B2", "C1", "C2"] },
    segments: {
      type: "ARRAY",
      items: { type: "OBJECT", properties: { start: { type: "NUMBER" }, end: { type: "NUMBER" }, text: { type: "STRING" } }, required: ["start", "end", "text"] },
    },
  },
  required: ["segments"],
};

async function transcribe(id: string) {
  const errs: string[] = [];
  const queue = MODELS.flatMap((m) => (m.includes("lite") ? [m, m] : [m])); // "lite" modellar band (503) bo'lsa ikkinchi marta sinab ko'riladi
  for (let qi = 0; qi < queue.length; qi++) {
    const m = queue[qi];
    if (qi > 0 && queue[qi - 1] === m) await new Promise((r) => setTimeout(r, 5000));
    let r: Response;
    try {
      r = await fetch(`${API}/${m.trim()}:generateContent`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": KEY },
        body: JSON.stringify({
          contents: [{ parts: [{ file_data: { file_uri: `https://www.youtube.com/watch?v=${id}` } }, { text: PROMPT }] }],
          generationConfig: { responseMimeType: "application/json", responseSchema: SCHEMA, temperature: 0.1, maxOutputTokens: 32000,
            mediaResolution: "MEDIA_RESOLUTION_LOW" },
        }),
        signal: AbortSignal.timeout(140000),
      });
    } catch (e) { errs.push(`${m}: ${String(e).slice(0, 80)}`); continue; }
    if (!r.ok) {
      const body = await r.text();
      const why = (body.match(/"(?:quotaId|message)":\s*"([^"]{0,120})/g) ?? []).slice(0, 3).join(" ");
      errs.push(`${m}: ${r.status} ${why || body.slice(0, 120)}`);
      if (r.status === 401 || r.status === 403) break;
      continue;
    }
    const res = await r.json();
    const c = res?.candidates?.[0];
    const txt = (c?.content?.parts ?? []).map((p: any) => p.text ?? "").join("");
    if (!txt) { errs.push(`${m}: ${c?.finishReason ?? res?.promptFeedback?.blockReason ?? "empty"}`); continue; }
    try { return JSON.parse(txt); } catch { errs.push(`${m}: bad json`); }
  }
  throw new Error(errs.join(" || ") || "no model");
}

// Gemini bergan bo'laklarni tozalaymiz: tartib, kesishmaslik, juda qisqa/bo'sh bo'laklar
function clean(segs: any[]) {
  const out: { s: number; e: number; t: string }[] = [];
  for (const x of (segs ?? [])) {
    const t = String(x.text ?? "").replace(/\s+/g, " ").trim();
    let s = Number(x.start), e = Number(x.end);
    if (!t || !isFinite(s) || !isFinite(e)) continue;
    if (out.length && s < out[out.length - 1].e) s = out[out.length - 1].e;
    if (e <= s) e = s + Math.max(1.2, t.split(" ").length * 0.38);
    out.push({ s: Math.round(s * 10) / 10, e: Math.round(e * 10) / 10, t });
  }
  return out;
}

async function process(admin: any, row: { id: string; youtube_id: string }) {
  try {
    const r = await transcribe(row.youtube_id);
    const segs = clean(r.segments);
    if (segs.length < 3) throw new Error("no_speech");
    const duration = Math.round(Math.max(Number(r.duration) || 0, segs[segs.length - 1].e));
    if (duration > MAX_SECONDS) throw new Error("too_long");
    await admin.from("shadow_videos").update({ segments: segs, level: r.level ?? null, duration, status: "ready", error: null }).eq("id", row.id);
  } catch (e) {
    await admin.from("shadow_videos").update({ status: "failed", error: String(e).slice(0, 1200) }).eq("id", row.id);
  }
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  let p: any;
  try { p = await req.json(); } catch { return json({ error: "bad_json" }, 400); }

  // Foydalanuvchi yoki administrator (boshlang'ich kutubxonani to'ldirish uchun)
  let uid: string | null = null, isAdmin = false;
  const adm = req.headers.get("x-admin");
  if (adm) {
    const { data: row } = await admin.from("app_secrets").select("value").eq("key", "selftest_token").maybeSingle();
    if (!row?.value || adm !== row.value) return json({ error: "unauthorized" }, 401);
    isAdmin = true;
  } else {
    const token = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
    const { data: { user } } = await admin.auth.getUser(token);
    if (!user) return json({ error: "unauthorized" }, 401);
    uid = user.id;
  }

  if (p.action === "add" || p.action === "retry") {
    const id = youtubeId(p.url ?? "");
    if (!id) return json({ error: "bad_url" }, 400);
    const cat = CATS.includes(p.category) ? p.category : "other";

    const { data: have } = await admin.from("shadow_videos").select("id, status, processing_at, added_by").eq("youtube_id", id).maybeSingle();
    const stale = have?.status === "processing" && Date.now() - new Date(have.processing_at).getTime() > 8 * 60e3;
    if (have && !(p.action === "retry" && (have.status === "failed" || stale) && (isAdmin || have.added_by === uid))) return json({ id: have.id, status: have.status });

    if (!isAdmin) {
      const { count } = await admin.from("shadow_videos").select("id", { count: "exact", head: true })
        .eq("added_by", uid).gte("created_at", new Date(Date.now() - 864e5).toISOString());
      if ((count ?? 0) >= DAILY) return json({ error: "limit" }, 429);
    }

    // YouTube oEmbed: video mavjudmi, saytga qo'yish mumkinmi, nomi va kanali
    const oe = await fetch(`https://www.youtube.com/oembed?format=json&url=${encodeURIComponent(`https://www.youtube.com/watch?v=${id}`)}`)
      .catch(() => null);
    if (!oe || !oe.ok) return json({ error: "not_embeddable" }, 400);
    const meta = await oe.json();

    let row: any;
    if (have) {
      const { data } = await admin.from("shadow_videos").update({ status: "processing", error: null, category: cat, processing_at: new Date().toISOString() }).eq("id", have.id).select("id, youtube_id").single();
      row = data;
    } else {
      const { data, error } = await admin.from("shadow_videos").insert({
        youtube_id: id, title: String(meta.title ?? "").slice(0, 200), channel: String(meta.author_name ?? "").slice(0, 120),
        category: cat, added_by: uid, featured: isAdmin && !!p.featured, status: "processing",
      }).select("id, youtube_id").single();
      if (error) return json({ error: error.message }, 400);
      row = data;
    }
    if (p.wait) { await process(admin, row); }
    // @ts-ignore EdgeRuntime Supabase'da mavjud
    else EdgeRuntime.waitUntil(process(admin, row));
    const { data: out } = await admin.from("shadow_videos").select("id, status, error").eq("id", row.id).single();
    return json(out);
  }

  return json({ error: "unknown_action" }, 400);
});
