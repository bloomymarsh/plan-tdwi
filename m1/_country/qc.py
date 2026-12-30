"""QC for a Module 1 country build (needs python3 -m http.server 8811 from the repo root, and Playwright).
  python3 m1/_country/qc.py miss  m1/br     -> second language: lines the page could not translate (__trMiss), console errors, 404s
  python3 m1/_country/qc.py read  m1/br     -> English read-aloud lines without a recording -> /tmp/qc_read_<cc>.json (feed to tts.py read)
  python3 m1/_country/qc.py shots m1/br DIR -> screenshots: story, question, feedback and the first state of each activity, both languages
  python3 m1/_country/qc.py results m1/br   -> plays each part through and prints the Results JSON sent to Storyline"""
import asyncio, json, sys, pathlib
sys.dont_write_bytecode = True
from playwright.async_api import async_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "m1/th/_src"))
from qc import poke, go, ids   # noqa: E402
PARTS = ["pretest", "lesson", "posttest"]
OUTD = sys.argv[2].rstrip("/"); CC = OUTD.replace("m1/", "").replace("/", "_")
BASE = f"http://localhost:8811/{OUTD}/"


async def open_part(p, part, lang):
    b = await p.chromium.launch(); ctx = await b.new_context(viewport={'width': 1920, 'height': 1152}); pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(f"{part}: {e}"))
    pg.on('console', lambda m: m.type == 'error' and errs.append(f"{part}: {m.text}"))
    pg.on('response', lambda r: r.status >= 400 and errs.append(f"{part}: {r.status} {r.url}"))
    await pg.goto(BASE + part + "/index.html?lang=" + lang + "&cc=" + lang + "&audio=" + lang); await pg.wait_for_timeout(1500)
    return b, pg, errs


async def miss():
    tot = {}
    async with async_playwright() as p:
        for part in PARTS:
            b, pg, errs = await open_part(p, part, "th")
            for i in await ids(pg): await go(pg, i); await poke(pg, i); await go(pg, i)
            m = await pg.evaluate('[...new Set(window.__trMiss || [])]'); tot[part] = {"trMiss": m, "errors": errs}
            await b.close(); print(part, "| trMiss:", len(m), m[:12], "| errors:", errs[:5])
    pathlib.Path(f"/tmp/qc_miss_{CC}.json").write_text(json.dumps(tot, ensure_ascii=False, indent=1))


async def read():
    out = {}
    async with async_playwright() as p:
        for part in PARTS:
            b, pg, errs = await open_part(p, part, "en")
            for i in await ids(pg):
                await go(pg, i); await poke(pg, i); await go(pg, i)
                n = await pg.evaluate('document.querySelectorAll("#stage section.on [tabindex], #stage section.on button, #stage section.on [role=radio]").length')
                for k in range(min(n, 60)):
                    await pg.evaluate(f'(() => {{ const c = [...document.querySelectorAll("#stage section.on [tabindex], #stage section.on button, #stage section.on [role=radio]")][{k}]; if (c) c.focus(); }})()')
                    await pg.wait_for_timeout(15)
            out[part] = await pg.evaluate('[...new Set(window.__readMiss || [])]')
            await b.close(); print(part, "read-aloud lines without recording:", len(out[part]), errs[:3])
    pathlib.Path(f"/tmp/qc_read_{CC}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


SHOT = {"pretest": ["story1", "story2", "story3", "story4", "kq", "kfb0", "kfb1", "kfb2", "afeel", "pract"],
        "lesson": ["hub", "st1", "st2", "st3", "fover", "f1", "e1", "check", "thub", "t0_1", "wrap"],
        "posttest": ["story1", "story2", "story3", "story4", "kq", "kfb0", "kfb1", "kfb2", "afeel", "pract"]}


async def shots(d):
    d = pathlib.Path(d); d.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        for lang in ("en", "th"):
            for part in PARTS:
                b, pg, errs = await open_part(p, part, lang); have = await ids(pg)
                for i in [x for x in SHOT[part] if x in have]:
                    await go(pg, i); await pg.wait_for_timeout(1600)
                    await pg.screenshot(path=str(d / f"{lang}_{part}_{i}.jpg"), type="jpeg", quality=55)
                await b.close(); print(lang, part, errs[:3])


async def results():
    """Answers: K = option C (2 pts); then reads what the page sent through setSL."""
    async with async_playwright() as p:
        for part in ("pretest", "posttest", "lesson"):
            b, pg, errs = await open_part(p, part, "en")
            await pg.evaluate('window.__SL = {}; const P = window.parent; window.GetPlayer = () => ({ SetVar: (k, v) => { window.__SL[k] = v; }, GetVar: k => window.__SL[k] })')
            for i in await ids(pg): await go(pg, i); await poke(pg, i)
            sl = await pg.evaluate('window.__SL'); keys = {k: v for k, v in sl.items() if "Result" in k or k.startswith("Post") or k in ("K_pts",)}
            print(part, json.dumps(keys, ensure_ascii=False)[:900], errs[:3]); await b.close()


if __name__ == "__main__":
    cmd = sys.argv[1]
    asyncio.run({"miss": miss, "read": read, "results": results}[cmd]() if cmd != "shots" else shots(sys.argv[3]))
