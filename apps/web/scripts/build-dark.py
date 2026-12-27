"""styles.css dan qorong'i mavzu (dark mode) uchun theme-dark.css yasaydi.
Har bir och fon, qora matn va och chiziq rangini mos qorong'i rangga almashtiradi.
Ishlatish: python3 scripts/build-dark.py  (styles.css o'zgarganda qayta ishga tushiring)"""
import colorsys, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "src"
css = (ROOT / "styles.css").read_text()
css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)

HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
NAMED = {"white": "#ffffff", "black": "#000000"}

def rgb(h):
    h = h.lstrip("#")
    if len(h) == 3: h = "".join(c * 2 for c in h)
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]

def to_hex(r, g, b): return "#%02X%02X%02X" % tuple(round(max(0, min(1, x)) * 255) for x in (r, g, b))

def lum(c): r, g, b = c; return .2126 * r + .7152 * g + .0722 * b

def surface(c):
    """Och fon -> qorong'i fon. Rangsiz bo'lsa kulrang, rangli bo'lsa o'sha tusdagi to'q rang."""
    h, l, s = colorsys.rgb_to_hls(*c)
    if max(c) - min(c) < .05 or l > .985:
        # oq -> karta, juda och kulrang -> sahifa foni, sal to'qroq kulrang -> ko'tarilgan qatlam
        if l > .995: return "#17191F"
        if l > .965: return "#0F1115"
        return "#22252D"
    return to_hex(*colorsys.hls_to_rgb(h, .16 + (1 - l) * .6, min(s, .55)))

def text(c):
    """To'q matn -> och matn (yorqinlikni teskari aylantiramiz)."""
    h, l, s = colorsys.rgb_to_hls(*c)
    if s > .35 and l > .2: return None          # rangli matn (ko'k, yashil) o'zgarmaydi
    return to_hex(*colorsys.hls_to_rgb(h, min(.94, 1 - l * .85), s * .3))

def line(c):
    h, l, s = colorsys.rgb_to_hls(*c)
    return "#2C3039" if max(c) - min(c) < .08 else to_hex(*colorsys.hls_to_rgb(h, .3, min(s, .45)))

BG_PROPS = ("background", "background-color", "--wash", "--card", "--bg", "fill")
TEXT_PROPS = ("color", "--ink", "--slate", "--muted", "caret-color")
LINE_PROPS = ("border", "border-color", "border-top", "border-bottom", "border-left", "border-right", "border-top-color",
              "border-bottom-color", "outline", "--rule", "--line", "box-shadow")

def convert(prop, value):
    prop = prop.strip().lower()
    if "gradient" in value and prop.startswith("background"):
        # faqat och tusli gradientlarni (manzaralar) almashtiramiz, rangli tugmalar qoladi
        cols = [rgb(x) for x in HEX.findall(value)]
        if cols and all(lum(c) > .8 for c in cols):
            return HEX.sub(lambda m: surface(rgb(m.group())), value)
        return None
    v = value
    for k, hx in NAMED.items(): v = re.sub(rf"\b{k}\b", hx, v)
    found = HEX.findall(v)
    if not found: return None
    changed = False
    def rep(m):
        nonlocal changed
        c = rgb(m.group())
        L = lum(c)
        out = None
        if prop in BG_PROPS or prop == "background":
            if L > .78: out = surface(c)
        elif prop in TEXT_PROPS:
            if L < .45: out = text(c)
        elif prop in LINE_PROPS or prop.startswith("border"):
            if L > .78: out = line(c)
        if out: changed = True; return out
        return m.group()
    v = HEX.sub(rep, v)
    return v if changed else None

