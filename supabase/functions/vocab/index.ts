// Vocabulary: so'zlar tarjimasi (keshga yoziladi) va erkin tarjimon.
// Tarjimon: tr_cache -> Google Cloud Translation (GOOGLE_TRANSLATE_API_KEY) + lug'at (vocab_words, dictionaryapi.dev); kalit bo'lmasa Gemini.
//  action "gloss":     { ids: number[], lang, lang_name }  → vocab_tr ga yo'q tarjimalarni yozadi, { [id]: {tr, ex_tr} } qaytaradi
//  action "translate": { text, from, from_name, to, to_name } → { translation, detected, kind, pos, ipa, alternatives, definition, examples }
import { createClient } from "jsr:@supabase/supabase-js@2";

const KEY = Deno.env.get("GEMINI_API_KEY") ?? "";
const GKEY = Deno.env.get("GOOGLE_TRANSLATE_API_KEY") ?? "";
const MODELS = ["gemini-3.5-flash", "gemini-2.5-flash", "gemini-flash-latest", "gemini-3.5-flash-lite", "gemini-flash-lite-latest"];
const API = "https://generativelanguage.googleapis.com/v1beta/models";
const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (d: unknown, status = 200) => new Response(JSON.stringify(d), { status, headers: { ...CORS, "Content-Type": "application/json" } });
const LANG_RE = /^[a-z]{2,3}(-[A-Za-z]{2,4})?$/;
const NAME_RE = /^[\p{L} ()'-]{2,40}$/u;

async function gemini(prompt: string, maxTokens = 4000) {
  const tried: string[] = [];
  for (const m of MODELS) {
    try {
      const r = await fetch(`${API}/${m}:generateContent`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": KEY },
        body: JSON.stringify({ contents: [{ role: "user", parts: [{ text: prompt }] }],
          generationConfig: { temperature: 0.2, responseMimeType: "application/json", maxOutputTokens: maxTokens } }),
        signal: AbortSignal.timeout(45000),
      });
      if (!r.ok) { tried.push(`${m}: ${r.status}`); if (r.status === 401 || r.status === 403) break; continue; }
      const res = await r.json();
      const text = (res?.candidates?.[0]?.content?.parts ?? []).map((p: any) => p.text ?? "").join("");
      return JSON.parse(text);
    } catch (e) { tried.push(`${m}: ${String(e).slice(0, 60)}`); }
  }
  throw new Error(tried.join(" | "));
}

async function gloss(admin: any, ids: number[], lang: string, langName: string) {
  const { data: have } = await admin.from("vocab_tr").select("word_id, tr, ex_tr").eq("lang", lang).in("word_id", ids);
  const out: Record<string, { tr: string; ex_tr: string | null }> = {};
  for (const h of have ?? []) out[h.word_id] = { tr: h.tr, ex_tr: h.ex_tr };
  const missing = ids.filter((id) => !out[id]);
  if (!missing.length) return out;
  const { data: words } = await admin.from("vocab_words").select("id, word, pos, def, example").in("id", missing);
  const items: Record<string, unknown> = {};
  for (const w of words ?? []) items[w.id] = { word: w.word, pos: w.pos, meaning: w.def, example: w.example };
  const res = await gemini(`You write a bilingual vocabulary list for learners of English whose native language is ${langName}.
For every key below you get an English word, its part of speech, its meaning in simple English and an example sentence.
Return for every key an object {"tr": ..., "ex": ...}:
- "tr": the ${langName} translation of the word in exactly this meaning: 1–4 words, the way a good dictionary gives it (several close synonyms may be separated by ", "). Keep the part of speech (a verb as a verb, an adjective as an adjective).
- "ex": a natural ${langName} translation of the example sentence.
Write in the normal script of ${langName}. Return only one JSON object with the same keys.

${JSON.stringify(items)}`, 8000);
  const rows = [];
  for (const id of missing) {
    const v = res?.[id];
    const tr = typeof v?.tr === "string" ? v.tr.trim().slice(0, 120) : "";
    if (!tr) continue;
    const ex = typeof v?.ex === "string" ? v.ex.trim().slice(0, 400) : null;
    rows.push({ word_id: id, lang, tr, ex_tr: ex });
    out[id] = { tr, ex_tr: ex };
  }
  if (rows.length) await admin.from("vocab_tr").upsert(rows);
  return out;
}

