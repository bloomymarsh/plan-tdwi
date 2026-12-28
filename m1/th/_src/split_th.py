"""Cut each downloaded Thai take (take_<n>.mp3, see takes_th.json) at its [long pause] gaps into <part>/audio/th/<key>.mp3.
The longest gaps are taken as the pauses; if too few are found, retries with looser silence thresholds (-38, -32, -28 dB).
  python3 split_th.py DOWNLOAD_DIR"""
import json, re, subprocess, sys, pathlib
import numpy as np
SRC = pathlib.Path(__file__).resolve().parent; HERE = SRC.parent
T = json.loads((SRC / "takes_th.json").read_text())


def abs_sil(f, db, d=0.4):
    e = subprocess.run(["ffmpeg", "-i", str(f), "-af", f"silencedetect=noise={db}dB:d={d}", "-f", "null", "-"], capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", e)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]))


def silences(f, db, d=0.3):
    """Quiet stretches, measured against the take's own median loudness (eleven_v3 pauses are often not true silence)."""
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32); fr = 320
    e = 10 * np.log10(np.mean(x[:len(x) // fr * fr].reshape(-1, fr) ** 2, axis=1) + 1e-3); low = e < np.median(e) + db / 2
    out, i = [], 0
    while i < len(low):
        if low[i]:
            j = i
            while j < len(low) and low[j]: j += 1
            if (j - i) * .02 >= d: out.append((i * .02, j * .02))
            i = j
        else: i += 1
    return out


def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)


def _narr(p):   # the built page: narr_<part>.json plus the Stage A changes
    h = (HERE / p / "index.html").read_text(); i = h.index("const NARR = ") + 13; return json.JSONDecoder().raw_decode(h[i:])[0]
NARR = {p: _narr(p) for p in ("pretest", "lesson", "posttest")}


def align(S, chars, D):
    """Pick one gap per screen boundary so each clip's length best fits its text length (speech rate is near constant);
    longer gaps are preferred, since [long pause] makes the longest silences."""
    mids = [(a + b) / 2 for a, b in S]; gl = [b - a for a, b in S]; n = len(chars); rate = D / sum(chars)
    exp = [sum(chars[:i + 1]) * rate for i in range(n - 1)]   # expected time of each boundary
    INF = float("inf"); best = {(-1, -1): (0.0, [])}
    for i in range(n - 1):   # boundary i takes gap j, gaps in order
        nb = {}
        for (pi, pj), (cost, path) in best.items():
            for j in range(pj + 1, len(mids)):
                c = cost + ((mids[j] - exp[i]) / D) ** 2 * 3000 - gl[j]
                if c < nb.get((i, j), (INF,))[0]: nb[(i, j)] = (c, path + [mids[j]])
        best = nb
    return [0.0] + min(best.values())[1] + [D]


if __name__ == "__main__":
  for t in T:
      f = pathlib.Path(sys.argv[1]) / f"take_{t['n']}.mp3"
      if len(t["keys"]) == 1:   # one screen: the whole take
          if f.exists(): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-b:a", "64k", str(HERE / t["part"] / "audio/th" / f"{t['keys'][0]}.mp3")], check=True); print(f"take {t['n']} {t['keys'][0]}: whole")
          continue
      if not f.exists(): continue
      need = len(t["keys"]) - 1; ch = [len(NARR[t["part"]][k]["th"]) for k in t["keys"]]; D = dur(f); best = None
      for S in [abs_sil(f, db) for db in (-45, -38, -32)] + [silences(f, db) for db in (-44, -38, -32, -28)]:   # several pause detectors:
          if len(S) < need: continue                                                                             # keep the split whose clips
          cuts = align(S, ch, D); r = np.array(ch) / np.diff(cuts); cv = r.std() / r.mean()                       # read at the most even speed
          if best is None or cv < best[0]: best = (cv, cuts)
      if best is None: print(f"take {t['n']}: too few pauses; split by hand"); continue
      cuts = best[1]
      for k, a, b in zip(t["keys"], cuts, cuts[1:]):
          dst = HERE / t["part"] / "audio/th" / f"{k}.mp3"; dst.parent.mkdir(parents=True, exist_ok=True)
          subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-af",
                          "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse",
                          "-b:a", "64k", str(dst)], check=True)
          r = len(NARR[t["part"]][k]["th"]) / (b - a); print(f"take {t['n']} {k}: {b - a:.1f}s {r:.1f} chars/s" + ("  CHECK" if not 7 <= r <= 17 else ""))
