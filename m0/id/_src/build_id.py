"""Build the Indonesia demo (m0/id) from the same untouched web objects as m0/th.
Run from anywhere:  python3 m0/id/_src/build_id.py
Content: content_id.py (stories, question, lesson activities). Translation: id_dict.json (English -> Bahasa Indonesia).
Inside the read-aloud engine the second language keeps the "th" slot name; window.TDWI_L2 = "id" sets the page language."""
import json, re, sys, shutil, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "th/_src"))
import patch as P            # the Thailand build steps (common read-aloud fixes, layout, results, empty plan…)
import content_id as C
sys.path.insert(0, str(HERE.parents[1] / "_country")); import rev1 as R1, rev1_tr as R1T

ROOT = P.ROOT
OUT = ROOT / "m0/id"
from id_tr import T as DICT
VT = {"Authenticity": "Keaslian Diri", "Balance": "Keseimbangan", "Connection": "Hubungan", "Emotional Health": "Kesehatan Emosional",
      "Gratitude": "Rasa Syukur", "Hard Work": "Kerja Keras", "Independence": "Kemandirian", "Justice": "Keadilan", "Kindness": "Kebaikan",
      "Open-Mindedness": "Keterbukaan Pikiran", "Physical Health": "Kesehatan Fisik", "Presence": "Hadir Sepenuhnya", "Privacy": "Privasi",
      "Spirituality": "Spiritualitas"}
DICT = {**DICT, **VT, **{f"Looks like you prioritize {e}!": f"Sepertinya kamu mengutamakan {i}!" for e, i in VT.items()}}
DICT.update({"On " + e: "Pada hari " + i for e, i in [("Monday", "Senin"), ("Tuesday", "Selasa"), ("Wednesday", "Rabu"), ("Thursday", "Kamis"), ("Friday", "Jumat")]})
DICT.update(R1T.lines("id", DICT)); DICT.update(C.REV_ID); DICT = R1.dict_rev(DICT, "id")   # revision 1
XPAT = [["^Myth or fact\\? · (\\d+) of (\\d+)$", "Mitos atau fakta? · $1 dari $2"],
        ["^Post-test score: (\\d+) / 4$", "Skor tes akhir: $1 / 4"],
        ["^Post-test score: (\\d+) out of 4$", "Skor tes akhir: $1 dari 4"],
        ["^Pre-test score: (\\d+) / 4$", "Skor tes awal: $1 / 4"],
        ["^(\\d+) of (\\d+) chosen$", "$1 dari $2 dipilih"],
        ["^Total diamonds: (\\d+)$", "Total berlian: $1"]]
PAT_ID = r'''  const ORD = { first: "pertama", second: "kedua", third: "ketiga", fourth: "keempat", fifth: "kelima" };
  const PAT = [
    [/^(.+) is put in the (first|second|third|fourth|fifth) rank$/, m => vn(m[1]) + " ditaruh di peringkat " + ORD[m[2]]],
    [/^On (\w+day), (.+)$/, m => { const t = thOne(m[2]); return t ? "Pada hari " + DT[m[1]] + ", " + t : null; }],
    [/^(.+) chosen$/, m => vn(m[1]) + " dipilih"], [/^(.+) removed$/, m => vn(m[1]) + " dihapus"], [/^(.+) picked up$/, m => vn(m[1]) + " diambil"],
    [/^(.+) placed at rank (\d)$/, m => vn(m[1]) + " ditaruh di peringkat " + m[2]], [/^(.+) planned for (\w+day)$/, m => vn(m[1]) + " direncanakan untuk hari " + DT[m[2]]],
    [/^(.+) removed from (\w+day)$/, m => vn(m[1]) + " dihapus dari hari " + DT[m[2]]], [/^(.+) removed from rank (\d)$/, m => vn(m[1]) + " dihapus dari peringkat " + m[2]],
    [/^Remove (.+) from (\w+day)$/, m => "Hapus " + vn(m[1]) + " dari hari " + DT[m[2]]], [/^Remove (.+) from rank (\d)$/, m => "Hapus " + vn(m[1]) + " dari peringkat " + m[2]],
    [/^Choose (.+)$/, m => "Pilih " + vn(m[1])], [/^(.+) Rank (\d)$/, m => vn(m[1]) + " peringkat " + m[2]],
    [/^(\d+) of (\d+) (chosen|found|placed|explored)$/, m => m[1] + " dari " + m[2] + " " + CNT[m[3]]], [/^(\d+) of 6 correct$/, m => m[1] + " dari 6 benar"],
    [/^You got (\d+) of 6 right$/, m => "Kamu menjawab benar " + m[1] + " dari 6"], [/^Rank (\d), most important, empty$/, m => "Peringkat " + m[1] + ", paling penting, kosong"],
    [/^Rank (\d), empty$/, m => "Peringkat " + m[1] + ", kosong"], [/^Rank (\d)$/, m => "Peringkat " + m[1]], [/^rank (\d)$/, m => "peringkat " + m[1]],
    [/^Press to place (.+)$/, m => "Tekan untuk menaruh " + vn(m[1])], [/^Press to plan (.+)$/, m => "Tekan untuk merencanakan " + vn(m[1])],
    [/^(\w+day), empty$/, m => "Hari " + DT[m[1]] + ", kosong"], [/^Diamonds: (\d+)$/, m => "Berlian: " + m[1]],
    [/^You got (\d+) diamonds?$/, m => "Kamu mendapat " + m[1] + " berlian!"], [/^Lesson progress (\d+)%$/, m => "Kemajuan pelajaran " + m[1] + "%"],
    [/^Card (\d) answer$/, m => "Jawaban kartu " + m[1]], [/^Card (\d)$/, m => "Kartu " + m[1]],
    [/^marked (Supports|Challenges)$/, m => "ditandai sebagai " + (m[1] === "Supports" ? "Pendukung" : "Tantangan")], [/^not marked$/, () => "belum ditandai"],
    [/^(Supports|Challenges)$/, m => m[1] === "Supports" ? "Pendukung" : "Tantangan"], [/^Section$/, () => "Bagian"]];
'''
NB = lambda t: t.replace("[", "").replace("]", "")
js = lambda o: json.dumps(o, ensure_ascii=False)


