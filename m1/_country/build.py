"""Build one country demo of Module 1 (Vibe Checking the Web) from the Thailand build m1/th (same engine, Stage A standard).
usage:  python3 m1/_country/build.py <cc> <lang> [<out subdir>]
  cc    country (br kh id la my mm ph sg tl vn); stories in m1/_country/stories.py, pictures/overlays/local lines in content_<cc>.py
  lang  second language: M0 pack m0/_country/lang_<lang>.py (+ M1 lines in m1/_country/tr_<lang>.json); id uses the m0/id build
  out   optional subfolder when a country offers two second languages (Singapore: sg/ms, sg/zh)
Never writes into m0/ or m1/th/. English voice-over: Kokoro (m1/_country/tts.py). Second language: device voice (menu kept)."""
import json, re, sys, shutil, pathlib, importlib
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TH = ROOT / "m1/th"
sys.path[:0] = [str(HERE)]
import stories as ST, generic as G, m0dict   # noqa: E402

CC, LANG = sys.argv[1], sys.argv[2]
SUB = sys.argv[3] if len(sys.argv) > 3 else ""
C = importlib.import_module(f"content_{CC}")
S = ST.S[CC]
OUT = ROOT / "m1" / CC / SUB if SUB else ROOT / "m1" / CC
NB = lambda t: t.replace("[", "").replace("]", "")
js = lambda o: json.dumps(o, ensure_ascii=False)
PARTS = ("pretest", "lesson", "posttest")

D0, L = m0dict.m0_dict(LANG)
DICT = dict(D0)
LANG_RX = "th|thai|ไทย|ภาษาไทย|id|indonesian|bahasa indonesia|ms|malay|bahasa melayu|fil|filipino|tagalog|vi|vietnamese|tiếng việt|my|burmese|myanmar|lo|lao|tet|tetum|zh|chinese|中文|km|khmer|ខ្មែរ|ភាសាខ្មែរ"   # same list as the M0 country add-on

def _story_tr():
    f = HERE / "tr_src" / f"{CC}_{LANG}.py"; c = HERE / "tr_src" / f"common_{LANG}.py"
    if not f.exists(): return C.LOCAL.get(LANG, {})
    T = {}
    for x in (c, f):   # lines shared by every country in this language, then the country's own lines
        if x.exists(): g = {}; exec(x.read_text(), g); T.update(g["T"])
    import story_lines
    miss = [t for t in story_lines.lines(CC) if t not in T]
    assert not miss, ("story lines without translation", miss[:5])
    return T


LOC_T = _story_tr()
TR = json.loads((HERE / f"tr_{LANG}.json").read_text()) if (HERE / f"tr_{LANG}.json").exists() else {}
DICT.update({k.replace("{HELP}", C.HELP): v.replace("{HELP}", NB(LOC_T.get(C.HELP, C.HELP))) for k, v in TR.items() if k != "__pat"})
DICT.update({NB(k): NB(v) for k, v in list(DICT.items()) if "[" in k})
LOC = LOC_T
DICT.update({NB(k): NB(v) for k, v in LOC.items()})   # local words are bracketed in the source table only; never on screen
DICT.update({k: NB(v) for k, v in LOC.items()})
DICT = {k: NB(v) for k, v in DICT.items()}   # values never show [brackets]
if "Tap the red-boxed control" in DICT: DICT[DICT["Tap the red-boxed control"]] = DICT["Tap the red-boxed control"]   # label is translated twice by the tutorial
for i in (1, 2, 3):   # three-slide stories: "Story, part 1 of 3" from the "of 4" line
    t = DICT.get(f"Story, part {i} of 4")
    if t: k = t.rfind("4"); DICT[f"Story, part {i} of 3"] = t[:k] + "3" + t[k + 1:]
_F = {k: NB(C.FACT[k]) for k in C.FACT}
if all(_F[k] in DICT for k in _F) and "Card 2 answer" in DICT:   # card 2 composites read by screen readers
    DICT[f"{_F['big']}. {_F['a']}"] = f"{DICT[_F['big']]}. {DICT[_F['a']]}"
    DICT[f"Card 2 answer: {_F['big']}. {_F['a']} {_F['src']}"] = f"{DICT['Card 2 answer']}: {DICT[_F['big']]}. {DICT[_F['a']]} {DICT[_F['src']]}"


