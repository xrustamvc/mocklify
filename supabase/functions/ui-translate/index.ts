// Interfeys matnlarini Gemini bilan boshqa tilga tarjima qilib, ui_translations jadvaliga saqlaydi.
// Faqat administrator chaqiradi: x-admin sarlavhasi app_secrets.selftest_token bilan bir xil bo'lishi kerak.
// Ingliz manbasi GitHub'dagi supabase/content/ui_en.json faylidan olinadi.
import { createClient } from "jsr:@supabase/supabase-js@2";

const KEY = Deno.env.get("GEMINI_API_KEY") ?? "";
const MODELS = ["gemini-3.5-flash", "gemini-2.5-flash", "gemini-flash-latest", "gemini-3.5-flash-lite", "gemini-flash-lite-latest"];
const API = "https://generativelanguage.googleapis.com/v1beta/models";
const SOURCE_PREFIX = "https://raw.githubusercontent.com/xrustamvc/mocklify/";
const json = (d: unknown, status = 200) => new Response(JSON.stringify(d), { status, headers: { "Content-Type": "application/json" } });

const KEEP = "Mocklify, IELTS, CEFR, SAT, DTM, Buddy, AI Talk, Daily English, Section Practice, Full Mock, Shadowing, Speaking Online, Google, XP, Listening, Reading, Writing, Speaking, Task 1, Task 2, Part 1, Part 2, Part 3";

async function translateChunk(entries: Record<string, any>, langName: string) {
  const prompt = `You translate the user interface of Mocklify, an app for learning English and preparing for the IELTS exam.
Translate every value of this JSON object from English into ${langName}.
Rules:
- Return a JSON object with exactly the same keys.
- Keep placeholders in curly braces such as {name} or {n} exactly as they are.
- Do not translate these product and exam names: ${KEEP}.
- Use short, natural, friendly wording that a native speaker would expect in a mobile app. Use the polite form of "you" where the language has one.
- Keep punctuation, emoji, and quotes like “ ” where they appear.

${JSON.stringify(entries)}`;
  const tried: string[] = [];
  for (const m of MODELS) {
    try {
      const r = await fetch(`${API}/${m}:generateContent`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": KEY },
        body: JSON.stringify({ contents: [{ role: "user", parts: [{ text: prompt }] }],
          generationConfig: { temperature: 0.2, responseMimeType: "application/json", maxOutputTokens: 16000 } }),
        signal: AbortSignal.timeout(70000),
      });
      if (!r.ok) { tried.push(`${m}: ${r.status} ${(await r.text()).replace(/\s+/g, " ").slice(0, 90)}`); if (r.status === 401 || r.status === 403) break; continue; }
      const res = await r.json();
      const text = (res?.candidates?.[0]?.content?.parts ?? []).map((p: any) => p.text ?? "").join("");
      return JSON.parse(text) as Record<string, any>;
    } catch (e) { tried.push(`${m}: ${String(e).slice(0, 80)}`); }
  }
  throw new Error(tried.join(" | "));
}

const holes = (s: string) => (s.match(/\{[a-z_]+\}/gi) ?? []).sort().join(",");
const same = (a: unknown, b: unknown) => JSON.stringify(a) === JSON.stringify(b);
// Tarjima to'g'ri shaklda ekanini tekshiradi: matn — o'sha {o'rinlar} bilan, ro'yxat — o'sha uzunlikda
const valid = (v: unknown, src: unknown) =>
  typeof src === "string" ? typeof v === "string" && v.trim() !== "" && holes(v) === holes(src)
  : Array.isArray(src) && Array.isArray(v) && v.length === src.length && v.every((x) => typeof x === "string");

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ error: "method" }, 405);
  const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data: row } = await admin.from("app_secrets").select("value").eq("key", "selftest_token").maybeSingle();
  if (!row?.value || req.headers.get("x-admin") !== row.value) return json({ error: "unauthorized" }, 401);

  const p = await req.json().catch(() => ({}));
  const { lang, name, source_url, max_chunks = 6, chunk = 90 } = p;
  if (!/^[a-z]{2,3}(-[A-Za-z]{2,4})?$/.test(lang ?? "") || !name) return json({ error: "bad lang" }, 400);
  if (typeof source_url !== "string" || !source_url.startsWith(SOURCE_PREFIX)) return json({ error: "bad source" }, 400);

  const src: Record<string, any> = await (await fetch(source_url, { signal: AbortSignal.timeout(15000) })).json();
  const { data: cur } = await admin.from("ui_translations").select("dict, source").eq("lang", lang).maybeSingle();
  const dict: Record<string, any> = cur?.dict ?? {};
  const prev: Record<string, any> = cur?.source ?? {};

  // Faqat yangi yoki o'zgargan inglizcha matnlar tarjima qilinadi
  const todo = Object.keys(src).filter((k) => !(k in dict) || !same(prev[k], src[k]));
  const chunks: Record<string, any>[] = [];
  for (let i = 0; i < todo.length && chunks.length < max_chunks; i += chunk) {
    chunks.push(Object.fromEntries(todo.slice(i, i + chunk).map((k) => [k, src[k]])));
  }

  const errors: string[] = [];
  let done = 0;
  const results = await Promise.allSettled(chunks.map((c) => translateChunk(c, name)));
  results.forEach((r, i) => {
    if (r.status !== "fulfilled") { errors.push(String(r.reason).slice(0, 700)); return; }
    for (const k of Object.keys(chunks[i])) {
      const v = r.value[k];
      if (valid(v, src[k])) { dict[k] = v; prev[k] = src[k]; done++; }
    }
  });
  // Manbada endi yo'q kalitlarni olib tashlaymiz
  for (const k of Object.keys(dict)) if (!(k in src)) { delete dict[k]; delete prev[k]; }

  const { error } = await admin.from("ui_translations").upsert({ lang, name, dict, source: prev, updated_at: new Date().toISOString() });
  if (error) errors.push(error.message);
  const remaining = Object.keys(src).filter((k) => !(k in dict) || !same(prev[k], src[k])).length;
  return json({ lang, translated: done, remaining, total: Object.keys(src).length, errors });
});
