"""Second-language dictionary inherited from Module 0 (m0/_country lang packs + revision 1 lines), read only. No country story lines."""
import json, sys, pathlib, importlib
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[2]
M0C = ROOT / "m0/_country"
if str(M0C) not in sys.path: sys.path.insert(0, str(M0C))
import rev1 as R1, rev1_tr as R1T   # noqa: E402

EN = json.loads((M0C / "en_list.json").read_text())


def m0_dict(lang):
    if lang == "id":   # Indonesia: dictionary of the M0 Indonesia build
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); L = importlib.import_module("lang_id")
        return dict(L.DICT0), L
    L = importlib.import_module(f"lang_{lang}")
    D = {EN[int(i)]: v for i, v in L.T.items()}
    D.update(L.VT)
    D.update({f"Looks like you prioritize {e}!": L.LOOKS.format(v=i) for e, i in L.VT.items()})
    D.update({"On " + e: L.ON_DAY.format(d=i) for e, i in L.DAYS.items()})
    D.update(R1T.lines(lang, D))
    return R1.dict_rev(D, lang), L
