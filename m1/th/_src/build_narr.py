"""Build each screen's voice-over line from what the screen shows (English), then its Thai from the Thai table.
Input: screens_en.json (text of every screen in DOM order, from qc_extract.py). Output: narr_<part>.json.
Labels, counters, status chips, symbols and the phone mock-ups are not voiced (they are read when focused)."""
import json, re, pathlib, sys
SRC = pathlib.Path(__file__).resolve().parent
R = json.loads(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else SRC / "screens_en.json").read_text())
SKIP = re.compile(r"^(FEATURE \d OF 5.*|\d+ / \d+|\d+/\d+|\d+|Start here|Not started|Next up|✓ Done · Tap to revisit|\+4 💎|Drop a name here|…|Feelings|"
                  r"Tutorial|Step \d of 3|\d Find it|\d .*|Screens may look different on your phone\.|3D diamond:.*|Source:.*|TRUE OR FALSE\?|Myth or fact\? · \d of \d|MYTH|FACT|"
                  r"✓ .*|Your answer is saved\.|Pre-test score: .*|Post-test score: .*|[^A-Za-z]+)$")
ENDP = re.compile(r"[.!?…:][\"”’)]*$")


_L = (SRC.parent / "lesson/index.html").read_text()
MYTH = json.JSONDecoder().raw_decode(_L[_L.index("const MYTH = ") + 13:])[0]


def units(part, sid, out):
    t = [re.sub(r"^\+\d+ 💎 ", "", o["t"]) for o in out if not o["ph"]]
    if sid == "kq":   # question, then each option with its letter
        opts = [x for x in t[1:] if not re.fullmatch(r"[ABC]\.", x)]
        return [t[0]] + [f"{'ABC'[i]}. {o}" for i, o in enumerate(opts)]
    if sid in ("hub", "ff"): return t[:3] if sid == "hub" else t[:2]   # boxes and cards are read when focused
    if re.fullmatch(r"m\d", sid): return ["True or false? " + t[2]]
    if sid == "mythSum": return [t[0]] + [("Fact: " if it["fact"] else "Myth: ") + it["st"][0].lower() + it["st"][1:] for it in MYTH["items"]]
    if sid == "afeel":   # title, hint, the five moments, then the feelings to choose from
        keep = [x for x in t if x.startswith("When ")]
        feel = [x for x in t if re.fullmatch(r"[A-Z][a-z]+( [a-z]+)?", x) and x not in ("Feelings",)]
        return t[:2] + keep + ["Feelings: " + ", ".join(feel) + "."]
    if sid == "mythSum":
        return [x for x in t if not SKIP.match(x)]
    return [x for x in t if not SKIP.match(x)]


def join(us):
    return " ".join(u if ENDP.search(u) else u + "." for u in us)


def main():
    TH = {}
    for f in ("tr_shared.json",):
        if (SRC / f).exists(): TH.update(json.loads((SRC / f).read_text()))
    for part, screens in R.items():
        T = dict(TH)
        if (SRC / f"tr_{part}.json").exists(): T.update(json.loads((SRC / f"tr_{part}.json").read_text()))
        N = {}
        for sid, v in screens.items():
            us = units(part, sid, v["out"]) if v else []
            if not us: continue
            N[sid] = {"en": join(us), "units": us}
        # hub variants: the status line changes with progress (keyFor picks hub, hub2, hub3)
        if "hub" in N:
            base = N["hub"]["units"]
            for k, line in (("hub2", "Well done! Choose the next box to continue."), ("hub3", "You’ve finished all three. Select Next to continue.")):
                us = [line if u == "Start with Fun Facts." else u for u in base]; N[k] = {"en": join(us), "units": us}
        if part == "posttest":   # the result screen names its line by score (fin<layout>_<score>), one recording each
            N.pop("finish", None)
            R3 = [("Not quite", "Looks like you haven’t learned this yet", "Go back to the course to look at the five designs again, then try once more."),
                  ("Almost", "You could do even better", "You’re close. Look back at the course, or try again to raise your score."),
                  ("Great job!", "Good job, you’ve learned a lot!", "You can go back to the course or finish here.")]
            for t in range(5):
                v = 2 if t >= 4 else 1 if t == 3 else 0; pill, head, body = R3[v]
                N[f"fin{v}_{t}"] = {"en": " ".join([pill if pill.endswith("!") else pill + ".", head + ".", f"Post-test score: {t} out of 4.", body]),
                                     "units": [], "th": " ".join([T[pill], T[head], f"คะแนนแบบทดสอบหลังเรียน: {t} จาก 4", T[body]])}
        miss = []
        for k, n in N.items():
            if not n["units"] and n.get("th"): n.pop("units"); continue
            th = []
            for u in n.pop("units"):
                x = T.get(u) or T.get(u.rstrip(".")) or T.get(u + ".")
                if x is None and re.match(r"^[ABC]\. ", u):
                    y = T.get(u[3:]); x = y and ("ตัวเลือก " + u[0] + ": " + y)
                if x is None and u.startswith("Feelings: "):
                    parts = [T.get(w.strip(" .")) for w in u[10:].split(",")]; x = all(parts) and "ความรู้สึก: " + " ".join(parts)
                if x is None:
                    m = re.match(r"^(True or false\?|Myth:|Fact:) (.+)$", u)
                    if m:
                        a = T.get(m.group(1).rstrip(":")); b = m.group(2); b = T.get(b) or T.get(b[0].upper() + b[1:])
                        x = a and b and a + " " + b
                if not x: miss.append(u); continue
                th.append(x)
            n["th"] = " ".join(th) if len(th) else ""
        (SRC / f"narr_{part}.json").write_text(json.dumps(N, ensure_ascii=False, indent=0))
        print(part, len(N), "screens; Thai missing for", len(miss), "units")
        if miss: pathlib.Path(f"/tmp/narr_miss_{part}.txt").write_text("\n".join(miss))


main()
