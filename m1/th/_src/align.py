"""Stage A: align the Module 1 Thailand web objects to the Module 0 standard (revision 1 of 25 Dec 2026, results and packaging).
Applied by patch.py after its own pre/post and lesson steps. Module 1 keeps its own content (stories, five designs, tutorials);
only the UI principles of Module 0 are taken over. Nothing under m0/ is edited: rev1.py and content_id.py are read only.
"""
import json, re, sys, shutil, pathlib
sys.dont_write_bytecode = True   # never write caches into m0/

ROOT = pathlib.Path(__file__).resolve().parents[3]
SRC = ROOT / "m1/th/_src"
sys.path[:0] = [str(ROOT / "m0/_country"), str(ROOT / "m0/id/_src")]
sys.path.append(str(ROOT / "m1/_country"))   # after m0 paths: m1/_country/content_id.py is the Indonesia content, not the M0 helpers
import stories as ST                   # noqa: E402  (approved M1 stories, 30 Dec 2026)
import rev1 as R1                      # noqa: E402  (M0 revision 1, read only)
from content_id import IDC             # noqa: E402  (M0 overlay card helpers, read only)
from patch import rep                  # noqa: E402  (M0 rep(): asserts each change lands exactly once)

js = lambda o: json.dumps(o, ensure_ascii=False)
NB = lambda t: t.replace("[", "").replace("]", "")   # local words are bracketed in the source only, never on screen

TITLE = "START: Vibe Checking the Web"
TITLE_TH = "เริ่มต้น: เช็กไวบ์โลกออนไลน์"
# M1 learning objectives (C4, A4, P2; Waterloo verbs), worded for the learner as M0 does
LO = ["Differentiate design features built to hold your attention from features that support your wellbeing, and infer how each one shapes what you see and how long you stay online",
      "Relate your wellbeing signals to what matters to you, and formulate one intentional technology habit that responds to them",
      "Follow guided steps to adjust attention settings on your phone, such as notifications, autoplay and app time limits"]
LO_TH = ["แยกแยะฟีเจอร์ที่ออกแบบมาเพื่อดึงความสนใจของเรา ออกจากฟีเจอร์ที่ช่วยสุขภาวะของเรา และอนุมานได้ว่าแต่ละฟีเจอร์ส่งผลต่อสิ่งที่เราเห็นและเวลาที่เราอยู่ออนไลน์อย่างไร",
         "เชื่อมโยงสัญญาณสุขภาวะของตัวเองกับสิ่งที่สำคัญกับเรา และวางนิสัยการใช้เทคโนโลยีอย่างตั้งใจหนึ่งอย่างเพื่อตอบสนองต่อสัญญาณเหล่านั้น",
         "ทำตามขั้นตอนเพื่อปรับการตั้งค่าที่ช่วยเรื่องความสนใจบนโทรศัพท์ เช่น การแจ้งเตือน การเล่นอัตโนมัติ และการจำกัดเวลาใช้แอป"]
# approved 31 Dec 2026 (storyboard "M1 tutorial intro - steps accordion")
ACC = '      { const acc = el("div", "abs", "left:960px;top:570px;width:860px;display:flex;flex-direction:column;gap:10px"); s.appendChild(acc); const rows = [];\n        const open = n => rows.forEach((r, j) => { const on = j === n; r.b.setAttribute("aria-expanded", String(on)); r.p.style.display = on ? "block" : "none"; r.c.style.transform = on ? "rotate(180deg)" : "none"; r.w.style.boxShadow = on ? "0 0 0 3px var(--P), 0 8px 24px rgba(0,0,0,.08)" : "0 6px 18px rgba(0,0,0,.06)"; });\n        t.steps.forEach((st, j) => { const w = el("div", null, "background:#fff;border-radius:22px;overflow:hidden"); acc.appendChild(w);\n          const b = el("button", null, "display:flex;align-items:center;gap:18px;width:100%;padding:10px 20px;background:none;border:0;font:inherit;text-align:left;cursor:pointer"); w.appendChild(b);\n          b.appendChild(txt("span", null, "flex:none;width:42px;height:42px;border-radius:50%;background:var(--P);color:#fff;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:800", String(j + 1)));\n          b.appendChild(txt("span", null, "flex:1;font-size:24px;font-weight:800;color:var(--g1)", st.h));\n          const c = txt("span", null, "flex:none;font-size:22px;color:var(--P);transition:transform .2s", "▾"); b.appendChild(c);\n          const p = txt("p", null, "margin:0;padding:0 24px 16px 80px;font-size:20px;line-height:1.35;color:var(--g3)", st.d); p.id = id(0) + "_s" + j; b.setAttribute("aria-controls", p.id); w.appendChild(p);\n          rows.push({ w, b, p, c }); b.addEventListener("click", () => open(j)); });\n        open(0); acc.appendChild(txt("p", null, "margin:4px 0 0;font-size:20px;color:var(--g3)", "Screens may look different on your phone.")); }'
WRAP_Q = ("Which tool will you try this week? (Only you see this.)", "Which tools will you try this week? (Only you see this.)")
KQ = {"pretest": ("What best explains what’s happening to Tilo?", "ข้อใดอธิบายสิ่งที่เกิดขึ้นกับทิโลได้ดีที่สุด?"),
      "posttest": ("What best explains what’s happening to Mopi?", "ข้อใดอธิบายสิ่งที่เกิดขึ้นกับโมปี้ได้ดีที่สุด?")}
