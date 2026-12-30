"""English lines of one country's stories, alt text, overlays and card 2 (what a story translation file must cover).  usage: python3 story_lines.py br"""
import sys, json, importlib
sys.dont_write_bytecode = True
import stories as ST


def lines(cc):
    C = importlib.import_module(f"content_{cc}"); S = ST.S[cc]; out = []
    add = lambda t: t and t not in out and out.append(t)
    for k in ("pre", "lesson", "post"): [add(t) for t in S[k]]
    for q, f in (("pre_q", "pre_fb"), ("post_q", "post_fb")):
        [add(t) for t in S[q]]
        for p, h, b in S[f]: add(p); add(h); add(b)
    add(ST.Q_TILO); add(ST.Q_MOPI)
    for k in ("pre", "lesson", "post"):
        [add(t) for t in C.ALT[k]]
        for sl in C.OV[k]:
            if sl.get("pin"): add(sl["pin"][2])
            for *_, items in sl.get("cards", []):
                for it in items: add(it.get("who")); add(it.get("msg"))
    for k in ("q", "big", "a", "src"): add(C.FACT[k])
    add("Card 2: " + C.FACT["q"]); add(C.HELP)
    return out


if __name__ == "__main__":
    for i, t in enumerate(lines(sys.argv[1])): print(i, t)
