"""Revision 1 of the M0 web objects (ID lead's storyboard edits, 25 Dec 2026; first applied to Brunei).
Applied after the Thailand build steps (patch.prepost / patch.lesson) and before a country's own content is put in.
Every change keeps the existing layout system: same stage (1920x1080), fonts, colours, button sizes and gaps."""
import json, re
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "th/_src"))
from patch import rep

CONN_OLD = "I build close relationships, I’m there for friends and family, and I make new friends"
CONN_NEW = "I build close relationships with friends and family"


def prepost(s, post):
    # shorter Connection statement (screen and voice-over)
    s = s.replace(CONN_OLD, CONN_NEW)
    # rank slot: "Rank N: Value" on its own line, the statement under it
    s = rep(s, 'sl.appendChild(txt("span", null, null, "Rank " + (j + 1) + ": " + v.st)).firstChild;',
            '{ const sp = el("span"); sp.appendChild(txt("b", null, "display:block;font-weight:800;color:var(--P)", "Rank " + (j + 1) + ": " + v.name)); sp.appendChild(txt("span", null, null, v.st)); sl.appendChild(sp); }')
    # #1-value message: "You put … in the first rank." as its own bold line, the reason under it
    s = rep(s, 'b.textContent = "You put “" + v.st.replace(/\\.$/, "") + "” first. " + v.body; }; }',
            'b.textContent = ""; b.appendChild(txt("span", null, "display:block;font-weight:800;margin-bottom:22px", "You put “" + v.st.replace(/\\.$/, "") + "” in the first rank.")); '
            'b.appendChild(txt("span", null, "display:block;font-weight:500;font-size:27px;line-height:1.4", v.body)); }; }')
    s = re.sub(r'(You put “[^”]*”) first\. ', r'\1 in the first rank. ', s)   # the same words in the voice-over lines
    # feedback heading may hold a line break the writer chose
    s = rep(s, ".fhead { position: absolute;", ".fhead { white-space: pre-line; position: absolute;")
    if not post:
        # pre-test: no "Answer saved" screen; the plan goes straight to the finish screen (scores are set the same way)
        s = rep(s, '"Continue", () => go("pmsg"), 34);', '"Continue", () => window.__pdone(), 34);')
        s = rep(s, 'fbScreen("pmsg", P_MSG, true, 803, [{ img: "fb2l", x: 37, h: 1061 }], () => {', 'window.__pdone = () => {')
        s = rep(s, 'go("finish"); }, "plan");', 'go("finish"); };')
        s = rep(s, '["finish", "pmsg", 1]', '["finish", "plan", 1]')
    return s


# second-language lines derived from existing ones (rank-1 message wording, shorter Connection statement)
from rev1_tr import CONN_L2


def dict_rev(D, lang):
    old = D.get(CONN_OLD + ".")
    new = CONN_L2.get(lang)
    for k, v in list(D.items()):
        if "” first." in k: D[k.replace("” first.", "” in the first rank.")] = v
    if old and new:
        o = old.rstrip(".。။។")
        for k, v in list(D.items()):
            if CONN_OLD in k and o in v: D[k.replace(CONN_OLD, CONN_NEW)] = v.replace(o, new)
    return D


ME_ST = {"authenticity": "I’m being myself, being genuine, and I know who I am.", "balance": "I am intentional about my time and focus.",
         "connection": "I build close relationships with friends and family.", "emotional_health": "I accept myself for who I am and look after my mental health and confidence.",
         "gratitude": "I appreciate the life and the things I have.", "hard_work": "I work hard at school and take steps toward my future career.",
         "independence": "I think for myself and make my own decisions.", "justice": "I stand up for what is right and fair.",
         "kindness": "I am considerate, helpful and caring, to myself and to others.", "open_mindedness": "I consider new ideas, listen to others, and keep learning and growing.",
         "physical_health": "I take care of my body, including sleep, food and movement.", "presence": "I am present in the moment and give people my full attention.",
         "privacy": "I keep my boundaries, respect other people’s, and protect myself.", "spirituality": "I lean into my faith, spirituality or enlightenment."}
MOPI_ST = {"authenticity": "He is being himself, being genuine, and he knows who he is.", "balance": "He is intentional about his time and focus.",
           "connection": "He builds close relationships with friends and family.", "emotional_health": "He accepts himself for who he is and looks after his mental health and confidence.",
           "gratitude": "He appreciates his life and the things he has.", "hard_work": "He works hard at school and takes steps toward his future career.",
           "independence": "He thinks for himself and makes his own decisions.", "justice": "He stands up for what is right and fair.",
           "kindness": "He is considerate, helpful and caring, to himself and to others.", "open_mindedness": "He considers new ideas, listens to others, and keeps learning and growing.",
           "physical_health": "He takes care of his body, including sleep, food and movement.", "presence": "He is present in the moment and gives people his full attention.",
           "privacy": "He keeps his boundaries, respects other people’s, and protects himself.", "spirituality": "He leans into his faith, spirituality or enlightenment."}

LO = ["Tell how technology, relationships, environments, and personal values interact to influence digital wellbeing, and tell apart choices that support digital thriving from those that challenge it",
      "Rank your personal values and relate them to the intentional digital choices you make",
      "Show willingness to adopt small digital habits that support your wellbeing"]
