// Daily English kursi matnlarini (so'zlar, gaplar, sarlavhalar) Gemini bilan tanlangan tilga tarjima qiladi
// va daily_glossary jadvaliga saqlaydi. Faqat administrator chaqiradi (x-admin = app_secrets.selftest_token).
// Manba: GitHub'dagi supabase/content/daily_src.json — {kalit: {en, uz, kind}}.
import { createClient } from "jsr:@supabase/supabase-js@2";

const KEY = Deno.env.get("GEMINI_API_KEY") ?? "";
const MODELS = ["gemini-3.5-flash", "gemini-2.5-flash", "gemini-flash-latest", "gemini-3.5-flash-lite", "gemini-flash-lite-latest"];
const API = "https://generativelanguage.googleapis.com/v1beta/models";
const SOURCE_PREFIX = "https://raw.githubusercontent.com/xrustamvc/mocklify/";
const json = (d: unknown, status = 200) => new Response(JSON.stringify(d), { status, headers: { "Content-Type": "application/json" } });

type Item = { en: string; uz: string; kind: string };

async function translateChunk(entries: Record<string, Item>, langName: string) {
  const prompt = `You are preparing an English course for learners whose native language is ${langName}.
For every key in the JSON below, write the ${langName} text. Each item has:
- "en": the English word, phrase or sentence the learner studies,
- "uz": the Uzbek meaning, given only so you know the exact sense,
- "kind": "word", "sentence", "title" (a course unit title) or "lesson_title" (a short lesson title; its "en" is in Uzbek, translate its meaning).
Rules:
- "word": a short dictionary meaning in ${langName} (1–4 words) for the sense shown by "uz". For grammar words with no direct equivalent, give a very short note in brackets, e.g. "(article)".
- "sentence": one natural, everyday ${langName} sentence with the same meaning and tone. Keep names (Anna, Tom, Ali, Tashkent) as they are.
- "title" and "lesson_title": short and natural, like a lesson title in an app.
- Write in the normal script of ${langName}.
Return only a JSON object: the same keys, each mapped to a string.

${JSON.stringify(entries)}`;
  const tried: string[] = [];
  for (const m of MODELS) {
    try {
      const r = await fetch(`${API}/${m}:generateContent`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": KEY },
        body: JSON.stringify({ contents: [{ role: "user", parts: [{ text: prompt }] }],
          generationConfig: { temperature: 0.2, responseMimeType: "application/json", maxOutputTokens: 20000 } }),
        signal: AbortSignal.timeout(90000),
      });
      if (!r.ok) { tried.push(`${m}: ${r.status} ${(await r.text()).replace(/\s+/g, " ").slice(0, 90)}`); if (r.status === 401 || r.status === 403) break; continue; }
      const res = await r.json();
      const text = (res?.candidates?.[0]?.content?.parts ?? []).map((p: any) => p.text ?? "").join("");
      return JSON.parse(text) as Record<string, unknown>;
    } catch (e) { tried.push(`${m}: ${String(e).slice(0, 80)}`); }
  }
  throw new Error(tried.join(" | "));
}

// jsonb kalitlar tartibini o'zgartiradi, shuning uchun maydonlar bo'yicha solishtiramiz
const same = (a: any, b: any) => !!a && !!b && a.en === b.en && a.uz === b.uz && a.kind === b.kind;

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ error: "method" }, 405);
  const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data: row } = await admin.from("app_secrets").select("value").eq("key", "selftest_token").maybeSingle();
  if (!row?.value || req.headers.get("x-admin") !== row.value) return json({ error: "unauthorized" }, 401);

  const p = await req.json().catch(() => ({}));
  const { lang, name, source_url, max_chunks = 4, chunk = 110 } = p;
  if (!/^[a-z]{2,3}(-[A-Za-z]{2,4})?$/.test(lang ?? "") || !name || lang === "en") return json({ error: "bad lang" }, 400);
  if (typeof source_url !== "string" || !source_url.startsWith(SOURCE_PREFIX)) return json({ error: "bad source" }, 400);

  const src: Record<string, Item> = await (await fetch(source_url, { signal: AbortSignal.timeout(20000) })).json();
  const { data: cur } = await admin.from("daily_glossary").select("dict, source").eq("lang", lang).maybeSingle();
  const dict: Record<string, string> = cur?.dict ?? {};
  const prev: Record<string, unknown> = cur?.source ?? {};

  const todo = Object.keys(src).filter((k) => !(k in dict) || !same(prev[k], src[k]));
  const chunks: Record<string, Item>[] = [];
  for (let i = 0; i < todo.length && chunks.length < max_chunks; i += chunk) {
    chunks.push(Object.fromEntries(todo.slice(i, i + chunk).map((k) => [k, src[k]])));
  }

  const errors: string[] = [];
  let done = 0;
  const results = await Promise.allSettled(chunks.map((c) => translateChunk(c, name)));
  results.forEach((r, i) => {
    if (r.status !== "fulfilled") { errors.push(String(r.reason).slice(0, 500)); return; }
    for (const k of Object.keys(chunks[i])) {
      const v = r.value[k];
      if (typeof v === "string" && v.trim() && v.length < 400) { dict[k] = v.trim(); prev[k] = src[k]; done++; }
    }
  });
  for (const k of Object.keys(dict)) if (!(k in src)) { delete dict[k]; delete prev[k]; }

  const { error } = await admin.from("daily_glossary").upsert({ lang, name, dict, source: prev, updated_at: new Date().toISOString() });
  if (error) errors.push(error.message);
  const remaining = Object.keys(src).filter((k) => !(k in dict) || !same(prev[k], src[k])).length;
  return json({ lang, translated: done, remaining, total: Object.keys(src).length, errors });
});
