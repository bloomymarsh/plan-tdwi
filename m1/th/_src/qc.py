"""QC for the Module 1 demo (needs: python3 -m http.server 8811 from the repo root, and Playwright).
  python3 m1/th/_src/qc.py extract   -> screens_en.json (text of every screen, English)
  python3 m1/th/_src/qc.py thai      -> Thai miss audit with every activity filled in (target: zero English left)
  python3 m1/th/_src/qc.py readmiss  -> English read-aloud misses after focusing every control (target: zero)
  python3 m1/th/_src/qc.py robot     -> Thai lines still read by the device voice after focusing every control and visiting every screen (target: zero)
  python3 m1/th/_src/qc.py shots DIR -> screenshot of every screen in both languages
"""
import asyncio, json, re, sys, pathlib
from playwright.async_api import async_playwright
BASE = "http://localhost:8811/m1/th/"
SRC = pathlib.Path(__file__).resolve().parent
PARTS = ["pretest", "lesson", "posttest"]
OK_LATIN = re.compile(r"^(TikTok|LINE|YouTube|Instagram|Facebook|Reels|Shorts|For You|Android|iPhone|Wi-Fi|OECD|CC BY 4\.0|Sketchfab|Digital You|START|ROV|UNICEF|"
                      r"Common Sense Media|Fitz|Hale|Guan|Jayuphan|Lukoff|Milli|Kugatsu Tsukai 3D Models Hub|Blue Diamond|Free Giveaway|v\d+\.\d+|pm|am|min)$")
JS_TEXT = r"""(id) => { const sec = document.getElementById(id); if (!sec) return null;
  const out = []; const w = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT); let x;
  while ((x = w.nextNode())) { const p = x.parentElement; if (!p || p.closest(".btn,[aria-hidden='true'],.sr,script,style,.award") || !p.getClientRects().length) continue;
    const cs = getComputedStyle(p); if (cs.visibility === "hidden" || cs.display === "none" || +cs.opacity === 0) continue;
    const t = (window.__srcOf ? window.__srcOf(x) : x.data).replace(/\s+/g, " ").trim(); if (!t) continue;
    const r = p.getBoundingClientRect(); out.push({ t, x: r.left, y: r.top, ph: !!p.closest(".m1k-ph") }); }
  const lab = []; sec.querySelectorAll("[aria-label],img[alt],[placeholder],[title]").forEach(e => ["aria-label","alt","placeholder","title"].forEach(a => { const v = e.getAttribute(a); if (v && v.trim()) lab.push((window.__srcAttr ? window.__srcAttr(e, a) : v).trim()); }));
  return { out, lab }; }"""
JS_LATIN = r"""() => { const bad = new Set(); const sec = document.querySelector("#stage section.on"); if (!sec) return [];
  const chk = s => { s = s.replace(/\[[^\]]*\]/g, ""); (s.match(/[A-Za-z][A-Za-z0-9’'.\- ]*[A-Za-z0-9]|[A-Za-z]/g) || []).forEach(w => bad.add(w.trim())); };
  const w = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT); let x;
  while ((x = w.nextNode())) { const p = x.parentElement; if (!p || p.closest("script,style") || !p.getClientRects().length) continue; chk(x.data); }
  sec.querySelectorAll("[aria-label],img[alt]").forEach(e => ["aria-label","alt"].forEach(a => { const v = e.getAttribute(a); if (v) chk(v); }));
  [...document.querySelectorAll(".award.on, #live")].forEach(e => chk(e.textContent));
  return [...bad]; }"""


async def page(p, part, lang, fresh=True):
    b = await p.chromium.launch(); ctx = await b.new_context(viewport={'width': 1920, 'height': 1152}); pg = await ctx.new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(f"{part}: {e}")); pg.on('console', lambda m: m.type == 'error' and errs.append(f"{part}: {m.text}"))
    await pg.goto(BASE + part + "/index.html?lang=" + lang + "&cc=" + lang + "&audio=" + lang); await pg.wait_for_timeout(1500)
    return b, pg, errs


async def ids(pg):
    return await pg.evaluate('[...document.querySelectorAll("#stage section")].map(s => s.id).filter(Boolean)')


async def go(pg, i):
    await pg.evaluate(f'window.__go("{i}")'); await pg.wait_for_timeout(200)


async def poke(pg, sid):
    """Tap every control of the screen that is not a navigation button (fills activities in), staying on the screen."""
    n = await pg.evaluate('document.querySelectorAll("#stage section.on button:not(.btn), #stage section.on [role=button]:not(.btn), #stage section.on [role=radio]").length')
    for k in range(min(n, 40)):
        await pg.evaluate(f'''(() => {{ const c = [...document.querySelectorAll("#stage section.on button:not(.btn), #stage section.on [role=button]:not(.btn), #stage section.on [role=radio]")][{k}]; if (c) c.click(); }})()''')
        await pg.wait_for_timeout(60)
        if await pg.evaluate('document.querySelector(".award.on") !== null'):
            await pg.evaluate('document.querySelector(".award.on button").click()'); await pg.wait_for_timeout(50)
        if await pg.evaluate(f'(document.querySelector("#stage section.on") || {{}}).id !== "{sid}"'): await go(pg, sid)


