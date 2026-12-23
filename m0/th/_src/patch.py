"""Apply the demo changes to the three web-object builds.
Reads each index.html from git (commit 2b3a28b, the untouched builds) so it can be re-run safely.
Run from m0/th:  python3 _src/patch.py
"""
import subprocess, shutil, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]   # repo root
BASE = "2b3a28b"


def orig(part):
    return subprocess.run(["git", "show", f"{BASE}:m0/th/{part}/index.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def rep(s, a, b, count=1):
    n = s.count(a)
    assert n == count, f"expected {count} match(es), found {n}: {a[:90]!r}"
    return s.replace(a, b)


# ---------- shared: read-aloud exposes one translator used by content, captions and audio ----------
def common(s):
    s = rep(s, "  function thOf(s) { const one = thOne(s); if (one) return one;",
            "  function thOf(s) { const one = trTh(s); if (one) return one;")
    s = rep(s, "  function units(text) {", """  Object.keys(window.TDWI_EXTRA || {}).forEach(k => { RD.tr[normS(k)] = window.TDWI_EXTRA[k]; });
  const NQ = s => normS(s).replace(/[“”"’'\\[\\]]/g, "");
  const NMAP = {}; Object.values(NARR).forEach(n => { if (n && n.en && n.th) NMAP[NQ(n.en)] = n.th; });
  const XPAT = (window.TDWI_PAT || []).map(([a, b]) => [new RegExp(a), b]);
  function trTh(s) { const s1 = s.replace(/[\\s.!?…:;,]+$/, "").trim(); for (const [rx, rp] of XPAT) if (rx.test(s1)) return s1.replace(rx, rp);
    const one = thOne(s); if (one) return one; const nm = NMAP[NQ(s)]; if (nm) return nm;
    const ci = s.indexOf(": "); if (ci > 0) { const a = trTh(s.slice(0, ci)), b = trTh(s.slice(ci + 2)); if (a && b) return a + ": " + b; }
    const ss = sents(s); if (ss.length > 1) { const t = ss.map(trTh); if (t.every(Boolean)) return t.join(" "); }
    const b = bits(s); if (b.length > 1) { const t = b.map(x => thOne(x)); if (t.every(Boolean)) return t.join(" "); }
    return null; }
  const DISP = t => String(t).replace(/อาร์โอวี/g, "ROV").replace(/ติ๊กต็อก/g, "TikTok");   // shown as in the Thai narration; recordings keep the spoken form
  window.__tr = { th: s => { const t = trTh(s); return t && DISP(t); }, setLang: () => {} };
  function units(text) {""")
    s = rep(s, "  function inNarr(text) { const n = key && NARR[key]; if (!n || !n.en) return false;",
            "  function inNarr(text) { const n = key && NARR[key]; if (!n || !n.en) return false;\n"
            "    if (n.th && /[\\u0E00-\\u0E7F]/.test(text)) { const c = t => normS(t).replace(/\\s/g, \"\"); return text.length > 6 && c(n.th).indexOf(c(text)) >= 0; }")
    s = rep(s, 'const c = cc === "th" ? sents(text).map(thOf).filter(Boolean).join(" ") : text;', 'const c = cc === "th" ? DISP(sents(text).map(thOf).filter(Boolean).join(" ")) : text;')
    s = rep(s, "<!-- ============ CC + AUDIO + READ-ALOUD", '<script src="tr_extra.js?v=20261223"></script>\n<!-- ============ CC + AUDIO + READ-ALOUD')
    s = rep(s, "</body>", '<script src="addon.js?v=20261223"></script>\n</body>')
    return s


# ---------- pre-test and post-test ----------
def prepost(s, post):
    pts = "post" if post else "pts"
    if post:
        flag = ('  const POSTK = "tdwi_m0y_th_post"; let POSTREC = null; try { POSTREC = JSON.parse(localStorage.getItem(POSTK) || "null"); } catch (e) {}\n'
                '  const FREE = !!(POSTREC && POSTREC.n >= 1);   // after the first take: every screen can be skipped and revisited\n')
    else:
        flag = ('  const PREK = "tdwi_m0y_th_pre_done"; let FREE = false; try { FREE = localStorage.getItem(PREK) === "1"; } catch (e) {}   // after the first take: skip and revisit freely\n')
    s = rep(s, "  const byKey = k => VALUES.find(v => v.key === k);\n", "  const byKey = k => VALUES.find(v => v.key === k);\n" + flag)
    # nav buttons stay enabled in free mode
    s = rep(s, "    b.addEventListener(\"click\", fn); parent.appendChild(b); return b; }\n\n  /* ---------- 1–3 story",
            "    if (FREE) Object.defineProperty(b, \"disabled\", { get: () => false, set: () => {} });\n"
            "    b.addEventListener(\"click\", fn); parent.appendChild(b); return b; }\n\n  /* ---------- 1–3 story")
    # skipped question: no score, go straight on
    k = "K_post" if post else "K_pts"
    s = rep(s, f'"Next", () => {{ S.kDone = true; setSL("{k}", S.k);',
            f'"Next", () => {{ if (S.k === null) {{ go("sort"); return; }} S.kDone = true; setSL("{k}", S.k);')
    t1 = "Top1_post" if post else "Top1"
    s = rep(s, f'"Continue", () => {{ setSL("{t1}", byKey(S.ranks[0]).name); go("amsg"); }}',
            f'"Continue", () => {{ if (S.ranks.some(k => !k)) {{ go("plan"); return; }} setSL("{t1}", byKey(S.ranks[0]).name); go("amsg"); }}')
    s = rep(s, "      S.ranks.forEach((k, i) => { const v = byKey(k), x = X0 + i * (TW + TG), used = Object.values(S.plan).includes(k);",
            "      S.ranks.forEach((k, i) => { if (!k) return; const v = byKey(k), x = X0 + i * (TW + TG), used = Object.values(S.plan).includes(k);")
    p = "P_post" if post else "P_pts"
    s = rep(s, f'    S.p = 1; setSL("{p}", 1);', f'    S.p = Object.keys(S.plan).length === 5 ? 1 : 0; setSL("{p}", S.p);')
    if not post:
        s = rep(s, 'setSL("PretestDone", true); go("finish"); }, "plan");',
                'setSL("PretestDone", true); try { localStorage.setItem(PREK, "1"); } catch (e) {} go("finish"); }, "plan");')
    # back buttons on screens that had none (free mode only)
    s = rep(s, '\n  go("story1");\n})();',
            '''
  if (FREE) [["sort", "kq"], ["plan", () => S.ranks[0] ? "amsg" : "sort"], ["finish", "pmsg", FINISH_BACK]].forEach(([id, to, at]) => {
    const sc = screens[id], nb = [...sc.querySelectorAll(":scope > .btn.primary")].pop(); if (!nb) return;
    nextBtn(sc, at ? at[0] : parseFloat(nb.style.left) - 260, at ? at[1] : parseFloat(nb.style.top), 230, parseFloat(nb.style.height), "outline back", "Back", () => go(typeof to === "function" ? to() : to), 34); });

  go("story1");
})();''')
    if post:
        s = rep(s, "cruel comments (“Stop, your voice is a crime”) and sharing", "cruel comments, “Stop, your voice is a crime,” and sharing")   # same words as the captions and voice-over
        a = s.index("  /* ---------- 12 finish ---------- */")
        b = s.index("  if (FREE) [[")
        s = s[:a] + POST_FINISH + "\n" + s[b:]
    s = s.replace("FINISH_BACK", "[625, 760]" if post else "null")
    return s


POST_FINISH = r'''  /* ---------- 12 result: score, requirement, retake ---------- */
  { const s = screen("finish", "grad", "Finished");
    const im = el("img", "abs", "left:60px;bottom:0;height:900px"); im.src = IMG.fb2l; im.alt = ""; s.appendChild(im);
    s.appendChild(focusable(txt("h1", "abs", "left:620px;top:250px;width:1200px;margin:0;font-size:56px;font-weight:800;color:var(--P);text-align:center", FINISH.head)));
    s.appendChild(txt("p", "abs", "left:620px;top:350px;width:1200px;margin:0;font-size:32px;color:var(--g2);text-align:center", FINISH.body));
    const sc = txt("p", "abs", "left:620px;top:430px;width:1200px;margin:0;font-size:40px;font-weight:800;color:var(--P);text-align:center", ""); s.appendChild(sc);
    const st = txt("p", "abs", "left:670px;top:500px;width:1100px;margin:0;font-size:28px;line-height:1.35;font-weight:700;text-align:center", ""); s.appendChild(st);
    const sl = (n, v) => setSL(n, v);
    s._enter = () => { const t = total(), met = S.k !== null && S.k > 0;   // the score-0 answer to the knowledge question means the requirement is not met
      if (!S.rec) { S.rec = true;
        const r = POSTREC || { first: null, last: null, n: 0, firstMet: null, lastMet: null };
        r.n += 1; if (r.first === null) { r.first = t; r.firstMet = met; } r.last = t; r.lastMet = met; r.t = Date.now(); POSTREC = r;
        try { localStorage.setItem(POSTK, JSON.stringify(r)); } catch (e) {}
        sl("PostFirst", r.first); sl("PostLast", r.last); sl("PostLastAttempt", r.n > 1 ? r.n : ""); sl("PostAvg", (r.first + r.last) / 2); sl("PostMet", met); }
      sc.textContent = "Post-test score: " + t + " / 4";
      st.textContent = met ? "You met the requirement." : "You haven’t met the requirement yet. Look at Mopi’s story again, then try again.";
      st.style.color = met ? "var(--P)" : "var(--g2)"; };
    nextBtn(s, 625, 640, 360, 84, "outline", "Back to course", () => { if (!sl("PosttestBackToCourse", true)) location.reload(); }, 30);
    nextBtn(s, 1015, 640, 300, 84, "outline", "Try again", () => { sl("PosttestRetry", true); location.reload(); }, 30);
    nextBtn(s, 1345, 640, 450, 84, "primary", "Back to Digital You", () => {
      say("Closing…"); if (!setSL("PosttestExit", true)) { try { window.top.close(); } catch (e) {} } }, 30); }
'''


# ---------- lesson ----------
def lesson(s):
    s = rep(s, "    b.addEventListener(\"click\", fn); parent.appendChild(b); return b; }\n  const D = (n, d)",
            "    Object.defineProperty(b, \"disabled\", { get: () => false, set: () => {} });   // every screen can be skipped\n"
            "    b.addEventListener(\"click\", fn); parent.appendChild(b); return b; }\n  const D = (n, d)")
    s = rep(s, '        else { bx.classList.add("locked"); bx.setAttribute("aria-disabled", "true"); bx._st.textContent = "Locked"; }',
            '        else { bx.removeAttribute("aria-disabled"); bx._st.textContent = "Not started"; }')
    # diamonds follow what was actually done, so skipping never earns them
    s = rep(s, 'give("ff", FUNFACTS.length,', 'give("ff", flipped.size,')
    s = rep(s, 'give("web", WEB.nodes.length,', 'give("web", seen.size,')
    s = rep(s, 'give("rings", RINGS.layers.length,', 'give("rings", seen.size,')
    s = rep(s, 'give("compass", 3,', 'give("compass", seen.size,')
    s = rep(s, 'give("pick_" + who, 5,', 'give("pick_" + who, C.length,')
    s = rep(s, 'give("plan_" + who, 5,', 'give("plan_" + who, Object.keys(plan).length,')
    # myth: skip and back on each question, back on intro and summary
    s = rep(s, '    const seeFb = btn(s, 1205, 890, 300, 84, "primary", "See feedback", () => go("mf" + n + (mythAns[i] ? "ok" : "no")), 30); seeFb.style.display = "none";',
            '    const seeFb = btn(s, 1205, 890, 300, 84, "primary", "See feedback", () => go("mf" + n + (mythAns[i] ? "ok" : "no")), 30); seeFb.style.display = "none";\n'
            '    btn(s, 860, 975, 230, 72, "outline back", "Back", () => go(n === 1 ? "mythIntro" : mythAns[i - 1] === undefined ? "m" + (n - 1) : "mf" + (n - 1) + (mythAns[i - 1] ? "ok" : "no")), 28);\n'
            '    btn(s, 1610, 975, 230, 72, "outline", "Skip", () => go(n < MYTH.items.length ? "m" + (n + 1) : "mythSum"), 28);')
    s = rep(s, '    btn(s, 1105, 600, 270, 84, "primary", "Start", () => { mythScore = 0; go("m1"); }, 34); }',
            '    btn(s, 845, 600, 230, 84, "outline back", "Back", () => go("hub"), 34);\n'
            '    btn(s, 1105, 600, 270, 84, "primary", "Start", () => { mythScore = 0; go("m1"); }, 34); }')
    s = rep(s, '    btn(s, 810, 860, 300, 84, "primary", "Continue", () => give("myth", mythAns.filter(Boolean).length, backToHub("myth")), 34); }',
            '    btn(s, 550, 860, 230, 84, "outline back", "Back", () => { const L = MYTH.items.length, a = mythAns[L - 1]; go(a === undefined ? "m" + L : "mf" + L + (a ? "ok" : "no")); }, 34);\n'
            '    btn(s, 810, 860, 300, 84, "primary", "Continue", () => give("myth", mythAns.filter(Boolean).length, backToHub("myth")), 34); }')
    # back on every other screen that had none
    s = rep(s, '\n  /* ============ RESUME + PROGRESS ============ */', '''
  [["ff", "hub"], ["web", "st4", 880, 880], ["rings", "web"], ["mark", "rings"], ["pickMopi", "st5", 1590, 50], ["planMopi", "pickMopi", 1590, 50], ["compass", "planMopi", 1630, 860],
   ["pickMe", "compass", 1590, 50], ["planMe", "pickMe", 1590, 50], ["finish", "planMe"]].forEach(([id, to, x, y]) => {
    const sc = screens[id], nb = [...sc.querySelectorAll(":scope > .btn.primary")].pop(); if (!nb) return;
    btn(sc, x !== undefined ? x : parseFloat(nb.style.left) - 260, y !== undefined ? y : parseFloat(nb.style.top), x !== undefined ? 280 : 230, parseFloat(nb.style.height), "outline back", "Back", () => go(to), 32); });

  /* ============ RESUME + PROGRESS ============ */''')
    # "Back to course" from the post-test opens the lesson at its start, keeping progress
    s = rep(s, "  function boot2(o) { READY = true;\n",
            "  function boot2(o) { READY = true;\n"
            "    const AT = new URLSearchParams(location.search).get(\"at\");\n"
            "    if (AT && screens[AT]) { if (o) restore(o); go(AT); startSession(o ? \"continue\" : \"start\"); return; }\n")
    return s


PAT = [["^Myth or fact\\? · (\\d+) of (\\d+)$", "เรื่องจริงหรือความเชื่อผิด ๆ? · ข้อ $1 จาก $2"],
       ["^Post-test score: (\\d+) / 4$", "คะแนนแบบทดสอบหลังเรียน: $1 / 4"],
       ["^Pre-test score: (\\d+) / 4$", "คะแนนแบบทดสอบก่อนเรียน: $1 / 4"],
       ["^(\\d+) of (\\d+) chosen$", "เลือกแล้ว $1 จาก $2"],
       ["^Total diamonds: (\\d+)$", "เพชรทั้งหมด $1 เม็ด"]]

for part in ("pretest", "lesson", "posttest"):
    s = orig(part)
    s = common(s)
    s = lesson(s) if part == "lesson" else prepost(s, part == "posttest")
    (ROOT / "m0/th" / part / "index.html").write_text(s)
    shutil.copy(ROOT / "m0/th/_src/addon.js", ROOT / "m0/th" / part / "addon.js")
    ex = ROOT / "m0/th/_src" / f"tr_extra_{part}.json"
    extra = json.loads(ex.read_text()) if ex.exists() else {}
    shared = ROOT / "m0/th/_src/tr_extra_shared.json"
    if shared.exists():
        extra = {**json.loads(shared.read_text()), **extra}
    (ROOT / "m0/th" / part / "tr_extra.js").write_text(
        "/* Thai for on-screen text that has no line in the recorded translation table. Native review needed. */\n"
        "window.TDWI_EXTRA = " + json.dumps(extra, ensure_ascii=False, indent=0) + ";\n"
        "window.TDWI_PAT = " + json.dumps(PAT, ensure_ascii=False) + ";\n")
    print("patched", part)