def norm(s): return re.sub(r"[\s.!?…:;,]+$", "", re.sub(r"\s+", " ", s).strip()).lower()


def sents(t):
    t = re.sub(r"\s+", " ", t).strip(); t = re.sub(r'([.!?…]["”’)]*)\s+', "\\1\x01", t)
    return [x.strip() for x in t.split("\x01") if x.strip()]


def to_l2(t, DN):
    """Second-language text for an English voice-over line: whole line, else the shortest cover of its sentences by dictionary lines
    (one line may hold several sentences), the text patterns, "Label: text" and comma lists (screen = voice)."""
    P = [(re.compile(a), b) for a, b in pats()]

    def piece(x):
        n = norm(x)
        if n in DN: return DN[n]
        if re.fullmatch(r"[\d.\s]+", x): return x
        for rx, b in P:
            m = rx.match(re.sub(r"[.!?]$", "", x.strip()))
            if m: return re.sub(r"\$(\d)", lambda g: m.group(int(g.group(1))), b)
        if ": " in x:
            a, b = x.split(": ", 1); ta, tb = piece(a), piece(b)
            if ta and tb: return ta.rstrip(":：") + ": " + tb
        if ", " in x and len(x) < 240:
            parts = [piece(y) for y in x.rstrip(".").split(", ")]
            if all(parts): return ", ".join(parts)
        return None

    if piece(t): return piece(t)
    S = sents(t); best = [None] * (len(S) + 1); best[0] = []
    for i in range(1, len(S) + 1):
        for j in range(i):
            if best[j] is None: continue
            x = piece(" ".join(S[j:i]))
            if x and (best[i] is None or len(best[j]) + 1 < len(best[i])): best[i] = best[j] + [x]
    return getattr(L, "JOIN", " ").join(best[-1]) if best[-1] else None


def jblock(s, key):
    i = s.index(key) + len(key); o, j = json.JSONDecoder().raw_decode(s[i:]); return o, i, i + j


def setj(s, key, o):
    _, i, j = jblock(s, key); return s[:i] + js(o) + s[j:]


def rep(s, a, b, n=1):
    assert s.count(a) >= 1, a[:80]
    return s.replace(a, b, n)


# ---------- overlays: python data -> the engine's IDC/tagname calls ----------
def ov_js(slide):
    out = []
    if slide.get("pin"):
        x, y, t = slide["pin"]; out.append(f'ov.appendChild(D(txt("div", "tagname", "left:{x}px;top:{y}px", {js(t)}), .1));')
    for x, y, w, d, items in slide.get("cards", []):
        out.append(f"IDC(ov, {x}, {y}, {w}, {d}, {js(items)});")
    return "ov => { " + " ".join(out) + " }"


def ovs(slides): return "[\n    " + ",\n    ".join(ov_js(x) for x in slides) + "\n  ]"


# ---------- English text of the stories ----------
def kq(part):
    q = ST.Q_TILO if part == "pretest" else ST.Q_MOPI
    o = S["pre_q" if part == "pretest" else "post_q"]; f = S["pre_fb" if part == "pretest" else "post_fb"]
    return {"question": q, "options": [{"score": i, "text": t} for i, t in enumerate(o)],
            "feedback": {str(i): {"pill": p, "head": h, "body": b} for i, (p, h, b) in enumerate(f)}}


def narr_story(part):
    N = {}
    if part == "lesson":
        for i, t in enumerate(S["lesson"]): N[f"st{i + 1}"] = NB(t)
        return N
    for i, t in enumerate(S["pre" if part == "pretest" else "post"]): N[f"story{i + 1}"] = NB(t)
    K = kq(part)
    N["kq"] = K["question"] + " " + " ".join(f"{'ABC'[i]}. {NB(o['text'])}" for i, o in enumerate(K["options"]))
    for k, f in K["feedback"].items():
        N["kfb" + k] = " ".join([f["pill"] if f["pill"][-1] in ".!?" else f["pill"] + ".", f["head"], NB(f["body"])])
    return N