async function translateAI(p: any) {
  const text = String(p.text ?? "").trim().slice(0, 1000);
  if (!text) throw new Error("empty");
  const fromName = p.from === "auto" ? null : p.from_name;
  const res = await gemini(`You are a careful translator and dictionary for language learners.
Translate the text below ${fromName ? `from ${fromName} ` : "(detect its language) "}into ${p.to_name}.
Text: ${JSON.stringify(text)}

Return only a JSON object:
{
  "detected": the language of the text, as an ISO 639-1 code (e.g. "en", "uz", "ru"),
  "kind": "word" if the text is a single word or a short fixed phrase (up to 4 words), otherwise "text",
  "translation": the best natural translation into ${p.to_name}. Keep line breaks. For "word", give the most common meaning,
  "alternatives": for "word" only: up to 4 other common translations or meanings in ${p.to_name}, else [],
  "pos": for "word" only: the part of speech in English (noun, verb, adjective, ...), else "",
  "ipa": for "word" only, when the word is English: its British IPA transcription like "/ˈkʌmftəbl/", else "",
  "definition": for "word" only, when the word is English: a short simple English definition, else "",
  "examples": for "word" only: 2 short example sentences that use the word, each {"src": sentence in the language of the text, "dst": its ${p.to_name} translation}, else []
}
Use the normal script of each language. Do not add comments.`, 3000);
  return {
    detected: String(res.detected ?? "").slice(0, 10),
    kind: res.kind === "word" ? "word" : "text",
    translation: String(res.translation ?? "").slice(0, 4000),
    alternatives: Array.isArray(res.alternatives) ? res.alternatives.map(String).slice(0, 4) : [],
    pos: String(res.pos ?? "").slice(0, 30),
    ipa: String(res.ipa ?? "").slice(0, 60),
    definition: String(res.definition ?? "").slice(0, 300),
    examples: Array.isArray(res.examples)
      ? res.examples.slice(0, 3).map((e: any) => ({ src: String(e?.src ?? "").slice(0, 300), dst: String(e?.dst ?? "").slice(0, 300) })) : [],
  };
}

// ---- Google Cloud Translation (Basic v2) ----
async function gtranslate(q: string[], to: string, from?: string) {
  const body: Record<string, unknown> = { q, target: to, format: "text" };
  if (from) body.source = from;
  const r = await fetch(`https://translation.googleapis.com/language/translate/v2?key=${encodeURIComponent(GKEY)}`, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body), signal: AbortSignal.timeout(10000),
  });
  if (!r.ok) throw new Error(`google ${r.status}: ${(await r.text()).slice(0, 200)}`);
  const d = await r.json();
  return (d?.data?.translations ?? []) as { translatedText: string; detectedSourceLanguage?: string }[];
}

// Inglizcha so'z: o'z lug'atimiz + dictionaryapi.dev (talaffuz, izoh, misollar)
async function dictEn(admin: any, word: string, to: string) {
  const w = word.toLowerCase();
  const [own, ext] = await Promise.all([
    admin.from("vocab_words").select("id, pos, def, example").ilike("word", w).limit(1).maybeSingle().then((r: any) => r.data).catch(() => null),
    fetch(`https://api.dictionaryapi.dev/api/v2/entries/en/${encodeURIComponent(w)}`, { signal: AbortSignal.timeout(4000) })
      .then((r) => (r.ok ? r.json() : null)).catch(() => null),
  ]);
  let alts: string[] = [];
  if (own?.id) {
    const { data: t } = await admin.from("vocab_tr").select("tr").eq("word_id", own.id).eq("lang", to).maybeSingle();
    if (t?.tr) alts = String(t.tr).split(/,\s*/).filter(Boolean);
  }
  const e = Array.isArray(ext) ? ext[0] : null;
  const ipa = e?.phonetic || e?.phonetics?.find((p: any) => p?.text)?.text || "";
  const meanings = e?.meanings ?? [];
  const firstDef = meanings.flatMap((m: any) => m.definitions ?? []).find((d: any) => d?.definition)?.definition || "";
  const examples: string[] = [];
  if (own?.example) examples.push(own.example);
  for (const m of meanings) for (const d of m.definitions ?? []) if (d?.example && examples.length < 2 && !examples.includes(d.example)) examples.push(d.example);
  return { pos: own?.pos || meanings[0]?.partOfSpeech || "", ipa: ipa ? (ipa.startsWith("/") ? ipa : `/${ipa}/`) : "", definition: own?.def || firstDef, examples: examples.slice(0, 2), alts };
}