T = {  # every new or changed English line of revision 1 (screen = voice)
    "intro": "– Introduction", "lo_head": "By this module, you will be able to:", "lms": "Back to LMS", "back_intro": "Back to Introduction", "go_to": "Go to ",
    "mf_q": "Myth or fact?", "of4": " of 4", "myth_no": "Actually,\nthat’s a myth!", "fact_no": "Actually,\nthat’s a fact!", "myth_ok": "You’re right,\nthat’s a myth!", "fact_ok": "You’re right,\nthat’s a fact!",
    "myth_b": "Myth", "fact_b": "Fact", "see_fb": "See feedback",
    "web_t": "Many things shape our digital life", "web_h": "Tap the icons to see what influences Mopi’s digital wellbeing.", "web_q": "What’s actually happening to Mopi?",
    "rings_t": "The layers of influence in our Digital Wellbeing Ecosystem", "rings_h0": "Click each layer to explore it",
    "rings_b0": "How each layer shapes your digital wellbeing will be shown here.", "rings_m0": "How each layer shapes Mopi’s digital wellbeing will be shown here.",
    "me_title": "Our feelings, body, and values", "places_body": "Where you are changes how and when you use your digital tools, such as phones, laptops and tablets.",
    "ecob": "Great job! Now that you know what shapes digital wellbeing, help Mopi spot when technology helps him and when it doesn’t.",
    "mark_t": "Support ★ or Challenge ⚠️", "mk_put_star": "You put the Support symbol", "mk_put_bang": "You put the Challenge symbol", "mark_q": "Which activities show how technology supports or challenges Mopi’s digital wellbeing?",
    "mark_h1": "Pick the star symbol and put it on the circle of a card that shows support.", "mark_h2": "Pick the exclamation mark symbol and put it on the circle of a card that shows a challenge.",
    "pick_sym": "Pick a symbol",
    "why_q": "Why is knowing your values important?", "why_a": "Knowing your values helps you make good choices online, even when no adult is watching.",
    "pick_mopi": "Help Mopi pick five values that matter most in his situation", "pick_me": "Pick five values that matter most to you",
    "plan_hint": "Drag or click each value and drop it on a day of the week.", "plan_me": "What would these values look like in your next 5 days?", "plan_tray_me": "Your top 5 values",
    "yt_a": "NOW IT’S", "yt_b": "YOUR TURN!", "yt_t": "Just like Mopi, your values are your compass",
    "yt_body": "You already know how values help you make good choices online, even when no adult is watching. Now let’s explore your values and plan how you’ll live them over the next 5 days!",
}


def lesson(s, C):
    js = lambda o: json.dumps(o, ensure_ascii=False)
    # data: Connection wording, values in first and third person for the pop-up, titles and hints
    for k in ME_ST:
        s = re.sub(r'(\{ key: "' + k + r'", name: "[^"]+", text: "[^"]+")', lambda m: m.group(1) + ", me: " + js(ME_ST[k]) + ", mopi: " + js(MOPI_ST[k]), s, count=1)
    s = rep(s, 'dim.querySelector("p").textContent = v.text || "";', 'dim.querySelector("p").textContent = (who === "mopi" ? v.mopi : v.me) || v.text || "";')
    s = s.replace('mopi: { title: "Pick the five values that matter most to Mopi in his situation",', 'mopi: { title: ' + js(T["pick_mopi"]) + ',')
    s = s.replace('me:   { title: "Now it’s your turn: pick the five values that matter most to you", hint: "This one is about you, not Mopi. There are no right or wrong answers." },',
                  'me:   { title: ' + js(T["pick_me"]) + ', hint: "Tap a card to see what it means. There are no right or wrong answers." },')
    s = rep(s, 'hint: "Give each value a day.",\n', 'hint: ' + js(T["plan_hint"]) + ',\n')
    s = rep(s, 'me:   { title: "What would your values look like in your next 5 days?", hint: "Give each of your values a day.",\n          tray: "My top 5 values",',
            'me:   { title: ' + js(T["plan_me"]) + ', hint: ' + js(T["plan_hint"]) + ',\n          tray: ' + js(T["plan_tray_me"]) + ',')
    s = rep(s, 'title: "Support ★ or Challenge ⚠︎?", hint:', 'title: ' + js(T["mark_t"]) + ', hint:')
    s = rep(s, '"Pick a mark"', js(T["pick_sym"]))
    s = rep(s, 'title: "What makes our Digital Wellbeing Ecosystem?",', 'title: ' + js(T["rings_t"]) + ',')
    s = rep(s, '{ id: "me", name: "Me", title: "Feelings, Body, Values",', '{ id: "me", name: "Me", title: ' + js(T["me_title"]) + ',')
    s = rep(s, 'body: "Where you are changes how and when you use your phone.",', 'body: ' + js(T["places_body"]) + ',')
    s = rep(s, '.mpick { position: absolute; top: 210px;', '.mpick { position: absolute; top: 236px;')
    s = rep(s, '.hbox { position: absolute; top: 470px; width: 520px; height: 420px; border-radius: 40px; background: #fff; text-align: left; padding: 50px 46px;',
            '.hbox { position: absolute; top: 550px; width: 486px; height: 318px; border-radius: 30px; background: #fff; text-align: left; padding: 26px 36px;')
    s = rep(s, '.hbox img.ic { width: 120px; height: 95px;', '.hbox img.ic { width: 90px; height: 70px;')
    s = rep(s, '.hbox h2 { font-size: 34px; font-weight: 800; color: var(--P); margin: 24px 0 14px; }', '.hbox h2 { font-size: 32px; font-weight: 800; color: var(--P); margin: 14px 0 8px; }')
    s = rep(s, '.hbox p { font-size: 22px;', '.hbox p { font-size: 20px;')
    s = rep(s, '.hbox .state { position: absolute; left: 46px; bottom: 36px;', '.hbox .state { position: absolute; left: 36px; bottom: 22px;')
    s = s.replace("</style>", ".award .gemBig { animation: gemspin var(--spin, 1.6s) steps(23) infinite; } #rings .ring:focus { outline: none !important; } html[lang=my] .revlo, html[lang=lo] .revlo, html[lang=th] .revlo { line-height: 1.55 !important; }</style>", 1)   # award gem keeps spinning; no box outline on clicked rings
    s = rep(s, '"You marked it " + (marks[i] === "star" ? "★" : "!")', '(marks[i] === "star" ? ' + js(T["mk_put_star"]) + ' : ' + js(T["mk_put_bang"]) + ')')
    s = s.replace("</style>", "#planMopi .chip, #planMe .chip { top: 461px !important; height: 100px; } #planMopi .chip img, #planMe .chip img, #planMopi .chip .ph, #planMe .chip .ph { width: 76px; height: 76px; } #planMopi .day, #planMe .day { top: 596px !important; height: 306px; } #planMopi .dfull .vs, #planMe .dfull .vs { font-size: 16px; line-height: 1.28; } #planMopi .day h3, #planMe .day h3 { height: 70px; }"
                  " #planMopi .dslot, #planMe .dslot, #planMopi .dfull, #planMe .dfull { top: 80px; height: 212px; } #planMopi .dfull, #planMe .dfull { padding-top: 14px !important; } #planMopi .dfull img, #planMe .dfull img, #planMopi .dfull .ph, #planMe .dfull .ph { display: none; } #planMopi .dslot, #planMe .dslot { gap: 8px; }</style>", 1)
    s = rep(s, 'y = i < 3 ? 318 : 624;', 'y = i < 3 ? 344 : 644;')
    s = rep(s, '"left:510px;top:196px;width:900px;height:104px;border-radius:52px;background:#fff"', '"left:510px;top:222px;width:900px;height:104px;border-radius:52px;background:#fff"')
    s = rep(s, '"left:556px;top:234px;font-size:22px;color:var(--g3)"', '"left:556px;top:260px;font-size:22px;color:var(--g3)"')
    # flow: Mopi's values -> his calendar story -> his plan; the old bridge (st5) and myth intro are no longer used
    s = rep(s, 'pickScreen("mopi", "planMopi");', 'pickScreen("mopi", "planStory");')
    s = rep(s, 'const Y0 = who === "me" ? 280 : 250;', 'const Y0 = 186;')
    s = rep(s, '"left:1432px;top:150px;width:400px;text-align:right;', '"left:1432px;top:128px;width:400px;text-align:right;')
    s = rep(s, '"mythIntro", "m1",', '"m1",')
    s = rep(s, '"web", "rings", "mark", "st5", "pickMopi", "planMopi", "compass",', '"web", "rings", "ecoBridge", "mark", "mopiVals", "valuesWhy", "pickMopi", "planStory", "planMopi", "compass",')
    s = rep(s, ': id === "web" || id === "rings" ? "Mopi’s digital life" : id === "mark" ? "Supports or challenges"',
            ': id === "web" || id === "rings" || id === "ecoBridge" ? "Mopi’s digital life" : /^(mark|mopiVals|valuesWhy|planStory)$/.test(id) ? "Supports or challenges"')
    # diamond pop-up after an introduction activity returns to the introduction
    s = rep(s, 'const b = award.querySelector("button"); b.disabled = true;',
            'const b = award.querySelector("button"); b.firstChild.textContent = /^(ff|why|myth)$/.test(key) ? ' + js(T["back_intro"]) + ' : "Continue"; b.disabled = true;')
    # free-mode Back buttons follow the new flow (web and "your turn" get their own)
    s = rep(s, '["web", "st4", 170], ', '')
    s = rep(s, '["mark", "rings", 230, 1], ["pickMopi", "st5", 200], ["planMopi", "pickMopi", 200], ["compass", "planMopi"],',
            '["mark", "ecoBridge", 230, 1], ["pickMopi", "valuesWhy", 200], ["planMopi", "planStory", 200],')
    cfg = {"T": T, "LO": LO, "WEB": C.WEB_NOTES, "VT": vals_thoughts(C), "VN": getattr(C, "VALS_NARR", VALS_NARR), "PC": getattr(C, "PLANS_CHIP", PLANS_CHIP),
           "PN": getattr(C, "PLANS_NARR", PLANS_NARR), "RM": getattr(C, "RINGS_MOPI", {})}
    s = rep(s, "\n  // c = the primary was centred in its container", "\n  const RV = " + js(cfg) + ";\n" + LESSON_JS + "\n  // c = the primary was centred in its container")
    return s