def block(s, start, end, new):
    """Replace from `start` up to and including the first `end` after it."""
    i = s.index(start); j = s.index(end, i) + len(end)
    return s[:i] + new + s[j:]


def norm(s): return re.sub(r"[\s.!?…:;,]+$", "", re.sub(r"\s+", " ", s).strip()).lower()


def sents(t):
    t = re.sub(r"\s+", " ", t).strip(); t = re.sub(r'([.!?…]["”’)]*)\s+', "\\1\x01", t)
    return [x.strip() for x in t.split("\x01") if x.strip()]


def to_id(t):
    """Indonesian for an English line, sentence by sentence, from the same dictionary the screen uses (screen = voice)."""
    D = {norm(k): v for k, v in DICT.items()}
    if norm(t) in D: return D[norm(t)]
    out = [D.get(norm(x)) for x in sents(t)]
    return " ".join(out) if all(out) else None


def narr_en(part):
    """Voice-over lines that change with the Indonesian content (same format as the Thai build)."""
    N = {}
    if part == "lesson":
        for i, t in enumerate(C.LESSON_STORY): N[f"st{i + 1}"] = NB(t)
        N.update(R1.narr_lesson(C)); N.update(R1.narr_myth(R1.MYTH_ITEMS))
        return N
    st, K = (C.PRE_STORY, C.PRE_K) if part == "pretest" else (C.POST_STORY, C.POST_K)
    for i, t in enumerate(st): N[f"story{i + 1}"] = NB(t)
    N["kq"] = K["question"] + " " + " ".join(f"{'ABC'[i]}. {o}" for i, o in enumerate(K["options"]))
    for i, (p, h, b) in enumerate(K["feedback"]): N[f"kfb{i}"] = " ".join([p if p[-1] in ".!?" else p + ".", h, b])
    return N


