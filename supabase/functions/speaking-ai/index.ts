// Mocklify Speaking AI: imtihonchining qo'shimcha savollari, AI Talk suhbati va band baholash.
// Gemini kaliti faqat shu yerda: Deno.env GEMINI_API_KEY (Supabase Edge Function Secrets).
import { createClient } from "jsr:@supabase/supabase-js@2";

const KEY = Deno.env.get("GEMINI_API_KEY") ?? "";
const TEXT_MODELS = (Deno.env.get("GEMINI_MODEL") ?? "gemini-3.5-flash,gemini-2.5-flash,gemini-3.8-flash,gemini-flash-latest").split(",");
const TTS_MODELS = (Deno.env.get("GEMINI_TTS_MODEL") ?? "gemini-3.8-flash-lite-tts,gemini-3.8-flash-tts,gemini-2.5-flash-preview-tts").split(",");
const FAST_MODELS = (Deno.env.get("GEMINI_FAST_MODEL") ?? "gemini-3.5-flash-lite,gemini-flash-lite-latest,gemini-2.5-flash-lite").split(",");
const API = "https://generativelanguage.googleapis.com/v1beta/models";
const LIMITS = { followup: 60, evaluate: 10, chat: 200, mso_grade: 8 };

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type, x-selftest",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (d: unknown, status = 200) =>
  new Response(JSON.stringify(d), { status, headers: { ...cors, "Content-Type": "application/json" } });

async function gemini(body: unknown, models: string[] = TEXT_MODELS, ms = 25000) {
  let last = "";
  for (const m of models) {
    let r: Response;
    try {
      r = await fetch(`${API}/${m.trim()}:generateContent`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": KEY },
        body: JSON.stringify(body),
        signal: AbortSignal.timeout(ms),
      });
    } catch (e) { last = `${m}: ${String(e).slice(0, 80)}`; continue; } // vaqt tugadi: keyingi model
    if (r.ok) return await r.json();
    last = `${m}: ${r.status} ${(await r.text()).slice(0, 200)}`;
    if (r.status === 401 || r.status === 403) break; // kalit muammosi: boshqa modelni sinash foydasiz
  }
  throw new Error(last);
}

const textOf = (res: any) => (res?.candidates?.[0]?.content?.parts ?? []).map((p: any) => p.text ?? "").join("").trim();

// PCM (s16le, 24 kHz, mono) -> WAV
function wav(pcm: Uint8Array, rate = 24000) {
  const h = new DataView(new ArrayBuffer(44));
  const s = (o: number, t: string) => [...t].forEach((c, i) => h.setUint8(o + i, c.charCodeAt(0)));
  s(0, "RIFF"); h.setUint32(4, 36 + pcm.length, true); s(8, "WAVE"); s(12, "fmt ");
  h.setUint32(16, 16, true); h.setUint16(20, 1, true); h.setUint16(22, 1, true);
  h.setUint32(24, rate, true); h.setUint32(28, rate * 2, true); h.setUint16(32, 2, true); h.setUint16(34, 16, true);
  s(36, "data"); h.setUint32(40, pcm.length, true);
  const out = new Uint8Array(44 + pcm.length);
  out.set(new Uint8Array(h.buffer), 0); out.set(pcm, 44);
  return out;
}
const b64 = (u: Uint8Array) => { let s = ""; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode(...u.subarray(i, i + 0x8000)); return btoa(s); };
const unb64 = (s: string) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));