async function translateGoogle(admin: any, p: any) {
  const text = String(p.text ?? "").trim().slice(0, 1000);
  const from = p.from === "auto" ? undefined : String(p.from).split("-")[0];
  const to = String(p.to).split("-")[0];
  const isWord = text.split(/\s+/).length <= 3 && !/[.!?;:\n]/.test(text) && text.length <= 40;
  const enWord = isWord && (from === "en" || (!from && /^[a-zA-Z' -]+$/.test(text)));
  const dict = enWord && to !== "en" ? await dictEn(admin, text, to) : null;
  const q = [text, ...(dict?.examples ?? [])];
  const tr = await gtranslate(q, to, from);
  const main = tr[0]?.translatedText ?? "";
  const detected = (from || tr[0]?.detectedSourceLanguage || "").slice(0, 10);
  const alternatives = (dict?.alts ?? []).filter((a) => a.toLowerCase() !== main.toLowerCase()).slice(0, 4);
  return {
    detected, kind: isWord ? "word" : "text", translation: main.slice(0, 4000), alternatives,
    pos: (dict?.pos ?? "").slice(0, 30), ipa: (dict?.ipa ?? "").slice(0, 60), definition: (dict?.definition ?? "").slice(0, 300),
    examples: (dict?.examples ?? []).map((src, i) => ({ src: src.slice(0, 300), dst: (tr[i + 1]?.translatedText ?? "").slice(0, 300) })),
    provider: "google",
  };
}

async function hashKey(s: string) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ error: "method" }, 405);
  if (!KEY && !GKEY) return json({ error: "ai_not_configured" }, 503);
  const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const p = await req.json().catch(() => ({}));
  // Administrator: tarjimalarni oldindan to'ldirish (x-admin = app_secrets.selftest_token)
  const xa = req.headers.get("x-admin");
  if (xa && p.action === "gloss") {
    const { data: row } = await admin.from("app_secrets").select("value").eq("key", "selftest_token").maybeSingle();
    if (!row?.value || xa !== row.value) return json({ error: "unauthorized" }, 401);
    const ids = (Array.isArray(p.ids) ? p.ids : []).map(Number).filter((n: number) => Number.isInteger(n) && n > 0).slice(0, 60);
    if (!ids.length || !LANG_RE.test(p.lang ?? "") || !NAME_RE.test(p.lang_name ?? "")) return json({ error: "bad_request" }, 400);
    try { return json({ n: Object.keys(await gloss(admin, ids, p.lang, p.lang_name)).length }); }
    catch (e) { return json({ error: String(e).slice(0, 300) }, 502); }
  }
  const token = (req.headers.get("Authorization") ?? "").replace("Bearer ", "");
  const { data: { user } } = await admin.auth.getUser(token);
  if (!user) return json({ error: "unauthorized" }, 401);

  try {
    if (p.action === "gloss") {
      if (!KEY) return json({ error: "ai_not_configured" }, 503);
      const ids = (Array.isArray(p.ids) ? p.ids : []).map(Number).filter((n: number) => Number.isInteger(n) && n > 0).slice(0, 60);
      if (!ids.length || !LANG_RE.test(p.lang ?? "") || p.lang === "en" || !NAME_RE.test(p.lang_name ?? "")) return json({ error: "bad_request" }, 400);
      const { data: ok } = await admin.rpc("ai_take", { p_user: user.id, p_kind: "vocab_gloss", p_limit: 60 });
      if (!ok) return json({ error: "daily_limit" }, 429);
      return json({ tr: await gloss(admin, ids, p.lang, p.lang_name) });
    }
    if (p.action === "translate") {
      if (!(p.from === "auto" || LANG_RE.test(p.from ?? "")) || !LANG_RE.test(p.to ?? "") || !NAME_RE.test(p.to_name ?? "")
          || (p.from !== "auto" && !NAME_RE.test(p.from_name ?? ""))) return json({ error: "bad_request" }, 400);
      const text = String(p.text ?? "").trim().slice(0, 1000);
      if (!text) return json({ error: "bad_request" }, 400);
      // 1) kesh: bir xil so'rov qayta tarjima qilinmaydi va limitdan yechilmaydi
      const k = await hashKey(`${p.from}|${p.to}|${text.toLowerCase()}`);
      const { data: hit } = await admin.from("tr_cache").select("result, hits").eq("k", k).maybeSingle();
      if (hit?.result) {
        admin.from("tr_cache").update({ hits: (hit.hits ?? 0) + 1 }).eq("k", k).then(() => {});
        return json({ ...hit.result, cached: true });
      }
      const { data: ok } = await admin.rpc("ai_take", { p_user: user.id, p_kind: "translate", p_limit: 300 });
      if (!ok) return json({ error: "daily_limit" }, 429);
      // 2) Google Cloud Translation, ishlamasa Gemini
      let out: any = null;
      if (GKEY) { try { out = await translateGoogle(admin, { ...p, text }); } catch (e) { console.error(e); } }
      if (!out && KEY) out = { ...(await translateAI({ ...p, text })), provider: "gemini" };
      if (!out) return json({ error: "ai_failed" }, 502);
      await admin.from("tr_cache").upsert({ k, src_lang: p.from, dst_lang: p.to, src: text, result: out });
      return json(out);
    }
    return json({ error: "bad_action" }, 400);
  } catch (e) {
    console.error(e);
    return json({ error: "ai_failed" }, 502);
  }
});