PRE_FINISH = {"head": "You’ve finished the pre-test", "body": "Thanks! Let’s start the lesson."}   # M0 wording

# Thai for every new on-screen line (ID-team draft; native review needed)
TH = {
    WRAP_Q[1]: "สัปดาห์นี้เราจะลองใช้เครื่องมือไหน? (เห็นแค่เราคนเดียว)",
    TITLE: TITLE_TH, TITLE + " – Pre Test": TITLE_TH + " – แบบทดสอบก่อนเรียน", TITLE + " – Post Test": TITLE_TH + " – แบบทดสอบหลังเรียน",
    TITLE + " – Introduction": TITLE_TH + " – บทนำ",
    **dict(zip(LO, LO_TH)), **{v[0]: v[1] for v in KQ.values()},
    "You’ve finished the pre-test": "คุณทำแบบทดสอบก่อนเรียนเสร็จแล้ว", "Thanks! Let’s start the lesson.": "ขอบคุณนะ! มาเริ่มบทเรียนกันเลย",
    "Continue": "ไปต่อ", "Feelings": "ความรู้สึก", "Tools": "เครื่องมือ", "Finish any 2 to continue.": "ทำให้ครบ 2 บทเพื่อไปต่อ",
    # story overlay cards (words from the story lines; the phone pictures' own words moved here)
    "📍 Khon Kaen, Thailand": "📍 ขอนแก่น ประเทศไทย", "📍 Udon Thani, Thailand": "📍 อุดรธานี ประเทศไทย",
    "Drawing ideas": "ไอเดียวาดรูป", "Illustrators I follow": "นักวาดที่ติดตาม",
    "Get ready with me!": "แต่งตัวไปด้วยกัน!", "Tilo": "ทิโล", "Mopi": "โมปี้", "Una": "อูน่า", "Mika": "มิกะ", "Ari": "อาริ",
    "Great!": "เยี่ยม!", "Love this": "ชอบมาก", "Beauty filter": "ฟิลเตอร์ความงาม", "Makeover": "เมกโอเวอร์",
    "An hour later": "หนึ่งชั่วโมงต่อมา", "Sketchbook still closed": "สมุดวาดรูปยังปิดอยู่",
    "Voice message from Mae": "ข้อความเสียงจากแม่", "Game": "เกม", "Your energy is full! Play now.": "พลังงานเต็มแล้ว! เล่นเลย",
    "Video app": "แอปวิดีโอ", "Your friend just posted!": "เพื่อนของคุณเพิ่งโพสต์!", "Past 11 pm": "เลยห้าทุ่มแล้ว",
    "One match turned into three": "เกมเดียวกลายเป็นสามเกม", "Game alerts": "การแจ้งเตือนจากเกม", "Mae": "แม่", "Voice message": "ข้อความเสียง",
    "Ta": "ตา", "Still on that phone?": "ยังเล่นโทรศัพท์อยู่อีกเหรอ?", "Class LINE group": "กลุ่ม LINE ของห้อง", "Group project": "งานกลุ่ม",
    "60 seconds": "60 วินาที", "Day in my life": "หนึ่งวันของฉัน", "Amazing skills": "เก่งมาก", "Must try this": "ต้องลองบ้างแล้ว",
    "Drag each name onto its phone, or tap a name and then a phone.": "ลากชื่อแต่ละชื่อไปวางบนโทรศัพท์ที่ตรงกัน หรือแตะชื่อแล้วแตะโทรศัพท์",
    # approved accountability changes (30 Dec 2026)
    "An hour later, her sketchbook is still closed. She came for drawing ideas.": "หนึ่งชั่วโมงต่อมา สมุดวาดรูปของเธอยังปิดอยู่ เธอเข้ามาหาไอเดียวาดรูป",
    "“Still on that phone?” Ta asks. Mopi sighs and puts it down. He feels tired and annoyed, and his homework still isn’t done.": "“ยังเล่นโทรศัพท์อยู่อีกเหรอ?” ตาถาม โมปี้ถอนหายใจแล้ววางโทรศัพท์ลง เขารู้สึกเหนื่อยและหงุดหงิด และการบ้านก็ยังไม่เสร็จ",
    "Self-control matters, but it’s not the whole story.": "การควบคุมตัวเองสำคัญ แต่ก็ไม่ใช่ทั้งหมดของเรื่องนี้",
    "Her For You page learned from a few glow-up videos and kept serving more.": "หน้า For You ของเธอเรียนรู้จากคลิปโกลว์อัปไม่กี่คลิป แล้วก็เสิร์ฟคลิปแบบนั้นมาเรื่อย ๆ",
    "Her feed learns from what she watches.": "ฟีดของเธอเรียนรู้จากสิ่งที่เธอดู", "A few glow-up videos brought many more.": "คลิปโกลว์อัปไม่กี่คลิปพาคลิปแบบเดียวกันมาอีกมาก",
    "The design pulls, but Tilo still chooses when to stop.": "การออกแบบดึงเราไว้ แต่ทิโลยังเป็นคนเลือกว่าจะหยุดเมื่อไร",
    "The design pulls, but Mopi still chooses when to stop.": "การออกแบบดึงเราไว้ แต่โมปี้ยังเป็นคนเลือกว่าจะหยุดเมื่อไร",
    "Spotting the pull makes that choice easier.": "การมองให้ทันว่ากำลังถูกดึง ช่วยให้เลือกได้ง่ายขึ้น",
    "The game and video alerts kept calling him back.": "การแจ้งเตือนจากเกมและวิดีโอคอยเรียกเขากลับไปเรื่อย ๆ",
    "Each alert was designed to get him to open the app.": "การแจ้งเตือนแต่ละอันถูกออกแบบมาให้เขาเปิดแอป",
    "Two hours later": "สองชั่วโมงต่อมา", "Message buried": "ข้อความจมหายไปแล้ว",
}

