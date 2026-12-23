"""Every line the read-aloud can speak in English, per part (lines_en.json): each sentence of every string a screen shows or labels,
plus the templates the page builds while it runs (counts, scores, diamonds, progress)."""
import json, re, pathlib
SRC = pathlib.Path(__file__).resolve().parent
R = json.loads((SRC / "screens_en.json").read_text())
def sents(t): return [x.strip() for x in re.sub(r'([.!?…]["”’)]*)\s+', "\\1\x01", re.sub(r"\s+", " ", t).strip()).split("\x01") if x.strip()]
def bits(s): return [x.strip() for x in re.sub(r"([,:;])\s+", "\\1\x01", s).split("\x01") if x.strip()]
T = json.loads((SRC / "tr_shared.json").read_text())
EXTRA = ["Congratulations!", "Nice try!", "No diamonds this time, but you’ve learned something new.", "Plus", "Remove", "Tap the red-boxed control", "Thanks!",
         "Noticing it is the first step.", "Nice choice. Try it this week.", "Your answer is saved.", "Not filled yet."] \
        + [f"You got {n} diamond{'s' if n > 1 else ''}!" for n in range(1, 21)] + [f"Total diamonds: {n}" for n in range(0, 61)] \
        + [f"Lesson progress {n}%" for n in range(0, 101)] + [str(n) for n in range(0, 21)] + [f"Finish any 2 ({n} of 2 done)." for n in range(3)] \
        + [f"Pre-test score: {n} / 4" for n in range(5)] + [f"Post-test score: {n} out of 4." for n in range(5)]
out = {}
for part, sc in R.items():
    S = set()
    for v in sc.values():
        if not v: continue
        for t in [o["t"] for o in v["out"]] + v["lab"]:
            for x in sents(t):
                S.add(x)
    for t in EXTRA:
        if part == "lesson" or not t.startswith(("Lesson progress", "Total diamonds")):
            for x in sents(t): S.add(x)
    out[part] = sorted(x for x in S if re.search(r"[A-Za-z0-9]", x))
(SRC / "lines_en.json").write_text(json.dumps(out, ensure_ascii=False, indent=0))
print({k: len(v) for k, v in out.items()})
