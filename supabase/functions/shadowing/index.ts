// Mocklify Shadowing: YouTube videoni kutubxonaga qo'shadi va Gemini orqali vaqt belgili transkript yasaydi.
// Video yuklab olinmaydi: Gemini ochiq YouTube havolasini o'zi o'qiydi; saytda video YouTube pleyeri orqali o'ynaydi.
import { createClient } from "jsr:@supabase/supabase-js@2";

const KEY = Deno.env.get("GEMINI_API_KEY") ?? "";
const MODELS = (Deno.env.get("GEMINI_SHADOW_MODEL") ?? "gemini-3.5-flash,gemini-3.5-flash-lite,gemini-3.8-flash,gemini-flash-latest,gemini-flash-lite-latest").split(",");
const API = "https://generativelanguage.googleapis.com/v1beta/models";
const CATS = ["music", "ted", "bbc", "ielts", "interviews", "podcasts", "cartoons", "movies", "news", "other"];
const MAX_SECONDS = 20 * 60;
const DAILY = 15;
const YT_KEY = Deno.env.get("YOUTUBE_API_KEY") ?? "";
const YT = "https://www.googleapis.com/youtube/v3";
const SD_KEY = Deno.env.get("SUPADATA_API_KEY") ?? "";
const SD = "https://api.supadata.ai/v1";

// Bo'limlar YouTube'dan to'ladi: har biri uchun qidiruv so'rovi
const FEEDS: Record<string, { q: string; dur?: string }> = {
  foryou: { q: "learn english listening practice", dur: "medium" },
  music: { q: "official lyric video" },
  ted: { q: "TED talk", dur: "medium" },
  bbc: { q: "BBC Learning English" },
  ielts: { q: "IELTS speaking test band" },
  interviews: { q: "interview english subtitles", dur: "medium" },
  podcasts: { q: "english podcast conversation", dur: "medium" },
  cartoons: { q: "cartoon full episode english kids", dur: "medium" },
  movies: { q: "movie scene clip english" , dur: "short" },
  news: { q: "BBC News english explained", dur: "medium" },
};

// ISO 8601 davomiylik -> soniya (PT1H2M3S)
function isoSec(d: string) {
  const m = /P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/.exec(d ?? "");
  if (!m) return 0;
  return (+(m[1] ?? 0)) * 86400 + (+(m[2] ?? 0)) * 3600 + (+(m[3] ?? 0)) * 60 + (+(m[4] ?? 0));
}
const unescape = (s: string) => (s ?? "").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">");