# ---------- story overlays: M0 cards (IDC), location pin, 3D clock with the story's time ----------
CLOCK_JS = r'''  const CLK = (ov, x, y, w, d, hh, mm) => { const c = D(el("div", null, `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;filter:drop-shadow(0 12px 18px rgba(0,0,0,.35))`), d); ov.appendChild(c);
    const f = el("img", null, "position:absolute;inset:0;width:100%;height:100%"); f.src = IMG.clockface; f.alt = ""; c.appendChild(f);
    [[(hh % 12 + mm / 60) * 30, .25, .05], [mm * 6, .36, .034]].forEach(([deg, L, W]) => c.appendChild(el("div", null,
      `position:absolute;left:${w * (.5 - W / 2)}px;top:${w * (.495 - L)}px;width:${w * W}px;height:${w * (L + .04)}px;border-radius:${w * W}px;background:#1F2A5A;transform-origin:50% ${w * L}px;transform:rotate(${deg}deg);box-shadow:2px 3px 3px rgba(0,0,0,.25)`)));
    c.appendChild(el("div", null, `position:absolute;left:${w * .46}px;top:${w * .455}px;width:${w * .08}px;height:${w * .08}px;border-radius:50%;background:#650093`)); };
'''
PIN = lambda x, y, t: f'ov.appendChild(D(txt("div", "tagname", "left:{x}px;top:{y}px", {js(t)}), .1));'
OV = {
    "pretest": [
        PIN(330, 120, "📍 Khon Kaen, Thailand") + ' IDC(ov, 1340, 80, 520, .4, [{ icon: "🎨", msg: "Drawing ideas", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "▶", who: "TikTok", msg: "Illustrators I follow" }]);',
        'IDC(ov, 60, 60, 560, .3, [{ icon: "▶", msg: "Get ready with me!", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { who: "Tilo", msg: "Great!" }, { who: "Mopi", msg: "🙌" }, { who: "Una", msg: "Love this" }]);',
        'IDC(ov, 40, 60, 480, .3, [{ icon: "✨", msg: "Beauty filter" }, { icon: "💄", msg: "Makeover" }, { icon: "✨", msg: "Beauty filter" }]);',
        'IDC(ov, 80, 80, 560, .3, [{ icon: "⏳", msg: "An hour later", big: 1, bg: "#F4F4F4" }, { icon: "📕", msg: "Sketchbook still closed", bg: "#FFEBEE", fg: "#C62828" }]);'],
    "posttest": [
        PIN(1480, 90, "📍 Udon Thani, Thailand") + ' IDC(ov, 1460, 190, 440, .4, [{ icon: "💬", who: "LINE", msg: "Voice message from Mae", bg: "#F0E5F4" }]);',
        'IDC(ov, 1440, 80, 450, .3, [{ icon: "🎮", who: "Game", msg: "Your energy is full! Play now.", bg: "#E3F7FD" }]); IDC(ov, 1440, 380, 450, 1.6, [{ icon: "▶", who: "Video app", msg: "Your friend just posted!", bg: "#E3F7FD" }]);',
        'CLK(ov, 1500, 50, 220, .2, 11, 10); IDC(ov, 1400, 300, 480, 1.0, [{ icon: "🕚", msg: "Past 11 pm", big: 1, bg: "#F4F4F4" }, { icon: "🎮", msg: "One match turned into three" }, { icon: "🔔", msg: "Game alerts", big: 1, bg: "#FFEBEE", fg: "#C62828" }, { icon: "🎙", who: "Mae", msg: "Voice message", bg: "#F4F4F4" }]);',
        'IDC(ov, 1480, 80, 400, .3, [{ icon: "👴", who: "Ta", msg: "Still on that phone?", bg: "#F0E5F4" }]);'],
    "lesson": [
        PIN(420, 110, "📍 Khon Kaen, Thailand") + ' IDC(ov, 1240, 60, 560, .4, [{ icon: "💬", who: "Class LINE group", msg: "Group project", big: 1, bg: "#F0E5F4", fg: "var(--P)" }]);',
        'IDC(ov, 60, 60, 560, .3, [{ icon: "▶", who: "60 seconds", msg: "Day in my life", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { who: "Mika", msg: "Amazing skills" }, { who: "Ari", msg: "Must try this" }, { who: "Una", msg: "🎹✨" }]);'
        ' IDC(ov, 1440, 40, 420, 1.4, [{ icon: "🔔", msg: "TikTok" }, { icon: "🔔", msg: "Instagram" }, { icon: "🔔", msg: "YouTube" }, { icon: "🔔", msg: "Facebook" }]);',
        'IDC(ov, 60, 80, 500, .3, [{ icon: "⏳", msg: "Two hours later", big: 1, bg: "#F4F4F4" }, { icon: "💬", who: "Class LINE group", msg: "Message buried", bg: "#FFEBEE", fg: "#C62828" }]);'],
}
ov_js = lambda part: "[\n" + ",\n".join(f"    ov => {{ {x} }}" for x in OV[part]) + "\n  ]"


