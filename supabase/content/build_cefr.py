"""CEFR (Multilevel) testlarini import uchun JSON'ga aylantiradi.
  python3 build_cefr.py json  > cefr_import.json     (barcha testlar; import_cefr_test uchun)
  python3 build_cefr.py audio                        (audio uchun matnlar ro'yxati; make_cefr_audio.py ishlatadi)
Audio: /audio/cefr/l{n}-p{part}.mp3 (listening), /audio/cefr/s{n}-{kalit}.mp3 (speaking savollari)."""
import json, sys
from cefr_listening import LISTENING
from cefr_reading import READING
from cefr_writing import WRITING
from cefr_speaking import SPEAKING

L = "ABCDEFGHIJ"
TFNG = ["TRUE", "FALSE", "NOT GIVEN"]
A = "/audio/cefr/"

def mc(prompt, options, correct, part, kind="mcq", letters=True, expl=None):
    return {"type": "multiple_choice", "prompt": prompt, "content": {"part": part, "kind": kind, "options": options, "letters": letters},
            "answer": {"value": correct}, "expl": expl}
def gap(prompt, accepted, part):
    return {"type": "fill_blank", "prompt": prompt, "content": {"part": part, "kind": "gap"}, "answer": {"value": accepted[0], "accepted": accepted}, "expl": None}

def listening(n, t):
    items, parts, scripts = [], [], []
    # Part 1
    parts.append({"part": 1, "title": "Questions 1–8", "audio": f"{A}l{n}-p1.mp3",
                  "instructions": "You will hear some sentences. You will hear each sentence twice. Choose the correct reply to each sentence (A, B or C)."})
    for i, (s, opts, k) in enumerate(t["p1"]):
        items.append(mc("", opts, opts[k], 1))
    scripts.append({"part": 1, "script": [{"who": "Speaker", "text": f"{i + 1}. {s}"} for i, (s, _, _) in enumerate(t["p1"])]})
    # Part 2
    p = t["p2"]
    parts.append({"part": 2, "title": "Questions 9–14", "audio": f"{A}l{n}-p2.mp3", "context": p["context"], "form": p["title"],
                  "instructions": "You will hear someone giving a talk. For each question, fill in the missing information. Write ONE WORD and/or A NUMBER for each answer."})
    for q, acc in p["qs"]: items.append(gap(q, acc, 2))
    scripts.append({"part": 2, "script": [{"who": "Speaker", "text": p["talk"]}]})
    # Part 3
    p = t["p3"]
    parts.append({"part": 3, "title": "Questions 15–18", "audio": f"{A}l{n}-p3.mp3", "context": p["intro"],
                  "options": [{"l": L[i], "t": o} for i, o in enumerate(p["options"])],
                  "instructions": "Match each speaker (15–18) to the correct option (A–F). There are TWO extra options which you do not need to use."})
    for i, (_, k) in enumerate(p["speakers"]): items.append(mc(f"Speaker {i + 1}", list(L[:6]), L[k], 3, "match"))
    scripts.append({"part": 3, "script": [{"who": f"Speaker {i + 1}", "text": s} for i, (s, _) in enumerate(p["speakers"])]})
    # Part 4
    p = t["p4"]
    letters = sorted(p["map"]["letters"])
    parts.append({"part": 4, "title": "Questions 19–23", "audio": f"{A}l{n}-p4.mp3", "context": p["context"], "map": p["map"],
                  "instructions": f"Label the map. Write the correct letter, A–{letters[-1]}, next to each place."})
    for name, k in p["qs"]: items.append(mc(name, letters, k, 4, "match"))
    scripts.append({"part": 4, "script": [{"who": "Guide", "text": p["talk"]}]})
    # Part 5
    parts.append({"part": 5, "title": "Questions 24–29", "audio": f"{A}l{n}-p5.mp3",
                  "extracts": [e["context"] for e in t["p5"]],
                  "instructions": "You will hear three extracts. Choose the correct answer (A, B or C). There are TWO questions for each extract."})
    for ei, e in enumerate(t["p5"]):
        for q, opts, k in e["qs"]:
            it = mc(q, opts, opts[k], 5); it["content"]["extract"] = ei + 1; items.append(it)
    scripts.append({"part": 5, "script": [{"who": f"Extract {ei + 1} — {w}", "text": x} for ei, e in enumerate(t["p5"]) for w, x in e["lines"]]})
    # Part 6
    p = t["p6"]
    parts.append({"part": 6, "title": "Questions 30–35", "audio": f"{A}l{n}-p6.mp3", "context": p["context"],
                  "instructions": "You will hear part of a lecture. Complete each sentence with ONE word you hear."})
    for q, acc in p["qs"]: items.append(gap(q, acc, 6))
    scripts.append({"part": 6, "script": [{"who": "Lecturer", "text": p["talk"]}]})
    assert len(items) == 35, len(items)
    return {"section": "listening", "n": n, "title": t["title"], "level": "upper", "duration": 45,
            "content": {"format": "cefr", "parts": parts}, "scripts": scripts, "items": items}