async function yt(path: string, params: Record<string, string>) {
  const u = new URL(`${YT}/${path}`);
  for (const [k, v] of Object.entries(params)) if (v) u.searchParams.set(k, v);
  u.searchParams.set("key", YT_KEY);
  const r = await fetch(u, { signal: AbortSignal.timeout(15000) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`youtube ${r.status}: ${j?.error?.errors?.[0]?.reason ?? j?.error?.message ?? ""}`);
  return j;
}

// Qidiruv natijasini videolar ro'yxatiga aylantiramiz: davomiylik, ko'rishlar, faqat saytga qo'yiladigan va 20 daqiqagacha
async function searchVideos(q: string, page: string, dur?: string) {
  const s = await yt("search", {
    part: "snippet", type: "video", q, maxResults: "24", pageToken: page, videoEmbeddable: "true", videoSyndicated: "true",
    relevanceLanguage: "en", safeSearch: "strict", videoDuration: dur ?? "",
  });
  const ids = (s.items ?? []).map((x: any) => x.id?.videoId).filter(Boolean);
  if (!ids.length) return { items: [], next: null };
  const v = await yt("videos", { part: "snippet,contentDetails,statistics,status", id: ids.join(",") });
  const items = (v.items ?? [])
    .filter((x: any) => x.status?.embeddable !== false && x.snippet?.liveBroadcastContent === "none")
    .map((x: any) => ({
      youtube_id: x.id, title: unescape(x.snippet.title), channel: unescape(x.snippet.channelTitle),
      duration: isoSec(x.contentDetails?.duration), views: Number(x.statistics?.viewCount ?? 0),
      published: x.snippet.publishedAt, captions: x.contentDetails?.caption === "true",
    }))
    .filter((x: any) => x.duration > 20 && x.duration <= MAX_SECONDS);
  return { items, next: s.nextPageToken ?? null };
}

async function cached(admin: any, key: string, make: () => Promise<any>) {
  const { data } = await admin.from("yt_cache").select("data, created_at").eq("key", key).maybeSingle();
  if (data && Date.now() - new Date(data.created_at).getTime() < 864e5) return data.data;
  const fresh = await make();
  await admin.from("yt_cache").upsert({ key, data: fresh, created_at: new Date().toISOString() });
  return fresh;
}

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

// Uzun videolarda Gemini vaqtlari siljiydi, shuning uchun videoni bir-birini qoplaydigan qisqa bo'laklarda o'qitamiz
const WIN = 150;        // har bo'lak shuncha soniyadan boshlanadi
const OVER = 20;        // keyingi bo'lak bilan qoplanish (gap uzilib qolmasligi uchun)
const MAX_WIN = Math.ceil(MAX_SECONDS / WIN);

const prompt = (first: boolean) => `This is a ${WIN + OVER}-second clip of a YouTube video, made for English learners to practise shadowing.
Transcribe ONLY the spoken English (or sung words if it is a song) exactly as said, split into short natural sentences or phrases
of 3 to 18 words that a learner can repeat in one breath. For each piece give its start and end time in seconds (one decimal),
measured from the START OF THIS CLIP (the clip begins at 0.0), as precisely as you can from the audio.
Include every piece that STARTS before second ${WIN} of the clip, even if it ends later. Leave out pieces that start at or after second ${WIN}.
${first ? "" : "If the clip begins in the middle of a sentence, leave out those first words: they belong to the previous clip."}
Pieces must be in order and must not overlap. Skip music-only parts, sound effects and on-screen text that is not spoken.
Also give clip_seconds: the real length of this clip in seconds (shorter than ${WIN + OVER} if the video ends inside it),
and the CEFR level of the speech (A2, B1, B2, C1 or C2).`;

const SCHEMA = {
  type: "OBJECT",
  properties: {
    clip_seconds: { type: "NUMBER" },
    level: { type: "STRING", enum: ["A2", "B1", "B2", "C1", "C2"] },
    segments: {
      type: "ARRAY",
      items: { type: "OBJECT", properties: { start: { type: "NUMBER" }, end: { type: "NUMBER" }, text: { type: "STRING" } }, required: ["start", "end", "text"] },
    },
  },
  required: ["clip_seconds", "segments"],
};

class GeminiError extends Error { constructor(msg: string, public beyondEnd = false) { super(msg); } }

async function gemini(id: string, start: number) {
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
          contents: [{ parts: [
            { file_data: { file_uri: `https://www.youtube.com/watch?v=${id}` },
              video_metadata: { start_offset: `${start}s`, end_offset: `${start + WIN + OVER}s` } },
            { text: prompt(start === 0) },
          ] }],
          generationConfig: { responseMimeType: "application/json", responseSchema: SCHEMA, temperature: 0.1, maxOutputTokens: 12000,
            mediaResolution: "MEDIA_RESOLUTION_LOW" },
        }),
        signal: AbortSignal.timeout(100000),
      });
    } catch (e) { errs.push(`${m}: ${String(e).slice(0, 80)}`); continue; }
    if (!r.ok) {
      const body = await r.text();
      const why = (body.match(/"(?:quotaId|message)":\s*"([^"]{0,120})/g) ?? []).slice(0, 3).join(" ");
      // Bo'lak video oxiridan keyin boshlansa, Gemini 400 qaytaradi: bu xato emas, video tugagan
      if (r.status === 400 && start > 0 && /offset|duration|exceed|range|invalid/i.test(body)) throw new GeminiError("beyond_end", true);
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
  throw new GeminiError(errs.join(" || ") || "no model");
}