def fact_card(s):
    F, i, j = jblock(s, "const FUNFACTS = ")
    old = dict(F[1]); F[1] = dict(C.FACT)
    return s[:i] + js(F) + s[j:], old


def localize(s, part):
    s = G.apply(s, C.HELP)
    if part in ("pretest", "posttest"):
        key = "pre" if part == "pretest" else "post"
        st = S[key]
        s = setj(s, "const STORY = ", st)
        s = setj(s, "const STORY_ALT = ", C.ALT[key])
        s = setj(s, "const STORY_UI = ", {"slides": [[] for _ in st]})
        s = setj(s, "const K = ", kq(part))
        i = s.index("const buildOverlay = "); j = s.index("\n  ];\n", i) + 6
        s = s[:i] + "const buildOverlay = " + ovs(C.OV[key]) + ";\n" + s[j:]
        s = rep(s, 'go("story4"), 34);', 'go("story" + STORY.length), 34);')
    else:
        s = setj(s, "const STORY = ", [{"text": t, "alt": a} for t, a in zip(S["lesson"], C.ALT["lesson"])])
        i = s.index("const LOV = "); j = s.index("\n  ];\n", i) + 6
        s = s[:i] + "const LOV = " + ovs(C.OV["lesson"]) + ";\n" + s[j:]
        s, old = fact_card(s)
        # Thai-baked design cards: every language shows the English picture (text is not baked for other languages)
        s = re.sub(r'"img/(f_[a-z]+)_th(_a)?\.webp"', lambda m: f'"img/{m.group(1)}{m.group(2) or ""}.webp"', s)
    # Thai literals of the engine -> second language (same replacements as m0/_country/build.py)
    s = rep(s, 'DT = { Monday: "วันจันทร์", Tuesday: "วันอังคาร", Wednesday: "วันพุธ", Thursday: "วันพฤหัสบดี", Friday: "วันศุกร์" };', "DT = " + js(L.DAYS) + ";")
    s = rep(s, 'CNT = { chosen: "เลือกแล้ว", found: "เจอแล้ว", placed: "วางแล้ว", explored: "สำรวจแล้ว" };', "CNT = " + js(L.CNT) + ";")
    i = s.index("  const ORD = { first: 1,") if "  const ORD = { first: 1," in s else s.index("  const ORD = {")
    j = s.index("\"ส่วน\"]];\n", i) + len("\"ส่วน\"]];\n")
    s = s[:i] + L.PAT_JS + s[j:]
    s = s.replace('"คะแนนแบบทดสอบหลังเรียน: " + t + " จาก 4"', js(L.POST_SCORE).replace("{n}", '" + t + "'))
    R, i, j = jblock(s, "const RD = "); R["tr"] = {}; R["vt"] = L.VT; s = s[:i] + js(R) + s[j:]
    s = s.replace('<script src="tr_extra.js', f'<script>window.TDWI_L2 = "{L.CODE}";</script>\n<script src="tr_extra.js', 1)
    s = re.sub(r"<title>M1 ([^<]*?)Thailand", lambda m: f"<title>M1 {m.group(1)}{C.COUNTRY}", s)
    return s


def narration(s, part, base):
    """English voice-over: stories from the approved table; every other line keeps the Thailand wording (with the generic changes)."""
    N, i, j = jblock(s, "const NARR = ")
    for k, v in N.items():
        e = v["en"]
        for a, b in G.SUBS: e = e.replace(NB(a), NB(b.replace("{HELP}", C.HELP)))
        v["en"] = e
    for k in [k for k in N if re.fullmatch(r"story\d|st\d", k)]: N.pop(k)
    for k, t in narr_story(part).items(): N.setdefault(k, {})["en"] = t
    DN = {norm(k): v for k, v in DICT.items()}
    miss = []
    for k, n in N.items():
        t = to_l2(n["en"], DN); n["th"] = t or n["en"]
        if not t: miss.append(k)
    changed = [k for k, n in N.items() if base.get(k, {}).get("en") != n["en"]]
    return s[:i] + js(N) + s[j:], miss, changed