LESSON_JS = r"""
  /* ===================== revision 1 (25 Dec 2026): ID lead's storyboard edits ===================== */
  ["vals", "plans", "ecob"].forEach(k => { IMG[k] = "img/" + k + ".webp"; });
  const RT = RV.T;
  const label = (b, t) => { const sp = b.querySelector("span:not([aria-hidden])"); if (sp) sp.textContent = t; return b; };
  const fresh = (b, fn) => { const n = b.cloneNode(true); b.replaceWith(n); n.addEventListener("click", fn); return n; };
  const prim = id => [...screens[id].querySelectorAll(":scope > .btn.primary")].pop();
  const INTRO = /^(hub|ff|why\d|m\d|mf\d(ok|no)|mythSum)$/;
  const ctEl = document.getElementById("ctitle");
  // longer languages: shrink a text box's type until it fits its space (runs on screen entry and when the language changes)
  const FITS = [];
  const fitNow = ([e, mw, mh, min, pre]) => { if (!e.offsetParent) return; let f = e._fs || (e._fs = parseFloat(e.style.fontSize) || parseFloat(getComputedStyle(e).fontSize)); e.style.fontSize = f + "px";
    if (pre) mw = pre(e);
    const wide = () => { if (!mw) return false; const r = document.createRange(); r.selectNodeContents(e); const k = e.getBoundingClientRect().width / e.offsetWidth || 1, cs = getComputedStyle(e);
      return e.scrollWidth > mw + 1 || r.getBoundingClientRect().width / k > mw - 2 * Math.max(parseFloat(cs.paddingLeft), /btn/.test(e.className) ? e.offsetHeight * .35 : 0) + 1; };   // pill buttons keep room at their round ends   // centred content can overflow on both sides
    while (f > min && (wide() || (mh && e.scrollHeight > mh + 1))) { f -= 1; e.style.fontSize = f + "px"; } };
  // a pill button first grows (up to half again its width; Back buttons grow to the left), then its type shrinks if still needed
  const growBtn = b => { const w0 = b._w0 || (b._w0 = parseFloat(b.style.width)); if (b._l0 === undefined) b._l0 = b.style.left; b.style.width = w0 + "px"; b.style.left = b._l0;
    const r = document.createRange(); r.selectNodeContents(b); const k = b.getBoundingClientRect().width / b.offsetWidth || 1, need = r.getBoundingClientRect().width / k + b.offsetHeight * .75;
    if (need > w0) { const w = Math.min(need, w0 * 1.5); b.style.width = w + "px"; if (b.classList.contains("back") && /px$/.test(b._l0)) b.style.left = (parseFloat(b._l0) - (w - w0)) + "px"; }
    return parseFloat(b.style.width); };
  const fitT = (e, mw, mh, min, pre) => { const it = [e, mw, mh, min || 16, pre]; FITS.push(it); new MutationObserver(() => fitNow(it)).observe(e, { childList: true, characterData: true, subtree: true }); return e; };
  const go0 = go; go = id => { if (id === "mythIntro") id = "m1"; if (id === "st5") id = "mopiVals"; go0(id); ctEl.textContent = COURSE_TITLE + (INTRO.test(id) ? " " + RT.intro : "");
    const run = () => FITS.forEach(fitNow); run(); setTimeout(run, 60); setTimeout(run, 400); };

  /* ---- hub: storyboard layout (objectives at left, smaller boxes, one button under them) ---- */
  { const s = screens.hub; const ps = s.querySelectorAll(":scope > p.abs"); ps[0].style.display = "none"; ps[1].style.display = "none";
    s.querySelector("h1").style.top = "160px";
    const lo = el("div", "abs", "left:264px;top:302px;width:1420px;font-size:29px;color:var(--g1)"); lo.appendChild(txt("p", null, "font-size:1.03em;font-weight:800;margin:0 0 2px", RT.lo_head));
    const ul = el("ul", null, "margin:0;padding-left:72px;font-size:1em;line-height:1.16;color:var(--g1)"); ul.className = "revlo"; RV.LO.forEach(t => ul.appendChild(txt("li", null, null, t))); lo.appendChild(ul); s.appendChild(fitT(lo, 0, 232, 18));
    s.querySelectorAll(":scope > .hbox").forEach((b, i) => { b.style.left = (247 + i * 507) + "px"; fitT(b.querySelector("p"), 0, 90, 12); });
    const hg = btn(s, 1360, 900, 388, 76, "primary", "", () => { const nx = HUB.boxes.find(b => !hubDone[b.id]); go(!nx ? "st1" : nx.id === "ff" ? "ff" : nx.id === "why" ? "why1" : "m1"); }, 30);
    const e0 = s._enter; s._enter = () => { e0(); s.querySelectorAll(":scope > .btn").forEach(b => { if (b !== hg) b.style.display = "none"; });
      const nx = HUB.boxes.find(b => !hubDone[b.id]); label(hg, nx ? RT.go_to + nx.title : RT.lms);
      hg.style.cssText += ";width:auto;min-width:280px;left:auto;right:172px;padding:0 44px;white-space:nowrap"; }; }

  /* ---- myth or fact: question and feedback screens rebuilt to the storyboard (no intro screen) ---- */
  // white 3D speech bubble (tail to Mopi) holding "n of 4" in purple
  const pill = (n, x, y) => { const b = el("div", "abs", `left:${x}px;top:${y}px;width:230px;height:213px;background:center/contain no-repeat url(${IMG.bubble});z-index:2;filter:drop-shadow(0 8px 14px rgba(0,0,0,.10))`);
    b.appendChild(txt("span", null, "position:absolute;left:17px;top:0;width:196px;height:91%;display:flex;align-items:center;justify-content:center;white-space:nowrap;font-size:44px;font-weight:800;color:var(--P)", n + RT.of4)); fitT(b.lastChild, 196, 0, 20); return b; };
  // one column for title, card and buttons so every myth/fact screen keeps the same gaps
  const col = (x, w) => el("div", "abs", `left:${x}px;top:0;width:${w}px;height:1000px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:36px`);
  const inRow = b => { b.style.position = "relative"; b.style.left = "auto"; b.style.top = "auto"; return b; };
  MYTH.items.forEach((m, i) => { const n = i + 1, q = screens["m" + n]; q.innerHTML = ""; q.className = "screen"; q._bg = null; q._bgCss = "#9FE4F6";
    q.appendChild(img("big_mopi", "abs", "left:20px;top:290px;height:1000px"));
    const c = col(696, 916); q.appendChild(c);
    const hd = el("div", null, "position:relative;width:100%"); c.appendChild(hd);   // bubble rides with the title
    hd.appendChild(focusable(txt("h1", null, "margin:0;text-align:center;font-size:72px;font-weight:800;line-height:1.1;color:var(--P)", RT.mf_q))); hd.appendChild(pill(n, -190, -96));
    c.appendChild(txt("p", null, "margin:0;width:100%;box-sizing:border-box;padding:34px 56px;border-radius:24px;background:#fff;text-align:center;font-size:44px;font-weight:700;line-height:1.35;color:var(--g1)", m.st));
    const row = el("div", null, "display:flex;gap:36px;justify-content:center"); c.appendChild(row);
    const tf = []; [[RT.myth_b, false], [RT.fact_b, true]].forEach(([lab, v]) => { const b = inRow(txt("button", "tfbtn", "width:280px;height:86px;font-size:38px", lab)); b._v = v; tf.push(b);
      b.addEventListener("click", () => { if (mythAns[i] !== undefined) return; const ok = v === m.fact; mythAns[i] = ok; mythPick[i] = v; saveSoon(); go("mf" + n + (ok ? "ok" : "no")); }); row.appendChild(b); });
    const sf = inRow(btn(q, 0, 0, 300, 76, "primary", RT.see_fb, () => go("mf" + n + (mythAns[i] ? "ok" : "no")), 30)); sf.style.display = "none"; c.appendChild(sf);
    const dots = el("div", "abs", "left:991px;top:952px;display:flex;gap:46px"); q.appendChild(dots);
    q._enter = () => { dots.innerHTML = ""; MYTH.items.forEach((_, k) => { dots.appendChild(el("span", null, "width:62px;height:62px;border-radius:50%;box-sizing:border-box;" +
        (k === i ? "background:#fff;border:5px solid #1EA7E8" : mythAns[k] !== undefined ? "background:#B9DCC9;border:4px solid #7FB89A" : "background:rgba(255,255,255,.75);border:4px solid #fff"))); });
      const done = mythAns[i] !== undefined; sf.style.display = done ? "flex" : "none";
      tf.forEach(b => { const me = done && b._v === mythPick[i]; b.style.background = me ? "var(--P)" : "#fff"; b.style.color = me ? "#fff" : "var(--P)"; b.style.opacity = done && !me ? ".55" : "1"; b.setAttribute("aria-pressed", me); }); };
    [true, false].forEach(ok => { const f = screens["mf" + n + (ok ? "ok" : "no")]; f.innerHTML = ""; f.className = "screen"; f._bg = null; f._bgCss = ok ? "#E2F2DA" : "#F0E5F4";
      f.appendChild(img(ok ? "mopi_happy" : "big_mopi", "abs", "left:20px;top:280px;height:1000px"));   // correct answers get a happy Mopi
      const c2 = col(634, 1130); f.appendChild(c2);
      const hd2 = el("div", null, "position:relative;width:100%"); c2.appendChild(hd2);
      hd2.appendChild(focusable(txt("h1", null, "margin:0;text-align:center;white-space:pre-line;font-size:72px;font-weight:800;line-height:1.25;color:var(--P)", RT[(m.fact ? "fact" : "myth") + (ok ? "_ok" : "_no")]))); hd2.appendChild(pill(n, -190, -40));
      c2.appendChild(txt("p", null, "margin:0;width:100%;box-sizing:border-box;padding:40px 60px;border-radius:24px;background:#fff;font-size:36px;font-weight:600;line-height:1.5;color:var(--g1)", m.body));
      const r2 = el("div", null, "display:flex;gap:30px;justify-content:center"); c2.appendChild(r2);
      r2.appendChild(inRow(btn(f, 0, 0, 214, 76, "outline back", "Back", () => go("m" + n), 32)));
      r2.appendChild(inRow(btn(f, 0, 0, 214, 76, "primary", "Next", () => go(n < MYTH.items.length ? "m" + (n + 1) : "mythSum"), 32)));
      }); });

  /* ---- story: Back from part 1 goes to the introduction ---- */

  /* ---- many things shape our digital life: kitchen background, collage of Mopi's story, five icons ---- */
  { const s = screens.web; s.innerHTML = ""; const seen = new Set(); s.className = "screen";
    const bgi = el("img", "abs", "left:0;top:0;width:1920px;height:1080px;object-fit:cover"); bgi.src = IMG.web_bg; bgi.alt = ""; s.appendChild(bgi);
    s.appendChild(el("div", "abs card", "left:78px;top:93px;width:1100px;height:942px;border-radius:40px"));
    s.appendChild(focusable(txt("h1", "abs", "left:98px;top:168px;width:1060px;text-align:center;font-size:52px;font-weight:800;white-space:nowrap;color:var(--P)", RT.web_t))); fitT(s.lastChild, 1060, 0, 30);
    s.appendChild(txt("p", "abs", "left:98px;top:240px;width:1060px;text-align:center;font-size:27px;line-height:1.25;color:var(--g2)", RT.web_h)); fitT(s.lastChild, 0, 70, 18);
    const Q = [["st1", 99, 357], ["st2", 645, 357], ["st3", 99, 674], ["st4", 645, 674]], QW = 528, QH = 300;
    const panes = Q.map(([k, x, y]) => { const w = el("div", "abs", `left:${x}px;top:${y}px;width:${QW}px;height:${QH}px;overflow:hidden`);
      const im = el("img", null, "width:100%;height:100%;object-fit:cover"); im.src = IMG[k] || IMG.st5; im.alt = ""; w.appendChild(im);
      const ov = txt("div", null, "position:absolute;inset:0;display:none;align-items:center;justify-content:center;text-align:center;padding:30px 70px;background:rgba(33,33,33,.72);color:#fff;font-size:28px;font-weight:600;line-height:1.35", ""); w.appendChild(ov); w._ov = ov; s.appendChild(w); return w; });
    const cbox = txt("div", "abs", "left:380px;top:540px;width:600px;display:none;padding:30px 44px;background:rgba(33,33,33,.86);color:#fff;font-size:28px;font-weight:600;line-height:1.35;text-align:center;z-index:3", ""); s.appendChild(cbox);
    const N = [["school", "ic_school", 115, 368, 0], ["people", "ic_people", 1162, 368, 1], ["rules", "ic_scale", 628, 664, -1], ["phone", "ic_phone", 115, 959, 2], ["home", "ic_house", 1162, 959, 3]];
    const nb = btn(s, 1600, 984, 222, 84, "white", "Next", () => give("web", seen.size, () => go("rings")), 32);
    btn(s, 1356, 984, 222, 84, "white back", "Back", () => go(STORY.length === 3 ? "st3" : "st4"), 32);
    let rulesBtn = null;
    N.forEach(([k, ic, cx, cy, qi]) => { const t = RV.WEB[k]; const b = el("button", "node", `left:${cx - 79}px;top:${cy - 79}px;width:158px;height:158px;background:#fff;z-index:4;transition:left .35s ease,top .35s ease`);
      b.appendChild(img(ic, null, "width:100px;height:100px")); b.appendChild(txt("span", "seen-mark", null, "✓")); b.setAttribute("aria-label", t); b._home = [cx - 79, cy - 79];
      if (k === "rules") rulesBtn = b;
      b.addEventListener("click", () => { panes.forEach(p => p._ov.style.display = "none"); cbox.style.display = "none"; s.querySelectorAll(".node.show").forEach(n => n.classList.remove("show")); b.classList.add("show");
        rulesBtn.style.left = rulesBtn._home[0] + "px"; rulesBtn.style.top = rulesBtn._home[1] + "px";
        if (qi >= 0) { panes[qi]._ov.textContent = t; panes[qi]._ov.style.display = "flex"; }
        else { cbox.textContent = t; cbox.style.display = "block"; b.style.left = "190px"; b.style.top = (540 + cbox.offsetHeight / 2 - 79) + "px"; }   // the scale icon steps aside so its note can be read
        if (!seen.has(k)) { seen.add(k); b.classList.add("seen"); } say(t); nb.disabled = seen.size !== N.length; }); s.appendChild(b); });
    s.appendChild(img("big_tilo", "abs", "left:1479px;top:140px;width:441px;height:940px;object-fit:contain"));
    const bq = txt("div", "abs", "left:1220px;top:104px;width:413px;padding:24px 26px;background:#fff;font-size:38px;font-weight:500;line-height:1.25;color:var(--g1);text-align:center", RT.web_q);
    bq.appendChild(el("span", null, "position:absolute;left:300px;bottom:-30px;width:0;height:0;border-left:16px solid transparent;border-right:34px solid transparent;border-top:32px solid #fff")); s.appendChild(bq);
    s.querySelectorAll(":scope > .btn").forEach(b => { b.style.zIndex = 6; s.appendChild(b); });
    s._enter = () => { nb.disabled = seen.size !== N.length; }; }

  /* ---- rings: one panel (title, layer, general note in a box, Mopi's case), the layer's icon in the centre ---- */
  { const s = screens.rings; const kids = [...s.children];
    const h1 = s.querySelector("h1"); h1.style.top = "185px"; h1.style.fontSize = "40px";
    const hint = s.querySelector("#ringHint"); hint.style.display = "none";
    const box = [...s.children].find(n => n.getAttribute && n.getAttribute("aria-live") === "polite");
    box.style.cssText += ";top:320px;height:540px;background:none;box-shadow:none;padding:0 10px";
    const [bl, bt, bb, bm] = box.children; bl.style.display = "none";
    bt.style.cssText += ";font-size:32px;margin:0 0 20px"; bb.style.cssText += ";padding:24px 28px;border-radius:24px;box-shadow:inset 0 0 0 4px var(--P);background:#fff;font-size:24px";
    bm.style.cssText += ";margin-top:24px;font-size:24px";
    bt.textContent = RT.rings_h0; bb.textContent = RT.rings_b0; bm.textContent = RT.rings_m0; box.style.visibility = "";
    kids.filter(n => n.tagName === "DIV" && /explored$/.test(n.textContent)).forEach(n => n.style.display = "none");
    const cen = el("div", "abs", "left:450px;top:418px;width:280px;height:280px;border-radius:50%;background:var(--P);display:none;align-items:center;justify-content:center;overflow:hidden;pointer-events:none"); s.appendChild(cen);
    const ICN = { people: "ic_people", places: "ic_house", platforms: "ic_phone", rules: "ic_scale" }; const seenR = new Set();
    const show = id => { seenR.add(id); cen.innerHTML = ""; cen.style.display = "flex";
      if (id === "me") cen.appendChild(img("mopi_center", null, "height:300px;margin-top:70px")); else cen.appendChild(img(ICN[id], null, "width:150px;height:150px;filter:brightness(0) invert(1)")); };
    s.querySelectorAll("svg g.ring").forEach(g => { const L = RINGS.layers.find(l => g.getAttribute("aria-label") === l.name + " layer"); if (!L) return;
      g.addEventListener("click", () => show(L.id)); g.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") show(L.id); }); });
    fresh(prim("rings"), () => give("rings", seenR.size, () => go("ecoBridge"))); }

  /* ---- narration screen after the rings (rings with Mopi in the centre, Mopi with arms crossed) ---- */
  { const s = screen("ecoBridge", null, "Great job"); s._bgCss = "linear-gradient(180deg,#fff 0%,#B2EBE1 55%,#91E1F6 100%)";
    const sv = screens.rings.querySelector("svg").cloneNode(true); sv.setAttribute("aria-hidden", "true"); sv.style.cssText = "left:304px;top:12px;transform:scale(.904);transform-origin:0 0"; s.appendChild(sv);
    const c = el("div", "abs", "left:720px;top:400px;width:232px;height:232px;border-radius:50%;background:var(--P);overflow:hidden;display:flex;justify-content:center"); c.appendChild(img("mopi_center", null, "height:250px;margin-top:40px")); s.appendChild(c);
    s.appendChild(img("mopi_cross", "abs", "left:1000px;top:150px;width:376px;height:1448px;object-fit:contain"));
    s.appendChild(el("div", "abs", "left:0;top:740px;width:1920px;height:340px;background:rgba(0,0,0,.7)"));   // rings sit under the narration bar, as in the storyboard
    s.appendChild(img("nar_tilo", "narr")); s.appendChild(focusable(txt("p", "ntext", null, RT.ecob)));
    btn(s, 1380, 975, 240, 80, "white back", "Back", () => go("rings"), 32); btn(s, 1640, 975, 240, 80, "white", "Next", () => go("mark"), 32);
    s.querySelectorAll(".narr, .ntext, .btn").forEach(e => e.style.zIndex = 5); }

  /* ---- support or challenge: the question, then one line for each symbol ---- */
  /* ---- support or challenge: layout as designed (title, question, hints, symbol pill, wide 3x2 cards, buttons centred) ---- */
  { const s = screens.mark; const p = s.querySelector(":scope > p.abs"); p.textContent = ""; p.style.top = "222px";
    s.querySelector(":scope > h1").style.cssText += ";top:146px;font-size:46px";
    p.style.fontSize = "22px"; p.appendChild(txt("span", null, "display:block;font-size:1.36em;font-weight:800;color:var(--g1);margin-bottom:1.36em", RT.mark_q));
    p.appendChild(txt("span", null, "display:block", RT.mark_h1)); p.appendChild(txt("span", null, "display:block", RT.mark_h2)); fitT(p, 0, 160, 15);
    const bg = [...s.children].find(e => e.style.borderRadius === "52px"); bg.style.cssText += ";left:566px;top:392px;width:788px;height:96px;border-radius:48px";
    bg.nextElementSibling.style.cssText += ";left:600px;top:426px";
    s.querySelectorAll(".mpick").forEach((b, k) => { b.style.cssText += `;left:${k ? 1072 : 820}px;top:404px;width:${k ? 264 : 230}px;height:72px`; });
    s.querySelectorAll(".mcard").forEach((d, i) => { d.style.cssText += `;left:${[144, 698, 1250][i % 3]}px;top:${i < 3 ? 532 : 734}px;width:526px;height:188px;border-radius:24px`;
      d.children[0].style.cssText += ";left:32px;top:51px;width:86px;height:86px";
      d.children[1].style.cssText += ";left:146px;top:0;width:350px;height:188px;font-size:29px;font-weight:700;line-height:1.3"; });
    const ck = prim("mark"); ck.style.cssText += ";left:876px;top:966px;width:412px;height:78px";
    const bk = s.querySelector(":scope > .btn.back"); if (bk) bk.style.cssText += ";left:632px;top:966px;width:214px;height:78px";
    const pp = s.querySelector(".pop"); if (pp) pp.style.width = "1480px"; }

  /* ---- Mopi wonders about his values; why values matter ---- */
  { const s = screen("mopiVals", null, "Mopi’s values"); s._bgImg = IMG.vals; const ov = el("div", "ov", "inset:0"); ov.setAttribute("aria-hidden", "true"); s.appendChild(ov);
    [["ic3_heart", 0, .3], ["ic3_mag", 1, 1.3], ["ic3_compass", 2, 2.3]].forEach(([ic, k, d]) => { const y = 201 + k * 113;
      ov.appendChild(D(txt("div", null, `position:absolute;left:1264px;top:${y}px;width:504px;height:74px;border-radius:12px;background:#fff;box-shadow:0 6px 16px rgba(0,0,0,.12);display:flex;align-items:center;justify-content:center;padding-left:70px;box-sizing:border-box;font-size:23px;font-weight:800;color:var(--g1)`, RV.VT[k]), d)); fitT(ov.lastChild, 0, 74, 14);
      ov.appendChild(D(img(ic, null, `position:absolute;left:1208px;top:${y - 18}px;width:107px;height:107px;object-fit:contain;filter:drop-shadow(0 4px 8px rgba(0,0,0,.18))`), d)); });
    s.appendChild(img("nar_tilo", "narr")); s.appendChild(focusable(txt("p", "ntext", null, RV.VN)));
    btn(s, 1380, 975, 240, 80, "white back", "Back", () => go("mark"), 32); btn(s, 1640, 975, 240, 80, "white", "Next", () => go("valuesWhy"), 32);
    s._enter = () => replay(ov); }
  { const s = screen("valuesWhy", "grad", RT.why_q);
    const c = el("div", "abs card", "left:110px;top:170px;width:780px;height:640px;border-radius:50px;padding:70px 64px;box-sizing:border-box"); s.appendChild(c);
    c.appendChild(txt("p", null, "font-size:28px;font-weight:700;color:var(--g2);margin:0 0 26px", RT.why_q));
    c.appendChild(focusable(txt("h1", null, "font-size:54px;font-weight:800;line-height:1.2;color:var(--P);margin:0", RT.why_a)));
    const im = el("img", "abs", "left:950px;top:170px;width:880px;height:640px;object-fit:cover;border-radius:50px;box-shadow:0 14px 36px rgba(0,0,0,.12)"); im.src = IMG.why_vals; im.alt = ""; s.appendChild(im);
    btn(s, 1360, 900, 230, 84, "outline back", "Back", () => go("mopiVals"), 32); btn(s, 1620, 900, 230, 84, "primary", "Next", () => go("pickMopi"), 32); }

  /* ---- pick: Back + Continue at the bottom right ---- */
  ["pickMopi", "pickMe"].forEach(id => { const s = screens[id]; const b = prim(id); b.style.top = "960px"; s.querySelector("h1").style.width = "1300px"; });
  /* ---- plan: header card, tray and compact day columns as designed; buttons below the columns ---- */
  ["planMopi", "planMe"].forEach(id => { const s = screens[id]; const b = prim(id); b.style.top = "982px"; b.style.left = "1522px"; b.style.width = "240px"; b.style.height = "80px";
    s.insertBefore(el("div", "abs card", "left:144px;top:167px;width:1622px;height:196px;border-radius:30px"), s.firstChild);
    const av = s.querySelector("img.abs:not(.card)"); if (av) { av.style.left = "180px"; av.style.top = "180px"; av.style.height = "170px"; }
    const h = s.querySelector("h1"); h.style.left = "400px"; h.style.top = "214px"; h.style.width = "1330px"; fitT(h, 0, 96, 24);
    const hn = s.querySelector("#" + id + "H"); if (hn) { hn.style.left = "400px"; hn.style.width = "1330px"; }
    s.querySelector("h2").style.top = "420px"; s.querySelector("h2").style.fontSize = "20px"; s.classList.add("planC"); });
  { const av = screens.planMe.querySelector("img.abs"); av.style.visibility = "hidden";
    screens.planMe.appendChild(img("ic3_compass", "abs", "left:186px;top:186px;width:158px;height:158px;object-fit:contain")); }

  /* ---- Mopi opens his calendar (story screen before his plan) ---- */
  { const s = screen("planStory", null, "Mopi plans his week"); s._bgImg = IMG.plans; const ov = el("div", "ov", "inset:0"); ov.setAttribute("aria-hidden", "true"); s.appendChild(ov);
    ov.appendChild(D(txt("div", null, "position:absolute;left:116px;top:302px;padding:14px 30px;border-radius:40px;background:#fff;box-shadow:0 6px 16px rgba(0,0,0,.12);font-size:28px;font-weight:500;color:var(--g1);white-space:nowrap", ""), .3)); ov.lastChild.appendChild(txt("span", null, "margin-right:10px", "📅")); ov.lastChild.appendChild(txt("span", null, null, RV.PC));
    s.appendChild(img("nar_tilo", "narr")); s.appendChild(focusable(txt("p", "ntext", null, RV.PN)));
    btn(s, 1380, 975, 240, 80, "white back", "Back", () => go("pickMopi"), 32); btn(s, 1640, 975, 240, 80, "white", "Next", () => go("planMopi"), 32);
    s._enter = () => replay(ov); }

  /* ---- your turn (replaces the three explore cards) ---- */
  { const s = screens.compass; s.innerHTML = ""; s.setAttribute("aria-label", RT.yt_t);
    s.appendChild(img("duo_fist", "abs", "left:90px;top:120px;height:960px"));
    const ban = el("div", "abs", "left:930px;top:190px;width:680px;height:200px;border-radius:30px;background:var(--P);transform:rotate(-4deg);box-shadow:0 14px 30px rgba(101,0,147,.25);display:flex;flex-direction:column;justify-content:center;padding-left:60px;box-sizing:border-box;color:#fff"); s.appendChild(ban);
    ban.appendChild(txt("div", null, "font-size:40px;font-weight:800;letter-spacing:.03em", RT.yt_a)); ban.appendChild(txt("div", null, "font-size:84px;font-weight:800;line-height:1;letter-spacing:.02em", RT.yt_b));
    s.appendChild(img("ic3_compass", "abs", "left:1540px;top:110px;width:190px;height:190px;object-fit:contain;transform:rotate(12deg)"));
    s.appendChild(focusable(txt("h1", "abs", "left:950px;top:450px;width:860px;height:112px;font-size:46px;font-weight:800;line-height:1.2;color:var(--P)", RT.yt_t))); fitT(s.lastChild, 0, 112, 28);
    s.appendChild(txt("p", "abs", "left:950px;top:580px;width:860px;height:290px;font-size:30px;line-height:1.45;color:var(--g2)", RT.yt_body)); fitT(s.lastChild, 0, 290, 20);
    btn(s, 1380, 900, 230, 84, "outline back", "Back", () => go("planMopi"), 32); btn(s, 1640, 900, 230, 84, "primary", "Next", () => go("pickMe"), 32); }

  Object.values(screens).forEach(sc => sc.querySelectorAll(".btn, .tfbtn, .mpick").forEach(b => { const w = parseFloat(b.style.width); if (!w) return; b.style.whiteSpace = "nowrap"; fitT(b, w, 0, 18, b.classList.contains("btn") ? growBtn : null); }));
"""