out = []
def walk(block, wrap=None):
    i = 0
    while i < len(block):
        j = block.find("{", i)
        if j < 0: break
        head = block[i:j].strip()
        depth, k = 1, j + 1
        while depth and k < len(block):
            depth += {"{": 1, "}": -1}.get(block[k], 0); k += 1
        body = block[j + 1:k - 1]
        i = k
        if head.startswith("@media") or head.startswith("@supports"):
            walk(body, head); continue
        if head.startswith("@"): continue
        decls, changed = [], False
        for d in body.split(";"):
            if ":" not in d: continue
            p, val = d.split(":", 1)
            prop = p.strip().lower()
            if not (prop in BG_PROPS or prop in TEXT_PROPS or prop in LINE_PROPS or prop.startswith("border") or prop.startswith("background")):
                continue
            nv = convert(p, val.strip())
            if nv: changed = True
            # O'zgarmagan rang ham qayta yoziladi: aks holda yuqoridagi umumiy qoida ustun kelib qoladi
            if HEX.search(val) or "gradient" in val or "var(" in val or "rgb" in val or "hsl" in val or "color-mix" in val or re.search(r"\b(white|black|transparent|none)\b", val):
                decls.append(f"{p.strip()}: {nv or val.strip()}")
        if not decls: continue
        sels = []
        for sel in head.split(","):
            sel = sel.strip()
            if sel in (":root", "html"): sels.append('html[data-theme="dark"]')
            elif sel == "body": sels.append('html[data-theme="dark"] body')
            else: sels.append(f'html[data-theme="dark"] {sel}')
        rule = f'{", ".join(sels)} {{ {"; ".join(decls)}; }}'
        out.append(f"{wrap} {{ {rule} }}" if wrap else rule)