def face(f, pre="fonts/"):
    return '@font-face { font-family: "TDWIL2"; src: url("' + pre + f + '") format("woff2"); font-weight: 100 900; unicode-range: ' + L.FONT[1] + '; }'


def audio_tables(s, d):
    A = d / "audio"
    F = {l: sorted(f.stem for f in (A / l).glob("*.mp3")) for l in ("en", "th")}
    _, i, j = jblock(s, "const FILES = "); s = s[:i] + json.dumps(F) + s[j:]
    R, i, j = jblock(s, "const RD = ")
    for l in ("en", "th"): R[l] = {f.stem: 1 for f in sorted((A / l / "r").glob("*.mp3"))}
    return s[:i] + js(R) + s[j:]


def pats():
    """M1 patterns (Thai list) in the second language: M0's XPAT plus the M1-only ones in tr_<lang>.json under "__pat"."""
    P = [list(x) for x in L.XPAT] + TR.get("__pat", [])
    seen, out = set(), []
    for a, b in P:
        if a not in seen: seen.add(a); out.append([a, b])
    return out


def main():
    report = {}
    (OUT / "_src").mkdir(parents=True, exist_ok=True)
    if not (OUT / "_src/VERSION").exists(): (OUT / "_src/VERSION").write_text("20261230a\n")
    for part in PARTS:
        d = OUT / part
        if d.exists(): shutil.rmtree(d / "img"); shutil.rmtree(d / "fonts", ignore_errors=True)
        d.mkdir(parents=True, exist_ok=True)
        for sub in ("img", "fonts"): shutil.copytree(TH / part / sub, d / sub, dirs_exist_ok=True)
        (d / "audio/en/r").mkdir(parents=True, exist_ok=True); (d / "audio/th/r").mkdir(parents=True, exist_ok=True)
        for f in (TH / part / "img").glob("f_*_th*.webp"): (d / "img" / f.name).unlink(missing_ok=True)
        key = {"pretest": "pre", "lesson": "lesson", "posttest": "post"}[part]
        names = [f"s{i + 1}" for i in range(4)] if key != "lesson" else [f"con{i + 1}" for i in range(3)]
        for n in names: (d / "img" / f"{n}.webp").unlink(missing_ok=True)
        for n, src in zip(names, C.IMG[key]):
            src = ROOT / src
            im = __import__("PIL.Image").Image.open(src).convert("RGB")
            if abs(im.width / im.height - 16 / 9) > .02: im = fit169(im)
            im.save(d / "img" / f"{n}.webp", quality=82)
        base_s = (TH / part / "index.html").read_text()
        base, _, _ = jblock(base_s, "const NARR = ")
        s = localize(base_s, part)
        s, miss, changed = narration(s, part, base)
        if key != "lesson" and len(C.IMG[key]) == 3: s = s.replace(', "s4": "img/s4.webp"', "")
        # English recordings: reuse the Thailand files for unchanged lines; changed lines are re-recorded by tts.py
        for f in (TH / part / "audio/en").glob("*.mp3"):
            if f.stem not in changed and f.stem in base: shutil.copy(f, d / "audio/en" / f.name)
        rec_f = OUT / "_src" / f"rec_{part}.json"; rec = json.loads(rec_f.read_text()) if rec_f.exists() else {}   # text of each Kokoro recording (tts.py)
        N2, _, _ = jblock(s, "const NARR = ")
        for k in changed:
            f = d / "audio/en" / f"{k}.mp3"
            if f.exists() and rec.get(k) != N2[k]["en"]: f.unlink()
        for f in (d / "audio/en").glob("*.mp3"):
            if f.stem not in N2: f.unlink()
        for f in (TH / part / "audio/en/r").glob("*.mp3"):
            if not (d / "audio/en/r" / f.name).exists(): shutil.copy(f, d / "audio/en/r" / f.name)
        s = audio_tables(s, d)
        if hasattr(L, "FONT"):
            shutil.copy(ROOT / "m0/_country/fonts" / L.FONT[0], d / "fonts" / L.FONT[0])
            s = rep(s, '@font-face { font-family: "PJS"; src: url("fonts/pjs0.woff2")', face(L.FONT[0]) + ' @font-face { font-family: "PJS"; src: url("fonts/pjs0.woff2")')
            s = s.replace('font-family: "PJS", "Noto Sans Thai"', 'font-family: "PJS", "TDWIL2", "Noto Sans Thai"').replace('"PJS", Arial', '"PJS", "TDWIL2", Arial')
            s = re.sub(r'font-family: "PJS"(?!; src)(?=[;"])', 'font-family: "PJS", "TDWIL2"', s)
            if hasattr(L, "CSS"): s = rep(s, face(L.FONT[0]), face(L.FONT[0]) + " " + L.CSS)
        (d / "index.html").write_text(s)
        # the player sends ContentLang = the country language name ("Khmer", "Bahasa Indonesia" …): the Thai add-on only knew "Thai"
        a = (TH / part / "addon.js").read_text(); a = rep(a, 'const norm = v => /^(th|thai|ไทย|ภาษาไทย)$/i', 'const norm = v => /^(' + LANG_RX + ')$/i'); a = rep(a, 'endS.textContent = lang === "th" ? "จบหน้าจอนี้" : "End of screen";', 'endS.textContent = lang === "th" ? ((window.TDWI_EXTRA || {})["End of screen"] || "End of screen") : "End of screen";')   # Thai screen-reader text
        (d / "addon.js").write_text(a)
        (d / "tr_extra.js").write_text(
            f"/* {L.LABEL} for every English line on screen and in the voice-over ({C.COUNTRY}, Module 1; m0/_country/lang_{LANG}.py + m1/_country). Native review needed. */\n"
            "window.TDWI_EXTRA = " + json.dumps(DICT, ensure_ascii=False, indent=0) + ";\n"
            "window.TDWI_PAT = " + js(pats()) + ";\nwindow.TDWI_SEC = {};\nwindow.TDWI_BAKED = {};\n")
        report[part] = {"narr_without_l2": miss, "en_rerecord": changed}
        print("built", OUT.relative_to(ROOT), part, "| voice-over keys without", L.NAME, ":", miss, "| English to record:", changed)
    (OUT / "_src/build.json").write_text(json.dumps(report, indent=1))
    if not SUB or hasattr(C, "SIBLINGS"): shell()