# shared story-screen lines (a country may override them in its content module)
VALS_NARR = "Now Mopi knows that our feelings, body and values are part of the ecosystem too. He realises he doesn’t know his values yet."
PLANS_CHIP = "Opens his calendar app to plan his values to-do list"
PLANS_NARR = "Mopi now knows which values can help his digital wellbeing. He plans to work on them over the next 5 days."
VT3 = "But what are my values?"
vals_thoughts = lambda C: list(C.VALS_THOUGHTS) + ([VT3] if len(C.VALS_THOUGHTS) == 2 else [])
MYTH_ITEMS = [("Digital wellbeing simply means less screen time.", False, "Time is only one signal, and a weak one. How, why and with whom you use technology matters more, and whether it fits your values and your offline life."),
              ("Spending hours online doesn’t automatically mean you’re addicted.", True, "A lot of use is normal at your age. A real problem means losing control, letting it push out other things that matter, and carrying on even when it clearly hurts you, for a long time."),
              ("Strict rules and bans are all teens need to stay safe online.", False, "Rules can help, but on their own they don’t build skills or trust. Studies in many countries found teens with very strict rules had weaker digital skills, and weren’t much safer."),
              ("Knowing your values can help you make good choices online, even when no adult is watching.", True, "Rules work while someone checks. Your values come with you into private chats, games and late nights. Teens in one study were more motivated by their values than by warnings.")]