// Bo'laklarni uchtadan parallel o'qitamiz; video tugagan bo'lakdan keyingilarini tashlab yuboramiz
async function transcribe(id: string) {
  const all: any[] = [];
  const levels: string[] = [];
  let duration = 0;
  for (let k = 0; k < MAX_WIN; k += 3) {
    const starts = [k, k + 1, k + 2].filter((i) => i < MAX_WIN).map((i) => i * WIN);
    const res = await Promise.allSettled(starts.map((s) => gemini(id, s)));
    let ended = false;
    for (let j = 0; j < res.length && !ended; j++) {
      const r = res[j], start = starts[j];
      if (r.status === "rejected") {
        if ((r.reason as GeminiError)?.beyondEnd) { ended = true; break; }
        throw r.reason;
      }
      const v = r.value, clip = Number(v.clip_seconds) || 0;
      if (v.level) levels.push(v.level);
      for (const x of v.segments ?? []) {
        const s0 = Number(x.start), e0 = Number(x.end);
        if (!isFinite(s0) || s0 >= WIN + 2) continue; // keyingi bo'lakka tegishli
        all.push({ start: start + s0, end: start + (isFinite(e0) ? e0 : s0 + 2), text: x.text });
      }
      duration = start + Math.min(clip || WIN + OVER, WIN + OVER);
      if (clip > 0 && clip < WIN + OVER - 6) ended = true;           // video shu bo'lak ichida tugadi
      else if (!(v.segments ?? []).length && start > 0) ended = true; // nutq tugadi
    }
    if (ended) break;
  }
  const level = levels.sort((a, b) => levels.filter((x) => x === b).length - levels.filter((x) => x === a).length)[0] ?? null;
  return { segments: all, duration, level };
}

// ───── Supadata: YouTube'ning o'z subtitrlari (vaqtlari aniq) ─────
const decode = (s: string) => (s ?? "").replace(/&#(\d+);/g, (_, n) => String.fromCharCode(+n)).replace(/&amp;/g, "&")
  .replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">");

async function supadata(id: string, mode: "native" | "generate") {
  const h = { "x-api-key": SD_KEY };
  const url = `${SD}/transcript?url=${encodeURIComponent(`https://www.youtube.com/watch?v=${id}`)}&lang=en&mode=${mode}`;
  let r = await fetch(url, { headers: h, signal: AbortSignal.timeout(60000) });
  let j: any = await r.json().catch(() => ({}));
  if (r.status === 202 && j.jobId) {
    // Uzun videolar uchun navbatdagi ish: natija tayyor bo'lguncha kutamiz
    const until = Date.now() + 110000;
    while (Date.now() < until) {
      await new Promise((x) => setTimeout(x, 1500));
      r = await fetch(`${SD}/transcript/${j.jobId}`, { headers: h, signal: AbortSignal.timeout(20000) });
      const k: any = await r.json().catch(() => ({}));
      if (k.status === "failed") throw new Error(`supadata job: ${k.error?.message ?? k.error ?? "failed"}`);
      if (k.status === "completed" || Array.isArray(k.content) || Array.isArray(k.result?.content)) { j = k.result ?? k; break; }
    }
    if (!Array.isArray(j.content)) throw new Error("supadata: timeout");
  } else if (r.status === 206 || (r.ok && !Array.isArray(j.content))) {
    return null;                                    // bu videoda subtitr yo'q
  } else if (!r.ok) {
    throw new Error(`supadata ${r.status}: ${j.error ?? j.message ?? ""}`.slice(0, 200));
  }
  if (j.lang && !String(j.lang).toLowerCase().startsWith("en")) return null; // inglizcha subtitr emas
  return j.content as { text: string; offset: number; duration: number }[];
}

const JOIN = new Set(["and", "or", "but", "so", "to", "the", "a", "an", "of", "in", "on", "at", "for", "with", "your", "my", "our", "their", "his", "her",
  "is", "are", "was", "were", "that", "which", "who", "if", "because", "as", "from", "by", "be", "i", "you", "we", "they", "it's", "i'm", "you're", "we're"]);
