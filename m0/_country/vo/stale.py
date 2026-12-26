"""Remove voice-over recordings whose narration line changed since the last commit (then vo_en.py records the new English lines;
second-language lines without a recording fall back to the device voice).
usage: python3 stale.py <rel>      e.g. my, sg/ms, th"""
import json, subprocess, sys, pathlib
REL = sys.argv[1]; ROOT = pathlib.Path(__file__).resolve().parents[3]


def narr(text):
    i = text.index("const NARR = ") + 13
    return json.JSONDecoder().raw_decode(text[i:])[0]


for part in ("pretest", "lesson", "posttest"):
    f = f"m0/{REL}/{part}/index.html"
    old = narr(subprocess.run(["git", "show", f"HEAD:{f}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    new = narr((ROOT / f).read_text())
    gone = []
    for k, n in new.items():
        for lang in ("en", "th"):
            if old.get(k, {}).get(lang) != n.get(lang):
                p = ROOT / f"m0/{REL}/{part}/audio/{lang}/{k}.mp3"
                if p.exists(): p.unlink(); gone.append(f"{lang}/{k}")
    print(REL, part, "removed", gone)
    # reuse an English recording of the very same line from another build (Brunei recorded the shared revision-1 lines)
    got = []
    for other in ("br", "my", "ph", "vn", "mm", "la", "tl", "sg/ms", "sg/zh", "id", "th"):
        if other == REL: continue
        try: on = narr((ROOT / f"m0/{other}/{part}/index.html").read_text())
        except FileNotFoundError: continue
        for k, n in new.items():
            dst = ROOT / f"m0/{REL}/{part}/audio/en/{k}.mp3"; src = ROOT / f"m0/{other}/{part}/audio/en/{k}.mp3"
            if not dst.exists() and src.exists() and on.get(k, {}).get("en") == n.get("en"):
                dst.write_bytes(src.read_bytes()); got.append(f"{k}<{other}")
    print(REL, part, "reused", got)