async def extract():
    res = {}
    async with async_playwright() as p:
        for part in PARTS:
            b, pg, errs = await page(p, part, "en")
            R = {}
            for i in await ids(pg): await go(pg, i); R[i] = await pg.evaluate(JS_TEXT, i)
            res[part] = R; await b.close(); print(part, len(R), errs)
    (SRC / "screens_en.json").write_text(json.dumps(res, ensure_ascii=False, indent=0))


async def thai():
    total = {}
    async with async_playwright() as p:
        for part in PARTS:
            b, pg, errs = await page(p, part, "th")
            left = {}
            for i in await ids(pg):
                await go(pg, i); await poke(pg, i); await go(pg, i)
                bad = [w for w in await pg.evaluate(JS_LATIN) if not OK_LATIN.match(w)]
                if bad: left[i] = bad
            miss = await pg.evaluate('[...(window.__trMiss || [])]')
            total[part] = {"english_left": left, "trMiss": miss, "errors": errs}
            await b.close()
            print(part, "screens with English left:", len(left), "| trMiss:", len(miss), "| errors:", len(errs))
    pathlib.Path("/tmp/qc_thai.json").write_text(json.dumps(total, ensure_ascii=False, indent=1))


async def readmiss():
    out = {}
    async with async_playwright() as p:
        for part in PARTS:
            b, pg, errs = await page(p, part, "en")
            await pg.evaluate('(() => { const P = window.GetPlayer ? window.GetPlayer() : null; })()')
            for i in await ids(pg):
                await go(pg, i)
                n = await pg.evaluate('document.querySelectorAll("#stage section.on [tabindex], #stage section.on button, #stage section.on [role=radio]").length')
                for k in range(min(n, 60)):
                    await pg.evaluate(f'(() => {{ const c = [...document.querySelectorAll("#stage section.on [tabindex], #stage section.on button, #stage section.on [role=radio]")][{k}]; if (c) c.focus(); }})()')
                    await pg.wait_for_timeout(15)
            out[part] = await pg.evaluate('[...new Set(window.__readMiss || [])]')
            await b.close(); print(part, "read-aloud misses:", len(out[part]), errs[:3])
    pathlib.Path("/tmp/qc_readmiss.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


ROBOT_JS = """(() => { window.__robot = [];
  class U { constructor(t) { this.text = t; } }
  window.SpeechSynthesisUtterance = U;
  const ss = { speaking: false, pending: false, paused: false, getVoices: () => [{ lang: "th-TH", name: "stub" }], cancel() {}, pause() {}, resume() {},
    speak(u) { window.__robot.push(u.text); setTimeout(() => { u.onend && u.onend({}); }, 5); }, addEventListener() {}, onvoiceschanged: null };
  Object.defineProperty(window, "speechSynthesis", { value: ss, configurable: true }); })()"""


async def robot():
    """Thai mode: anything the page hands to the device voice (no recording) is a miss."""
    out = {}
    async with async_playwright() as p:
        for part in PARTS:
            b = await p.chromium.launch(); ctx = await b.new_context(viewport={'width': 1920, 'height': 1152}); await ctx.add_init_script(ROBOT_JS)
            pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(BASE + part + "/index.html?lang=th&cc=th&audio=th"); await pg.wait_for_timeout(1500)
            for i in await ids(pg):
                await go(pg, i); await pg.wait_for_timeout(300)
                n = await pg.evaluate('document.querySelectorAll("#stage section.on [tabindex], #stage section.on button, #stage section.on [role=radio]").length')
                for k in range(min(n, 60)):
                    await pg.evaluate(f'(() => {{ const c = [...document.querySelectorAll("#stage section.on [tabindex], #stage section.on button, #stage section.on [role=radio]")][{k}]; if (c) c.focus(); }})()')
                    await pg.wait_for_timeout(15)
                await poke(pg, i); await pg.wait_for_timeout(300)
            out[part] = sorted(set(await pg.evaluate('window.__robot')))
            await b.close(); print(part, "device-voice lines:", len(out[part]), errs[:3])
    pathlib.Path("/tmp/qc_robot.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


async def shots(d):
    d = pathlib.Path(d); d.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        for lang in ("en", "th"):
            for part in PARTS:
                b, pg, errs = await page(p, part, lang)
                for i in await ids(pg):
                    await go(pg, i); await pg.wait_for_timeout(700)
                    await pg.screenshot(path=str(d / f"{lang}_{part}_{i}.jpg"), type="jpeg", quality=60)
                await b.close(); print(lang, part, errs[:3])


if __name__ == "__main__":
    cmd = sys.argv[1]
    asyncio.run({"extract": extract, "thai": thai, "readmiss": readmiss, "robot": robot}[cmd]() if cmd != "shots" else shots(sys.argv[2]))