async function speak(text: string, female: boolean, friendly = false) {
  try {
    const res = await gemini({
      contents: [{ parts: [{ text: `${friendly ? "Say in a warm, natural, friendly voice" : "Say in a calm, neutral British examiner voice"}: ${text}` }] }],
      generationConfig: {
        responseModalities: ["AUDIO"],
        speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: friendly ? (female ? "Aoede" : "Puck") : (female ? "Kore" : "Charon") } } },
      },
    }, TTS_MODELS, 10000);
    const inl = res?.candidates?.[0]?.content?.parts?.find((p: any) => p.inlineData)?.inlineData;
    if (!inl?.data) return null;
    if (/wav|mpeg|mp3|ogg/.test(inl.mimeType ?? "")) return `data:${inl.mimeType};base64,${inl.data}`;
    const rate = Number(/rate=(\d+)/.exec(inl.mimeType ?? "")?.[1] ?? 24000);
    return `data:audio/wav;base64,${b64(wav(unb64(inl.data), rate))}`;
  } catch (_) {
    return null; // ovoz bo'lmasa, brauzer o'zi o'qiydi
  }
}

async function followup(p: any) {
  const answer = String(p.answer ?? "").slice(0, 1500).trim();
  if (answer.split(/\s+/).length < 6) return { text: null };
  const res = await gemini({
    systemInstruction: { parts: [{ text:
      "You are a certified IELTS Speaking examiner in Part " + (p.part === 1 ? 1 : 3) + ". " +
      "Ask exactly ONE short follow-up question (max 18 words) that builds on the candidate's answer, " +
      "the way a real examiner would. British English. No feedback, no praise, no greetings, no quotes. " +
      "Never mention scores. Output only the question." }] },
    contents: [{ role: "user", parts: [{ text: `Topic: ${String(p.topic ?? "").slice(0, 100)}\nExaminer question: ${String(p.question ?? "").slice(0, 300)}\nCandidate answer (speech-to-text): ${answer}` }] }],
    generationConfig: { temperature: 0.7, maxOutputTokens: 400 },
  }, FAST_MODELS, 8000);
  let q = textOf(res).split("\n")[0].replace(/^["'\s]+|["'\s]+$/g, "");
  if (!q || q.length > 200) return { text: null };
  if (!q.endsWith("?")) q += "?";
  return { text: q, audio: await speak(q, !!p.female) };
}

// AI Talk: ochiq suhbat. messages = [{role: "user"|"ai", text}]
const CHAT_SCHEMA = {
  type: "OBJECT",
  properties: { reply: { type: "STRING" }, tip: { type: "STRING" } },
  required: ["reply"],
};
async function chat(p: any) {
  const msgs = (Array.isArray(p.messages) ? p.messages : []).slice(-20)
    .map((m: any) => ({ role: m.role === "ai" ? "model" : "user", parts: [{ text: String(m.text ?? "").slice(0, 600) }] }))
    .filter((m: any) => m.parts[0].text.trim());
  if (!msgs.length || msgs[0].role !== "user") msgs.unshift({ role: "user", parts: [{ text: "(The learner opened the chat. Greet them and start.)" }] });
  const topic = String(p.topic ?? "").slice(0, 60);
  const uz = p.lang === "uz";
  const voiceOnly = p.voice_only === true;
  const finish = p.finish === true;
  if (finish) msgs.push({ role: "user", parts: [{ text: "(The learner ended the conversation. Give your spoken feedback now.)" }] });
  const rules = voiceOnly
    ? "This is a voice-only conversation: everything you write will be spoken aloud, and the learner never sees text. " +
      "If the learner's LAST turn has a clear grammar or word-choice mistake, start your reply with one short, kind spoken correction in English " +
      "(for example: 'Quick tip: we say I went, not I go.'), then continue the conversation naturally. Correct at most one thing per turn. Leave 'tip' empty. "
    : "If the learner's LAST message has a clear grammar or word-choice mistake, put one brief correction in 'tip' " +
      `(${uz ? "in Uzbek Latin script, quoting the corrected English phrase" : "in English"}), e.g. the better phrase and why in a few words. Otherwise leave 'tip' empty. `;
  const finishRule = finish
    ? "The conversation is over. Give spoken feedback in 5-7 short sentences: thank them, name two things they did well, " +
      "two specific things to improve with the better phrase, and an estimated IELTS speaking band like 'around band 6'. End with encouragement. Do not ask a question. "
    : "";
  const res = await gemini({
    systemInstruction: { parts: [{ text:
      "You are Buddy, the friendly AI speaking partner in the Mocklify English learning app. " +
      "Have a natural spoken conversation in English about anything the learner wants" + (topic ? ` (suggested topic: ${topic})` : "") + ". " +
      "If this is the start, greet them warmly in one sentence and ask an easy, interesting question to get them talking. " +
      "Their words come from speech-to-text, so ignore missing punctuation and obvious recognition errors. " +
      "Keep each reply short and spoken-style: 1-3 sentences, then usually ask one question to keep the conversation going. " +
      "Match the learner's level: simpler words if they struggle. Be warm and curious, never robotic. No emojis, no markdown, no lists. " +
      rules + finishRule +
      "Do not correct pronunciation. Refuse harmful or adult content politely and change the subject." }] },
    contents: msgs,
    generationConfig: { temperature: 0.8, maxOutputTokens: finish ? 900 : 500, responseMimeType: "application/json", responseSchema: CHAT_SCHEMA },
  }, FAST_MODELS, finish ? 20000 : 10000);
  const out = JSON.parse(textOf(res));
  const reply = String(out.reply ?? "").trim().slice(0, finish ? 1200 : 600);
  if (!reply) throw new Error("empty");
  return { reply, tip: String(out.tip ?? "").trim().slice(0, 300) || null, audio: p.voice === false ? null : await speak(reply, p.female !== false, true) };
}


// Milliy sertifikat · Ona tili: 36–44 ochiq javoblar va 45-esse (rasmiy 12 mezon, har biri 0–2 ball)
const MSO_SCHEMA = {
  type: "OBJECT",
  properties: {
    open: { type: "ARRAY", items: { type: "OBJECT", properties: {
      n: { type: "STRING" }, a: { type: "NUMBER" }, b: { type: "NUMBER" }, fa: { type: "STRING" }, fb: { type: "STRING" } }, required: ["n", "a", "b"] } },
    essay: { type: "OBJECT", properties: {
      c: { type: "ARRAY", items: { type: "NUMBER" } }, offtopic: { type: "BOOLEAN" }, summary: { type: "STRING" },
      strengths: { type: "ARRAY", items: { type: "STRING" } }, improvements: { type: "ARRAY", items: { type: "STRING" } },
      fixes: { type: "ARRAY", items: { type: "OBJECT", properties: { from: { type: "STRING" }, to: { type: "STRING" } }, required: ["from", "to"] } } } },
    task: { type: "ARRAY", items: { type: "OBJECT", properties: {
      n: { type: "STRING" }, s: { type: "ARRAY", items: { type: "NUMBER" } }, f: { type: "ARRAY", items: { type: "STRING" } } }, required: ["n", "s"] } },
  },
  required: ["open"],
};
const MSO_CRITERIA = [
  "1. Uslub: esse to'liq publitsistik uslubda (2), ayrim o'rinlarda chekinish (1.5), qisman publitsistik (1), to'liq badiiy (0.5), so'zlashuv (0)",
  "2. Nuqtai nazarlar: ikki tomon fikri va muallifning o'z fikri to'liq yoritilgan (2), ikki tomon bor, o'z fikri yo'q (1.5), bir tomon to'liq (1), bir tomon qisman (0.5), yo'q (0)",
  "3. Dalillash: ikki fikr ham dalillangan (2), faqat bittasi (1.5), ayrim dalillar vaziyatga mos emas (1), ikkala dalil ham mos emas (0.5), dalil yo'q (0)",
  "4. Tuzilish: kirish, asosiy qism, xulosa to'liq (2), ikki qism to'liq (1.5), ikki qism yuzaki (1), bir qism to'liq (0.5), bir qism yuzaki yoki yo'q (0)",
  "5. Mantiqiy qurilish va xatboshi: xato yo'q (2), 1–2 (1.5), 3–4 (1), 5–6 (0.5), 7+ yoki xatboshi yo'q (0)",
  "6. Izchillik va fikr takrori: takror yo'q (2), 1–2 (1.5), 3–4 (1), 5–6 (0.5), 7+ (0)",
  "7. Imlo xatolari: 0 (2), 1–2 (1.5), 3–4 (1), 5–6 (0.5), 7+ (0)",
  "8. Punktuatsiya xatolari: 0 (2), 1–2 (1.5), 3–4 (1), 5–6 (0.5), 7+ (0)",
  "9. Qo'shimchalar qo'llanishidagi xatolar: 0 (2), 1–2 (1.5), 3–4 (1), 5–6 (0.5), 7+ (0)",
  "10. So'z qo'llashdagi uslubiy xatolar (noo'rin so'z, ortiqcha takror, ortiqcha yoki tushib qolgan so'z, bog'lovchi xatosi): 0 (2), 1–2 (1.5), 3–4 (1), 5–6 (0.5), 7+ (0)",
  "11. Leksik boylik: ko'chma ma'noli so'zlar, vaziyatga mos atamalar, turg'un birikmalar xilma-xil va o'rinli (2), kam va ayrim o'rinda (1.5), xilma-xil, ayrimlari noo'rin (1), kam va ko'pincha noo'rin (0.5), yo'q (0)",
  "12. Sheva so'zlari, vulgarizm, varvarizm, parazit so'zlar: yo'q (2), 1–2 (1.5), 3–4 (1), 5–6 (0.5), 7+ (0)",
].join("\n");

async function msoGrade(admin: any, uid: string, p: any) {
  const { data: att } = await admin.from("mso_mock_attempts").select("id, user_id, number, answers, result, finished_at").eq("id", p.attempt_id).single();
  if (!att || att.user_id !== uid || !att.finished_at) return json({ error: "not_found" }, 404);
  if (att.result?.ai === "done") return json(att.result);
  const [{ data: mock }, { data: keyRow }] = await Promise.all([
    admin.from("mso_mocks").select("passages, questions, subject").eq("number", att.number).single(),
    admin.from("mso_mock_keys").select("key").eq("number", att.number).single(),
  ]);
  const key = keyRow?.key ?? {}; const qs = mock?.questions ?? []; const pas = mock?.passages ?? {};
  const ans = att.answers ?? {};
  const open = qs.filter((q: any) => q.t === "open").map((q: any) => {
    const k = key[String(q.n)] ?? {}; const u = ans[String(q.n)] ?? {};
    const ctx = q.p && pas[q.p] ? `Matn: ${String(pas[q.p].text).slice(0, 1500)}\n` : "";
    return `### ${q.n}\n${ctx}Topshiriq: ${q.q}\n${q.ctx ? `Berilgan: ${q.ctx}\n` : ""}a) ${q.pa} [${k.pa} ball]\n  Namuna javob: ${k.ka}\n  O'quvchi: ${String(u.a ?? "").slice(0, 600) || "(javob yo'q)"}\n` +
      `b) ${q.pb} [${k.pb} ball]\n  Namuna javob: ${k.kb}\n  O'quvchi: ${String(u.b ?? "").slice(0, 600) || "(javob yo'q)"}`;
  }).join("\n\n");
  const eq = qs.find((q: any) => q.t === "essay");
  const essay = String(ans["45"] ?? "").slice(0, 8000);
  const words = essay.trim() ? essay.trim().split(/\s+/).length : 0;
  const tarix = mock?.subject === "tarix";
  const bio = mock?.subject === "bio";
  const huquq = mock?.subject === "huquq";
  const fizika = mock?.subject === "fizika";
  const tasks = qs.filter((q: any) => q.t === "task").map((q: any) => {
    const k = key[String(q.n)] ?? {}; const u = ans[String(q.n)] ?? {};
    return `### ${q.n}\nMasala: ${q.q}\n` + (q.parts ?? []).map((p: any, i: number) =>
      `${i + 1}) ${p.q} [${k.parts?.[i]?.pts ?? p.pts} ball]\n  Namuna yechim: ${k.parts?.[i]?.k ?? ""}\n  O'quvchi: ${String(u[String(i + 1)] ?? "").slice(0, 1500) || "(javob yo'q)"}`).join("\n");
  }).join("\n\n");
  const openRule =
      "OCHIQ JAVOBLAR (open): har bir topshiriq uchun a va b bandga ball qo'y. Javob mazmunan namuna javobga mos bo'lsa — to'liq ball, " +
      "qisman to'g'ri bo'lsa — yarim ball, noto'g'ri yoki bo'sh bo'lsa — 0. Imlo xatosi ma'noni buzmasa ball kamaytirilmaydi. " +
      (huquq ? "Huquqda atama, organ nomi, muddat yoki yosh chegarasi so'ralgan bo'lsa, u O'zbekiston qonunchiligiga aniq mos bo'lishi shart; noto'g'ri muddat yoki boshqa organ — 0. Mazmunan to'g'ri, boshqacha so'zlar bilan yozilgan javob to'g'ri hisoblanadi. " : "") +
      (fizika ? "Fizikada javob odatda son: u namuna javobga son jihatdan teng bo'lsa to'liq ball (o'nli kasr nuqta yoki vergul bilan, kasr ko'rinishida, standart shaklda — 5·10^14, 5e14 — yoki boshqa mos birlikda, masalan 0,2 m = 20 sm, yozilgan bo'lsa ham). " +
        "Savolda yaxlitlash so'ralgan bo'lsa, oxirgi xonadagi ±1 farq to'g'ri hisoblanadi. Birlik so'ralgan birlikdan farq qilsa, lekin qiymat unga mos o'girilgan bo'lsa — to'liq ball; birlik noto'g'ri va qiymat o'girilmagan bo'lsa (masalan, 20 sm o'rniga 20 m) — 0. Ishorasi yoki tartibi (daraja ko'rsatkichi) xato son — 0. Formula yoki yechim yozilib, yakuniy son yo'q bo'lsa — 0. " : "") +
      (tarix ? "Tarixda sana, shaxs, joy yoki atama so'ralgan bo'lsa, u aniq bo'lishi shart; noto'g'ri sana yoki boshqa shaxs — 0. Bir xil shaxsning boshqacha yozilishi (masalan, Temur — Amir Temur) to'g'ri hisoblanadi. " : "") +
      "fa va fb: o'quvchiga qisqa izoh (o'zbek lotin yozuvida, 1 gap). n — topshiriq raqami (satr).\n";
  const res = await gemini({
    systemInstruction: { parts: [{ text: bio
      ? "Sen O'zbekiston Bilim va malakalarni baholash agentligining biologiya fanidan tajribali, xolis ekspertisan. " +
        "Milliy sertifikat imtihonidagi talabgor javoblarini baholaysan. Saxiy emas, adolatli bo'l.\n" + openRule +
        "YOZMA MASALALAR (task): har bir masalaning har bir bandiga s massivida tartib bilan ball qo'y (0 dan band balligacha, 0.5 qadam bilan). " +
        "Baholash: yechim usuli (to'g'ri formula, qonuniyat, genotip va gametalar yozilishi) — band ballining yarmi, to'g'ri hisob va javob — qolgan yarmi. " +
        "Usul to'g'ri, lekin hisobda xato bo'lsa — faqat usul uchun ball. Hech qanday yechimsiz yozilgan yakuniy javob — 0. Javob mantiqan namuna yechimga teng bo'lsa (boshqa yo'l bilan topilgan bo'lsa ham) to'liq ball. " +
        "f massivida har bir band uchun 1–2 gaplik izoh ber: nima to'g'ri, xato qayerda. Bu fanda esse yo'q: essay maydonini qaytarma. Hammasini o'zbek tilida (lotin yozuvida) yoz."
      : huquq
      ? "Sen O'zbekiston Bilim va malakalarni baholash agentligining huquqshunoslik fanidan tajribali, xolis ekspertisan. " +
        "Milliy sertifikat imtihonidagi talabgorning ochiq topshiriqlarga javoblarini O'zbekiston Respublikasi Konstitutsiyasi va qonunlari asosida baholaysan. Saxiy emas, adolatli bo'l.\n" + openRule +
        "Bu fanda esse yo'q: essay maydonini qaytarma. Hammasini o'zbek tilida (lotin yozuvida) yoz."
      : fizika
      ? "Sen O'zbekiston Bilim va malakalarni baholash agentligining fizika fanidan tajribali, xolis ekspertisan. " +
        "Milliy sertifikat imtihonidagi talabgorning ochiq topshiriqlarga (hisoblash masalalari) javoblarini namuna javob asosida baholaysan. Saxiy emas, adolatli bo'l.\n" + openRule +
        "Bu fanda esse yo'q: essay maydonini qaytarma. Hammasini o'zbek tilida (lotin yozuvida) yoz."
      : tarix
      ? "Sen O'zbekiston Bilim va malakalarni baholash agentligining tarix fanidan tajribali, xolis ekspertisan. " +
        "Milliy sertifikat imtihonidagi talabgorning ochiq topshiriqlarga javoblarini baholaysan. Saxiy emas, adolatli bo'l.\n" + openRule +
        "Bu fanda esse yo'q: essay maydonini qaytarma. Hammasini o'zbek tilida (lotin yozuvida) yoz."
      : "Sen O'zbekiston Bilim va malakalarni baholash agentligining ona tili va adabiyot fanidan tajribali, xolis ekspertisan. " +
      "Milliy sertifikat imtihonidagi talabgor javoblarini rasmiy mezonlar asosida baholaysan. Saxiy emas, adolatli bo'l.\n" + openRule +
      "ESSE (essay): 12 mezon bo'yicha c massivida aynan 12 ta ball ber (har biri 0, 0.5, 1, 1.5 yoki 2):\n" + MSO_CRITERIA + "\n" +
      "Esse mavzuga mos bo'lmasa yoki boshqa manbadan ko'chirilgani aniq bo'lsa offtopic=true. Talab: kirish 2–3 gap, asosiy qism kamida 3 xatboshi " +
      "(ikki tomon fikri va o'z fikri dalillar bilan), xulosa 2–3 gap; reja va epigraf qo'yilmaydi; publitsistik uslub. " +
      "summary — 2–3 gaplik umumiy baho; strengths va improvements — 2–3 tadan qisqa band; fixes — essedan aynan olingan 5 tagacha xato parcha va to'g'ri shakli. " +
      "Hammasini o'zbek tilida (lotin yozuvida) yoz. Esse bo'lmasa essay maydonini qoldirma: c ni 12 ta 0 bilan ber." }] },
    contents: [{ role: "user", parts: [{ text:
      bio ? `OCHIQ TOPSHIRIQLAR:\n${open}\n\nYOZMA MASALALAR:\n${tasks}` :
      (tarix || huquq || fizika) ? `OCHIQ TOPSHIRIQLAR:\n${open}` :
      `OCHIQ TOPSHIRIQLAR:\n${open}\n\nESSE TOPSHIRIG'I:\n${eq?.q ?? ""}\n\nO'QUVCHI ESSESI (${words} so'z):\n${essay || "(yozilmagan)"}` }] }],
    generationConfig: { temperature: 0.1, responseMimeType: "application/json", responseSchema: MSO_SCHEMA, maxOutputTokens: bio ? 8000 : 6000 },
  }, TEXT_MODELS, bio ? 45000 : 35000);
  const ai = JSON.parse(textOf(res));
  ai.open = (ai.open ?? []).map((o: any) => ({ ...o, n: String(o.n).replace(/\D/g, "") }));
  ai.task = (ai.task ?? []).map((o: any) => ({ ...o, n: String(o.n).replace(/\D/g, "") }));
  if (!bio) delete ai.task;
  if (!words || tarix || bio || huquq || fizika) delete ai.essay;
  const { data: r, error } = await admin.rpc("mso_ai_apply", { p_attempt: att.id, p_ai: ai });
  if (error) throw error;
  return json(r);
}

const SCHEMA = {
  type: "OBJECT",
  properties: {
    fluency: { type: "NUMBER" }, lexical: { type: "NUMBER" }, grammar: { type: "NUMBER" }, pronunciation: { type: "NUMBER" },
    summary: { type: "STRING" },
    strengths: { type: "ARRAY", items: { type: "STRING" } },
    improvements: { type: "ARRAY", items: { type: "STRING" } },
    corrections: { type: "ARRAY", items: { type: "OBJECT", properties: { original: { type: "STRING" }, better: { type: "STRING" } }, required: ["original", "better"] } },
  },
  required: ["fluency", "lexical", "grammar", "pronunciation", "summary", "strengths", "improvements", "corrections"],
};
const half = (n: number) => Math.min(9, Math.max(0, Math.round(Number(n) * 2) / 2));

async function evaluate(admin: any, uid: string, p: any) {
  const { data: att } = await admin.from("attempts").select("id, user_id, exam_id, exams(section)").eq("id", p.attempt_id).single();
  if (!att || att.user_id !== uid || att.exams?.section !== "speaking") return json({ error: "not_found" }, 404);
  const { data: rows } = await admin.from("attempt_answers")
    .select("response, exercises(prompt, content)").eq("attempt_id", att.id);
  const items = (rows ?? []).map((r: any) => ({
    part: r.exercises?.content?.part, number: r.exercises?.content?.number ?? 0, q: r.exercises?.prompt,
    sec: r.response?.sec ?? 0, text: String(r.response?.transcript ?? "").slice(0, 2500),
  })).sort((a: any, b: any) => a.number - b.number);
  const words = items.reduce((s: number, i: any) => s + (i.text ? i.text.split(/\s+/).length : 0), 0);
  if (words < 30) return json({ error: "too_short" }, 422);

  const uz = p.lang === "uz";
  const transcript = items.map((i: any) => `[Part ${i.part}] Q: ${i.q}\nA (${i.sec}s speaking): ${i.text || "(no answer)"}`).join("\n\n");
  const res = await gemini({
    systemInstruction: { parts: [{ text:
      "You are an experienced IELTS Speaking examiner. Score the candidate using the official public band descriptors " +
      "(Fluency and Coherence, Lexical Resource, Grammatical Range and Accuracy, Pronunciation), each 0-9 in 0.5 steps. " +
      "The answers are browser speech-to-text, so ignore obvious recognition errors and missing punctuation. " +
      "Pronunciation can only be estimated from how intelligible the recognised text is; be cautious. " +
      "Very short or missing answers lower Fluency. Be honest and calibrated, not generous. " +
      `Write summary, strengths and improvements in ${uz ? "Uzbek (Latin script)" : "English"}; ` +
      "keep 2-3 items each, one sentence per item. corrections: up to 5 real sentences the candidate said with an improved version in English." }] },
    contents: [{ role: "user", parts: [{ text: transcript }] }],
    generationConfig: { temperature: 0.2, responseMimeType: "application/json", responseSchema: SCHEMA },
  }, TEXT_MODELS, 30000);
  const f = JSON.parse(textOf(res));
  const b = { fluency: half(f.fluency), lexical: half(f.lexical), grammar: half(f.grammar), pronunciation: half(f.pronunciation) };
  const overall = Math.round(((b.fluency + b.lexical + b.grammar + b.pronunciation) / 4) * 2) / 2;
  const feedback = { ...b, overall, summary: f.summary, strengths: (f.strengths ?? []).slice(0, 3),
    improvements: (f.improvements ?? []).slice(0, 3), corrections: (f.corrections ?? []).slice(0, 5), lang: uz ? "uz" : "en" };
  await admin.from("attempts").update({ status: "graded", scaled_score: String(overall), ai_feedback: feedback }).eq("id", att.id);
  return json(feedback);
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const p = await req.json().catch(() => ({}));

  // Serverdan tekshiruv (faqat maxfiy token bilan)
  if (p.action === "selftest") {
    const { data: row } = await admin.from("app_secrets").select("value").eq("key", "selftest_token").maybeSingle();
    if (!row?.value || req.headers.get("x-selftest") !== row.value) return json({ error: "unauthorized" }, 401);
    const out: Record<string, unknown> = { key_present: !!KEY, step: p.step };
    const t0 = Date.now();
    try {
      if (p.step === "models") {
        const r = await fetch(`${API}?pageSize=200`, { headers: { "x-goog-api-key": KEY }, signal: AbortSignal.timeout(15000) });
        const d = await r.json();
        out.status = r.status;
        out.models = (d.models ?? []).map((m: any) => m.name.replace("models/", "")).filter((n: string) => /flash|tts/.test(n));
      } else if (p.step === "tts") {
        const res = await gemini({ contents: [{ parts: [{ text: "Say: Thank you." }] }], generationConfig: { responseModalities: ["AUDIO"],
          speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } } } } }, TTS_MODELS, 30000);
        out.tts_bytes = (res?.candidates?.[0]?.content?.parts?.find((x: any) => x.inlineData)?.inlineData?.data ?? "").length;
        out.mime = res?.candidates?.[0]?.content?.parts?.find((x: any) => x.inlineData)?.inlineData?.mimeType;
      } else if (p.step === "grade") {
        const res = await gemini({ contents: [{ parts: [{ text: "[Part 1] Q: Where is your hometown?\nA (12s): I am from Fergana it is a beautiful city in the east of Uzbekistan and I like it because people is very friendly" }] }],
          generationConfig: { temperature: 0.2, responseMimeType: "application/json", responseSchema: SCHEMA } }, TEXT_MODELS, 30000);
        out.grade = JSON.parse(textOf(res));
      } else if (p.step === "chat") {
        const r = await chat({ messages: [{ role: "user", text: "hi buddy i go to university yesterday and it was very tired" }], voice: p.voice === true, lang: "uz" });
        out.chat = { ...r, audio: r.audio ? `${r.audio.length} chars` : null };
      } else if (p.step === "followup") {
        out.followup = (await followup({ part: 3, topic: "public transport", question: "Should public transport be free?",
          answer: "Yes I think it should be free because many students cannot pay and it reduces traffic in the city" })).text;
      } else {
        out.text = textOf(await gemini({ contents: [{ parts: [{ text: "Reply with the single word OK." }] }] })).slice(0, 20);
      }
    } catch (e) { out.error = String(e).slice(0, 400); }
    out.ms = Date.now() - t0;
    return json(out);
  }
  if (!KEY) return json({ error: "ai_not_configured" }, 503);

  const token = (req.headers.get("Authorization") ?? "").replace("Bearer ", "");
  const { data: { user } } = await admin.auth.getUser(token);
  if (!user) return json({ error: "unauthorized" }, 401);

  try {
    if (p.action === "followup" || p.action === "evaluate" || p.action === "chat" || p.action === "mso_grade") {
      const { data: ok } = await admin.rpc("ai_take", { p_user: user.id, p_kind: p.action, p_limit: LIMITS[p.action as keyof typeof LIMITS] });
      if (!ok) return json({ error: "daily_limit" }, 429);
      if (p.action === "mso_grade") {
        try { return await msoGrade(admin, user.id, p); }
        catch (e) { console.error(e); await admin.rpc("mso_ai_failed", { p_attempt: p.attempt_id }); return json({ error: "ai_failed" }, 502); }
      }
      if (p.action === "followup") return json(await followup(p));
      if (p.action === "chat") return json(await chat(p));
      return await evaluate(admin, user.id, p);
    }
    return json({ error: "bad_action" }, 400);
  } catch (e) {
    console.error(e);
    return json({ error: "ai_failed" }, 502);
  }
});
