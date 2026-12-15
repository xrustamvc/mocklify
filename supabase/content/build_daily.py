"""Daily English kursidan mashqlar va SQL yasash.
  python3 build_daily.py sql   > daily_import.sql      (SQL)
  python3 build_daily.py texts                          (audio kerak bo'lgan matnlar ro'yxati, JSON)
Audio: /audio/daily/<kalit>.mp3, kalit = matnning md5 boshi."""
import hashlib, json, random, re, sys, uuid
from daily_course import COURSE
from daily_a2 import A2
from daily_b1 import B1
from daily_b2 import B2
from daily_c1 import C1

LEVELS = [("A1", COURSE), ("A2", A2), ("B1", B1), ("B2", B2), ("C1", C1)]
ABSTRACT = {"B1", "B2", "C1"}   # bu darajalarda rasm o'rniga ma'no tanlash

AUDIO = "/audio/daily/"
NS = uuid.UUID("6b0f3f9e-2a7c-4d1a-9a55-1f0d3c2b7e11")

def key(text): return hashlib.md5(text.strip().lower().encode()).hexdigest()[:12]
def audio(text): return AUDIO + key(text) + ".mp3"
def uid(*parts): return str(uuid.uuid5(NS, "/".join(map(str, parts))))
def clean(s): return re.sub(r"[.,!?]", "", s).strip()
def tokens(s): return clean(s).split()

PAIRS = [("I am", "I'm"), ("you are", "you're"), ("he is", "he's"), ("she is", "she's"), ("it is", "it's"),
         ("we are", "we're"), ("they are", "they're"), ("is not", "isn't"), ("are not", "aren't"), ("do not", "don't"),
         ("does not", "doesn't"), ("what is", "what's"), ("where is", "where's"), ("there is", "there's"),
         ("my name is", "my name's")]

def variants(s):
    out = {clean(s).lower()}
    for _ in range(3):
        for v in list(out):
            for a, b in PAIRS:
                for x, y in ((a.lower(), b.lower()), (b.lower(), a.lower())):
                    pat = r"(?<![\w'])" + re.escape(x) + r"(?![\w'])"
                    if re.search(pat, v): out.add(re.sub(pat, y, v))
    return sorted(out)

def single_words(lesson):
    return [w for w in lesson["words"] if " " not in w[0]]

