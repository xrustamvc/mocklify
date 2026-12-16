"""Daily English kursidan mashqlar va SQL yasash.
  python3 build_daily.py sql                            (SQL; daily_import/<daraja>.sql ga bo'lib yoziladi)
  python3 build_daily.py glossary > daily_src.json      (tarjima manbasi)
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

# Tarjima kalitlari: mashqlarda ona tilidagi matn o'rniga {"k": kalit} saqlanadi.
# Ilova foydalanuvchining tarjima tiliga qarab daily_glossary jadvalidan matnni oladi.
def wk(w): return "w" + hashlib.md5((w[0] + "|" + w[1]).encode()).hexdigest()[:10]
def sk(s): return "s" + hashlib.md5(s[0].strip().encode()).hexdigest()[:10]
def tk(title): return "t" + hashlib.md5(title.strip().encode()).hexdigest()[:10]
def R(k): return {"k": k}

def build_lesson(u, li, lesson, all_words, code="A1"):
    """Duolingo uslubidagi ~14 mashq. Ona tilidagi matnlar kalit bilan, inglizchasi o'zi bilan."""
    rnd = random.Random(f"v2-{code}-{u}-{li}")
    W, S = lesson["words"], lesson["sents"]
    ex = []
    def add(type_, prompt, content, answer, audio_url=None, p=None):
        c = dict(content)
        if p: c["p"] = p
        ex.append(dict(type=type_, prompt=prompt, content=c, answer=answer, audio_url=audio_url, explanation=None))

    abstract = code in ABSTRACT
    pool = [w for w in all_words if w[0] not in {x[0] for x in W}]
    PW = [x for x in W if not x[1].startswith("(")]
    order = rnd.sample(S, len(S))
    other_s = lambda s: rnd.choice([y for y in S if y != s])

    # Tanlash: ona tilidagi so'z → inglizcha (A1–A2: rasm bilan; B1+: rasmsiz)
    for w in rnd.sample(PW, 2):
        opts = [w] + rnd.sample([x for x in (PW if len(PW) > 3 else W) if x != w], 2 if not abstract else 3)
        rnd.shuffle(opts)
        if abstract:
            add("multiple_choice", "lx.howEn", {"mode": "choose", "options": [o[0] for o in opts]}, {"value": w[0]}, p={"w": R(wk(w))})
        else:
            add("multiple_choice", "lx.which",
                {"mode": "picture", "options": [{"text": o[0], "emoji": o[2], "audio": audio(o[0])} for o in opts]},
                {"value": w[0]}, p={"w": R(wk(w))})
    # Eshitib so'zni tanlash
    w = rnd.choice(W)
    opts = [w[0]] + [x[0] for x in rnd.sample([x for x in W if x != w], 3)]
    rnd.shuffle(opts)
    add("multiple_choice", "lx.heard", {"mode": "listen", "options": opts}, {"value": w[0]}, audio(w[0]))
    # So'z ma'nosi: inglizcha so'z → ona tilidagi ma'no (kalit bilan tekshiriladi)
    w = rnd.choice(PW)
    opts = [w] + rnd.sample([x for x in W if x != w], 3)
    rnd.shuffle(opts)
    add("multiple_choice", "lx.meaning", {"mode": "meaning", "word": w[0], "options": [R(wk(o)) for o in opts]}, {"value": wk(w)}, audio(w[0]))
    # Juftlarni topish (inglizchasi ovoz bilan)
    pick = rnd.sample(W, 5)
    add("matching", "lx.pairs", {"left": [p[0] for p in pick], "right": [R(wk(p)) for p in pick], "audio": {p[0]: audio(p[0]) for p in pick}},
        {"value": [[p[0], wk(p)] for p in pick]})
    # Bo'sh joyni to'ldirish
    vocab = single_words(lesson) if code == "A1" else W
    cands = [(s, w) for s in S for w in vocab if re.search(r"\b" + re.escape(w[0]) + r"\b", s[0], re.I)]
    if cands:
        s, w = rnd.choice(cands)
        blank = re.sub(r"\b" + re.escape(w[0]) + r"\b", "___", s[0], count=1, flags=re.I)
        others = [x[0] for x in vocab if x[0].lower() != w[0].lower()]
        opts = [w[0]] + rnd.sample(others, min(2 if code in ("A1", "A2") else 3, len(others)))
        rnd.shuffle(opts)
        add("multiple_choice", "lx.blank", {"mode": "blank", "text": blank, "hint": R(sk(s)), "full": s[0], "options": opts}, {"value": w[0]}, audio(s[0]))
    # Gap ma'nosini tanlash: inglizcha gap → 3 ta ona tilidagi variant
    s = order[0]
    opts = [s] + rnd.sample([y for y in S if y != s], 2)
    rnd.shuffle(opts)
    add("multiple_choice", "lx.sense", {"mode": "sense", "text": s[0], "options": [R(sk(o)) for o in opts]}, {"value": sk(s)}, audio(s[0]))
    # Tarjima: ona tili → inglizcha so'zlardan yig'ish
    def bank_en(s, mode="translate"):
        t = tokens(s[0])
        extra = [x[0] for x in rnd.sample(pool + W, min(8, len(pool + W))) if " " not in x[0] and x[0].lower() not in {y.lower() for y in t}][:2 if len(t) < 7 else 3]
        c = {"mode": mode, "words": t + extra, "full": s[0]}
        if mode == "translate": c["source"] = R(sk(s))
        else: c["sk"] = sk(s)
        add("word_order", "lx.translate" if mode == "translate" else "lx.tapHear", c, {"value": t}, audio(s[0]))
    bank_en(order[1])
    # Eshitib so'zlardan yig'ish (Duolingo: "Tap what you hear")
    bank_en(order[2], "listen")
    # Eshitib yozish
    def lw(s):
        add("listen_write", "lx.write", {"sk": sk(s), "full": s[0]}, {"value": clean(s[0]), "accepted": variants(s[0])}, audio(s[0]))
    lw(order[3])
    # Inglizcha → ona tili: so'zlar ilovada tarjimadan yasaladi, tekshiruv tarjima tili bo'yicha
    s = order[4 % len(order)]
    add("word_order", "lx.toNative", {"mode": "native", "source": s[0], "source_audio": audio(s[0]), "sk": sk(s), "distract": sk(other_s(s))},
        {"value_key": sk(s)}, audio(s[0]))
    # Yozib tarjima qilish
    s = order[2]
    add("fill_blank", "lx.toEn", {"mode": "write", "source": R(sk(s)), "full": s[0]}, {"value": clean(s[0]), "accepted": variants(s[0])}, audio(s[0]))
    # Gapirish
    s = order[1]
    add("speak", "lx.speak", {"say": s[0], "hint": R(sk(s))}, {"value": clean(s[0])}, audio(s[0]))
    # Yakun: yana eshitib yig'ish va yozish (takrorlash)
    bank_en(order[0], "listen" if abstract else "translate")
    lw(order[4 % len(order)] if abstract else order[0])
    return ex

