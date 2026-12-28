"""Build one country demo of Module 0 from the untouched Thailand web objects (same engine as m0/th, m0/id, m0/br).
usage:  python3 m0/_country/build.py <cc> <lang> [<out subdir>]
  cc    country folder under m0/ (my, sg, ph, vn, mm, la, tl); content in m0/<cc>/_src/content_<cc>.py
  lang  second-language pack m0/_country/lang_<lang>.py (ms, zh, fil, vi, my, lo, tet)
  out   optional subfolder, used when a country offers two second languages (Singapore: sg/ms, sg/zh)
Content module: stories, alt text, knowledge question, overlays, lesson activities, IMG sources and LOCAL[lang] (story lines in the
second language). Language pack: T (index into en_list.json, the course lines shared by every country), value names, days, read-aloud
grammar (PAT_JS), shell labels. Inside the engine the second language keeps the "th" slot name; window.TDWI_L2 sets the page language.
Second-language voice-over is added under audio/th when it exists; until then the shell offers English audio only."""
import json, re, sys, shutil, pathlib, importlib
HERE = pathlib.Path(__file__).resolve().parent
M0 = HERE.parent
sys.path[:0] = [str(M0 / "th/_src"), str(M0 / "id/_src"), str(HERE)]
import patch as P
from content_id import IDC
import rev1 as R1, rev1_tr as R1T

CC, LANG = sys.argv[1], sys.argv[2]
SUB = sys.argv[3] if len(sys.argv) > 3 else ""
sys.path.insert(0, str(M0 / CC / "_src"))
C = importlib.import_module(f"content_{CC}")
L = importlib.import_module(f"lang_{LANG}")
ROOT = P.ROOT
OUT = M0 / CC / SUB if SUB else M0 / CC
EN = json.loads((HERE / "en_list.json").read_text())
NB = lambda t: t.replace("[", "").replace("]", "")
js = lambda o: json.dumps(o, ensure_ascii=False)

DICT = {EN[int(i)]: v for i, v in L.T.items()}
LOC = C.LOCAL.get(LANG, {})
DICT.update({k: NB(v) for k, v in LOC.items()})   # local words are bracketed in the source table only; never on screen
DICT.update({NB(k): NB(v) for k, v in LOC.items() if "[" in k})
DICT.update(L.VT)
DICT.update({f"Looks like you prioritize {e}!": L.LOOKS.format(v=i) for e, i in L.VT.items()})
DICT.update({"On " + e: L.ON_DAY.format(d=i) for e, i in L.DAYS.items()})
DICT.update(R1T.lines(LANG, DICT))   # revision 1 lines (hub, myth/fact, new screens); story lines come from LOCAL
DICT = R1.dict_rev(DICT, LANG)
for i in (1, 2, 3):   # three-slide stories: "Story, part 1 of 3" from the "of 4" line
    t = DICT[f"Story, part {i} of 4"]; k = t.rfind("4"); DICT[f"Story, part {i} of 3"] = t[:k] + "3" + t[k + 1:]


def block(s, start, end, new):
    i = s.index(start); j = s.index(end, i) + len(end)
    return s[:i] + new + s[j:]


def norm(s): return re.sub(r"[\s.!?…:;,]+$", "", re.sub(r"\s+", " ", s).strip()).lower()


def sents(t):
    t = re.sub(r"\s+", " ", t).strip(); t = re.sub(r'([.!?…]["”’)]*)\s+', "\\1\x01", t)
    return [x.strip() for x in t.split("\x01") if x.strip()]


DN = {norm(k): v for k, v in DICT.items()}


def to_l2(t):
    """Second-language text for an English voice-over line, sentence by sentence, from the screen dictionary (screen = voice)."""
    if norm(t) in DN: return DN[norm(t)]
    out = [DN.get(norm(x)) for x in sents(t)]
    return (L.JOIN if hasattr(L, "JOIN") else " ").join(out) if all(out) else None


def narr_en(part):
    N = {}
    if part == "lesson":
        for i, t in enumerate(C.LESSON_STORY): N[f"st{i + 1}"] = NB(t)
        N.update(R1.narr_lesson(C)); N.update(R1.narr_myth(R1.MYTH_ITEMS))
        return N
    st, K = (C.PRE_STORY, C.PRE_K) if part == "pretest" else (C.POST_STORY, C.POST_K)
    for i, t in enumerate(st): N[f"story{i + 1}"] = NB(t)
    N["kq"] = K["question"] + " " + " ".join(f"{'ABC'[i]}. {o}" for i, o in enumerate(K["options"]))
    for i, (p, h, b) in enumerate(K["feedback"]): N[f"kfb{i}"] = " ".join([p if p[-1] in ".!?" else p + ".", h, b])
    return N