def block_json(s, start):
    """Replace-in-place helper: returns (value, i, j) for a JSON literal that follows `start`."""
    i = s.index(start) + len(start); v, n = json.JSONDecoder().raw_decode(s[i:]); return v, i, i + n


def set_json(s, start, v):
    _, i, j = block_json(s, start); return s[:i] + js(v) + s[j:]


TAG_CSS = (".tagname { position: absolute; padding: 10px 24px; border-radius: 26px; background: #fff; font-size: 26px; font-weight: 800; box-shadow: 0 8px 20px rgba(0,0,0,.15); white-space: nowrap; transform: translateX(-50%); }\n"
           ".tagname::after { content: \"\"; position: absolute; left: 50%; bottom: -12px; margin-left: -12px; border: 12px solid transparent; border-bottom: 0; border-top-color: #fff; }\n"
           ".tagname.a { transform: none; }")   # location pin (same rules as the lesson page)


def copy_img(part, extra):
    d = ROOT / "m1/th" / part / "img"
    for k, f in extra.items(): shutil.copy(f, d / (k + ".webp"))


def prepost(s, part):
    post = part == "posttest"
    s = rep(s, 'COURSE_TITLE = "Vibe Checking the Web"', f'COURSE_TITLE = "{TITLE} – {"Post" if post else "Pre"} Test"')
    # knowledge question: M0 stem; options in M0 order (scores 0, 1, 2: the correct answer is always C)
    K = block_json(s, "const K = ")[0]; K["question"] = KQ[part][0]; K["options"].sort(key=lambda o: o["score"])
    ch = ST.TH_CHANGES["post" if post else "pre"]   # approved accountability changes
    K["feedback"]["0"]["body"] = ch["fb0"]; K["feedback"]["2"]["body"] = ch["fb2"]
    st = block_json(s, "const STORY = ")[0]; st[3] = ch["story4"]; s = set_json(s, "const STORY = ", st)
    s = set_json(s, "const K = ", K)
    # P: at least one real tool; "I don't usually do anything" completes the item but scores 0
    s = rep(s, "S.p = S.prac.length ? 1 : 0;", "S.p = S.prac.some(i => i !== NONE) ? 1 : 0;")
    if post:   # retakes: free mode after the first attempt (POST_FINISH stores first/last, not n)
        s = rep(s, "const FREE = !!(POSTREC && POSTREC.n >= 1);", "const FREE = !!(POSTREC && POSTREC.first != null);")
    else:      # M0 finish screen and report column
        s = set_json(s, "const FINISH = ", PRE_FINISH)
        s = rep(s, 'function pushTotal() { setSL("totalpretest", total()); }',
                'function pushTotal() { setSL("totalpretest", total()); setSL("PreResults", JSON.stringify({ K: S.k || 0, A: S.a, P: S.p, Total: total() })); }')
    # A and P items: M0 interaction layout (title and hint at left, white panel with counter and Continue inside)
    s = rep(s, '''    s.appendChild(el("div", "abs", "left:0;top:0;width:560px;height:1080px;overflow:hidden")).appendChild(pimg(A_FEEL.art, "position:absolute;left:0;top:0;width:560px;height:1080px;object-fit:cover"));
    s.appendChild(focusable(txt("h1", "abs", "left:620px;top:40px;width:1100px;margin:0;font-size:44px;font-weight:800;color:var(--P)", A_FEEL.title)));
    s.appendChild(txt("p", "abs", "left:620px;top:104px;width:1240px;margin:0;font-size:22px;color:var(--g3)", A_FEEL.hint));''',
            '''    s.appendChild(focusable(txt("h1", "abs", "left:116px;top:110px;width:1060px;margin:0;font-size:44px;font-weight:800;color:var(--P)", A_FEEL.title)));
    s.appendChild(txt("p", "abs", "left:116px;top:176px;width:1060px;margin:0;font-size:22px;line-height:1.35;color:var(--g2)", A_FEEL.hint));
    s.appendChild(el("div", "abs", "left:1222px;top:105px;width:590px;height:937px;border-radius:44px;background:#fff;box-shadow:0 10px 30px rgba(0,0,0,.06)"));
    s.appendChild(txt("h2", "abs", "left:1278px;top:140px;margin:0;font-size:36px;font-weight:800;color:var(--P)", "Feelings"));
    const cnt = txt("div", "abs", "left:1280px;top:196px;font-size:22px;font-weight:700;color:var(--g3)", "0 of 5 placed"); s.appendChild(cnt);''')
    s = rep(s, '''const nb = nextBtn(s, 1580, 960, 280, 84, "primary", "Next", () => { S.a = S.feel.every''', '''const nb = nextBtn(s, 1378, 940, 280, 78, "primary", "Continue", () => { S.a = S.feel.every''')
    s = rep(s, 'function render() { box.innerHTML = ""; nb.disabled = S.feel.some(v => v == null);',
            'function render() { box.innerHTML = ""; nb.disabled = S.feel.some(v => v == null); cnt.textContent = S.feel.filter(v => v != null).length + " of 5 placed";')
    s = rep(s, 'const y = 170 + i * 158, on = cur === i, v = S.feel[i];', 'const y = 268 + i * 154, on = cur === i, v = S.feel[i];')
    s = rep(s, 'position:absolute;left:620px;top:${y}px;width:840px;height:140px;border-radius:28px;', 'position:absolute;left:116px;top:${y}px;width:1060px;height:136px;border-radius:18px;')
    s = rep(s, '"position:absolute;left:28px;top:44px;width:540px;font-size:23px;font-weight:600;line-height:1.3", t));', '"position:absolute;left:28px;top:44px;width:740px;font-size:23px;font-weight:600;line-height:1.3", t));')
    s = rep(s, '      box.appendChild(txt("div", "abs", "left:1500px;top:170px;font-size:22px;font-weight:800;color:var(--g3)", "Feelings"));\n', '')
    s = rep(s, 'position:absolute;left:${1500 + (j % 2) * 190}px;top:${210 + Math.floor(j / 2) * 98}px;width:176px;height:78px;border-radius:20px;background:var(--aB);',
            'position:absolute;left:${1270 + (j % 2) * 252}px;top:${250 + Math.floor(j / 2) * 96}px;width:236px;height:80px;border-radius:18px;background:var(--aB);')
    s = rep(s, '''    s.appendChild(el("div", "abs", "left:0;top:0;width:560px;height:1080px;overflow:hidden")).appendChild(pimg(P_PRAC.art, "position:absolute;left:0;top:0;width:560px;height:1080px;object-fit:cover"));
    s.appendChild(focusable(txt("h1", "abs", "left:620px;top:40px;width:1240px;margin:0;font-size:40px;font-weight:800;color:var(--P);line-height:1.2", P_PRAC.title)));
    s.appendChild(txt("p", "abs", "left:620px;top:150px;width:1200px;margin:0;font-size:22px;color:var(--g3)", "Choose all that apply."));''',
            '''    s.appendChild(focusable(txt("h1", "abs", "left:116px;top:110px;width:1690px;margin:0;font-size:44px;font-weight:800;color:var(--P);line-height:1.2", P_PRAC.title)));
    s.appendChild(txt("p", "abs", "left:116px;top:176px;width:1200px;margin:0;font-size:22px;color:var(--g2)", "Choose all that apply."));
    const cnt = txt("div", "abs", "left:116px;top:970px;font-size:22px;font-weight:700;color:var(--g3)", ""); s.appendChild(cnt);''')
    s = rep(s, '"Next", () => { S.p = S.prac', '"Continue", () => { S.p = S.prac')
    s = rep(s, 'function render() { box.innerHTML = ""; nb.disabled = !S.prac.length;',
            'function render() { box.innerHTML = ""; nb.disabled = !S.prac.length; cnt.textContent = S.prac.length + " of " + P_PRAC.options.length + " chosen";')
    s = rep(s, 'x = 620 + (i % 2) * 630, y = 210 + Math.floor(i / 2) * 175;', 'x = 116 + (i % 2) * 852, y = 240 + Math.floor(i / 2) * 170;')
    s = rep(s, 'position:absolute;left:${x}px;top:${y}px;width:600px;height:150px;border-radius:28px;', 'position:absolute;left:${x}px;top:${y}px;width:826px;height:148px;border-radius:18px;')
    s = rep(s, 'position:absolute;left:100px;top:20px;width:470px;height:110px;', 'position:absolute;left:100px;top:20px;width:690px;height:110px;')
    # story overlays (M0 cards, pin, clock); the location pin needs the lesson's CSS
    s = rep(s, "  const buildOverlay = STORY_UI.slides.map(sp => ov => drawSpec(ov, sp));", IDC + CLOCK_JS + "  const buildOverlay = " + ov_js(part) + ";")
    s = s.replace("</style>", TAG_CSS + "\n</style>", 1)
    s = rep(s, '"s4": "img/s4.webp"', '"s4": "img/s4.webp", "clockface": "img/clockface.webp"')
    copy_img(part, {"clockface": SRC / "clockface.webp"})
    return s