walk(css)
extra = """
/* Qo'lda: umumiy fon, rasmlar va manzaralar */
html[data-theme="dark"] { color-scheme: dark; }
html[data-theme="dark"] body { background: #0F1115; color: #E8EAF0; }
html[data-theme="dark"] .sc { filter: brightness(.42) saturate(.85); }
html[data-theme="dark"] .vt-mic { background: #E8EAF0; color: #0F1115; }
html[data-theme="dark"] .vt-mic.listening { background: #12A150; color: #fff; }
html[data-theme="dark"] .avatar-btn { background: #E8EAF0; color: #0F1115; }
html[data-theme="dark"] .hdr { background: rgba(23,25,31,.92); }
/* SAT imtihon oynasi: --sat-ink o'zgaruvchisi avtomatik aylanmaydi */
html[data-theme="dark"] .sat { --sat-ink: #E6E8EC; --sat: #0D9488; }
html[data-theme="dark"] .sat-qnum, html[data-theme="dark"] .sat-qnav, html[data-theme="dark"] .sat-legend i.cur { color: #0F1115; }
html[data-theme="dark"] .sat-btn.ghost, html[data-theme="dark"] .sat-tool:hover, html[data-theme="dark"] .sat-tool.on { color: #5EEAD4; }
html[data-theme="dark"] .sat-btn.ghost { box-shadow: inset 0 0 0 2px #5EEAD4; }
html[data-theme="dark"] .sat-opt.on { border-color: #5EEAD4; box-shadow: inset 0 0 0 1px #5EEAD4; }
html[data-theme="dark"] .sat-mark.on, html[data-theme="dark"] .sat-timer.warn span { color: #F87171; }
/* Milliy sertifikat: Mavzular (to'q ko'k rang qorong'ida ochroq) */
html[data-theme="dark"] .msm-kicker, html[data-theme="dark"] .msm-chn, html[data-theme="dark"] .msm-code, html[data-theme="dark"] .msm-crumbs a, html[data-theme="dark"] .msm-exn, html[data-theme="dark"] .msm-link, html[data-theme="dark"] .msm-next-go, html[data-theme="dark"] .msm-score b { color: #93B4FF; }
html[data-theme="dark"] .msm-bar i { background: #5B83F0; }
html[data-theme="dark"] .msm-rule { border-left-color: #5B83F0; }
html[data-theme="dark"] .msm-btn.ghost { color: #93B4FF; box-shadow: inset 0 0 0 2px #93B4FF; }
html[data-theme="dark"] .msm-opt.on { border-color: #93B4FF; }
html[data-theme="dark"] .mmk-format b, html[data-theme="dark"] .mmk-big b, html[data-theme="dark"] .mmk-num, html[data-theme="dark"] .mmk-timer { color: #A8C2FF; }
html[data-theme="dark"] .mmk-num, html[data-theme="dark"] .mmk-timer, html[data-theme="dark"] .mmk-bar { background: #1E2740; }
html[data-theme="dark"] .mmk-timer.warn { background: #3A1C1C; color: #FDA29B; }
html[data-theme="dark"] .mmk-bar i { background: #6F95FF; }
html[data-theme="dark"] .mmk-stem { background: #1C2030; }
html[data-theme="dark"] .mmk-part.ok { background: #0F2A1C; border-color: #2E9E5E; }
html[data-theme="dark"] .mmk-part.bad { background: #2E1717; border-color: #D9534F; }
html[data-theme="dark"] .mmk-dot.done { background: #3557C8; border-color: #3557C8; }
html[data-theme="dark"] .mmk-dot.alt:not(.done) { border-color: #5B6FA8; }
html[data-theme="dark"] .mmk-tag.ok { background: #0F2A1C; color: #6CE9A6; }
html[data-theme="dark"] .mmk-tag.bad { background: #2E1717; color: #FDA29B; }
html[data-theme="dark"] .mmk-best, html[data-theme="dark"] .mmk-reward { color: #6CE9A6; }
html[data-theme="dark"] .msm-fb.ok b, html[data-theme="dark"] .msm-saved { color: #4ADE80; } html[data-theme="dark"] .msm-fb.bad b { color: #F87171; }
/* SAT Daily */
html[data-theme="dark"] .sd-btn.ghost { color: #5EEAD4; box-shadow: inset 0 0 0 2px #5EEAD4; }
html[data-theme="dark"] .sd-facts b, html[data-theme="dark"] .sd-score { color: #5EEAD4; }
html[data-theme="dark"] .sd-fb.ok b, html[data-theme="dark"] .sd-verdict.ok, html[data-theme="dark"] .sd-opt.right .sd-mark { color: #4ADE80; }
html[data-theme="dark"] .sd-fb.bad b, html[data-theme="dark"] .sd-verdict.bad, html[data-theme="dark"] .sd-opt.wrongpick .sd-mark, html[data-theme="dark"] .sd-err { color: #F87171; }
html[data-theme="dark"] .sd-opt.on, html[data-theme="dark"] .sd-dot.cur { border-color: #2DD4BF; }
html[data-theme="dark"] input, html[data-theme="dark"] textarea, html[data-theme="dark"] select { background-color: #17191F; color: #E8EAF0; }
html[data-theme="dark"] .week-num { fill: #E8EAF0; }
html[data-theme="dark"] .shp-pill.shp-play, html[data-theme="dark"] .sh-add, html[data-theme="dark"] .sh-chips button.on, html[data-theme="dark"] .shp-toast { background: #E8EAF0; color: #0F1115; }
html[data-theme="dark"] .sh-add.ghost { background: #22252D; color: #E8EAF0; }
html[data-theme="dark"] .shp-line { color: #7C8292; } html[data-theme="dark"] .shp-line.past { color: #4A4F5C; } html[data-theme="dark"] .shp-line.on { color: #7FA0FF; }
html[data-theme="dark"] .os-top { background: rgba(15,17,21,.92); }
html[data-theme="dark"] .os-foot { background: linear-gradient(to top, #0F1115 72%, rgba(15,17,21,0)); }
html[data-theme="dark"] .os-msg.ai p, html[data-theme="dark"] .os-line code, html[data-theme="dark"] .os-mock-tip, html[data-theme="dark"] .os-hw { background: #22252D; color: #E8EAF0; }
html[data-theme="dark"] .pk-bar { background: linear-gradient(to top, #0F1115 70%, rgba(15,17,21,0)); }
html[data-theme="dark"] .sx-dots span.on { background: #fff; }
html[data-theme="dark"] .sx-tap { background: #E8EAF0; }
html[data-theme="dark"] .sx-chip, html[data-theme="dark"] .sx-word, html[data-theme="dark"] .sx-sub { color: #fff; }
html[data-theme="dark"] .sx-sub { color: rgba(255,255,255,.82); }
html[data-theme="dark"] .de { --mist: #0F1115; --road: #262A33; --lbl: #0F1115; }
html[data-theme="dark"] .de-label { color: #D6D8DE; }
html[data-theme="dark"] .de-label.locked { color: #80869A; }
html[data-theme="dark"] .de-road-dash { stroke: #3A3F4B; }
html[data-theme="dark"] .de-banner { box-shadow: 0 8px 22px -14px rgba(0,0,0,.8); }
html[data-theme="dark"] .sk-target { color: #4ADE80; background: rgba(18,161,80,.16); }
html[data-theme="dark"] .ls-foot.ok { background: #143D1E; } html[data-theme="dark"] .ls-foot.bad { background: #47181B; }
html[data-theme="dark"] .ls-foot.ok .ls-fb-ico, html[data-theme="dark"] .ls-foot.bad .ls-fb-ico { background: #0F1115; }
"""
(ROOT / "theme-dark.css").write_text("/* build-dark.py yasagan fayl, qo'lda tahrirlamang */\n" + "\n".join(out) + "\n" + extra)
print(len(out), "rules")