def localize(s, part):
    if part in ("pretest", "posttest"):
        st, alt, K, ov = (C.PRE_STORY, C.PRE_ALT, C.PRE_K, C.PRE_OV) if part == "pretest" else (C.POST_STORY, C.POST_ALT, C.POST_K, C.POST_OV)
        s = block(s, "const STORY = [", "\n];\n", "const STORY = " + js(st) + ";\n")
        s = block(s, "const STORY_ALT = [", "\n];\n", "const STORY_ALT = " + js(alt) + ";\n")
        k = {"question": K["question"], "options": [{"score": i, "text": o} for i, o in enumerate(K["options"])],
             "feedback": {str(i): {"pill": p, "head": h, "body": b} for i, (p, h, b) in enumerate(K["feedback"])}}
        s = block(s, "const K = {", "\n};\n", "const K = " + js(k) + ";\n")
        s = block(s, "  const buildOverlay = [", "\n  ];\n", IDC + "  const buildOverlay = " + ov + ";\n")
        if len(st) == 4: s = P.rep(s, '"s3": "img/s3.webp"', '"s3": "img/s3.webp", "s4": "img/s4.webp"')
    else:
        s = block(s, "const STORY = [", "\n];\n", "const STORY = " + js([{"text": t, "alt": a} for t, a in zip(C.LESSON_STORY, C.LESSON_ALT)]) + ";\n")
        s = block(s, "  const overlays = [", "\n  ];\n", IDC + "  const overlays = " + C.LESSON_OV + ";\n")
        for lid, t in C.RINGS_MOPI.items():
            s = re.sub(r'(\{ id: "' + lid + r'",[\s\S]*?mopi: )"[^"]*"', lambda m: m.group(1) + js(t), s, count=1)
        s = re.sub(r"  cards: \[ \{ t: \"Video-editing[\s\S]*?\],\n", "  cards: " + js([{"t": t, "a": a} for t, a in C.MARK_CARDS]) + ",\n", s, count=1)
        s = P.rep(s, 'ph: "e.g. Ask Mae for a quiet time after 10 pm"', "ph: " + js(C.PLAN_MOPI_PH))
        if len(C.LESSON_STORY) == 3:   # three story screens: st1-st3, then the web; the bridge keeps its id st5 (mark and pickMopi point to it)
            s = P.rep(s, 'const s = screen(storyIds[i], null, "Story, part " + (i + 1)); s._bgImg = IMG["st" + (i + 1)];',
                      'const NS = STORY.length, sid = i === NS ? "st5" : storyIds[i]; const s = screen(sid, null, "Story, part " + (i + 1)); s._bgImg = IMG[sid];')
            s = P.rep(s, "overlays[i](ov);", "overlays[i === NS ? 4 : i](ov);")
            s = P.rep(s, 'go(i === 0 ? "hub" : i === 4 ? "mark" : storyIds[i - 1])', 'go(i === 0 ? "hub" : i === NS ? "mark" : storyIds[i - 1])')
            s = P.rep(s, 'go(i < 3 ? storyIds[i + 1] : i === 3 ? "web" : "pickMopi")', 'go(i < NS - 1 ? storyIds[i + 1] : i === NS - 1 ? "web" : "pickMopi")')
            s = s.replace('"st3", "st4", "web"', '"st3", "web"').replace('"st3", "st4", "st5"', '"st3", "st5"')
    s = P.rep(s, 'DT = { Monday: "วันจันทร์", Tuesday: "วันอังคาร", Wednesday: "วันพุธ", Thursday: "วันพฤหัสบดี", Friday: "วันศุกร์" };',
              "DT = " + js(L.DAYS) + ";")
    s = P.rep(s, 'CNT = { chosen: "เลือกแล้ว", found: "เจอแล้ว", placed: "วางแล้ว", explored: "สำรวจแล้ว" };', "CNT = " + js(L.CNT) + ";")
    s = block(s, "  const ORD = { first: 1,", "\"ส่วน\"]];\n", L.PAT_JS)
    i = s.index("const RD = ") + 11; R, j = json.JSONDecoder().raw_decode(s[i:])
    R["tr"] = {}; R["vt"] = L.VT
    s = s[:i] + js(R) + s[i + j:]
    i = s.index("const NARR = ") + 13; N, j = json.JSONDecoder().raw_decode(s[i:])
    for k, t in narr_en(part).items(): N.setdefault(k, {})["en"] = t
    if part == "lesson" and len(C.LESSON_STORY) == 3: N.pop("st4", None)
    miss = []
    for k, n in N.items():
        t = to_l2(n["en"]); n["th"] = t or n["en"]
        if not t: miss.append(k)
    s = s[:i] + js(N) + s[i + j:]
    s = s.replace('<script src="tr_extra.js', f'<script>window.TDWI_L2 = "{L.CODE}";</script>\n<script src="tr_extra.js', 1)
    s = s.replace('"คะแนนแบบทดสอบหลังเรียน: " + t + " จาก 4"', js(L.POST_SCORE).replace("{n}", '" + t + "'))
    return s, miss


