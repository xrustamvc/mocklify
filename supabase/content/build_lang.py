"""Til kurslari (rus, koreys) uchun mashqlar: build_daily.py dagi Duolingo tuzilishini (tugun → 3 dars) qayta ishlatadi.
  python3 build_lang.py json ru > lang_ru_import.json     (import_course uchun)
  python3 build_lang.py texts ru > /tmp/texts_ru.json      (audio kerak bo'lgan matnlar)
  python3 build_lang.py glossary                          (ru + ko kalitlari, daily_src.json ga qo'shiladi)
Audio: /audio/<lang>/<kalit>.mp3 (make_lang_audio.py, Supertonic)."""
import json, re, sys, uuid
import build_daily as bd
from lang_ru_a1 import RU_A1
from lang_ko_a1 import KO_A1

COURSES = {
    "ru": {"track": "russian", "speech": "ru-RU", "levels": [("A1", RU_A1)]},
    "ko": {"track": "korean", "speech": "ko-KR", "levels": [("A1", KO_A1)]},
}
NS = uuid.UUID("0c3c5a1e-77a4-4e0b-9d0f-6c0a7f2b9e51")

def setup(lang):
    bd.AUDIO = f"/audio/{lang}/"
    def variants(s):
        v = bd.clean(s).lower()
        out = {v}
        if lang == "ru": out.add(v.replace("ё", "е"))
        return sorted(out)
    bd.variants = variants

def uid(lang, *parts): return str(uuid.uuid5(NS, "/".join(map(str, (lang,) + parts))))

def build(lang):
    setup(lang); C = COURSES[lang]; out = []
    for code, course in C["levels"]:
        seen = []
        for ui, unit in enumerate(course):
            lessons = []
            for li, lesson in enumerate(unit["lessons"]):
                seen += lesson["words"]
                parts = []
                for p in range(3):
                    exs = bd.build_lesson(ui, li, lesson, list(seen), code, p)
                    for e in exs:
                        if e["prompt"] == "lx.howEn": e["prompt"] = "lx.howL"
                        if e["prompt"] == "lx.toEn": e["prompt"] = "lx.toL"
                        e["content"]["L"] = lang
                        if e["type"] == "speak": e["content"]["lang"] = C["speech"]
                    parts.append(exs)
                lessons.append({**lesson, "parts": parts})
            out.append({**unit, "level": code, "ui": ui, "lessons": lessons})
    return out

def import_json(lang):
    data = build(lang); C = COURSES[lang]; out = []
    for code, _ in C["levels"]:
        units = []
        for unit in [u for u in data if u["level"] == code]:
            ui = unit["ui"]; ls = []
            for li, lesson in enumerate(unit["lessons"]):
                for p, exs in enumerate(lesson["parts"]):
                    lid = uid(lang, code, "lesson", ui, li, p)
                    ls.append({"id": lid, "title": lesson["title"], "title_k": bd.tk(lesson["title"]), "vocab": bd.vocab_of(lesson), "topic": unit["unit_en"],
                               "sort": li * 3 + p + 1, "node": li + 1, "part": p + 1, "xp": 10,
                               "ex": [{"id": uid(lang, code, "ex", ui, li, p, ei), "type": e["type"], "prompt": e["prompt"], "content": e["content"],
                                       "audio": e["audio_url"], "sort": ei + 1, "answer": e["answer"]} for ei, e in enumerate(exs)]})
            units.append({"id": uid(lang, code, "unit", ui), "title": unit["unit"], "title_en": unit["unit_en"], "title_k": bd.tk(unit["unit"]), "sort": ui + 1, "lessons": ls})
        out.append({"code": code, "units": units})
    return {"track": C["track"], "levels": out}

def texts(lang):
    t = set()
    for _, course in COURSES[lang]["levels"]:
        for u in course:
            for l in u["lessons"]:
                t |= {w[0] for w in l["words"]} | {s[0] for s in l["sents"]}
    return {bd.key(x): x for x in sorted(t)}

def glossary():
    out = {}
    for lang, C in COURSES.items():
        for _, course in C["levels"]:
            for unit in course:
                out[bd.tk(unit["unit"])] = {"en": unit["unit_en"], "uz": unit["unit"], "kind": "title"}
                for lesson in unit["lessons"]:
                    out[bd.tk(lesson["title"])] = {"en": lesson["title"], "uz": lesson["title"], "kind": "lesson_title"}
                    for w in lesson["words"]: out[bd.wk(w)] = {"en": w[0], "uz": w[1], "kind": "word", "lang": lang}
                    for s in lesson["sents"]: out[bd.sk(s)] = {"en": s[0], "uz": s[1], "kind": "sentence", "lang": lang}
    return out

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "json": print(json.dumps(import_json(sys.argv[2]), ensure_ascii=False, separators=(",", ":")))
    elif cmd == "texts": print(json.dumps(texts(sys.argv[2]), ensure_ascii=False))
    elif cmd == "glossary": print(json.dumps(glossary(), ensure_ascii=False, indent=0, sort_keys=True))