def vocab_of(lesson):
    return [{"en": w[0], "k": wk(w), "e": w[2], "a": audio(w[0])} for w in lesson["words"]]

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
            L.append(f"  insert into public.units (id, level_id, title, title_en, title_k, sort_order) values ({q(unit_id)}, lvl, {q(unit['unit'])}, {q(unit['unit_en'])}, {q(tk(unit['unit']))}, {ui + 1})"
                     " on conflict (id) do update set level_id = excluded.level_id, title = excluded.title, title_en = excluded.title_en, title_k = excluded.title_k, sort_order = excluded.sort_order;")
            for li, lesson in enumerate(unit["lessons"]):
                lid = ids(code, "lesson", ui, li)
                L.append(f"  insert into public.lessons (id, unit_id, title, title_k, vocab, topic, sort_order, xp_reward, is_published) values "
                         f"({q(lid)}, {q(unit_id)}, {q(lesson['title'])}, {q(tk(lesson['title']))}, {j(vocab_of(lesson))}, {q(unit['unit_en'])}, {li + 1}, {10 + 2 * [c for c, _ in LEVELS].index(code)}, true)"
                         " on conflict (id) do update set unit_id = excluded.unit_id, title = excluded.title, title_k = excluded.title_k, vocab = excluded.vocab, topic = excluded.topic, sort_order = excluded.sort_order, xp_reward = excluded.xp_reward, is_published = true;")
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

def glossary_source():
    """Tarjima manbasi: {kalit: {en, uz, kind}}. uz — ma'noni aniqlashtirish uchun."""
    out = {}
    for code, course in LEVELS:
        for unit in course:
            out[tk(unit["unit"])] = {"en": unit["unit_en"], "uz": unit["unit"], "kind": "title"}
            for lesson in unit["lessons"]:
                out[tk(lesson["title"])] = {"en": lesson["title"], "uz": lesson["title"], "kind": "lesson_title"}
                for w in lesson["words"]: out[wk(w)] = {"en": w[0], "uz": w[1], "kind": "word"}
                for st in lesson["sents"]: out[sk(st)] = {"en": st[0], "uz": st[1], "kind": "sentence"}
    return out

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sql"
    if cmd == "glossary": print(json.dumps(glossary_source(), ensure_ascii=False, indent=0, sort_keys=True))
    elif cmd == "texts": print(json.dumps({key(t): t for t in texts()}, ensure_ascii=False))
    else: print(sql())
