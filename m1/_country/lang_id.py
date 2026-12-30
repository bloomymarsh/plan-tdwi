"""Bahasa Indonesia pack read from the M0 Indonesia build (m0/id was built outside m0/_country; read only)."""
import json, re, pathlib
_M0 = pathlib.Path(__file__).resolve().parents[2] / "m0/id"
_s = (_M0 / "pretest/index.html").read_text()
CODE, NAME, LABEL, SHORT, HTML, TTS = "id", "Indonesian", "Bahasa Indonesia", "ID", "id", True
DAYS = json.loads(re.sub(r"(\w+):", r'"\1":', re.search(r"DT = (\{[^}]*\})", _s).group(1)))
CNT = json.loads(re.sub(r"(\w+):", r'"\1":', re.search(r"CNT = (\{[^}]*\})", _s).group(1)))
_i = _s.index("  const ORD = {"); PAT_JS = _s[_i:_s.index("]];\n", _i) + 4]
POST_SCORE = "Skor tes akhir: {n} dari 4."
_i = _s.index("const RD = ") + 11; VT = json.JSONDecoder().raw_decode(_s[_i:])[0].get("vt", {})


def _extra():
    D, P = {}, []
    for part in ("pretest", "lesson", "posttest"):
        t = (_M0 / part / "tr_extra.js").read_text()
        i = t.index("window.TDWI_EXTRA = ") + 20; D.update(json.JSONDecoder().raw_decode(t[i:])[0])
        if "window.TDWI_PAT = " in t: i = t.index("window.TDWI_PAT = ") + 18; P += json.JSONDecoder().raw_decode(t[i:])[0]
    return D, P


DICT0, XPAT = _extra()
