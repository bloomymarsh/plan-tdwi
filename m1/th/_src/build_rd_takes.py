"""Batch the Thai read-aloud lines (lines_th.json) into ElevenLabs takes joined by [long pause].
Writes rd_takes_th.json (line list per take) and /home/claude/rt/rt_<n>.txt (the prompt to paste)."""
import json, re, pathlib, hashlib
SRC = pathlib.Path(__file__).resolve().parent
L = json.loads((SRC / "lines_th.json").read_text())


def say(s):   # what the voice should read: symbols the screen shows but nobody says
    s = s.replace("→", ", ").replace("☰", "").replace("⋮", "จุดสามจุด").replace("()", "").replace("💎", "เพชร")
    s = re.sub(r"(\d)\s*/\s*(\d)", r"\1 จาก \2", s).replace(" – ", " ")
    return re.sub(r"\s+", " ", s).strip()


PROG = {0, 3, 6, 9, 12, 15, 18, 21, 24, 26, 29, 32, 35, 38, 41, 44, 47, 50, 53, 56, 59, 62, 65, 68, 71, 74, 76, 79, 82, 85, 88, 91, 94, 97, 100}   # round(i / 34 * 100): the lesson's 35 screens
takes, cur, n = [], [], 0
for line in L:
    m = re.fullmatch(r"ความคืบหน้าของบทเรียน ร้อยละ (\d+)", line)
    if m and int(m[1]) not in PROG: continue   # never shown
    if cur and n + len(line) > 2300: takes.append(cur); cur, n = [], 0
    cur.append(line); n += len(line) + 14
takes.append(cur)
out = []
for i, t in enumerate(takes, 1):
    txt = " [long pause] ".join(say(x) for x in t)
    p = pathlib.Path(f"/home/claude/rt/rt_{i}.txt"); p.write_text(txt)
    out.append({"n": i, "lines": t, "say": [say(x) for x in t], "chars": len(txt), "status": "not generated yet"})
    print(i, len(t), len(txt), hashlib.sha256(txt.encode()).hexdigest(), p)
(SRC / "rd_takes_th.json").write_text(json.dumps(out, ensure_ascii=False, indent=0))
