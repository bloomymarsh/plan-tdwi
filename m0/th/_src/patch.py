"""Apply the demo changes to the three web-object builds.
Reads each index.html from git (commit 2b3a28b, the untouched builds) so it can be re-run safely.
Run from m0/th:  python3 _src/patch.py
"""
import subprocess, shutil, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]   # repo root
BASE = "2b3a28b"


def orig(part):
    return subprocess.run(["git", "show", f"{BASE}:m0/th/{part}/index.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def rep(s, a, b, count=1):
    n = s.count(a)
    assert n == count, f"expected {count} match(es), found {n}: {a[:90]!r}"
    return s.replace(a, b)


# ---------- shared: read-aloud exposes one translator used by content, captions and audio ----------
def audio_tables(s, part):
    """FILES and the read-aloud recording lists come from the audio folders, so a new recording is used as soon as it is there."""
    A = ROOT / "m0/th" / part / "audio"
    i = s.index("const FILES = ") + 14; F, j = json.JSONDecoder().raw_decode(s[i:])
    F = {l: sorted(f.stem for f in (A / l).glob("*.mp3")) for l in ("en", "th")}
    s = s[:i] + json.dumps(F) + s[i + j:]
    i = s.index("const RD = ") + 11; R, j = json.JSONDecoder().raw_decode(s[i:])
    for l in ("en", "th"): R[l] = {f.stem: 1 for f in sorted((A / l / "r").glob("*.mp3"))}
    return s[:i] + json.dumps(R, ensure_ascii=False) + s[i + j:]


def common(s):
    # second language: a line with no recording of its own may play as two recordings split at its first comma ("On Monday," + the I-statement)
    s = s.replace('else { const th = thOf(s); if (!th) return; const id = h32(normS(th)); out.push(RD.th[id] ? { f: "audio/th/r/" + id + ".mp3" } : { t: th, l: "th" }); } });',
                  'else { const th = thOf(s); if (!th) return; const id = h32(normS(th)); if (RD.th[id]) { out.push({ f: "audio/th/r/" + id + ".mp3" }); return; }\n'
                  '        const k = th.indexOf(", "), ia = k > 0 ? h32(normS(th.slice(0, k))) : "", ib = k > 0 ? h32(normS(th.slice(k + 2))) : "";\n'
                  '        if (k > 0 && RD.th[ia] && RD.th[ib]) { out.push({ f: "audio/th/r/" + ia + ".mp3" }, { f: "audio/th/r/" + ib + ".mp3" }); return; }\n'
                  '        out.push({ t: th, l: "th" }); } });')
    # empty slots name what the voice says (agreed script): "Rank N" for rank slots, "On <day>" for day slots
    s = s.replace('S.pickedCard ? "Tap here to place" :', 'S.pickedCard ? "Rank " + (j + 1) :')
    s = s.replace('S.pickedChip ? "Tap here to plan" :', 'S.pickedChip ? "On " + d :')
    s = s.replace('picked ? "Tap here to plan" :', 'picked ? "On " + d :')
    # after-pick message: find the value from the English body or its on-screen translation
    s = s.replace('const v = VALUES.find(v => v.body && t.includes(v.body));', 'const v = VALUES.find(v => v.body && (t.includes(v.body) || t.includes((window.TDWI_EXTRA || {})[v.body] || "\u0000")));')
    # CC/Audio variables may name the second language ("Indonesian", "Bahasa Indonesia"…): it maps to the "th" slot
    s = rep(s, "/^(th|thai|ไทย|ภาษาไทย)$/.test(v)", "/^(th|thai|ไทย|ภาษาไทย|id|indonesian|bahasa indonesia|indonesia|ms|malay|bahasa melayu|melayu|fil|filipino|tagalog|vi|vietnamese|tiếng việt|my|burmese|myanmar|lo|lao|tet|tetum|zh|chinese|中文|km|khmer|ខ្មែរ|ភាសាខ្មែរ)$/.test(v)")
    s = rep(s, "  function thOf(s) { const one = thOne(s); if (one) return one;",
            "  function thOf(s) { const one = trTh(s); if (one) return one;")
    s = rep(s, "  function units(text) {", """  Object.keys(window.TDWI_EXTRA || {}).forEach(k => { RD.tr[normS(k)] = window.TDWI_EXTRA[k]; });
  const NQ = s => normS(s).replace(/[“”"’'\\[\\]]/g, "");
  const NMAP = {}; Object.values(NARR).forEach(n => { if (n && n.en && n.th) NMAP[NQ(n.en)] = n.th; });
  const XPAT = (window.TDWI_PAT || []).map(([a, b]) => [new RegExp(a), b]);
  window.__NARR = NARR;
  function trTh(s) { const so = window.__secTh && window.__secTh(s); if (so) return so; const s1 = s.replace(/[\\s.!?…:;,]+$/, "").trim(); for (const [rx, rp] of XPAT) if (rx.test(s1)) return s1.replace(rx, rp);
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
    # read-aloud works from the English source text (the add-on keeps it), so each channel gets its own language
    s = rep(s, "  function textOf(n) {", """  const SRC = x => window.__srcOf ? window.__srcOf(x) : x.textContent;
  const ATR = (n, a) => window.__srcAttr ? window.__srcAttr(n, a) : n.getAttribute(a);
  function srcText(n) { let o = ""; const w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT); let x; while ((x = w.nextNode())) o += SRC(x); return o.replace(/\\s+/g, " ").trim(); }
  function textOf(n) {""")
    s = rep(s, 'const s = x.textContent.replace(/\\s+/g, " ").trim(); if (!s || SYM.test(s)) continue;', 'const s = SRC(x).replace(/\\s+/g, " ").trim(); if (!s || SYM.test(s)) continue;')
    s = rep(s, 'if (!t) t = n.getAttribute("aria-label") || "";', 'if (!t) t = ATR(n, "aria-label") || "";')
    s = rep(s, 'const al = n.getAttribute("aria-label"); if (al) return al;', 'const al = ATR(n, "aria-label") || (n.tagName === "IMG" ? ATR(n, "alt") : ""); if (al) return al;')
    s = rep(s, 'return e ? e.textContent : ""; }).join(" ");', 'return e ? srcText(e) : ""; }).join(" ");')
    s = rep(s, 'const t = x.textContent.trim(); if (t && !SYM.test(t)) parts.push(t); }', 'const t = SRC(x).trim(); if (t && !SYM.test(t)) parts.push(t); }')
    # sound = screen: the hidden status messages (e.g. "Justice picked up. Choose a rank.") are for screen readers only, never voiced
    s = rep(s, 'const t = live.textContent.trim(); if (t) speak(t);', 'return;')
    # focus and taps read the words shown on the control; aria-label only for a symbol-only control, alt text for a picture
    s = rep(s, "  function nameOf(n) {", """  function shownName(n) { if (!n || !n.getAttribute) return "";
    if (n.tagName === "IMG") return ATR(n, "alt") || "";
    { const al = ATR(n, "aria-label") || "", rk = al.match(/^Rank \\d/), sl = n.closest(".slot, [data-idx]");
      if (n.matches(".slot") && rk) return rk[0];   // keyboard users hear just the rank
      if (n.matches(".rm")) return sl && sl.dataset.idx !== undefined ? "Rank " + (+sl.dataset.idx + 1) + ". Remove" : "Remove"; }   // its label names a value this screen may not show
    const parts = []; const w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT); let x;
    while ((x = w.nextNode())) { const p = x.parentElement; if (!p || p.closest("[aria-hidden='true'], .sr") || !p.getClientRects().length || getComputedStyle(p).visibility === "hidden") continue;
      const t = SRC(x).replace(/\\s+/g, " ").trim(); if (!t || SYM.test(t)) continue;
      if (parts.length && !/[.!?:…]["”’)]*$/.test(parts[parts.length - 1])) parts[parts.length - 1] += ".";
      parts.push(t); }
    if (parts.length) return parts.join(" ");
    const lb = nameOf(n);   // symbol-only control: keep only the words this screen shows
    return /^Thing \\d/.test(lb) ? "Plus" : lb.replace(/^Choose /, "").replace(/, (not marked|marked \\w+)$/, ""); }
  function nameOf(n) {""")
    s = rep(s, "    speak(nameOf(t), \"nocap\"); }, true);", """    speak(shownName(t)); }, true);
  // tapping a card, option, slot or chip reads what it shows (navigation buttons are left silent)
  document.addEventListener("click", e => { const c = e.target && e.target.closest && e.target.closest("#stage button, #stage [role=button], #stage [role=radio], #stage label");
    if (!c || c.matches(".btn, .x, .rm")) return;
    speak(shownName(c)); }, true);""")
    s = rep(s, 'const s = (n.innerText || n.textContent || "").replace(/\\s+/g, " ").trim();', 'const s = srcText(n);')
    s = rep(s, 'if (e.key === "Tab" || e.key.indexOf("Arrow") === 0) kb = true;', 'if (e.key === "Tab" || e.key.indexOf("Arrow") === 0 || /^[wsad]$/i.test(e.key)) kb = true;')
    # a screen can name its own voice-over line (e.g. an empty plan, a score-based result)
    s = rep(s, "  function keyFor(sec) { const id = sec.id;", "  function keyFor(sec) { const id = sec.id; if (sec.dataset.narr) return sec.dataset.narr;")
    s = rep(s, "  const PAT = [", """  const ORD = { first: 1, second: 2, third: 3, fourth: 4, fifth: 5 };
  const PAT = [
    [/^(.+) is put in the (first|second|third|fourth|fifth) rank$/, m => "ใส่" + vn(m[1]) + "ไว้ในอันดับที่ " + ORD[m[2]] + " แล้ว"],
    [/^On (\\w+day), (.+)$/, m => { const t = thOne(m[2]); return t ? DT[m[1]] + " " + t : null; }],""")
    # the "th" slot is the build's second language (Thai, Indonesian…): device voice and caption language follow TDWI_L2
    s = rep(s, "function voiceFor(lang) { if (!voices.length) loadVoices();", "function voiceFor(lang) { if (lang === \"th\") lang = window.TDWI_L2 || \"th\"; if (!voices.length) loadVoices();")
    s = rep(s, "capT.lang = cc;", "capT.lang = cc === \"th\" ? (window.TDWI_L2 || \"th\") : cc;")
    s = rep(s, "<!-- ============ CC + AUDIO + READ-ALOUD", '<script src="tr_extra.js?v=20261230"></script>\n<!-- ============ CC + AUDIO + READ-ALOUD')
    s = rep(s, "</body>", '<script src="addon.js?v=20261230"></script>\n</body>')
    return s


# ---------- pre-test and post-test ----------
def prepost(s, post):
    pts = "post" if post else "pts"
    if post:
        flag = ('  const POSTK = "tdwi_m0y_th_post"; let POSTREC = null; try { POSTREC = JSON.parse(localStorage.getItem(POSTK) || "null"); } catch (e) {}\n'
                '  const FREE = !!(POSTREC && POSTREC.first != null);   // after the first take: every screen can be skipped and revisited\n')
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
  if (FREE) [["sort", "kq", 1], ["plan", () => S.ranks[0] ? "amsg" : "sort"], ["finish", "pmsg", 1]].forEach(([id, to, c]) => {   // c: centre the pair where the primary was centred
    const sc = screens[id], nb = [...sc.querySelectorAll(":scope > .btn.primary")].pop(); if (!nb) return;
    const L = parseFloat(nb.style.left), W = parseFloat(nb.style.width); if (c) nb.style.left = (L + 130) + "px";
    nextBtn(sc, (c ? L + 130 : L) - 260, parseFloat(nb.style.top), 230, parseFloat(nb.style.height), "outline back", "Back", () => go(typeof to === "function" ? to() : to), 34); });

  go("story1");
})();''')
    if post:
        s = rep(s, "cruel comments (“Stop, your voice is a crime”) and sharing", "cruel comments, “Stop, your voice is a crime,” and sharing")   # same words as the captions and voice-over
        a = s.index("  /* ---------- 12 finish ---------- */")
        b = s.index("  if (FREE) [[")
        s = s[:a] + POST_FINISH + "\n" + s[b:]
    if not post:   # results as JSON with the report columns: PreResults = {"K","A","P","Total"}
        s = rep(s, 'function pushTotal() { setSL("totalpretest", total()); }',
                'function pushTotal() { setSL("totalpretest", total()); setSL("PreResults", JSON.stringify({ K: S.k || 0, A: S.a, P: S.p, Total: total() })); }')
        s = rep(s, 'setSL("P_pts", S.p); setSL("totalpretest", total());', 'setSL("P_pts", S.p); pushTotal();')
    s = s.replace("FINISH_BACK", "null")
    # planner: tray card = value name, then the I-statement chosen in the ranking; scheduled card = I-statement, then value name
    s = rep(s, 't.appendChild(txt("b", null, null, v.name)); t.appendChild(txt("small", null, null, "Rank " + (i + 1))); c.appendChild(t);',
            't.appendChild(txt("b", null, null, v.name)); t.appendChild(txt("i", "cst", null, v.st)); t.appendChild(txt("small", null, null, "Rank " + (i + 1))); c.appendChild(t);')
    s = rep(s, 'f.appendChild(im); f.appendChild(txt("div", "vn", null, v.name));\n          f.appendChild(txt("div", "rk", null, "Rank " + (S.ranks.indexOf(k) + 1))); f.appendChild(txt("p", "vs", null, v.st));',
            'f.appendChild(im); f.appendChild(txt("p", "vs", null, v.st));\n          f.appendChild(txt("div", "vn", null, v.name)); f.appendChild(txt("div", "rk", null, "Rank " + (S.ranks.indexOf(k) + 1)));')
    # voice-over: what the learner just did, spoken after focus moves so it is not cut off
    s = rep(s, 'say(byKey(key).name + " placed at rank " + (j + 1) + ". " + n + " of 5 placed."); render();',
            'say(byKey(key).name + " placed at rank " + (j + 1) + ". " + n + " of 5 placed."); render();\n'
            '      setTimeout(() => window.__read && window.__read(byKey(key).name + " is put in the " + ["first", "second", "third", "fourth", "fifth"][j] + " rank."), 30);')
    s = rep(s, 'say(byKey(key).name + " planned for " + d + "."); render();',
            'say(byKey(key).name + " planned for " + d + "."); render(); setTimeout(() => window.__read && window.__read("On " + d + ", " + byKey(key).st), 30);')
    s = s.replace("</style>", """.chip { top: 218px; height: 150px; align-items: flex-start; padding: 14px 12px; }
.chip img { width: 72px; height: 72px; }
.chip b { font-size: 21px; } .chip .cst { display: block; font-style: normal; font-size: 15px; line-height: 1.25; color: var(--g1); margin-top: 4px; } .chip small { font-size: 15px; }
.chip.used { align-items: center; }
.dfull img { width: 130px; height: 130px; }
.dfull .vs { font-size: 21px; font-weight: 800; line-height: 1.3; color: var(--g1); margin: 14px 0 10px; }
.dfull .vn { font-size: 20px; margin: 0 0 8px; }
</style>""", 1)
    # plan: title and hint leave room for the Back + Continue pair; an empty plan says so (screen and voice-over)
    s = rep(s, "top:50px;width:1300px;margin:0;font-size:38px;", "top:50px;width:1130px;margin:0;font-size:38px;")
    s = rep(s, "top:112px;width:1300px;margin:0;font-size:21px;", "top:112px;width:1130px;margin:0;font-size:21px;")
    s = rep(s, "    s.appendChild(txt(\"h2\", \"abs\", `left:${X0}px;top:180px;", "    const trayH = s.appendChild(txt(\"h2\", \"abs\", `left:${X0}px;top:180px;")
    s = rep(s, "    function render() { wrap.innerHTML = \"\";\n",
            "    function render() { wrap.innerHTML = \"\";\n"
            "      const none = !S.ranks.some(Boolean); s.dataset.narr = none ? \"planEmpty\" : \"\";\n"
            "      [hint, trayH, wrap].forEach(n => n.style.display = none ? \"none\" : \"\"); emp.style.display = none ? \"\" : \"none\";\n")
    s = rep(s, "    const wrap = el(\"div\"); s.appendChild(wrap);\n    function place(key, d, refocus) { if (!key) return; Object.keys(S.plan)",
            "    const wrap = el(\"div\"); s.appendChild(wrap);\n"
            "    const emp = txt(\"p\", \"abs\", `left:${X0}px;top:300px;width:1714px;margin:0;text-align:center;font-size:34px;font-weight:800;line-height:1.45;color:var(--P);display:none`, \"" + EMPTY["planEmpty"]["en"] + "\"); s.appendChild(emp);\n"
            "    function place(key, d, refocus) { if (!key) return; Object.keys(S.plan)")
    s = rep(s, '  const NARR = {"story1"', '  const NARR = {' + json.dumps({"planEmpty": NARR_EMPTY("planEmpty")}, ensure_ascii=False)[1:-1] + ', "story1"')
    return s


POST_FINISH = r'''  /* ---------- 12 result: layout and message follow the score; retake ---------- */
  { const s = screen("finish", "lav", "Finished"); const box = el("div", "abs", "inset:0"); s.appendChild(box);
    const R = [   // 0–2 of 4, 3 of 4, 4 of 4: same layouts as the knowledge-question feedback
      { pill: "Not quite", ok: false, x0: 452, chars: [{ img: "fb0l", x: 0, h: 757 }, { img: "fb0r", right: 1, h: 696 }],
        head: "Looks like you haven’t learned this yet", body: "Go back to the course to look at Mopi’s story again, then try once more." },
      { pill: "Almost", ok: false, x0: 452, chars: [{ img: "fb1l", x: 19, h: 677 }, { img: "fb1r", right: 1, h: 593 }],
        head: "You could do even better", body: "You’re close. Look back at the course, or try again to raise your score." },
      { pill: "Great job!", ok: true, x0: 803, chars: [{ img: "fb2l", x: 37, h: 1061 }],
        head: "Good job, you’ve learned a lot!", body: "You can go back to the course or finish here." }];
    const sl = (n, v) => setSL(n, v);
    s._enter = () => { const t = total();
      if (!S.rec) { S.rec = true;   // retakes are unlimited; only the first and the latest attempt are kept (K, A, P, Total each), plus their average
        const now = { K: S.k || 0, A: S.a, P: S.p, Total: t };
        const r = POSTREC && POSTREC.first && typeof POSTREC.first === "object" ? POSTREC : { first: now };
        r.last = now; r.avg = {}; ["K", "A", "P", "Total"].forEach(c => { r.avg[c] = (r.first[c] + r.last[c]) / 2; }); POSTREC = r;
        const json = { "First": r.first, "Last": r.last, "Post Avg.": r.avg };
        try { localStorage.setItem(POSTK, JSON.stringify({ first: r.first, last: r.last, avg: r.avg })); } catch (e) {}
        sl("PostResults", JSON.stringify(json));
        [["PostFirst", r.first], ["PostLast", r.last], ["PostAvg", r.avg]].forEach(([n, o]) => ["K", "A", "P", "Total"].forEach(c => sl(n + c, o[c]))); }
      const v = t >= 4 ? 2 : t === 3 ? 1 : 0, f = R[v], cx = f.x0 + 508, score = "Post-test score: " + t + " out of 4.";
      box.innerHTML = "";
      f.chars.forEach(c => { const im = el("img", "ch", c.right ? "right:0" : `left:${c.x}px`); im.src = IMG[c.img]; im.alt = ""; im.style.height = px(c.h); box.appendChild(im); });
      box.appendChild(txt("div", "pill", `left:${cx}px;top:120px;background:${f.ok ? "var(--P)" : "var(--g3)"}`, f.pill));
      box.appendChild(focusable(txt("h1", "fhead", `left:${f.x0}px`, f.head)));
      box.appendChild(txt("p", "fbody", `left:${f.x0 + 10}px;font-size:38px;font-weight:800`, score));
      box.appendChild(txt("p", "fbody", `left:${f.x0 + 10}px;top:520px;color:var(--g2);font-weight:600`, f.body));
      // voice-over and captions say exactly what the screen shows (no recording yet: the device voice reads it)
      const TH = window.TDWI_EXTRA || {}, th = x => TH[x] || x;
      window.__NARR["fin" + v] = { en: [f.pill.replace(/[^.!?]$/, "$&."), f.head.replace(/[^.!?]$/, "$&."), score, f.body].join(" "),
        th: [th(f.pill), th(f.head), "คะแนนแบบทดสอบหลังเรียน: " + t + " จาก 4", th(f.body)].join(" ") };
      window.__NARR["fin" + v + "_" + t] = window.__NARR["fin" + v]; s.dataset.narr = "fin" + v + "_" + t;   // one recording per score
      const B = [["outline", "Back to course", 330, () => { if (!sl("PosttestBackToCourse", true)) location.reload(); }],
                 ["outline", "Try again", 250, () => { sl("PosttestRetry", true); location.reload(); }],
                 ["primary", "Back to Digital You", 400, () => { say("Closing…"); if (!setSL("PosttestExit", true)) { try { window.top.close(); } catch (e) {} } }]];
      const G = 30, W = B.reduce((a, b) => a + b[2], 0) + G * (B.length - 1); let x = cx - W / 2;
      B.forEach(([k, l, w, fn]) => { nextBtn(box, x, 740, w, 84, k, l, fn, 30); x += w + G; }); }; }
'''


# ---------- lesson ----------
def lesson(s):
    s = rep(s, "function setSL(n, v) { const p = player(); if (!p) return false; try { p.SetVar(n, v); return true; } catch (e) { return false; } }",
            "function setSL(n, v) { const p = player(); if (!p) return false; try { p.SetVar(n, v); if (n === \"totalscore\") p.SetVar(\"ContentResults\", JSON.stringify({ Diamond: v })); return true; } catch (e) { return false; } }")   # results as JSON with the report column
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
            '    const seeFb = btn(s, 1540, 975, 300, 76, "primary", "See feedback", () => go("mf" + n + (mythAns[i] ? "ok" : "no")), 28); seeFb.style.display = "none";\n'
            '    btn(s, 860, 975, 230, 76, "outline back", "Back", () => go(n === 1 ? "mythIntro" : mythAns[i - 1] === undefined ? "m" + (n - 1) : "mf" + (n - 1) + (mythAns[i - 1] ? "ok" : "no")), 28);\n'
            '    const skp = btn(s, 1610, 975, 230, 76, "outline skip", "Skip", () => go(n < MYTH.items.length ? "m" + (n + 1) : "mythSum"), 28);')
    s = rep(s, 'hintP.textContent = "Your answer is saved."; hintP.style.top = "990px"; seeFb.style.display = "flex";',
            'hintP.textContent = "Your answer is saved."; hintP.style.top = "880px"; seeFb.style.display = "flex"; skp.style.display = "none";')
    s = rep(s, '"Tap True or False."); s.appendChild(hintP);', '""); s.appendChild(hintP);')   # not in the voice-over
    s = rep(s, '    btn(s, 1105, 600, 270, 84, "primary", "Start", () => { mythScore = 0; go("m1"); }, 34); }',
            '    btn(s, 975, 600, 230, 84, "outline back", "Back", () => go("hub"), 34);\n'
            '    btn(s, 1235, 600, 270, 84, "primary", "Start", () => { mythScore = 0; go("m1"); }, 34); }')
    s = rep(s, '    btn(s, 810, 860, 300, 84, "primary", "Continue", () => give("myth", mythAns.filter(Boolean).length, backToHub("myth")), 34); }',
            '    btn(s, 695, 860, 230, 84, "outline back", "Back", () => { const L = MYTH.items.length, a = mythAns[L - 1]; go(a === undefined ? "m" + L : "mf" + L + (a ? "ok" : "no")); }, 34);\n'
            '    btn(s, 955, 860, 300, 84, "primary", "Continue", () => give("myth", mythAns.filter(Boolean).length, backToHub("myth")), 34); }')
    # back on every other screen that had none
    s = rep(s, '\n  /* ============ RESUME + PROGRESS ============ */', '''
  // c = the primary was centred in its container: centre the pair there; otherwise Back sits left of a right-aligned primary
  [["ff", "hub", 230, 1], ["web", "st4", 170], ["rings", "web", 230, 1], ["mark", "rings", 230, 1], ["pickMopi", "st5", 200], ["planMopi", "pickMopi", 200], ["compass", "planMopi"],
   ["pickMe", "compass", 200], ["planMe", "pickMe", 200], ["finish", "planMe", 230, 1]].forEach(([id, to, w = 230, c]) => {
    const sc = screens[id], nb = [...sc.querySelectorAll(":scope > .btn.primary")].pop(); if (!nb) return;
    const g = w < 230 ? 20 : 30, L = parseFloat(nb.style.left); if (c) nb.style.left = (L + (w + g) / 2) + "px";
    btn(sc, (c ? L + (w + g) / 2 : L) - w - g, parseFloat(nb.style.top), w, parseFloat(nb.style.height), "outline back", "Back", () => go(to), parseFloat(nb.style.fontSize) || 32); });

  /* ============ RESUME + PROGRESS ============ */''')
    # "Back to course" from the post-test opens the lesson at its start, keeping progress
    s = rep(s, "  function boot2(o) { READY = true;\n",
            "  function boot2(o) { READY = true;\n"
            "    const AT = new URLSearchParams(location.search).get(\"at\");\n"
            "    if (AT && screens[AT]) { if (o) restore(o); go(AT); startSession(o ? \"continue\" : \"start\"); return; }\n")
    s = lesson_more(s)
    return s


def lesson_more(s):
    # mark screen: say plainly what to do with each mark (user feedback 23 Dec)
    # longer instruction: title up, hint wider and smaller, mark picker and cards down
    s = rep(s, '"left:300px;top:40px;width:1320px;text-align:center;font-size:46px;font-weight:800;color:var(--P)", MARK.title', '"left:300px;top:24px;width:1320px;text-align:center;font-size:46px;font-weight:800;color:var(--P)", MARK.title')
    s = rep(s, '"left:300px;top:112px;width:1320px;text-align:center;font-size:22px;color:var(--g3)", MARK.hint', '"left:200px;top:94px;width:1520px;text-align:center;font-size:21px;line-height:1.35;color:var(--g3)", MARK.hint')
    s = rep(s, '"left:510px;top:168px;width:900px;height:104px;border-radius:52px;background:#fff"', '"left:510px;top:196px;width:900px;height:104px;border-radius:52px;background:#fff"')
    s = rep(s, '"left:556px;top:206px;font-size:22px;color:var(--g3)", "Pick a mark"', '"left:556px;top:234px;font-size:22px;color:var(--g3)", "Pick a mark"')
    s = rep(s, '.mpick { position: absolute; top: 182px;', '.mpick { position: absolute; top: 210px;')
    s = rep(s, 'y = i < 3 ? 300 : 612;', 'y = i < 3 ? 318 : 624;')
    s = rep(s, 'title: "Mark every use: ★ or !", hint: "Ask: What am I doing? Why? How do I feel afterwards? Who am I with? When and where?",',
            'title: "Support ★ or Challenge ⚠︎?", hint: "Click the star symbol and put it on the circle of a card that shows how technology supports Mopi’s wellbeing. Click the exclamation mark symbol and put it on the circle of a card that shows how technology challenges Mopi’s wellbeing.",')
    s = rep(s, '"mark": {"en": "Mark every use with a star for supports, or an exclamation mark for challenges. Ask: What am I doing? Why? How do I feel afterwards? Who am I with? When and where?", "th": "ทำเครื่องหมายทุกการใช้งาน ดาวคือสิ่งที่ช่วย เครื่องหมายตกใจคือสิ่งที่เป็นปัญหา ลองถามตัวเองว่า เรากำลังทำอะไร? ทำไม? รู้สึกอย่างไรหลังจากนั้น? อยู่กับใคร? ที่ไหนและเมื่อไหร่?"}',
            '"mark": ' + json.dumps({"en": "Support or challenge? " + "Click the star symbol and put it on the circle of a card that shows how technology supports Mopi’s wellbeing." + " " + "Click the exclamation mark symbol and put it on the circle of a card that shows how technology challenges Mopi’s wellbeing.", "th": "สิ่งที่ช่วย หรือ สิ่งที่เป็นปัญหา? " + "คลิกที่สัญลักษณ์ดาว แล้ววางลงบนวงกลมของการ์ดที่แสดงว่าเทคโนโลยีช่วยสุขภาวะดิจิทัลของโมปี้อย่างไร" + " " + "คลิกที่สัญลักษณ์เครื่องหมายตกใจ แล้ววางลงบนวงกลมของการ์ดที่แสดงว่าเทคโนโลยีเป็นปัญหาต่อสุขภาวะดิจิทัลของโมปี้อย่างไร"}, ensure_ascii=False))
    # hub: what is on screen is what the voice-over says (the learning-objective and duration lines have no recording)
    s = rep(s, " By the end, you’ll be able to look at a teen’s situation, see how these things work together, and tell which choices help them thrive and which don’t. About 20 minutes.\",", "\",")
    s = rep(s, "line-height:1.45;color:var(--g2)\", HUB.intro));\n",
            "line-height:1.45;color:var(--g2)\", HUB.intro));\n"
            "    const hst = txt(\"p\", \"abs\", \"left:240px;top:330px;width:1440px;text-align:center;font-size:30px;font-weight:800;color:var(--P)\", \"\"); s.appendChild(hst);\n")
    s = rep(s, "      nb.disabled = !HUB.boxes.every(b => hubDone[b.id]); };",
            "      const nd = HUB.boxes.filter(b => hubDone[b.id]).length;   // same three lines as the hub voice-over (hub, hub2, hub3)\n"
            "      hst.textContent = nd === 0 ? \"Start with Fun Facts.\" : nd < 3 ? \"Well done! Choose the next box to continue.\" : \"You’ve finished all three. Select Next to continue.\";\n"
            "      nb.disabled = !HUB.boxes.every(b => hubDone[b.id]); };")
    # web: no unvoiced lines; Back and the primary share the panel row
    s = rep(s, "Hover over or tap the icons on the left to see", "Hover over or tap the icons to see")
    s = rep(s, '  cta: "To see the whole picture of Mopi’s digital life, map his Digital Wellbeing Ecosystem.",', '  cta: "",')
    s = rep(s, 'const nb = btn(s, 1192, 880, 560, 84, "primary", WEB.btn,', 'const nb = btn(s, 1382, 880, 370, 84, "primary", WEB.btn,')
    s = rep(s, 'give("web", seen.size, () => go("rings")), 30);', 'give("web", seen.size, () => go("rings")), 24);')
    # rings: the empty answer box had unvoiced filler text; it now appears with the first layer
    s = rep(s, 'defTitle: "Every layer plays a different part", defBody: "Click each layer to find out.",', 'defTitle: "", defBody: "",')
    s = rep(s, "[bl, bt, bb, bm].forEach(n => box.appendChild(n)); s.appendChild(box);", "[bl, bt, bb, bm].forEach(n => box.appendChild(n)); s.appendChild(box); box.style.visibility = \"hidden\";")
    s = rep(s, "    function pick(id) { const L = RINGS.layers.find(l => l.id === id);", "    function pick(id) { box.style.visibility = \"\"; const L = RINGS.layers.find(l => l.id === id);")
    # pick and plan: hints match the voice-over; Back + Continue side by side, right-aligned to the content
    s = rep(s, 'hint: "Tap a card to see what it means. Tap ○ to choose it. There are no right or wrong answers." },', 'hint: "Tap a card to see what it means. There are no right or wrong answers." },')
    s = rep(s, 'hint: "This one is about you, not Mopi. Tap a card to see what it means. Tap ○ to choose it. There are no right or wrong answers." },', 'hint: "This one is about you, not Mopi. There are no right or wrong answers." },')
    s = rep(s, 'hint: "Give each value a day. Drag a value onto a day, or tap it and then tap a day.",', 'hint: "Give each value a day.",')
    s = rep(s, 'hint: "Give each of your values a day. Drag a value onto a day, or tap it and then tap a day.",', 'hint: "Give each of your values a day.",')
    s = rep(s, '  body: "You’ve helped Mopi. Now let’s turn to you. Values are the things that matter most to you, like Connection, Kindness or Spirituality.",', '  body: "You’ve helped Mopi. Now let’s turn to you.",')
    s = rep(s, '"abs", "left:86px;top:50px;width:1440px;font-size:42px;', '"abs", "left:86px;top:50px;width:1230px;font-size:42px;')
    s = rep(s, '    s.appendChild(txt("p", "abs", "left:86px;top:" + (who === "me" ? 160 : 132) + "px;width:1350px;font-size:24px;color:var(--g2);line-height:1.35", PICK[who].hint));',
            '    const ph = txt("p", "abs", "left:86px;top:132px;width:1230px;font-size:24px;color:var(--g2);line-height:1.35", PICK[who].hint); s.appendChild(ph);\n'
            '    { const t = s.querySelector("h1"); new ResizeObserver(() => { ph.style.top = (t.offsetTop + t.offsetHeight + 12) + "px"; }).observe(t); }')
    s = rep(s, '"left:1180px;top:" + (who === "me" ? 230 : 196) + "px;width:400px;text-align:right;', '"left:1432px;top:150px;width:400px;text-align:right;')
    s = rep(s, 'const nb = btn(s, 1590, 150, 280, 84, "primary", "Continue", () => give("pick_" + who,', 'const nb = btn(s, 1572, 50, 260, 84, "primary", "Continue", () => give("pick_" + who,')
    s = rep(s, 'const nb = btn(s, 1590, 150, 280, 84, "primary", "Continue", () => give("plan_" + who,', 'const nb = btn(s, 1557, 44, 260, 84, "primary", "Continue", () => give("plan_" + who,')
    s = rep(s, "top:44px;width:1200px;font-size:38px;", "top:44px;width:1030px;font-size:38px;")
    s = rep(s, "top:104px;width:1200px;font-size:21px;color:var(--g2);line-height:1.35`, PLAN[who].hint); hint.id = s.id + \"H\"; s.appendChild(hint);",
            "top:104px;width:1030px;font-size:21px;color:var(--g2);line-height:1.35`, PLAN[who].hint); hint.id = s.id + \"H\"; s.appendChild(hint);\n"
            "    { const t = s.querySelector(\"h1\"); new ResizeObserver(() => { hint.style.top = (t.offsetTop + t.offsetHeight + 10) + \"px\"; }).observe(t); }")
    # plan with no values chosen: say so, on screen and in the voice-over
    s = rep(s, "    s.appendChild(txt(\"h2\", \"abs\", `left:${X0}px;top:252px;", "    const trayH = s.appendChild(txt(\"h2\", \"abs\", `left:${X0}px;top:252px;")
    s = rep(s, "    const wrap = el(\"div\"); s.appendChild(wrap);\n    function place(key, d, refocus) { if (!key) return; Object.keys(plan).forEach(",
            "    const wrap = el(\"div\"); s.appendChild(wrap);\n"
            "    const emp = txt(\"p\", \"abs\", `left:${X0}px;top:330px;width:1714px;text-align:center;font-size:34px;font-weight:800;line-height:1.45;color:var(--P);display:none`, EMPTY_PLAN[who]); s.appendChild(emp);\n"
            "    function place(key, d, refocus) { if (!key) return; Object.keys(plan).forEach(")
    s = rep(s, "    function render() { saveSoon(); wrap.innerHTML = \"\";\n      chosen[who].forEach(",
            "    function render() { saveSoon(); wrap.innerHTML = \"\";\n"
            "      const none = !chosen[who].length; s.dataset.narr = none ? s.id + \"Empty\" : \"\";\n"
            "      [hint, trayH, wrap].forEach(n => n.style.display = none ? \"none\" : \"\"); emp.style.display = none ? \"\" : \"none\";\n"
            "      chosen[who].forEach(")
    s = rep(s, "const PLAN = {\n", "const EMPTY_PLAN = { mopi: \"" + EMPTY["planMopiEmpty"]["en"] + "\", me: \"" + EMPTY["planMeEmpty"]["en"] + "\" };\nconst PLAN = {\n")
    s = rep(s, '  const NARR = {"hub"', '  const NARR = {' + json.dumps({k: NARR_EMPTY(k) for k in ("planMopiEmpty", "planMeEmpty")}, ensure_ascii=False)[1:-1] + ', "hub"')
    # compass: room for the Back + Next pair beside the Balance card
    s = rep(s, 'const nb = btn(s, 1630, 956, 230, 84, "primary", "Next", () => give("compass",', 'const nb = btn(s, 1660, 956, 230, 84, "primary", "Next", () => give("compass",')
    # compass: "Your turn" is the headline of the screen (the next activities are about the learner); Mopi and the compass step back
    s = rep(s, "const CX = 1300, CY = 540, R = 330;", "const CX = 1360, CY = 520, R = 280;")
    s = rep(s, '"yt", "left:110px;top:44px", "★ YOUR TURN"', '"yt", "left:100px;top:60px;font-size:64px;padding:18px 48px;border-radius:48px;letter-spacing:.03em", "★ YOUR TURN"')
    s = rep(s, '"left:110px;top:120px;width:700px;font-size:48px;', '"left:110px;top:215px;width:760px;font-size:44px;')
    s = rep(s, '"left:110px;top:256px;width:680px;font-size:26px;line-height:1.45;color:var(--g2)"', '"left:110px;top:335px;width:760px;font-size:26px;line-height:1.45;color:var(--g2)"')
    s = rep(s, '"left:110px;top:400px;width:680px;font-size:26px;font-weight:800;line-height:1.4"', '"left:110px;top:395px;width:760px;font-size:26px;font-weight:800;line-height:1.4"')
    s = rep(s, '"left:110px;top:486px;font-size:24px;color:var(--g3)", "0 of 3 explored"', '"left:110px;top:445px;font-size:24px;color:var(--g3)", "0 of 3 explored"')
    s = rep(s, 'img("mopi_wk", "abs", "left:40px;top:568px;height:512px")', 'img("mopi_wk", "abs", "left:60px;top:700px;height:380px")')
    s = rep(s, '"sbub", "left:430px;top:720px;white-space:nowrap;font-size:30px"', '"sbub", "left:360px;top:800px;white-space:nowrap;font-size:26px"')
    s = rep(s, "const MK = [[CX + 233, CY - 233], [CX - 233, CY + 233], [CX + 233, CY + 233]];", "const Q = Math.round(R * .707), MK = [[CX + Q, CY - Q], [CX - Q, CY + Q], [CX + Q, CY + Q]];")
    # story 2: the phone post is baked into the picture in English; Thai mode lays the Thai line over it
    s = rep(s, 'p.style.animationDelay = ".2s"; ov.appendChild(p);',
            'p.style.animationDelay = ".2s"; ov.appendChild(p);\n'
            '      const pw = el("div", "ov slide th-only", "left:1195px;top:0;width:725px;height:1080px;pointer-events:none"); pw.style.animationDelay = ".2s"; pw.setAttribute("aria-hidden", "true");\n'
            '      const pt = el("div", "abs", "left:170px;top:132px;width:450px;height:126px;background:#fbfbfb;transform:rotate(-4deg);display:flex;align-items:center;padding:0 10px;font-size:42px;font-weight:800;line-height:1.2;color:#1c1c1c");\n'
            '      pt.appendChild(txt("span", null, null, "Look at everything I bought!")); pt.appendChild(document.createTextNode(" 🛍️")); pw.appendChild(pt); ov.appendChild(pw);')
    return s


EMPTY = {
    "planMopiEmpty": {"en": "We don’t have any values to plan for Mopi’s week yet. Go back to the previous screen and choose his values.",
                      "th": "เรายังไม่มีค่านิยมให้วางแผนสำหรับสัปดาห์ของโมปี้ ย้อนกลับไปหน้าก่อนหน้าแล้วเลือกค่านิยมให้โมปี้"},
    "planMeEmpty": {"en": "We don’t have any values to plan for your week yet. Go back to the previous screen and choose your values.",
                    "th": "เรายังไม่มีค่านิยมให้วางแผนสำหรับสัปดาห์ของคุณ ย้อนกลับไปหน้าก่อนหน้าแล้วเลือกค่านิยมของคุณ"},
    "planEmpty": {"en": "We don’t have any values to plan for your week yet. Go back to the previous screen and rank your values.",
                  "th": "เรายังไม่มีค่านิยมให้วางแผนสำหรับสัปดาห์ของคุณ ย้อนกลับไปหน้าก่อนหน้าแล้วเรียงค่านิยมของคุณ"}}

TITLES = {"planMopiEmpty": ("What would these values look like in Mopi’s next 5 days?", "ค่านิยมเหล่านี้จะเป็นอย่างไรใน 5 วันข้างหน้าของโมปี้?"),
          "planMeEmpty": ("What would your values look like in your next 5 days?", "ค่านิยมของคุณจะเป็นอย่างไรใน 5 วันข้างหน้า?"),
          "planEmpty": ("What would your days look like with these values?", "วันต่าง ๆ ของคุณจะเป็นอย่างไร ถ้าคุณใช้ค่านิยมเหล่านี้")}
NARR_EMPTY = lambda k: {"en": TITLES[k][0] + " " + EMPTY[k]["en"], "th": TITLES[k][1] + " " + EMPTY[k]["th"]}   # the screen title is read too


PAT = [["^Myth or fact\\? · (\\d+) of (\\d+)$", "เรื่องจริงหรือความเชื่อผิด ๆ? · ข้อ $1 จาก $2"],
       ["^Post-test score: (\\d+) / 4$", "คะแนนแบบทดสอบหลังเรียน: $1 / 4"],
       ["^Post-test score: (\\d+) out of 4$", "คะแนนแบบทดสอบหลังเรียน: $1 จาก 4"],
       ["^Pre-test score: (\\d+) / 4$", "คะแนนแบบทดสอบก่อนเรียน: $1 / 4"],
       ["^(\\d+) of (\\d+) chosen$", "เลือกแล้ว $1 จาก $2"],
       ["^Total diamonds: (\\d+)$", "เพชรทั้งหมด $1 เม็ด"]]

def rev1(s, part):
    """Revision 1 of the M0 web objects (m0/_country/rev1.py), with Thai for the new lines; returns the page and the extra Thai lines."""
    import re as _re
    sys.path.insert(0, str(ROOT / "m0/_country")); sys.path.insert(0, str(ROOT / "m0/th/_src"))
    import rev1 as R1, rev1_tr as R1T, content_th as CT
    i = s.index("const RD = ") + 11; R, j = json.JSONDecoder().raw_decode(s[i:])
    D = dict(R["tr"])
    for f in ("tr_extra_shared.json", f"tr_extra_{part}.json"):
        x = ROOT / "m0/th/_src" / f
        if x.exists(): D.update(json.loads(x.read_text()))
    D.update({"fun facts": "เรื่องน่ารู้", "why?": "ทำไม?", "myth or fact?": "เรื่องจริงหรือความเชื่อผิด ๆ?"})
    box = {"Fun Facts": D["fun facts"], "Why?": D["why?"], "Myth or Fact?": D["myth or fact?"]}
    rev = R1T.lines("th", box); rev.update(CT.TH)
    s = R1.lesson(s, CT) if part == "lesson" else R1.prepost(s, part == "posttest")
    if part == "lesson":
        s = R1.add_images(s, ROOT / "m0/th/lesson")
        nrm = lambda t: _re.sub(r"[\s.!?…:;,]+$", "", _re.sub(r"\s+", " ", t).strip()).lower()
        DN = {nrm(k): v for k, v in {**D, **rev}.items()}
        def to_th(t):
            if nrm(t) in DN: return DN[nrm(t)]
            parts = [x.strip() for x in _re.sub(r'([.!?…]["”’)]*)\s+', "\\1\x01", _re.sub(r"\s+", " ", t).strip()).split("\x01") if x.strip()]
            out = [DN.get(nrm(x)) for x in parts]
            return " ".join(out) if all(out) else None
        i = s.index("const NARR = ") + 13; N, j = json.JSONDecoder().raw_decode(s[i:])
        new = {**R1.narr_lesson(CT), **R1.narr_myth(R1.MYTH_ITEMS)}
        for k, t in new.items():
            n = N.setdefault(k, {})
            if n.get("en") != t: n["en"] = t; n["th"] = to_th(t) or t
        s = s[:i] + json.dumps(N, ensure_ascii=False) + s[i + j:]
        print("  thai voice-over lines without Thai:", [k for k in new if N[k]["th"] == N[k]["en"]])
    s = s.replace("tr_extra.js?v=20261230", "tr_extra.js?v=20261226r3").replace("addon.js?v=20261230", "addon.js?v=20261226r3")
    return s, rev


def main():
  for part in ("pretest", "lesson", "posttest"):
      s = orig(part)
      s = common(s)
      s = lesson(s) if part == "lesson" else prepost(s, part == "posttest")
      s, rev = rev1(s, part)
      s = audio_tables(s, part)
      (ROOT / "m0/th" / part / "index.html").write_text(s)
      shutil.copy(ROOT / "m0/th/_src/addon.js", ROOT / "m0/th" / part / "addon.js")
      ex = ROOT / "m0/th/_src" / f"tr_extra_{part}.json"
      extra = json.loads(ex.read_text()) if ex.exists() else {}
      # after-pick message: its heading and body are the two halves of the amsg_<value> voice-over, so Thai screen = Thai voice
      if "const NARR = {" in s:
          N = json.JSONDecoder().raw_decode(s[s.index("const NARR = {") + 13:])[0]
          for k, n in N.items():
              if k.startswith("amsg_") and "! " in n["en"] and "! " in n["th"]:
                  he, be = n["en"].split("! ", 1); ht, bt = n["th"].split("! ", 1)
                  extra.setdefault(he + "!", ht + "!"); extra.setdefault(be, bt)
      shared = ROOT / "m0/th/_src/tr_extra_shared.json"
      if shared.exists():
          extra = {**json.loads(shared.read_text()), **extra}
      extra.update(rev)
      (ROOT / "m0/th" / part / "tr_extra.js").write_text(
          "/* Thai for on-screen text that has no line in the recorded translation table. Native review needed. */\n"
          "window.TDWI_EXTRA = " + json.dumps(extra, ensure_ascii=False, indent=0) + ";\n"
          "window.TDWI_PAT = " + json.dumps(PAT, ensure_ascii=False) + ";\n"
          "window.TDWI_SEC = " + ((ROOT / "m0/th/_src" / f"sec_{part}.json").read_text() if (ROOT / "m0/th/_src" / f"sec_{part}.json").exists() else "{}") + ";\n")
      print("patched", part)


if __name__ == "__main__":
    main()