# shared pictures (Mopi/Tilo assets and ElevenLabs scenes made for Brunei), copied into every country build
SCN = pathlib.Path(__file__).resolve().parents[1] / "br/_src/scenes"
GEN_LESSON_IMG = {"vals": "lesson_vals.png", "plans": "lesson_plan.png", "ecob": "grad_bg.png"}
GEN_EXTRA_IMG = {"ic3_heart": "ic3_heart.webp", "ic3_mag": "ic3_mag.webp", "ic3_compass": "ic3_compass.webp", "why_vals": "why_vals.webp", "duo_fist": "duo_fist.webp",
                 "web_bg": "web_bg.webp", "mopi_cross": "mopi_cross.webp", "mopi_happy": "mopi_happy.webp", "bubble": "bubble.webp"}


def add_images(s, d, extra=None):
    """Copy the shared lesson pictures into build folder d (lesson) and list them in IMG."""
    from PIL import Image
    for k, f in GEN_LESSON_IMG.items(): Image.open(SCN / f).convert("RGB").save(d / "img" / (k + ".webp"), quality=82)
    ex = {k: SCN / f for k, f in GEN_EXTRA_IMG.items()}; ex.update(extra or {})
    for k, f in ex.items(): __import__("shutil").copy(f, d / "img" / (k + ".webp"))
    return s.replace("const IMG = {", "const IMG = {" + ", ".join(f'"{k}": "img/{k}.webp"' for k in ex) + ", ", 1)


