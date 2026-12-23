"""Cut each Thai read-aloud take (rd_<n>.mp3, see rd_takes_th.json) at its [long pause] gaps into
<part>/audio/th/r/<h32(normS(line))>.mp3 for every part that shows the line.
  python3 split_rd.py DOWNLOAD_DIR"""
import json, subprocess, sys, pathlib
import numpy as np
from split_th import abs_sil, dur, SRC, HERE
import re


def normS(s): return re.sub(r"[\s.!?…:;,]+$", "", re.sub(r"\s+", " ", str(s)).strip()).lower()   # same as tts_en.py / the page


def h32(s):
    h = 0x811c9dc5; b = s.encode("utf-16-le")
    for i in range(0, len(b), 2): h ^= int.from_bytes(b[i:i + 2], "little"); h = (h * 0x01000193) & 0xFFFFFFFF
    return format(h, "08x")



def spoken(s):
    """Rough spoken length in Thai-letter units: digits are read out as words, Latin letters are slower."""
    n = len(re.sub(r"[0-9A-Za-z\s·,:;!?…“”‘’()\-–/+.]", "", s))
    n += sum(2 + 3.5 * len(m) for m in re.findall(r"\d+", s)) + 1.3 * len(re.findall(r"[A-Za-z]", s))
    return max(n, 2)


def align2(f, chars, db=-28, mind=0.25, W=8.0):
    """Lines end at gaps; each line's speech time ~ a + b*chars; long gaps preferred."""
    D = dur(f); S = [g for g in abs_sil(f, db, mind) if g[0] > 0.05 and g[1] < D - 0.05]
    n = len(chars); m = len(S)
    if m < n - 1: return None
    top = sorted((b - a for a, b in S), reverse=True)[:n - 1]
    speech = D - sum(top); a0 = 0.45; b0 = max(speech - a0 * n, 1) / sum(chars)
    ends = [g[0] for g in S] + [D]; starts = [0.0] + [g[1] for g in S]   # line ends at gap start; next starts at gap end
    gl = [b - a for a, b in S] + [0]
    INF = 1e18; C = np.full((n, m + 1), INF); P = np.zeros((n, m + 1), int)
    def seg(k, j, i):   # line i from starts[k] (k=0 start of file, else after gap k-1) to ends[j]
        d = ends[j] - starts[k]; e = a0 + b0 * chars[i]
        return ((d - e) / max(e, 1.0)) ** 2 * W
    for j in range(m + 1):
        if j < m or n == 1: C[0][j] = seg(0, j, 0) - gl[j]
    for i in range(1, n):
        for j in range(i, m + 1):
            if i < n - 1 and j == m: continue
            if i == n - 1 and j != m: continue
            best = INF; bk = 0
            for k in range(i - 1, j):
                c = C[i - 1][k] + seg(k + 1, j, i)
                if c < best: best, bk = c, k
            C[i][j] = best - gl[j]; P[i][j] = bk
    j = m; out = []
    for i in range(n - 1, -1, -1):
        k = P[i][j] if i else -1
        out.append((starts[k + 1] if i else 0.0, ends[j])); j = k
    return out[::-1], b0




def from_words(wf):
    """Line spans from an ElevenLabs Scribe transcript (include_timestamps): it tags each [long pause]."""
    W = [w for w in json.loads(pathlib.Path(wf).read_text())["words"] if w["type"] == "word"]
    spans, start, prev_end = [], None, None
    for i, w in enumerate(W):
        if w["text"].startswith("[long"): spans.append((start, prev_end)); start = None; continue
        if w["text"].endswith("pause]"): continue
        if start is None: start = w["start"]
        prev_end = w["end"]
    spans.append((start, prev_end))
    return spans


L = json.loads((SRC / "lines_th.json").read_text())
if __name__ == "__main__":
  for t in json.loads((SRC / "rd_takes_th.json").read_text()):
    f = pathlib.Path(sys.argv[1]) / f"rd_{t['n']}.mp3"; wf = f.with_name(f"w{t['n']}.json")
    if not f.exists(): continue
    if wf.exists():   # Scribe word times: exact line boundaries
        sp = from_words(wf)
        if len(sp) != len(t["say"]) or any(a is None for a, b in sp): print(f"rd {t['n']}: transcript has {len(sp)} lines, want {len(t['say'])}"); continue
        D = dur(f); cuts = []
        for i, (a, b) in enumerate(sp):
            lo = (sp[i - 1][1] + a) / 2 if i else 0.0; hi = (b + sp[i + 1][0]) / 2 if i + 1 < len(sp) else D
            cuts.append((max(lo, a - .25), min(hi, b + .25)))
        b0 = sum(b - a for a, b in sp) / sum(spoken(s) for s in t["say"]); print(f"rd {t['n']}: {len(cuts)} lines from transcript")
    else:
        ch = [spoken(s) for s in t["say"]]; best = None
        for db, mind in ((-28, .25), (-30, .2), (-25, .2), (-32, .15), (-22, .15)):
            got = align2(f, ch, db, mind)
            if not got: continue
            cuts, b0 = got; bad = sum(abs(b - a - (.45 + b0 * c)) / max(.45 + b0 * c, 1) > .5 for c, (a, b) in zip(ch, cuts))
            if best is None or bad < best[0]: best = (bad, cuts, b0)
        if not best: print(f"rd {t['n']}: too few pauses"); continue
        _, cuts, b0 = best; print(f"rd {t['n']}: {len(cuts)} lines by gap search")
    for line, s, (a, b) in zip(t["lines"], t["say"], cuts):
        for part in L[line]:
            dst = HERE / part / "audio/th/r" / f"{h32(normS(line))}.mp3"; dst.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-af",
                            "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse",
                            "-b:a", "64k", str(dst)], check=True)
