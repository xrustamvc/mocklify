"""IELTS Full Mock yozish uchun yordamchilar. Har bir mock alohida faylda (m01.py, m02.py ...) MOCK = mock(...) ko'rinishida.
Savollar raqamlari avtomatik (Listening 1–40, Reading 1–40)."""

ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"]
LET = "ABCDEFGHIJ"


# ───────── Listening ─────────
def part(n, title, context, voices, names, lines, groups, form=None):
    return dict(part=n, title=title, context=context, voices=voices, names=names, lines=lines, groups=groups, form=form)

def form(form_title, items, words="ONE WORD AND/OR A NUMBER", kind="form", instr=None):
    """items: (prompt '______' bilan, [qabul qilinadigan javoblar], izoh)"""
    return dict(kind="form", form=form_title, words=words, items=items,
                instr=instr or f"Complete the {'notes' if kind == 'notes' else 'table' if kind == 'table' else 'form'} below. Write {words} for each answer.")

def mcq(items, n_opts=3, instr=None):
    """items: (savol, [variantlar], to'g'ri indeks, izoh)"""
    return dict(kind="mcq", items=items, instr=instr or f"Choose the correct letter, {', '.join(LET[:n_opts - 1])} or {LET[n_opts - 1]}.")

def lmap(title, spec, letters, items):
    """Map/plan labelling: items: (joy nomi, harf, izoh)"""
    return dict(kind="map", title=title, spec=spec, letters=list(letters), items=items,
                instr=f"Label the map below. Write the correct letter, {letters[0]}–{letters[-1]}, next to Questions {{a}}–{{b}}.")

def match(box_title, box, items, instr):
    """box: [(harf, matn)], items: (savol, harf, izoh)"""
    return dict(kind="match", box_title=box_title, box=box, items=items, instr=instr)


# ───────── Reading ─────────
def passage(title, paragraphs, groups, subtitle=None, glossary=None):
    return dict(title=title, subtitle=subtitle, paragraphs=paragraphs, groups=groups, glossary=glossary)

def tfng(items, yn=False):
    opts = ["YES", "NO", "NOT GIVEN"] if yn else ["TRUE", "FALSE", "NOT GIVEN"]
    instr = ("Do the following statements agree with the claims of the writer? Write YES if the statement agrees with the claims of the writer, "
             "NO if the statement contradicts the claims of the writer, NOT GIVEN if it is impossible to say what the writer thinks about this.") if yn else \
            ("Do the following statements agree with the information given in the reading passage? Write TRUE if the statement agrees with the information, "
             "FALSE if the statement contradicts the information, NOT GIVEN if there is no information on this.")
    return dict(kind="choice", opts=opts, items=items, instr=instr)

def headings(heads, items):
    """heads: [matn...] (rim raqamlari avtomatik), items: (paragraf harfi, rim raqami, izoh)"""
    box = [(ROMAN[i], h) for i, h in enumerate(heads)]
    return dict(kind="choice", opts=[r for r, _ in box], box_title="List of Headings", box=box,
                items=[(f"Paragraph {p}", a, e) for p, a, e in items],
                instr="The reading passage has several paragraphs. Choose the correct heading for each paragraph from the list of headings below.")

def matchinfo(letters, items):
    return dict(kind="choice", opts=list(letters), items=items,
                instr=f"The reading passage has paragraphs {letters[0]}–{letters[-1]}. Which paragraph contains the following information? NB You may use any letter more than once.")

def features(box_title, box, items, instr):
    return dict(kind="choice", opts=[k for k, _ in box], box_title=box_title, box=box, items=items, instr=instr)

def complete(items, words="NO MORE THAN TWO WORDS", what="sentences", instr=None):
    return dict(kind="fill", items=items, instr=instr or f"Complete the {what} below. Choose {words} from the passage for each answer.")

def rmcq(items):
    return dict(kind="mcq", items=items, instr="Choose the correct letter, A, B, C or D.")


def mock(n, listening, reading, writing, speaking):
    return dict(n=n, listening=listening, reading=reading, writing=writing, speaking=speaking)