def face(f, pre="fonts/"):
    return '@font-face { font-family: "TDWIL2"; src: url("' + pre + f + '") format("woff2"); font-weight: 100 900; unicode-range: ' + L.FONT[1] + '; }'


IMGS = {"pretest": C.PRE_IMG, "lesson": C.LESSON_IMG, "posttest": C.POST_IMG}


def audio_tables(s, part):
    A = OUT / part / "audio"
    i = s.index("const FILES = ") + 14; F, j = json.JSONDecoder().raw_decode(s[i:])
    F = {l: sorted(f.stem for f in (A / l).glob("*.mp3")) for l in ("en", "th")}
    s = s[:i] + json.dumps(F) + s[i + j:]
    i = s.index("const RD = ") + 11; R, j = json.JSONDecoder().raw_decode(s[i:])
    for l in ("en", "th"): R[l] = {f.stem: 1 for f in sorted((A / l / "r").glob("*.mp3"))}
    return s[:i] + js(R) + s[i + j:]


def main():
    for part in ("pretest", "lesson", "posttest"):
        d = OUT / part
        if not d.exists():   # assets once: images, fonts, English audio; second-language audio goes under audio/th
            shutil.copytree(ROOT / "m0/th" / part, d, ignore=shutil.ignore_patterns("index.html", "index_cap.html", "tr_extra.js", "addon.js", "th"))
            (d / "audio/th/r").mkdir(parents=True, exist_ok=True)
            for k in [*narr_en(part), *(["st4"] if part == "lesson" else [])]: (d / "audio/en" / f"{k}.mp3").unlink(missing_ok=True)   # Thai-story recordings no longer match
        for name, src in IMGS[part].items():   # scenes: existing pictures (m0/...) or local edits in m0/<cc>/_src/scenes/
            src = M0 / CC / "_src/scenes" / src if "/" not in src else ROOT / src
            if src.suffix == ".webp": shutil.copy(src, d / "img" / (name + ".webp"))
            else: __import__("PIL.Image").Image.open(src).convert("RGB").save(d / "img" / (name + ".webp"), quality=82)
        s = P.orig(part); s = P.common(s)
        s = P.lesson(s) if part == "lesson" else P.prepost(s, part == "posttest")
        s = R1.lesson(s, C) if part == "lesson" else R1.prepost(s, part == "posttest")
        if part == "lesson": s = R1.add_images(s, d)
        s, miss = localize(s, part)
        s = s.replace("tr_extra.js?v=20261230", "tr_extra.js?v=20261226r3").replace("addon.js?v=20261230", "addon.js?v=20261226r3")   # new files after revision 1
        s = audio_tables(s, part)
        if hasattr(L, "FONT"):   # script font for the second language (subset Noto, OFL), used only for its unicode range
            shutil.copy(HERE / "fonts" / L.FONT[0], d / "fonts" / L.FONT[0])
            s = P.rep(s, '@font-face { font-family: "PJS"; src: url("fonts/pjs0.woff2")', face(L.FONT[0]) + ' @font-face { font-family: "PJS"; src: url("fonts/pjs0.woff2")')
            s = s.replace('font-family: "PJS", "Noto Sans Thai"', 'font-family: "PJS", "TDWIL2", "Noto Sans Thai"').replace('"PJS", Arial', '"PJS", "TDWIL2", Arial')   # own family: whole clusters fall back together
            s = re.sub(r'font-family: "PJS"(?!; src)(?=[;"])', 'font-family: "PJS", "TDWIL2"', s)
            if hasattr(L, "CSS"): s = P.rep(s, face(L.FONT[0]), face(L.FONT[0]) + " " + L.CSS)
        (d / "index.html").write_text(s)
        shutil.copy(ROOT / "m0/th/_src/addon.js", d / "addon.js")
        (d / "tr_extra.js").write_text(
            f"/* {L.LABEL} for every English line on screen and in the voice-over ({C.COUNTRY}; m0/_country/lang_{LANG}.py + m0/{CC}/_src). Native review needed. */\n"
            "window.TDWI_EXTRA = " + json.dumps(DICT, ensure_ascii=False, indent=0) + ";\n"
            "window.TDWI_PAT = " + js(L.XPAT) + ";\nwindow.TDWI_SEC = {};\n")
        print("built", OUT.relative_to(M0), part, f"| voice-over keys without {L.NAME}:", miss)
    if not SUB or hasattr(C, "SIBLINGS"): shell()