def lesson(s):
    s = rep(s, 'COURSE_TITLE = "Vibe Checking the Web"', f'COURSE_TITLE = "{TITLE}"')
    s = rep(s, "function setSL(n, v) { const p = player(); if (!p) return false; try { p.SetVar(n, v); return true; } catch (e) { return false; } }",
            "function setSL(n, v) { const p = player(); if (!p) return false; try { p.SetVar(n, v); if (n === \"totalscore\") p.SetVar(\"ContentResults\", JSON.stringify({ Diamond: v })); return true; } catch (e) { return false; } }")
    # hub boxes and award pop-up as in M0 revision 1 (same CSS edits as rev1.lesson)
    s = rep(s, '.hbox { position: absolute; top: 470px; width: 520px; height: 420px; border-radius: 40px; background: #fff; text-align: left; padding: 50px 46px;',
            '.hbox { position: absolute; top: 550px; width: 486px; height: 318px; border-radius: 30px; background: #fff; text-align: left; padding: 26px 36px;')
    s = rep(s, '.hbox img.ic { width: 120px; height: 95px;', '.hbox img.ic { width: 90px; height: 70px;')
    s = rep(s, '.hbox h2 { font-size: 34px; font-weight: 800; color: var(--P); margin: 24px 0 14px; }', '.hbox h2 { font-size: 32px; font-weight: 800; color: var(--P); margin: 14px 0 8px; }')
    s = rep(s, '.hbox p { font-size: 22px;', '.hbox p { font-size: 20px;')
    s = rep(s, '.hbox .state { position: absolute; left: 46px; bottom: 36px;', '.hbox .state { position: absolute; left: 36px; bottom: 22px;')
    s = s.replace("</style>", ".award .gemBig { animation: gemspin var(--spin, 1.6s) steps(23) infinite; } html[lang=th] .revlo { line-height: 1.55 !important; }</style>", 1)
    s = rep(s, 'const b = award.querySelector("button"); b.disabled = true;',
            'const b = award.querySelector("button"); b.firstChild.textContent = /^(ff|why|myth)$/.test(key) ? ' + js(R1.T["back_intro"]) + ' : "Continue"; b.disabled = true;')
    s = rep(s, '"mythIntro", "m1",', '"m1",')   # no myth intro screen (M0 revision 1)
    # tutorials: diamonds by size (one per step), no inline "+4" chips
    s = rep(s, 'give("tool" + i, 4,', 'give("tool" + i, t.steps.length,')
    s = rep(s, '"+4 💎 Tutorial complete!"', '"Tutorial complete!"')
    s = rep(s, '${d ? "background:var(--ok);color:#fff" : "background:var(--aB);color:var(--P)"}`, d ? "✓ Done" : "+4 💎"', '${d ? "background:var(--ok);color:#fff" : "display:none"}`, d ? "✓ Done" : ""')
    s = rep(s, '(d ? ". Done" : ". Plus 4 diamonds")', '(d ? ". Done" : "")')
    s = rep(s, ' + " of 2 done). Each one you finish gives +4 diamonds.";', ' + " of 2 done).";')
    s = rep(s, '"Finish 2 to continue. Each extra one = more diamonds!"', '""')
    s = rep(s, "or tap a name and then a phone. +1 diamond for each match.", "or tap a name and then a phone.")
    # chips: the note sits under the chips however many rows they wrap to (it overlapped the third row of tools)
    s = rep(s, 'function chips(s, x, y, list, key, multi, msg) { const wrap = el("div", "abs", `left:${x}px;top:${y}px;width:1000px;display:flex;flex-wrap:wrap;gap:14px`); s.appendChild(wrap);\n    const note = txt("p", "abs", `left:${x}px;top:${y + (list.length > 4 ? 150 : 84)}px;margin:0;font-size:22px;font-weight:700;color:var(--ok);display:none`, msg); s.appendChild(note);',
            'function chips(s, x, y, list, key, multi, msg) { const box = el("div", "abs", `left:${x}px;top:${y}px;width:1000px;display:flex;flex-direction:column;gap:18px`); s.appendChild(box);\n    const wrap = el("div", null, "display:flex;flex-wrap:wrap;gap:14px"); box.appendChild(wrap);\n    const note = txt("p", null, "margin:0;font-size:22px;font-weight:700;color:var(--ok);display:none", msg); box.appendChild(note);')
    # tutorial intro: steps shown as an accordion (numbered cards, one open at a time) instead of a plain list; "When it helps" moves up to make room
    s = rep(s, 's.appendChild(txt("h2", "abs", "left:960px;top:400px;margin:0;font-size:34px;font-weight:800;color:var(--P)", "When it helps"));\n      P1(s, t.help, 960, 450, 860, 24);',
            's.appendChild(txt("h2", "abs", "left:960px;top:330px;margin:0;font-size:34px;font-weight:800;color:var(--P)", "When it helps"));\n      P1(s, t.help, 960, 380, 860, 24);')
    s = rep(s, '''      t.steps.forEach((st, j) => s.appendChild(txt("p", "abs", `left:960px;top:${730 + j * 50}px;margin:0;font-size:24px;font-weight:700;color:var(--g3)`, (j + 1) + "  " + st.h)));
      s.appendChild(txt("p", "abs", "left:960px;top:890px;margin:0;font-size:20px;color:var(--g3)", "Screens may look different on your phone."));''', ACC)
    # wrap-up: learners may pick more than one tool
    s = rep(s, 'chips(w, 0, 0, TOOLS.map(t => t.t), "wrap", false,', 'chips(w, 0, 0, TOOLS.map(t => t.t), "wrap", true,')
    s = rep(s, '"wrapQ": "' + WRAP_Q[0] + '"', '"wrapQ": "' + WRAP_Q[1] + '"')
    # hub (objectives, smaller boxes, one "Go to" button) and myth/fact screens: M0 revision 1 code, taken as is
    L = R1.LESSON_JS
    js_hub_myth = L[:L.index("  /* ---- story: Back from part 1")] + L[L.index("  Object.values(screens).forEach(sc =>"):]
    js_hub_myth = rep(js_hub_myth, '  ["vals", "plans", "ecob"].forEach(k => { IMG[k] = "img/" + k + ".webp"; });\n', "")   # M0-only story pictures
    rv = {"T": R1.T, "LO": LO}
    s = rep(s, "\n  /* ============ RESUME + PROGRESS ============ */", "\n  const RV = " + js(rv) + ";\n" + js_hub_myth + "\n  /* ============ RESUME + PROGRESS ============ */")
    # lesson story: overlay cards like M0
    s = rep(s, '''    const alt = el("span", "sr"); alt.setAttribute("role", "img"); alt.setAttribute("aria-label", t.alt); s.appendChild(alt);
    s.appendChild(img("c_nar", "narr"));''',
            '''    const ov = el("div", "ov", "inset:0"); ov.setAttribute("aria-hidden", "true"); s.appendChild(ov); LOV[i](ov); s._enter = () => replay(ov);
    const alt = el("span", "sr"); alt.setAttribute("role", "img"); alt.setAttribute("aria-label", t.alt); s.appendChild(alt);
    s.appendChild(img("c_nar", "narr"));''')
    s = rep(s, "  /* ---- story (3) ---- */\n", "  /* ---- story (3) ---- */\n" + IDC + CLOCK_JS + "  const LOV = " + ov_js("lesson") + ";\n")
    sc = R1.SCN
    copy_img("lesson", {"bubble": sc / "bubble.webp", "mopi_happy": sc / "mopi_happy.webp", "clockface": SRC / "clockface.webp"})
    s = s.replace("const IMG = {", 'const IMG = {"bubble": "img/bubble.webp", "mopi_happy": "img/mopi_happy.webp", "clockface": "img/clockface.webp", ', 1)
    return s