# ───────── JSON (import_ielts_mock uchun) ─────────
def _range(a, b):
    return f"Questions {a}–{b}" if b > a else f"Question {a}"

def build(m):
    n = m["n"]; L = m["listening"]
    items, parts, scripts, num, gid = [], [], [], 0, 0
    for p in L["parts"]:
        parts.append({"part": p["part"], "title": p["title"], "context": p["context"], "audio": f"/audio/ielts-mock/{n}-{p['part']}.mp3", "names": p["names"]})
        scripts.append([p["part"], [[w, t] for w, t in p["lines"]]])
        for g in p["groups"]:
            gid += 1; a = num + 1; b = num + len(g["items"])
            grp = {"id": gid, "part": p["part"], "kind": g["kind"], "title": _range(a, b),
                   "instructions": g["instr"].replace("{a}", str(a)).replace("{b}", str(b))}
            if g["kind"] == "form": grp["form"] = g["form"]
            if g["kind"] == "map": grp.update(map=g["spec"], letters=g["letters"], form=g["title"])
            if g.get("box"): grp["box"] = {"title": g.get("box_title"), "items": [list(x) for x in g["box"]]}
            for it in g["items"]:
                num += 1
                if g["kind"] == "form":
                    pr, acc, ex = it
                    items.append({"type": "fill_blank", "prompt": pr, "content": {"number": num, "words": g["words"], "group": grp},
                                  "answer": {"value": acc[0], "accepted": acc}, "explanation": ex})
                elif g["kind"] == "mcq":
                    q, o, k, ex = it
                    items.append({"type": "multiple_choice", "prompt": q, "content": {"number": num, "options": o, "letters": True, "group": grp},
                                  "answer": {"value": o[k]}, "explanation": ex})
                else:  # map / match: javob harf
                    q, k, ex = it
                    letters = g["letters"] if g["kind"] == "map" else [x for x, _ in g["box"]]
                    items.append({"type": "multiple_choice", "prompt": q, "content": {"number": num, "options": letters, "group": grp},
                                  "answer": {"value": k}, "explanation": ex})
    assert num == 40, f"mock {n} listening has {num} questions"
    listening = {"title": L["title"], "parts": parts, "scripts": scripts, "items": items}

    passages, num, gid = [], 0, 0
    for pi, P in enumerate(m["reading"]["passages"]):
        its = []
        for g in P["groups"]:
            gid += 1; a = num + 1; b = num + len(g["items"])
            grp = {"id": gid, "kind": g["kind"], "title": _range(a, b), "instructions": g["instr"]}
            if g.get("box"): grp["box"] = {"title": g.get("box_title"), "items": [list(x) for x in g["box"]]}
            for it in g["items"]:
                num += 1
                if g["kind"] == "fill":
                    pr, acc, ex = it
                    its.append({"type": "fill_blank", "prompt": pr, "content": {"number": num, "group": grp},
                                "answer": {"value": acc[0], "accepted": acc}, "explanation": ex})
                elif g["kind"] == "mcq":
                    q, o, k, ex = it
                    its.append({"type": "multiple_choice", "prompt": q, "content": {"number": num, "options": o, "letters": True, "group": grp},
                                "answer": {"value": o[k]}, "explanation": ex})
                else:
                    q, k, ex = it
                    assert k in g["opts"], (n, q, k)
                    its.append({"type": "multiple_choice", "prompt": q, "content": {"number": num, "options": g["opts"], "group": grp},
                                "answer": {"value": k}, "explanation": ex})
        passages.append({"title": P["title"], "subtitle": P.get("subtitle"), "glossary": P.get("glossary"),
                         "paragraphs": [{"label": l, "text": t} for l, t in P["paragraphs"]], "items": its})
    assert num == 40, f"mock {n} reading has {num} questions"
    reading = {"title": m["reading"]["title"], "passages": passages}
    S = m["speaking"]
    speaking = {"title": S["title"], "audio": f"/audio/speaking-mock/{n}/", "p1": S["p1"], "p2": S["p2"], "p3": S["p3"]}
    return {"n": n, "listening": listening, "reading": reading, "writing": m["writing"], "speaking": speaking}