def idify(s, part):
    if part in ("pretest", "posttest"):
        st, alt, K, ov = (C.PRE_STORY, C.PRE_ALT, C.PRE_K, C.PRE_OV) if part == "pretest" else (C.POST_STORY, C.POST_ALT, C.POST_K, C.POST_OV)
        s = block(s, "const STORY = [", "\n];\n", "const STORY = " + js(st) + ";\n")
        s = block(s, "const STORY_ALT = [", "\n];\n", "const STORY_ALT = " + js(alt) + ";\n")
        k = {"question": K["question"], "options": [{"score": i, "text": o} for i, o in enumerate(K["options"])],
             "feedback": {str(i): {"pill": p, "head": h, "body": b} for i, (p, h, b) in enumerate(K["feedback"])}}
        s = block(s, "const K = {", "\n};\n", "const K = " + js(k) + ";\n")
        s = block(s, "  const buildOverlay = [", "\n  ];\n", C.IDC + "  const buildOverlay = " + ov + ";\n")
        s = P.rep(s, '"s3": "img/s3.webp"', '"s3": "img/s3.webp", "s4": "img/s4.webp"')
    else:
        s = block(s, "const STORY = [", "\n];\n", "const STORY = " + js([{"text": t, "alt": a} for t, a in zip(C.LESSON_STORY, C.LESSON_ALT)]) + ";\n")
        s = block(s, "  const overlays = [", "\n  ];\n", C.IDC + "  const overlays = " + C.LESSON_OV + ";\n")
        s = P.rep(s, '"Mopi smiles at his laptop, ready to improve things."', js(C.LESSON_BRIDGE_ALT))
        for lid, t in C.RINGS_MOPI.items():
            s = re.sub(r'(\{ id: "' + lid + r'",[\s\S]*?mopi: )"[^"]*"', lambda m: m.group(1) + js(t), s, count=1)
        s = re.sub(r"  cards: \[ \{ t: \"Video-editing[\s\S]*?\],\n", "  cards: " + js([{"t": t, "a": a} for t, a in C.MARK_CARDS]) + ",\n", s, count=1)
        s = P.rep(s, 'ph: "e.g. Ask Mae for a quiet time after 10 pm"', "ph: " + js(C.PLAN_MOPI_PH))
    # read-aloud: Indonesian day names, counts and patterns; translation table comes from tr_extra.js
    s = P.rep(s, 'DT = { Monday: "วันจันทร์", Tuesday: "วันอังคาร", Wednesday: "วันพุธ", Thursday: "วันพฤหัสบดี", Friday: "วันศุกร์" };',
              'DT = { Monday: "Senin", Tuesday: "Selasa", Wednesday: "Rabu", Thursday: "Kamis", Friday: "Jumat" };')
    s = P.rep(s, 'CNT = { chosen: "เลือกแล้ว", found: "เจอแล้ว", placed: "วางแล้ว", explored: "สำรวจแล้ว" };',
              'CNT = { chosen: "dipilih", found: "ditemukan", placed: "ditaruh", explored: "dijelajahi" };')
    s = block(s, "  const ORD = { first: 1,", "\"ส่วน\"]];\n", PAT_ID)
    i = s.index("const RD = ") + 11; R, j = json.JSONDecoder().raw_decode(s[i:])
    R["tr"] = {}; R["vt"] = VT
    s = s[:i] + js(R) + s[i + j:]
    # voice-over: new English lines; Indonesian (kept in the "th" slot) from the same dictionary as the screen
    i = s.index("const NARR = ") + 13; N, j = json.JSONDecoder().raw_decode(s[i:])
    for k, t in narr_en(part).items(): N.setdefault(k, {})["en"] = t
    miss = []
    for k, n in N.items():
        t = to_id(n["en"]); n["th"] = t or n["en"]
        if not t: miss.append(k)
    s = s[:i] + js(N) + s[i + j:]
    s = s.replace('<script src="tr_extra.js', '<script>window.TDWI_L2 = "id";</script>\n<script src="tr_extra.js', 1)
    s = s.replace('"คะแนนแบบทดสอบหลังเรียน: " + t + " จาก 4"', '"Skor tes akhir: " + t + " dari 4."')
    s = s.replace("<html lang=\"en\">", "<html lang=\"en\">", 1)
    return s, miss


def main():
    for part in ("pretest", "lesson", "posttest"):
        d = OUT / part
        if not d.exists():   # assets once: images, fonts, English audio; Indonesian audio is added under audio/th
            shutil.copytree(ROOT / "m0/th" / part, d, ignore=shutil.ignore_patterns("index.html", "tr_extra.js", "addon.js", "th"))
            (d / "audio/th/r").mkdir(parents=True, exist_ok=True)
            for k in narr_en(part): (d / "audio/en" / f"{k}.mp3").unlink(missing_ok=True)   # Thai-story recordings no longer match
        s = P.orig(part); s = P.common(s)
        s = P.lesson(s) if part == "lesson" else P.prepost(s, part == "posttest")
        s = R1.lesson(s, C) if part == "lesson" else R1.prepost(s, part == "posttest")
        if part == "lesson": s = R1.add_images(s, d)
        s, miss = idify(s, part)
        s = s.replace("tr_extra.js?v=20261230", "tr_extra.js?v=20261226r3").replace("addon.js?v=20261230", "addon.js?v=20261226r3")
        s = audio_tables(s, part)
        (d / "index.html").write_text(s)
        shutil.copy(ROOT / "m0/th/_src/addon.js", d / "addon.js")
        (d / "tr_extra.js").write_text(
            "/* Bahasa Indonesia for every English line on screen and in the voice-over (m0/id/_src/id_dict.json). Native review needed. */\n"
            "window.TDWI_EXTRA = " + json.dumps(DICT, ensure_ascii=False, indent=0) + ";\n"
            "window.TDWI_PAT = " + js(XPAT) + ";\nwindow.TDWI_SEC = {};\n")
        print("built", part, "| voice-over keys without Indonesian:", miss)


def audio_tables(s, part):
    A = OUT / part / "audio"
    i = s.index("const FILES = ") + 14; F, j = json.JSONDecoder().raw_decode(s[i:])
    F = {l: sorted(f.stem for f in (A / l).glob("*.mp3")) for l in ("en", "th")}
    s = s[:i] + json.dumps(F) + s[i + j:]
    i = s.index("const RD = ") + 11; R, j = json.JSONDecoder().raw_decode(s[i:])
    for l in ("en", "th"): R[l] = {f.stem: 1 for f in sorted((A / l / "r").glob("*.mp3"))}
    return s[:i] + js(R) + s[i + j:]


if __name__ == "__main__":
    main()