# sentences cut from existing voice-over lines (no inline diamond promises; the award pop-up says what was earned)
CUT = {"lesson": {"thub": [(" Each one you finish gives +4 diamonds.", " ทำเสร็จแต่ละบทได้ +4 เพชร"), (" Finish 2 to continue. Each extra one = more diamonds!", " ทำให้ครบ 2 บทเพื่อไปต่อ ทำเพิ่มได้เพชรเพิ่ม!")],
                  "check": [(" +1 diamond for each match.", " จับคู่ถูกหนึ่งคู่ได้ +1 เพชร")]}}
PAT = [["^(\\d+) of (\\d+) chosen$", "เลือกแล้ว $1 จาก $2"], ["^Finish any 2 \\((\\d) of 2 done\\)$", "ทำบทไหนก็ได้ให้ครบ 2 บท (เสร็จแล้ว $1 จาก 2)"]]


def thai_lines():
    """Thai for the revision-1 lines (hub heading, Go to …, myth/fact) plus this module's new lines."""
    import rev1_tr as R1T
    D = json.loads((SRC / "tr_shared.json").read_text())
    box = {x: D[x] for x in ("Fun Facts", "Why?", "Myth or Fact?") if x in D}
    out = R1T.lines("th", box); out.update(TH)
    return out


