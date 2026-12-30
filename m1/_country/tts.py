"""English voice-over for a country build with Kokoro (af_bella, 1.05; same settings as m1/th/_src/tts_en.py).
  python3 m1/_country/tts.py narr m1/br          -> <part>/audio/en/<key>.mp3 for NARR lines without a file
  python3 m1/_country/tts.py read m1/br FILE     -> <part>/audio/en/r/<hash>.mp3 for read-aloud lines in FILE ({part: [line, ...]}, from qc.py readmiss)
Then rebuild (build.py) so FILES / RD list the new recordings."""
import json, sys, pathlib, re, shutil, os
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "m1/th/_src"))
import tts_en as T   # noqa: E402

mode, out = sys.argv[1], ROOT / sys.argv[2]
if mode == "narr":
    for part in ("pretest", "lesson", "posttest"):
        h = (out / part / "index.html").read_text(); i = h.index("const NARR = ") + 13
        N = json.JSONDecoder().raw_decode(h[i:])[0]
        rf = out / "_src" / f"rec_{part}.json"; rf.parent.mkdir(exist_ok=True); rec = json.loads(rf.read_text()) if rf.exists() else {}
        for k, n in N.items():
            dst = out / part / "audio/en" / f"{k}.mp3"
            if dst.exists(): continue
            a, sr = T.synth(n["en"]); T.save(a, sr, dst); rec[k] = n["en"]; print(part, k, flush=True)
        rf.write_text(json.dumps(rec, ensure_ascii=False, indent=0))
else:
    L = json.loads(pathlib.Path(sys.argv[3]).read_text())
    for part, lines in L.items():
        for line in lines:
            hid = T.h32(T.normS(line)); dst = out / part / "audio/en/r" / f"{hid}.mp3"
            if dst.exists() or not re.search(r"[A-Za-z0-9]", line): continue
            cache = pathlib.Path(os.environ.get("TTS_CACHE", "/tmp/tts_cache")) / f"{hid}.mp3"
            if not cache.exists(): a, sr = T.synth(line); T.save(a, sr, cache)
            dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy(cache, dst); print(part, line[:60], flush=True)