// Mayda subtitr bo'laklarini so'zlarga, so'zlarni esa takrorlashga qulay gaplarga yig'amiz
function captionsToSegments(items: { text: string; offset: number; duration: number }[]) {
  const words: { w: string; a: number; b: number }[] = [];
  for (const it of items) {
    const txt = decode(String(it.text ?? "")).replace(/\[[^\]]*\]|\([^)]*\)|>>/g, " ").replace(/\s+/g, " ").trim();
    if (!txt) continue;
    const toks = txt.split(" "), a0 = Number(it.offset) / 1000, d = Math.max(0.2, Number(it.duration) / 1000) / toks.length;
    toks.forEach((w, i) => words.push({ w, a: a0 + i * d, b: a0 + (i + 1) * d }));
  }
  const punct = words.filter((x) => /[.?!]["')\]]?$/.test(x.w)).length > words.length / 40; // subtitrda tinish belgilari bormi
  const segs: { start: number; end: number; text: string }[] = [];
  let cur: typeof words = [];
  const flush = () => {
    if (!cur.length) return;
    let t = cur.map((x) => x.w).join(" ");
    if (!punct) t = t.charAt(0).toUpperCase() + t.slice(1);
    segs.push({ start: cur[0].a, end: cur[cur.length - 1].b, text: t });
    cur = [];
  };
  for (let i = 0; i < words.length; i++) {
    const x = words[i], nx = words[i + 1];
    cur.push(x);
    const gap = nx ? nx.a - x.b : 99, n = cur.length;
    const sentenceEnd = /[.?!]["')\]]?$/.test(x.w);
    const softEnd = /[,;:]$/.test(x.w);
    const dangling = JOIN.has(x.w.toLowerCase().replace(/[^a-z']/g, "")); // "and", "the" kabi so'zda gapni uzmaymiz
    if ((sentenceEnd && n >= 3) || n >= 22 || (gap > 1.2 && n >= 3)
      || (!dangling && ((softEnd && n >= 12) || (!punct && gap > 0.5 && n >= 9) || (!punct && n >= 15 && gap > 0.25)))) flush();
  }
  flush();
  return segs;
}

// Nutq darajasini taxminiy baholaymiz: so'z uzunligi va tezlik
function guessLevel(segs: { s: number; e: number; t: string }[]) {
  const words = segs.flatMap((x) => x.t.split(/\s+/));
  const long = words.filter((w) => w.replace(/[^a-z]/gi, "").length >= 7).length / Math.max(1, words.length);
  const mins = Math.max(0.5, (segs[segs.length - 1].e - segs[0].s) / 60), wpm = words.length / mins;
  const score = long * 100 + (wpm - 120) / 8;
  return score < 12 ? "A2" : score < 17 ? "B1" : score < 22 ? "B2" : score < 27 ? "C1" : "C2";
}

// Gemini bergan bo'laklarni tozalaymiz: tartib, kesishmaslik, juda qisqa/bo'sh bo'laklar
function clean(segs: any[]) {
  const out: { s: number; e: number; t: string }[] = [];
  for (const x of (segs ?? [])) {
    const t = String(x.text ?? "").replace(/\s+/g, " ").trim();
    let s = Number(x.start), e = Number(x.end);
    if (!t || !isFinite(s) || !isFinite(e)) continue;
    const prev = out[out.length - 1];
    if (prev && prev.t.toLowerCase() === t.toLowerCase() && s - prev.s < 25) continue; // bo'laklar chegarasida takrorlangan gap
    if (prev && s < prev.e) s = prev.e;
    if (e <= s) e = s + Math.max(1.2, t.split(" ").length * 0.38);
    out.push({ s: Math.round(s * 10) / 10, e: Math.round(e * 10) / 10, t });
  }
  return out;
}

async function process(admin: any, row: { id: string; youtube_id: string }) {
  const errs: string[] = [];
  const save = async (segs: any[], level: string | null, duration: number, source: string) => {
    if (duration > MAX_SECONDS) throw new Error("too_long");
    await admin.from("shadow_videos").update({ segments: segs, level: level ?? guessLevel(segs), duration, source, status: "ready", error: null }).eq("id", row.id);
  };
  try {
    // 1) YouTube subtitri (Supadata) — eng aniq va arzon
    if (SD_KEY) {
      try {
        const cap = await supadata(row.youtube_id, "native");
        const segs = cap ? clean(captionsToSegments(cap)) : [];
        if (segs.length >= 3) return await save(segs, null, Math.round(segs[segs.length - 1].e), "youtube");
        errs.push("supadata: no captions");
      } catch (e) { if (String(e).includes("too_long")) throw e; errs.push(String(e).slice(0, 200)); }
    } else errs.push("supadata: no key");
    // 2) Gemini videoni o'zi eshitib yozadi
    try {
      const r = await transcribe(row.youtube_id);
      const segs = clean(r.segments);
      if (segs.length >= 3) return await save(segs, r.level, Math.round(segs[segs.length - 1].e), "gemini");
      errs.push("gemini: no_speech");
    } catch (e) { if (String(e).includes("too_long")) throw e; errs.push(String(e).slice(0, 300)); }
    // 3) Supadata AI orqali yozish (qimmatroq, oxirgi chora)
    if (SD_KEY) {
      try {
        const gen = await supadata(row.youtube_id, "generate");
        const segs = gen ? clean(captionsToSegments(gen)) : [];
        if (segs.length >= 3) return await save(segs, null, Math.round(segs[segs.length - 1].e), "supadata-ai");
        errs.push("supadata-ai: no speech");
      } catch (e) { if (String(e).includes("too_long")) throw e; errs.push(String(e).slice(0, 200)); }
    }
    throw new Error(errs.join(" || ") || "no_speech");
  } catch (e) {
    await admin.from("shadow_videos").update({ status: "failed", error: String(e).slice(0, 1500) }).eq("id", row.id);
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

  // Lenta va qidiruv: YouTube'dan, 24 soatlik kesh bilan
  if (p.action === "feed" || p.action === "search") {
    if (!YT_KEY) return json({ error: "no_youtube_key" }, 500);
    const page = String(p.page ?? "").slice(0, 60);
    try {
      if (p.action === "feed") {
        const f = FEEDS[p.cat] ?? FEEDS.foryou;
        return json(await cached(admin, `feed:${p.cat}:${page}`, () => searchVideos(f.q, page, f.dur)));
      }
      const q = String(p.q ?? "").trim().replace(/\s+/g, " ").slice(0, 100);
      if (q.length < 2) return json({ items: [], next: null });
      return json(await cached(admin, `q:${q.toLowerCase()}:${page}`, () => searchVideos(q, page)));
    } catch (e) {
      const m = String(e);
      return json({ error: /quota/i.test(m) ? "quota" : "youtube", detail: m.slice(0, 200) }, 502);
    }
  }

  // Videoni ochish: bazada bo'lmasa yaratib, gaplarni tayyorlashni boshlaymiz
  if (p.action === "open") {
    const id = youtubeId(p.url ?? p.youtube_id ?? "");
    if (!id) return json({ error: "bad_url" }, 400);
    p = { ...p, action: "add", url: id, category: CATS.includes(p.category) ? p.category : "other", open: true };
  }

  if (p.action === "add" || p.action === "retry") {
    const id = youtubeId(p.url ?? "");
    if (!id) return json({ error: "bad_url" }, 400);
    const cat = CATS.includes(p.category) ? p.category : "other";

    const { data: have } = await admin.from("shadow_videos").select("id, status, processing_at, added_by").eq("youtube_id", id).maybeSingle();
    const stale = have?.status === "processing" && Date.now() - new Date(have.processing_at).getTime() > 8 * 60e3;
    if (have && !((p.action === "retry" || p.open) && (have.status === "failed" || stale) && (isAdmin || have.added_by === uid || p.open)))
      return json({ id: have.id, status: have.status });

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
    const { data: out } = await admin.from("shadow_videos").select("id, status, error, youtube_id, source").eq("id", row.id).single();
    return json(out);
  }

  return json({ error: "unknown_action" }, 400);
});
