"""Apply the Module 0 demo decisions to the Module 1 Thailand web objects.
Reads each index.html from git (commit 294de35, the Module 1 builds before this pass) so it can be re-run safely.
Shared engine changes (read-aloud, captions, language, focus) are taken from m0/th/_src/patch.py, read-only.
Run from the repo root:  python3 m1/th/_src/patch.py
"""
import subprocess, shutil, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]   # repo root
BASE = "294de35"
HERE = ROOT / "m1/th"
SRC = HERE / "_src"
VER = (SRC / "VERSION").read_text().strip()   # cache-busting version, bumped on every release

# common() and rep() come unchanged from the Module 0 patch (read only, nothing under m0/ is edited)
_m0 = (ROOT / "m0/th/_src/patch.py").read_text()
exec(_m0[_m0.index("def rep("):_m0.index("# ---------- pre-test and post-test")])


def orig(part):
    return subprocess.run(["git", "show", f"{BASE}:m1/th/{part}/index.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def audio_tables(s, part):
    """FILES and the read-aloud recording lists come from the audio folders, so a new recording is used as soon as it is there."""
    A = HERE / part / "audio"
    i = s.index("const FILES = ") + 14; F, j = json.JSONDecoder().raw_decode(s[i:])
    F = {l: sorted(f.stem for f in (A / l).glob("*.mp3")) for l in ("en", "th")}
    s = s[:i] + json.dumps(F) + s[i + j:]
    i = s.index("const RD = ") + 11; R, j = json.JSONDecoder().raw_decode(s[i:])
    for l in ("en", "th"): R[l] = {f.stem: 1 for f in sorted((A / l / "r").glob("*.mp3"))}
    return s[:i] + json.dumps(R, ensure_ascii=False) + s[i + j:]


def narr(s, part):
    """Every screen has a voice-over line that says what the screen shows (_src/narr_<part>.json, built by qc.py)."""
    p = SRC / f"narr_{part}.json"
    if not p.exists(): return s
    N = json.loads(p.read_text())
    i = s.index("const NARR = ") + 13; _, j = json.JSONDecoder().raw_decode(s[i:])
    return s[:i] + json.dumps(N, ensure_ascii=False) + s[i + j:]


# ---------- pre-test and post-test ----------
POST_FINISH = _m0[_m0.index("POST_FINISH = r'''") + 18:_m0.index("'''", _m0.index("POST_FINISH = r'''") + 18)]


def prepost(s, post):
    pre = "post" if post else "pre"
    if post:
        flag = ('  const POSTK = "tdwi_m1y_th_post"; let POSTREC = null; try { POSTREC = JSON.parse(localStorage.getItem(POSTK) || "null"); } catch (e) {}\n'
                '  const FREE = !!(POSTREC && POSTREC.n >= 1);   // after the first take: every screen can be skipped and revisited\n')
    else:
        flag = '  const PREK = "tdwi_m1y_th_pre_done"; let FREE = false; try { FREE = localStorage.getItem(PREK) === "1"; } catch (e) {}   // after the first take: skip and revisit freely\n'
    s = rep(s, "  const byKey = k => VALUES.find(v => v.key === k);\n", "  const byKey = k => VALUES.find(v => v.key === k);\n" + flag)
    s = rep(s, '    b.addEventListener("click", fn); parent.appendChild(b); return b; }\n\n  /* ---------- 1–3 story',
            '    if (FREE) Object.defineProperty(b, "disabled", { get: () => false, set: () => {} });\n'
            '    b.addEventListener("click", fn); parent.appendChild(b); return b; }\n\n  /* ---------- 1–3 story')
    # feedback screens: fb0l/fb1l already hold both characters (fb0r/fb1r are blank), so move the text clear of them
    s = rep(s, 'false, 452, [{ img: "fb0l", x: 0, h: 757 }, { img: "fb0r", right: 1, h: 696 }]', 'false, 640, [{ img: "fb0l", x: 0, h: 757 }]')
    s = rep(s, 'false, 452, [{ img: "fb1l", x: 19, h: 677 }, { img: "fb1r", right: 1, h: 593 }]', 'false, 640, [{ img: "fb1l", x: 19, h: 677 }]')
    # a skipped question is not scored
    k = "K_post" if post else "K_pts"
    s = rep(s, f'"Next", () => {{ S.kDone = true; setSL("{k}", S.k);', f'"Next", () => {{ if (S.k === null) {{ go("afeel"); return; }} S.kDone = true; setSL("{k}", S.k);')
    # feelings and tactics score only when done (any answer); skipping scores 0
    s = rep(s, '() => { S.a = 1; setSL(SLV.A, 1); pushTotal(); go("pract"); }', '() => { S.a = S.feel.every(v => v != null) ? 1 : 0; setSL(SLV.A, S.a); pushTotal(); go("pract"); }')
    s = rep(s, '() => { S.p = 1; setSL(SLV.P, 1); pushTotal();', '() => { S.p = S.prac.length ? 1 : 0; setSL(SLV.P, S.p); pushTotal();')
    if not post:
        s = rep(s, 'setSL(SLV.done, true); go("finish"); }, 34);', 'setSL(SLV.done, true); try { localStorage.setItem(PREK, "1"); } catch (e) {} go("finish"); }, 34);')
    else:
        a = s.index("/* ---------- 12 finish ---------- */"); b = s.index('\n  window.__go = go; go("story1");\n})();')
        s = s[:a] + POST_FINISH.replace("look at Mopi’s story again", "look at the five designs again") + "\n" + s[b:]
    # Back beside the primary on screens that had none (free mode): right-aligned primary, Back right beside it
    s = rep(s, '\n  window.__go = go; go("story1");\n})();', '''
  if (FREE) [["afeel", () => S.k === null ? "kq" : "kfb" + S.k], ["pract", "afeel"], ["finish", "pract", 1]].forEach(([id, to, c]) => {
    const sc = screens[id], nb = [...sc.querySelectorAll(":scope > .btn.primary")].pop(); if (!nb) return;
    const L = parseFloat(nb.style.left); if (c) nb.style.left = (L + 130) + "px";
    nextBtn(sc, (c ? L + 130 : L) - 260, parseFloat(nb.style.top), 230, parseFloat(nb.style.height), "outline back", "Back", () => go(typeof to === "function" ? to() : to), 34); });

  window.__go = go; go("story1");
})();''')
    return s


# ---------- lesson ----------
def lesson(s):
    # every screen can be skipped; no locked hub boxes
    s = rep(s, '    b.addEventListener("click", fn); parent.appendChild(b); return b; }\n  const D = (n, d)',
            '    Object.defineProperty(b, "disabled", { get: () => false, set: () => {} });   // every screen can be skipped\n'
            '    b.addEventListener("click", fn); parent.appendChild(b); return b; }\n  const D = (n, d)')
    s = rep(s, '        else { bx.classList.add("locked"); bx.setAttribute("aria-disabled", "true"); bx._st.textContent = "Locked"; }',
            '        else { bx.removeAttribute("aria-disabled"); bx._st.textContent = "Not started"; }')
    s = rep(s, 'give("ff", FUNFACTS.length,', 'give("ff", flipped.size,')
    # myth: Back on the left of the card, Skip on the right; "See feedback" replaces Skip after answering
    s = rep(s, '    const seeFb = btn(s, 1205, 890, 300, 84, "primary", "See feedback", () => go("mf" + n + (mythAns[i] ? "ok" : "no")), 30); seeFb.style.display = "none";',
            '    const seeFb = btn(s, 1540, 975, 300, 76, "primary", "See feedback", () => go("mf" + n + (mythAns[i] ? "ok" : "no")), 28); seeFb.style.display = "none";\n'
            '    btn(s, 860, 975, 230, 76, "outline back", "Back", () => go(n === 1 ? "mythIntro" : mythAns[i - 1] === undefined ? "m" + (n - 1) : "mf" + (n - 1) + (mythAns[i - 1] ? "ok" : "no")), 28);\n'
            '    const skp = btn(s, 1610, 975, 230, 76, "outline skip", "Skip", () => go(n < MYTH.items.length ? "m" + (n + 1) : "mythSum"), 28);')
    s = rep(s, 'hintP.textContent = "Your answer is saved."; hintP.style.top = "990px"; seeFb.style.display = "flex";',
            'hintP.textContent = "Your answer is saved."; hintP.style.top = "880px"; seeFb.style.display = "flex"; skp.style.display = "none";')
    s = rep(s, '"Tap True or False."); s.appendChild(hintP);', '""); s.appendChild(hintP);')
    s = rep(s, '    btn(s, 1105, 600, 270, 84, "primary", "Start", () => { mythScore = 0; go("m1"); }, 34); }',
            '    btn(s, 975, 600, 230, 84, "outline back", "Back", () => go("hub"), 34);\n'
            '    btn(s, 1235, 600, 270, 84, "primary", "Start", () => { mythScore = 0; go("m1"); }, 34); }')
    s = rep(s, '    btn(s, 810, 860, 300, 84, "primary", "Continue", () => give("myth", mythAns.filter(Boolean).length, backToHub("myth")), 34); }',
            '    btn(s, 695, 860, 230, 84, "outline back", "Back", () => { const L = MYTH.items.length, a = mythAns[L - 1]; go(a === undefined ? "m" + L : "mf" + L + (a ? "ok" : "no")); }, 34);\n'
            '    btn(s, 955, 860, 300, 84, "primary", "Continue", () => give("myth", mythAns.filter(Boolean).length, backToHub("myth")), 34); }')
    # hub: a status line that changes with progress, same three lines as the hub voice-over (hub, hub2, hub3)
    s = rep(s, 'line-height:1.45;color:var(--g2)", HUB.intro));\n',
            'line-height:1.45;color:var(--g2)", HUB.intro));\n'
            '    const hst = txt("p", "abs", "left:240px;top:330px;width:1440px;text-align:center;font-size:30px;font-weight:800;color:var(--P)", ""); s.appendChild(hst);\n')
    s = rep(s, "      nb.disabled = !HUB.boxes.every(b => hubDone[b.id]); };",
            "      const nd = HUB.boxes.filter(b => hubDone[b.id]).length;\n"
            "      hst.textContent = nd === 0 ? \"Start with Fun Facts.\" : nd < 3 ? \"Well done! Choose the next box to continue.\" : \"You’ve finished all three. Select Next to continue.\";\n"
            "      nb.disabled = !HUB.boxes.every(b => hubDone[b.id]); };")
    s = rep(s, "  function boot2(o) { READY = true;\n",
            "  function boot2(o) { READY = true;\n"
            "    const AT = new URLSearchParams(location.search).get(\"at\");\n"
            "    if (AT && screens[AT]) { if (o) restore(o); go(AT); startSession(o ? \"continue\" : \"start\"); return; }\n")

    # story and bridge screens: Back 230 wide, 30 px left of Next
    s = rep(s, 'btn(s, 1380, 975, 240, 80, "white back", "Back", () => go(i ? "st" + i : "hub"), 32);', 'btn(s, 1380, 975, 230, 80, "white back", "Back", () => go(i ? "st" + i : "hub"), 32);')
    s = rep(s, 'btn(s, 1380, 975, 240, 80, "white back", "Back", () => go("check"), 32);', 'btn(s, 1380, 975, 230, 80, "white back", "Back", () => go("check"), 32);')

    # five designs menu: nothing locked; the next one to do is highlighted; diamonds for the screens actually seen
    s = rep(s, 'const M1S = { refl: {}, fd: {},', 'const M1S = { refl: {}, fd: {}, fv: {},')
    s = rep(s, 'btn(s, 160, 870, 230, 84, "outline back", "Back", () => go("st" + STORY.length), 32);', 'btn(s, 690, 870, 230, 84, "outline back", "Back", () => go("st" + STORY.length), 32);')
    s = rep(s, 'const nb = btn(s, 820, 870, 280, 84, "primary", "Start",', 'const nb = btn(s, 950, 870, 280, 84, "primary", "Start",')
    s = rep(s, 'locked = !done && !cur;', 'locked = false;')
    s = rep(s, 'done ? "✓ Done · Tap to revisit" : cur ? (i ? "Next up" : "Start here") : "Locked"', 'done ? "✓ Done · Tap to revisit" : cur ? (i ? "Next up" : "Start here") : "Not started"')
    s = rep(s, '(done ? ". Done" : cur ? ". Next up" : ". Locked")', '(done ? ". Done" : cur ? ". Next up" : ". Not started")')
    # feature screens: page counter moves left of the buttons; Back sits right beside Next
    s = rep(s, '"left:1440px;top:972px;width:180px;text-align:center;font-size:24px;font-weight:800;color:var(--g3);line-height:60px", "1 / 2"',
            '"left:1040px;top:972px;width:180px;font-size:24px;font-weight:800;color:var(--g3);line-height:60px", "1 / 2"')
    s = rep(s, '"left:1440px;top:972px;width:180px;text-align:center;font-size:24px;font-weight:800;color:var(--g3);line-height:60px", "2 / 2"',
            '"left:1040px;top:972px;width:180px;font-size:24px;font-weight:800;color:var(--g3);line-height:60px", "2 / 2"')
    s = rep(s, 'btn(s, X, 960, 230, 84, "outline back", "Back", () => go("fover"), 32);', 'btn(s, 1380, 960, 230, 84, "outline back", "Back", () => go("fover"), 32);')
    s = rep(s, 'btn(s, X, 960, 230, 84, "outline back", "Back", () => go("f" + n), 32);', 'btn(s, 1380, 960, 230, 84, "outline back", "Back", () => go("f" + n), 32);')
    s = rep(s, 'btn(s, 1640, 960, 200, 84, "primary", "Next", () => go("e" + n), 32); }', 'btn(s, 1640, 960, 200, 84, "primary", "Next", () => go("e" + n), 32); s._enter = () => { M1S.fv["f" + n] = 1; }; }')
    s = rep(s, 'give("feat" + n, 2, () => { M1S.fd[i] = true; go("fover"); }), 32); } });',
            'give("feat" + n, (M1S.fv["f" + n] || 0) + 1, () => { M1S.fd[i] = true; go("fover"); }), 32); } });')
    # quick check: diamonds for the matches made
    s = rep(s, '() => give("check", 5, () => go("lo3"))', '() => { const n = M1S.chk.filter(v => v != null).length; if (n) give("check", n, () => go("lo3")); else go("lo3"); }')
    # tutorials: Next is always there (skip); diamonds only for a tutorial actually done
    s = rep(s, 'nx.style.display = M1S.tstep[i] >= k ? "" : "none"; }; } }); });', 'nx.style.display = ""; }; } }); });')
    s = rep(s, '{ M1S.tdone[i] = true; give("tool" + i, 4, () => go("thub")); }', '{ const ok = M1S.tstep[i] >= t.steps.length - 1; if (ok) { M1S.tdone[i] = true; give("tool" + i, 4, () => go("thub")); } else go("thub"); }')
    # lesson finish: Back + Next pair centred where Next was
    s = rep(s, '    btn(s, 1225, 740, 230, 84, "primary", "Next", () => { say("Closing…");',
            '    btn(s, 1095, 740, 230, 84, "outline back", "Back", () => go("wrap"), 34);\n'
            '    btn(s, 1355, 740, 230, 84, "primary", "Next", () => { say("Closing…");')
    s = rep(s, "    if (i === 2) [0, 1, 2].forEach(", '    if (i === 2 && matchMedia("(prefers-reduced-motion: reduce)").matches) [0, 1, 2].forEach(')
    # fun facts: Back + Next pair centred where Next was
    s = rep(s, '\n  /* ============ RESUME + PROGRESS ============ */', '''
  // pictures with English baked in: Thai mode shows the Thai version (img/<name>_th.webp);
  // design cards play their animated version (img/<name>[_th]_a.webp) unless the learner asked for reduced motion; the quick-check phones stay still
  { const TH_IMG = ["f_bait", "f_recs", "f_notif"], ANIM_IMG = ["f_scroll", "f_auto", "f_notif"], MOVE = !matchMedia("(prefers-reduced-motion: reduce)").matches;
    setInterval(() => { const l = document.documentElement.lang;   // every tick: screens such as the design menu draw their cards late
      document.querySelectorAll("#stage img").forEach(im => { const m = im.getAttribute("src") && im.getAttribute("src").match(/img[/](f_scroll|f_auto|f_bait|f_recs|f_notif)(_th)?(_a)?[.]webp/); if (!m) return;
        const a = MOVE && ANIM_IMG.includes(m[1]) && im.style.height !== "430px";
        const want = "img/" + m[1] + (l === "th" && TH_IMG.includes(m[1]) ? "_th" : "") + (a ? "_a" : "") + ".webp";
        if (im.getAttribute("src") !== want) im.src = want; }); }, 300); }
  [["ff", "hub", 230, 1]].forEach(([id, to, w, c]) => {
    const sc = screens[id], nb = [...sc.querySelectorAll(":scope > .btn.primary")].pop(); if (!nb) return;
    const g = w < 230 ? 20 : 30, L = parseFloat(nb.style.left); if (c) nb.style.left = (L + (w + g) / 2) + "px";
    btn(sc, (c ? L + (w + g) / 2 : L) - w - g, parseFloat(nb.style.top), w, parseFloat(nb.style.height), "outline back", "Back", () => go(to), parseFloat(nb.style.fontSize) || 32); });

  /* ============ RESUME + PROGRESS ============ */''')
    # baked-in English on the feature pictures: Thai overlay (shown in Thai mode only)
    s = rep(s, '    if (i === 4) s.appendChild(txt("div", "abs", "left:150px;top:110px;',
            '    BAKED[i] && BAKED[i].forEach(([css, t]) => { const o = txt("div", "abs th-only", css, t); o.setAttribute("aria-hidden", "true"); s.appendChild(o); });\n'
            '    if (i === 4) s.appendChild(txt("div", "abs", "left:150px;top:110px;')
    s = rep(s, "    const wrap = mk(\"div\", `position:absolute;left:${x}px;top:${y}px;width:${Wd}px;height:${H}px`); parent.appendChild(wrap);",
            "    const wrap = mk(\"div\", `position:absolute;left:${x}px;top:${y}px;width:${Wd}px;height:${H}px`); wrap.className = \"m1k-ph\"; parent.appendChild(wrap);")
    s = rep(s, '"Video. Press and hold for options"', '"Video"')   # symbol-only control: name only (the step text says what to do)
    s = rep(s, "  const NOTIF = ", "  const BAKED = window.TDWI_BAKED || {};\n  const NOTIF = ")
    return s


def shell():
    t = (ROOT / "m0/th/index.html").read_text()
    t = rep(t, "<title>Digital You · Module 0 (Thailand) · Demo</title>", "<title>Digital You · Module 1 (Thailand) · Demo</title>")
    t = t.replace("Digital You · Module 0", "Digital You · Module 1").replace("Digital You · โมดูล 0", "Digital You · โมดูล 1")
    t = rep(t, "/tdwi|m0y|L1State/i", "/tdwi_m1y|L1State/i")
    i = t.index('const V = "') + 11; t = t[:i] + VER + t[t.index('"', i):]
    (HERE / "index.html").write_text(t)


PAT = json.loads((SRC / "pat.json").read_text()) if (SRC / "pat.json").exists() else []

if __name__ == "__main__":
    for part in ("pretest", "lesson", "posttest"):
        s = orig(part)
        s = common(s)
        s = s.replace('<script src="tr_extra.js?v=20261230"></script>\n', '').replace('addon.js?v=20261230', f'addon.js?v={VER}')
        i = s.index("<script"); s = s[:i] + f'<script src="tr_extra.js?v={VER}"></script>\n' + s[i:]   # loaded first: the lesson reads TDWI_BAKED while it builds
        s = lesson(s) if part == "lesson" else prepost(s, part == "posttest")
        s = narr(s, part)
        s = audio_tables(s, part)
        (HERE / part / "index.html").write_text(s)
        shutil.copy(SRC / "addon.js", HERE / part / "addon.js")
        extra = {}
        for f in ("tr_shared.json", f"tr_{part}.json"):
            if (SRC / f).exists(): extra.update(json.loads((SRC / f).read_text()))
        sec = SRC / f"sec_{part}.json"; baked = SRC / f"baked_{part}.json"
        (HERE / part / "tr_extra.js").write_text(
            "/* Thai for every on-screen line of Module 1 (written for this demo; native review needed). */\n"
            "window.TDWI_EXTRA = " + json.dumps(extra, ensure_ascii=False, indent=0) + ";\n"
            "window.TDWI_PAT = " + json.dumps(PAT, ensure_ascii=False) + ";\n"
            "window.TDWI_SEC = " + (sec.read_text() if sec.exists() else "{}") + ";\n"
            "window.TDWI_BAKED = " + (baked.read_text() if baked.exists() else "{}") + ";\n")
        print("patched", part)
    shell()
    print("shell ok")