def fit169(im):
    """Studio render that is not 16:9: centre it on a blurred, darkened fill of itself (same treatment as the M0 country scenes)."""
    from PIL import ImageFilter, ImageEnhance
    W, H = 1920, 1080; bg = im.copy().resize((W, H)).filter(ImageFilter.GaussianBlur(40)); bg = ImageEnhance.Brightness(bg).enhance(.85)
    r = min(W / im.width, H / im.height); fg = im.resize((round(im.width * r), round(im.height * r)))
    bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2)); return bg


def shell():
    """Player shell m1/<cc>/index.html: the Module 0 shell of the same country and language, retitled for Module 1."""
    src = ROOT / "m0" / CC / SUB / "index.html" if SUB else ROOT / "m0" / CC / "index.html"
    t = src.read_text()
    t = re.sub(r"(Digital You · [^\"<]*?)0(?=[\"<])", r"\g<1>1", t)
    t = t.replace("Module 0 (", "Module 1 (")
    t = re.sub(r'const V = "[^"]*";', f'const V = "{(OUT / "_src/VERSION").read_text().strip() if (OUT / "_src/VERSION").exists() else "1"}";', t)
    t = re.sub(r"filter\(k => /[^/]*/i\.test\(k\)\)", "filter(k => /tdwi_m1y|L1State/i.test(k))", t)
    if not re.search(r'data-au="' + re.escape(L.NAME) + '"', t):   # M0 shell dropped the second-language audio item: device voice reads it now
        a = '<button data-au="English" role="menuitemradio">English</button>'   # anchor in the audio menu (the first English item is the language menu)
        t = t.replace(a, a + '<button data-au="' + L.NAME + '" role="menuitemradio">' + L.LABEL + "</button>", 1)
    (OUT / "index.html").write_text(t)


if __name__ == "__main__":
    main()