def narr_lesson(C):
    t = lambda k: T[k].replace("\n", " ")
    hub = "Foundations of Digital Wellbeing. " + T["lo_head"] + " " + " ".join(x + "." for x in LO)
    N = {"hub": hub, "hub2": hub, "hub3": hub,
         "web": T["web_t"] + ". " + T["web_h"] + " " + T["web_q"],
         "rings": T["rings_t"] + ". " + T["rings_h0"] + ". " + T["rings_b0"] + " " + T["rings_m0"],
         "ecoBridge": T["ecob"], "mark": "Support or challenge? " + T["mark_q"] + " " + T["mark_h1"] + " " + T["mark_h2"],
         "mopiVals": getattr(C, "VALS_NARR", VALS_NARR), "valuesWhy": T["why_q"] + " " + T["why_a"],
         "pickMopi": T["pick_mopi"] + ". Tap a card to see what it means. There are no right or wrong answers.",
         "planStory": getattr(C, "PLANS_NARR", PLANS_NARR), "planMopi": "What would these values look like in Mopi’s next 5 days? " + T["plan_hint"],
         "compass": "Now it’s your turn! " + T["yt_t"] + ". " + T["yt_body"],
         "pickMe": T["pick_me"] + ". Tap a card to see what it means. There are no right or wrong answers.",
         "planMe": T["plan_me"] + " " + T["plan_hint"]}
    return N


def narr_myth(MYTH):
    N = {}
    for i, (st, fact, body) in enumerate(MYTH, 1):
        N[f"m{i}"] = f"{T['mf_q']} {i}{T['of4']}. {st}"
        for ok in (True, False):
            N[f"mf{i}{'ok' if ok else 'no'}"] = T[("fact" if fact else "myth") + ("_ok" if ok else "_no")].replace("\n", " ") + " " + body
    return N