def narr_updates(s, part, th):
    """Voice-over lines that change with the alignment (screen = voice); th(en) gives the Thai or None."""
    new = {}
    if part in ("pretest", "posttest"):
        K = block_json(s, "const K = ")[0]; en_o = [NB(o["text"]) for o in K["options"]]
        new["kq"] = {"en": K["question"] + " " + " ".join(f"{'ABC'[i]}. {o}" for i, o in enumerate(en_o)),
                     "th": KQ[part][1] + "".join(f" ตัวเลือก {'ABC'[i]}: {th(o)}" for i, o in enumerate(en_o))}
        st = block_json(s, "const STORY = ")[0]; new["story4"] = {"en": NB(st[3]), "th": th(NB(st[3]))}
        for k in ("0", "2"):
            f = K["feedback"][k]; e = f"{f['pill'] if f['pill'][-1] in '.!?' else f['pill'] + '.'} {f['head']} {f['body']}"
            parts = [f["pill"], f["head"]] + re.split(r"(?<=[.!?])\s+", NB(f["body"]))
            new["kfb" + k] = {"en": NB(e), "th": " ".join(th(x) or "" for x in parts) if all(th(x) for x in parts) else None}
        if part == "pretest":
            new["finish"] = {"en": PRE_FINISH["head"] + ". " + PRE_FINISH["body"], "th": TH[PRE_FINISH["head"]] + " " + TH[PRE_FINISH["body"]]}
    else:
        hub = {"en": "Vibe Checking the Web. " + R1.T["lo_head"] + " " + " ".join(x + "." for x in LO),
               "th": th("Vibe Checking the Web") + " " + th(R1.T["lo_head"]) + " " + " ".join(LO_TH)}
        new.update({"hub": hub, "hub2": hub, "hub3": hub})
        w = block_json(s, "const NARR = ")[0]["wrap"]
        new["wrap"] = {"en": w["en"].replace(WRAP_Q[0], WRAP_Q[1]), "th": w["th"]}   # Thai has no plural: same words
        M = block_json(s, "const MYTH = ")[0]["items"]
        for i, m in enumerate(M, 1):   # same words as rev1.narr_myth; Thai composed from the screen's own parts
            new[f"m{i}"] = {"en": f"{R1.T['mf_q']} {i}{R1.T['of4']}. {m['st']}", "th": th(f"{R1.T['mf_q']} {i} of 4.") + " " + th(m["st"])}
            for ok in (True, False):
                hd = R1.T[("fact" if m["fact"] else "myth") + ("_ok" if ok else "_no")].replace("\n", " ")
                new[f"mf{i}{'ok' if ok else 'no'}"] = {"en": hd + " " + m["body"], "th": th(hd) + " " + th(m["body"])}
    return new