def shell(langs=None):
    """Player shell m0/<cc>/index.html: English + the second language(s); audio menu lists only languages with voice-over."""
    langs = langs or [(L, "")]
    t = (M0 / "br/index.html").read_text()
    t = t.replace("Module 0 (Brunei)", f"Module 0 ({C.COUNTRY})").replace("full Brunei course", f"full {C.COUNTRY} course")
    i = t.index("    th: { title:"); j = t.index("} };", i) + 1
    t = t[:i] + "    th: " + js({**L.SHELL, "intro": L.SHELL["intro"].format(country=C.COUNTRY_L.get(LANG, C.COUNTRY))}) + t[j:]
    t = t.replace('"Malay"', js(L.NAME)).replace(">Bahasa Melayu<", f">{L.LABEL}<")
    t = t.replace('lang === "th" ? "ms" : "en"', f'lang === "th" ? "{L.HTML}" : "en"').replace('"MS"', js(L.SHORT))
    t = t.replace("/^(th|ms)/i", f"/^(th|{L.CODE})/i")
    for code, (label, path) in getattr(C, "SIBLINGS", {}).items():   # another second language lives in a sibling build (Singapore: ms, zh)
        if code == LANG: continue
        b = f'<button class="ghost" data-sib="{path}?lang={code}" aria-pressed="false" lang="{code}">{label}</button>'
        t = t.replace(f">{L.LABEL}</button></div>\n  <button class=\"cta\"", f">{L.LABEL}</button>{b}</div>\n  <button class=\"cta\"", 1)
        t = t.replace(f'role="menuitemradio">{L.LABEL}</button></div></div>\n  <div class="menu"><button id="ccBtn"',
                      f'role="menuitemradio">{L.LABEL}</button>{b.replace(' class="ghost"', ' role="menuitemradio"').replace(' aria-pressed="false"', '')}</div></div>\n  <div class="menu"><button id="ccBtn"', 1)
    if "data-sib" in t:
        t = t.replace('  $("start").onclick =', '  document.querySelectorAll("[data-sib]").forEach(b => b.onclick = e => { e.stopPropagation(); location.href = b.dataset.sib + (part >= 0 ? "&part=" + (part + 1) : ""); });\n  $("start").onclick =', 1)
    has_audio = any((OUT / "pretest/audio/th").glob("*.mp3"))
    if not has_audio and not getattr(L, "TTS", False):   # TTS packs keep the menu item: the engine reads with the device voice
        t = re.sub(r'<button data-au="' + re.escape(L.NAME) + r'" role="menuitemradio">[^<]*</button>', "", t)
    if hasattr(L, "FONT"): t = t.replace('font-family: "PJS", "Plus Jakarta Sans"', 'font-family: "PJS", "TDWIL2", "Plus Jakarta Sans"'); t = t.replace('  @font-face { font-family: "PJS"; src: url("pretest/fonts/pjs0.woff2")', "  " + face(L.FONT[0], "pretest/fonts/") + '\n  @font-face { font-family: "PJS"; src: url("pretest/fonts/pjs0.woff2")', 1)
    (OUT / "index.html").write_text(t)


if __name__ == "__main__":
    main()