def reading(n, t):
    items, parts = [], []
    p = t["p1"]
    parts.append({"part": 1, "title": "Questions 1–6", "heading": p["title"], "text": p["text"],
                  "instructions": "Read the text. Fill in each gap with ONE word."})
    for i, acc in enumerate(p["answers"]): items.append(gap(f"Gap {i + 1}", acc, 1))
    p = t["p2"]
    parts.append({"part": 2, "title": "Questions 7–14", "instructions": p["intro"], "texts": [{"l": l, "t": x} for l, x in p["texts"]]})
    for q, k in p["qs"]: items.append(mc(q, list(L[:len(p["texts"])]), k, 2, "match"))
    p = t["p3"]
    parts.append({"part": 3, "title": "Questions 15–20", "heading": p["title"],
                  "instructions": "Read the text. Choose the correct heading for each paragraph (15–20) from the list. There are TWO extra headings.",
                  "options": [{"l": L[i], "t": h} for i, h in enumerate(p["headings"])],
                  "paragraphs": [x for x, _ in p["paragraphs"]]})
    for i, (_, k) in enumerate(p["paragraphs"]): items.append(mc(f"Paragraph {i + 1}", list(L[:len(p["headings"])]), L[k], 3, "match"))
    p = t["p4"]
    parts.append({"part": 4, "title": "Questions 21–29", "heading": p["title"], "text": p["text"],
                  "instructions": "Read the text. For questions 21–24, choose the correct answer (A, B, C or D). For questions 25–29, decide if the statements are TRUE, FALSE or NOT GIVEN."})
    for q, opts, k in p["mcq"]: items.append(mc(q, opts, opts[k], 4))
    for q, a in p["tfng"]: items.append(mc(q, TFNG, a, 4, "tfng", letters=False))
    p = t["p5"]
    parts.append({"part": 5, "title": "Questions 30–35", "heading": p["title"], "text": p["text"], "summary": p["summary"],
                  "instructions": "Read the text. For questions 30–33, complete the summary with ONE word from the text. For questions 34–35, choose the correct answer (A, B, C or D)."})
    for i, acc in enumerate(p["answers"]): items.append(gap(f"Gap {30 + i}", acc, 5))
    for q, opts, k in p["mcq"]: items.append(mc(q, opts, opts[k], 5))
    assert len(items) == 35, len(items)
    return {"section": "reading", "n": n, "title": t["title"], "level": "upper", "duration": 60,
            "content": {"format": "cefr", "parts": parts}, "items": items}

def writing(n, t):
    title, situation, t11, t12, p2 = t
    items = [
        {"type": "essay", "prompt": t11, "content": {"task": "1.1", "level": "B1", "words": "~50", "min": 40, "max": 80}, "answer": {"value": None}, "expl": None},
        {"type": "essay", "prompt": t12, "content": {"task": "1.2", "level": "B2", "words": "120–150", "min": 120, "max": 150}, "answer": {"value": None}, "expl": None},
        {"type": "essay", "prompt": p2, "content": {"task": "2", "level": "C1", "words": "180–200", "min": 180, "max": 200}, "answer": {"value": None}, "expl": None},
    ]
    return {"section": "writing", "n": n, "title": title, "level": "upper", "duration": 60,
            "content": {"format": "cefr", "situation": situation}, "items": items}

def speaking_keys(n, t):
    """(kalit, matn) — imtihonchi o'qiydigan savollar"""
    out = [(f"s{n}-q{i + 1}", q) for i, q in enumerate(t["p11"])]
    out += [(f"s{n}-q{4 + i}", q) for i, q in enumerate(t["p12"]["qs"])]
    out.append((f"s{n}-p2", f"Now, look at the picture and answer these questions. {' '.join(t['p2']['qs'])} You have one minute to prepare. You can make notes."))
    out.append((f"s{n}-p3", f"Now, read the statement and the points for and against it. {t['p3']['statement']} You have one minute to prepare a balanced argument."))
    return out

def speaking(n, t):
    items = []
    for i, q in enumerate(t["p11"]):
        items.append({"type": "speak", "prompt": q, "content": {"part": "1.1", "audio": f"{A}s{n}-q{i + 1}.mp3", "prep": 0, "time": 30}, "answer": {"value": ""}, "expl": None})
    for i, q in enumerate(t["p12"]["qs"]):
        items.append({"type": "speak", "prompt": q, "content": {"part": "1.2", "audio": f"{A}s{n}-q{4 + i}.mp3", "prep": 0, "time": 45 if i == 0 else 30}, "answer": {"value": ""}, "expl": None})
    items.append({"type": "speak", "prompt": t["p2"]["topic"], "content": {"part": "2", "audio": f"{A}s{n}-p2.mp3", "prep": 60, "time": 120, "qs": t["p2"]["qs"]}, "answer": {"value": ""}, "expl": None})
    items.append({"type": "speak", "prompt": t["p3"]["statement"], "content": {"part": "3", "audio": f"{A}s{n}-p3.mp3", "prep": 60, "time": 120,
                  "for": t["p3"]["for"], "against": t["p3"]["against"]}, "answer": {"value": ""}, "expl": None})
    return {"section": "speaking", "n": n, "title": t["title"], "level": "upper", "duration": 15,
            "content": {"format": "cefr", "intro": f"{A}s-intro.mp3",
                        "p12": {"topic": t["p12"]["topic"], "pics": [None, None], "alt": t["p12"]["pics"]},
                        "p2": {"pic": None, "alt": t["p2"]["pic"]}},
            "items": items}

def all_tests():
    out = []
    out += [listening(i + 1, t) for i, t in enumerate(LISTENING)]
    out += [reading(i + 1, t) for i, t in enumerate(READING)]
    out += [writing(i + 1, t) for i, t in enumerate(WRITING)]
    out += [speaking(i + 1, t) for i, t in enumerate(SPEAKING)]
    return out

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "json"
    if cmd == "json": print(json.dumps(all_tests(), ensure_ascii=False, separators=(",", ":")))
    elif cmd == "audio":
        print(json.dumps({"speaking": [k for i, t in enumerate(SPEAKING) for k in speaking_keys(i + 1, t)]}, ensure_ascii=False))
