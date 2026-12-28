"""English voice-over with Kokoro (kokoro-onnx, model-files-v1.0). Narrator af_bella, speed 1.05, en-us.
Quoted lines in the stories get their own character voice.
  python3 tts_en.py narr        -> <part>/audio/en/<key>.mp3 for every NARR line (skips files that exist)
  python3 tts_en.py read        -> <part>/audio/en/r/<h32(normS(line))>.mp3 for every read-aloud line (lines_en.json)
Needs KOKORO_DIR with kokoro-v1.0.onnx and voices-v1.0.bin."""
import json, os, re, sys, subprocess, pathlib, tempfile, shutil
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
SRC = pathlib.Path(__file__).resolve().parent; HERE = SRC.parent
KD = pathlib.Path(os.environ.get("KOKORO_DIR", "/home/claude/kokoro"))
K = Kokoro(str(KD / "kokoro-v1.0.onnx"), str(KD / "voices-v1.0.bin"))
NARRATOR = ("af_bella", 1.05)
# character voices for quoted lines, by screen
CHAR = {("posttest", "story2"): "af_sky", ("posttest", "story4"): "am_onyx"}


def normS(s): return re.sub(r"[\s.!?…:;,]+$", "", re.sub(r"\s+", " ", str(s)).strip()).lower()


def h32(s):
    h = 0x811c9dc5; b = s.encode("utf-16-le")   # same as the page: FNV-1a over UTF-16 code units
    for i in range(0, len(b), 2):
        h ^= int.from_bytes(b[i:i + 2], "little"); h = (h * 0x01000193) & 0xFFFFFFFF
    return format(h, "08x")


def say(t):
    """Text as it should be spoken (screen text is unchanged)."""
    t = re.sub(r"\[localise: helpline\]", "a helpline", t)
    t = re.sub(r"\[([^\]]+)\]", r"\1", t)
    t = t.replace("→", ",").replace("☰", "").replace("⋮", "the three dots").replace("💎", "diamonds").replace("⟳", "")
    t = re.sub(r"\+(\d)", r"plus \1", t)
    t = t.replace("Sun–Thu", "Sunday to Thursday").replace("22:00 – 06:00", "10 pm to 6 am").replace("22:00–06:00", "10 pm to 6 am").replace("22:00", "10 pm")
    t = t.replace("Android / iPhone", "Android or iPhone").replace(" / ", " or ").replace("Wi-Fi", "Wi-Fi").replace("et al.", "and colleagues")
    t = re.sub(r"[🌙⏸️👎🚩⏳🔕🛏🎮▶♪💬🔔✨✏️✓⚙]", "", t)
    t = re.sub(r"(\d+)/4\b", r"\1 of 4", t)
    return re.sub(r"\s+", " ", t).strip()


def synth(text, voice=NARRATOR[0], speed=NARRATOR[1]):
    a, sr = K.create(say(text), voice=voice, speed=speed, lang="en-us"); return a, sr


def narr_audio(part, key, text):
    segs = re.split(r"(“[^”]+”)", text) if (part, key) in CHAR else [text]
    out = []; sr = 24000
    for sg in segs:
        if not sg.strip(): continue
        if sg.startswith("“"): a, sr = synth(sg.strip("“”"), CHAR[(part, key)], 1.0)
        else: a, sr = synth(sg)
        out.append(a); out.append(np.zeros(int(sr * .12), dtype=a.dtype))
    return np.concatenate(out), sr


def save(a, sr, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".wav") as w:
        sf.write(w.name, a, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w.name, "-af",
                        "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse",
                        "-ac", "1", "-b:a", "64k", str(dst)], check=True)


if __name__ == "__main__":
    if sys.argv[1] == "narr":
        for part in ("pretest", "lesson", "posttest"):
            h = (HERE / part / "index.html").read_text(); i = h.index("const NARR = ") + 13
            N = json.JSONDecoder().raw_decode(h[i:])[0]   # the built page: narr_<part>.json plus the alignment changes
            for k, n in N.items():
                dst = HERE / part / "audio/en" / f"{k}.mp3"
                if dst.exists(): continue
                a, sr = narr_audio(part, k, n["en"]); save(a, sr, dst); print(part, k, flush=True)
    else:
        L = json.loads((SRC / "lines_en.json").read_text())
        for part, lines in L.items():
            for line in lines:
                hid = h32(normS(line)); dst = HERE / part / "audio/en/r" / f"{hid}.mp3"
                if dst.exists() or not re.search(r"[A-Za-z0-9]", line): continue
                cache = pathlib.Path(os.environ.get("TTS_CACHE", "/tmp/tts_cache")) / f"{hid}.mp3"   # same line in several parts: synthesise once
                if not cache.exists(): a, sr = synth(line); save(a, sr, cache)
                dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy(cache, dst); print(part, line[:60], flush=True)
