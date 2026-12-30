"""tr_src/<lang>.py (lines in need_en.json order) -> tr_<lang>.json.  usage: python3 make_tr.py ms [km ...]"""
import json, sys, pathlib, importlib.util
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
NEED = json.loads((HERE / "need_en.json").read_text())
COMMON = {"TikTok": "TikTok", "YouTube": "YouTube"}   # brand names read as they are
for lang in sys.argv[1:]:
    sp = importlib.util.spec_from_file_location(lang, HERE / "tr_src" / f"{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    assert len(m.TR) == len(NEED), (lang, len(m.TR), len(NEED))
    for e, t in zip(NEED, m.TR):   # same brackets, placeholders and leading numbers/emoji in both
        assert e.count("[") == t.count("[") and ("{HELP}" in e) == ("{HELP}" in t), (lang, e, t)
    d = dict(zip(NEED, m.TR)); d.update(COMMON); d.update(getattr(m, "EXTRA", {})); d["__pat"] = m.PAT
    (HERE / f"tr_{lang}.json").write_text(json.dumps(d, ensure_ascii=False, indent=0))
    print(lang, len(d) - 1)