def build_lesson(u, li, lesson, all_words, code="A1"):
    rnd = random.Random(f"{u}-{li}" if code == "A1" else f"{code}-{u}-{li}")
    W, S = lesson["words"], lesson["sents"]
    ex = []
    def add(type_, prompt, content, answer, audio_url=None, explanation=None):
        ex.append(dict(type=type_, prompt=prompt, content=content, answer=answer, audio_url=audio_url, explanation=explanation))

    pool = [w for w in all_words if w[0] not in {x[0] for x in W}]
    # 1–2. Rasmli tanlash: «olma» qaysi biri? (faqat aniq ma'noli so'zlar)
    PW = [x for x in W if not x[1].startswith("(")]
    if code in ABSTRACT:
        a, b = rnd.sample(PW, 2)
        opts = [a[1]] + [x[1] for x in rnd.sample([x for x in W if x != a], 3)]
        rnd.shuffle(opts)
        add("multiple_choice", "Bu so'z nimani anglatadi?", {"mode": "meaning", "word": a[0], "options": opts}, {"value": a[1]}, audio(a[0]))
        opts = [b[0]] + [x[0] for x in rnd.sample([x for x in W if x != b], 3)]
        rnd.shuffle(opts)
        add("multiple_choice", f"«{b[1]}» inglizcha qanday?", {"mode": "choose", "options": opts}, {"value": b[0]})
    else:
      for w in rnd.sample(PW, 2):
        opts = [w] + rnd.sample([x for x in PW if x != w], 2)
        rnd.shuffle(opts)
        add("multiple_choice", f"«{w[1]}» qaysi biri?",
            {"mode": "picture", "options": [{"text": o[0], "emoji": o[2], "audio": audio(o[0])} for o in opts]},
            {"value": w[0]})
    # 3. Eshitib tanlash
    w = rnd.choice(W)
    opts = [w[0]] + [x[0] for x in rnd.sample([x for x in W if x != w], 3)]
    rnd.shuffle(opts)
    add("multiple_choice", "Nimani eshitdingiz?", {"mode": "listen", "options": opts}, {"value": w[0]}, audio(w[0]))
    # 4. Juftlash
    pick = rnd.sample(W, 5)
    add("matching", "Juftlarini toping", {"left": [p[0] for p in pick], "right": [p[1] for p in pick]},
        {"value": [[p[0], p[1]] for p in pick]})
    # 5. Bo'sh joyni to'ldirish (tanlash)
    cands = [(s, w) for s in S for w in (single_words(lesson) if code == "A1" else W) if re.search(r"\b" + re.escape(w[0]) + r"\b", s[0], re.I)]
    if cands:
        s, w = rnd.choice(cands)
        blank = re.sub(r"\b" + re.escape(w[0]) + r"\b", "___", s[0], count=1, flags=re.I)
        others = [x[0] for x in (single_words(lesson) if code == "A1" else W) if x[0].lower() != w[0].lower()]
        opts = [w[0]] + rnd.sample(others, min(2, len(others)))
        rnd.shuffle(opts)
        add("multiple_choice", "Bo'sh joyni to'ldiring", {"mode": "blank", "text": blank, "hint": s[1], "options": opts},
            {"value": w[0]}, explanation=f"{s[0]} — {s[1]}")
    order = rnd.sample(S, len(S))
    # 6. Tarjima: o'zbekcha → inglizcha so'zlardan yig'ish
    def wo_en(s):
        t = tokens(s[0]); extra = [x[0] for x in rnd.sample(pool + W, 6) if " " not in x[0] and x[0].lower() not in {y.lower() for y in t}][:2]
        add("word_order", "Bu gapni tarjima qiling", {"mode": "translate", "source": s[1], "words": t + extra},
            {"value": t}, audio(s[0]), f"{s[0]} — {s[1]}")
    wo_en(order[0])
    # 7. Eshitib yozish
    def lw(s):
        add("listen_write", "Eshitganingizni yozing", {}, {"value": clean(s[0]), "accepted": variants(s[0])},
            audio(s[0]), f"{s[0]} — {s[1]}")
    lw(order[1])
    # 8. Inglizcha → o'zbekcha so'zlardan yig'ish
    s = order[2]; t = tokens(s[1])
    extra = [x for x in tokens(rnd.choice([y for y in S if y != s])[1]) if x.lower() not in {y.lower() for y in t}][:2]
    add("word_order", "Bu gapni o'zbekchaga tarjima qiling", {"mode": "translate", "source": s[0], "words": t + extra, "source_audio": audio(s[0])},
        {"value": t}, audio(s[0]), f"{s[0]} — {s[1]}")
    # 9. Yozib tarjima qilish
    s = order[3]
    add("fill_blank", "Inglizchaga tarjima qiling", {"mode": "write", "source": s[1]},
        {"value": clean(s[0]), "accepted": variants(s[0])}, None, f"{s[0]} — {s[1]}")
    # 10. Gapirish
    s = order[4]
    add("speak", "Ovoz chiqarib o'qing", {"say": s[0], "hint": s[1]}, {"value": clean(s[0])}, audio(s[0]), f"{s[0]} — {s[1]}")
    # 11–12. Yana bir yig'ish va eshitib yozish
    wo_en(order[3]); lw(order[2])
    return ex

def build():
    out = []
    for code, course in LEVELS:
        seen = []
        for ui, unit in enumerate(course):
            lessons = []
            for li, lesson in enumerate(unit["lessons"]):
                seen += lesson["words"]
                lessons.append({**lesson, "exercises": build_lesson(ui, li, lesson, list(seen), code)})
            out.append({**unit, "level": code, "ui": ui, "lessons": lessons})
    return out

