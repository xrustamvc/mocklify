"""Til kurslari (rus, koreys, turk, nemis, fransuz, ispan, arab, xitoy, yapon) uchun mashqlar: build_daily.py dagi Duolingo tuzilishini (tugun → 3 dars) qayta ishlatadi.
  python3 build_lang.py json ru > lang_ru_import.json     (import_course uchun)
  python3 build_lang.py texts ru > /tmp/texts_ru.json      (audio kerak bo'lgan matnlar)
  python3 build_lang.py glossary                          (ru + ko kalitlari, daily_src.json ga qo'shiladi)
Audio: /audio/<lang>/<kalit>.mp3 (make_lang_audio.py, Supertonic)."""
import json, re, sys, unicodedata, uuid
import build_daily as bd
from lang_ru_a1 import RU_A1
from lang_ko_a1 import KO_A1
from lang_base_a1 import BASE_A1
from lang_more_a1 import MORE_A1

def from_base(tr):
    """Umumiy o'zbekcha asos + bitta tilning tarjimalari → kurs (RU_A1 bilan bir xil tuzilish)."""
    out, i = [], 0
    for unit, unit_en, lessons in BASE_A1:
        ls = []
        for title, words, sents in lessons:
            tw, ts = tr[i][0].split("|"), tr[i][1].split("|"); i += 1
            assert len(tw) == 6 and len(ts) == 10, (title, len(tw), len(ts))
            ls.append({"title": title, "words": [(t, uz, e) for t, (uz, e) in zip(tw, words)], "sents": list(zip(ts, sents))})
        out.append({"unit": unit, "unit_en": unit_en, "lessons": ls})
    assert i == len(tr), (i, len(tr))
    return out

COURSES = {
    "ru": {"track": "russian", "speech": "ru-RU", "levels": [("A1", RU_A1)]},
    "ko": {"track": "korean", "speech": "ko-KR", "levels": [("A1", KO_A1)]},
}
for _l, _t, _sp in [("tr", "turkish", "tr-TR"), ("de", "german", "de-DE"), ("fr", "french", "fr-FR"), ("es", "spanish", "es-ES"),
                    ("ar", "arabic", "ar-SA"), ("zh", "chinese", "zh-CN"), ("ja", "japanese", "ja-JP")]:
    COURSES[_l] = {"track": _t, "speech": _sp, "levels": [("A1", from_base(MORE_A1[_l]))]}
CJK = {"zh", "ja"}   # gaplarda so'zlar bo'shliq bilan ajratilgan; ekranda bo'shliqsiz
PUNCT = r"[.,!?;:¿¡،؟。，！？、「」“”«»]"
def cjk(s): return re.sub(r"(?<=[^\x00-\x7F])\s+(?=[^\x00-\x7F])", "", s)
def plain(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
NS = uuid.UUID("0c3c5a1e-77a4-4e0b-9d0f-6c0a7f2b9e51")

def setup(lang):
    bd.AUDIO = f"/audio/{lang}/"
    bd.clean = lambda s: re.sub(r"\s+", " ", re.sub(PUNCT, "", s)).strip()
    def variants(s):
        v = bd.clean(s).lower()
        out = {v}
        if lang == "ru": out.add(v.replace("ё", "е"))
        if lang in ("tr", "de", "fr", "es"):   # urg'u/harf belgisisiz yozsa ham qabul
            out.add(plain(v).replace("ı", "i"))
        if lang == "de": out |= {v.replace("ß", "ss"), v.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")}
        if lang == "ar":
            a = re.sub(r"[\u064B-\u0652\u0640]", "", v)
            out |= {a, re.sub("[أإآ]", "ا", a).replace("ة", "ه").replace("ى", "ي")}
        if lang in CJK: out |= {x.replace(" ", "") for x in out}
        return sorted(out)
    bd.variants = variants

def show(e):
    """Xitoy/yapon: ekranda ko'rinadigan matnlardan so'zlar orasidagi bo'shliqni olib tashlash (kartochkalar qoladi)."""
    c = e["content"]
    for k in ("full", "text", "say", "word"):
        if isinstance(c.get(k), str): c[k] = cjk(c[k])
    if isinstance(c.get("source"), str): c["source"] = cjk(c["source"])
    if e["type"] in ("listen_write", "fill_blank", "speak") and isinstance(e["answer"].get("value"), str):
        e["answer"]["value"] = e["answer"]["value"].replace(" ", "")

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
                        if e["type"] == "speak":
                            e["content"]["lang"] = C["speech"]
                            if lang in CJK: e["answer"]["chars"] = True   # nutq tanishda so'z emas, belgi bo'yicha
                        if lang in CJK: show(e)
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
    return {bd.key(x): (x.replace(" ", "") if lang in CJK else x) for x in sorted(t)}

def glossary():
    out = {}
    for lang, C in COURSES.items():
        for _, course in C["levels"]:
            for unit in course:
                out[bd.tk(unit["unit"])] = {"en": unit["unit_en"], "uz": unit["unit"], "kind": "title"}
                for lesson in unit["lessons"]:
                    out[bd.tk(lesson["title"])] = {"en": lesson["title"], "uz": lesson["title"], "kind": "lesson_title"}
                    for w in lesson["words"]: out[bd.wk(w)] = {"en": w[0], "uz": w[1], "kind": "word", "lang": lang}
                    for s in lesson["sents"]: out[bd.sk(s)] = {"en": cjk(s[0]) if lang in CJK else s[0], "uz": s[1], "kind": "sentence", "lang": lang}
    return out

def check():
    """Har darsda so'z, gap va emoji takrorlanmasin; bir xil gap butun kursda bitta ma'noga ega bo'lsin."""
    bad = 0
    for lang, C in COURSES.items():
        mean = {}
        for _, course in C["levels"]:
            for u in course:
                for l in u["lessons"]:
                    for what, xs in (("word", [w[0].lower() for w in l["words"]]), ("emoji", [w[2] for w in l["words"]]), ("sent", [x[0] for x in l["sents"]])):
                        d = {x for x in xs if xs.count(x) > 1}
                        if d: bad += 1; print(lang, l["title"], what, d)
                    for t, uz in l["sents"]:
                        if mean.setdefault(t, uz) != uz: bad += 1; print(lang, "ma'no", t, mean[t], "/", uz)
    print("muammo:", bad)

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "json": print(json.dumps(import_json(sys.argv[2]), ensure_ascii=False, separators=(",", ":")))
    elif cmd == "texts": print(json.dumps(texts(sys.argv[2]), ensure_ascii=False))
    elif cmd == "check": check()
    elif cmd == "glossary": print(json.dumps(glossary(), ensure_ascii=False, indent=0, sort_keys=True))