def ids(code, *parts):
    return uid(*parts) if code == "A1" else uid(code, *parts)

def texts():
    t = set()
    for u in [u for _, c in LEVELS for u in c]:
        for l in u["lessons"]:
            t |= {w[0] for w in l["words"]} | {s[0] for s in l["sents"]}
    return sorted(t)

def q(v): return "'" + str(v).replace("'", "''") + "'"
def j(v): return q(json.dumps(v, ensure_ascii=False)) + "::jsonb"

def sql():
    data = build()
    L = ["-- Daily English A1–C1 (build_daily.py yasagan)", "do $$ declare lvl uuid; begin"]
    for code, _ in LEVELS:
        L += [f"  select l.id into lvl from public.levels l join public.tracks t on t.id = l.track_id where t.slug = 'english' and l.code = '{code}';"]
        keep_u, keep_l, keep_e = [], [], []
        for unit in [u for u in data if u["level"] == code]:
            ui = unit["ui"]; unit_id = ids(code, "unit", ui)
            keep_u.append(unit_id)
            L.append(f"  insert into public.units (id, level_id, title, sort_order) values ({q(unit_id)}, lvl, {q(unit['unit'])}, {ui + 1})"
                     " on conflict (id) do update set level_id = excluded.level_id, title = excluded.title, sort_order = excluded.sort_order;")
            for li, lesson in enumerate(unit["lessons"]):
                lid = ids(code, "lesson", ui, li)
                L.append(f"  insert into public.lessons (id, unit_id, title, topic, sort_order, xp_reward, is_published) values "
                         f"({q(lid)}, {q(unit_id)}, {q(lesson['title'])}, {q(unit['unit_en'])}, {li + 1}, {10 + 2 * [c for c, _ in LEVELS].index(code)}, true)"
                         " on conflict (id) do update set unit_id = excluded.unit_id, title = excluded.title, topic = excluded.topic, sort_order = excluded.sort_order, xp_reward = excluded.xp_reward, is_published = true;")
                keep_l.append(lid)
                for ei, e in enumerate(lesson["exercises"]):
                    eid = ids(code, "ex", ui, li, ei)
                    L.append(f"  insert into public.exercises (id, lesson_id, type, prompt, content, audio_url, status, source, sort_order) values "
                             f"({q(eid)}, {q(lid)}, {q(e['type'])}, {q(e['prompt'])}, {j(e['content'])}, "
                             f"{q(e['audio_url']) if e['audio_url'] else 'null'}, 'approved', 'manual', {ei + 1})"
                             " on conflict (id) do update set lesson_id = excluded.lesson_id, type = excluded.type, prompt = excluded.prompt, content = excluded.content, audio_url = excluded.audio_url, status = 'approved', sort_order = excluded.sort_order;")
                    keep_e.append(eid)
                    L.append(f"  insert into public.exercise_answers (exercise_id, answer, explanation) values "
                             f"({q(eid)}, {j(e['answer'])}, {q(e['explanation']) if e['explanation'] else 'null'})"
                             " on conflict (exercise_id) do update set answer = excluded.answer, explanation = excluded.explanation;")
        arr = lambda xs: "array[" + ",".join(q(x) for x in xs) + "]::uuid[]"
        L += [f"  delete from public.exercises where lesson_id in (select ls.id from public.lessons ls join public.units u on u.id = ls.unit_id where u.level_id = lvl) and id <> all({arr(keep_e)});",
              f"  delete from public.lessons where unit_id in (select id from public.units where level_id = lvl) and id <> all({arr(keep_l)});",
              f"  delete from public.units where level_id = lvl and id <> all({arr(keep_u)});"]
    L += ["end $$;"]
    return "\n".join(L)

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sql"
    if cmd == "texts": print(json.dumps({key(t): t for t in texts()}, ensure_ascii=False))
    else: print(sql())
