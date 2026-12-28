"""Remove the English words baked into two story pictures (the phone stays; the words move into live overlay cards).
Reads the picture from git (commit 294de35) so it can be re-run; fills the caption panel with its own background colour.
Run from the repo root:  python3 m1/th/_src/unbake.py"""
import io, subprocess, pathlib
from PIL import Image, ImageDraw
ROOT = pathlib.Path(__file__).resolve().parents[3]
# picture: panel box (x0, y0, x1, y1) in the 1600x900 picture, measured on its white caption panel
PANELS = {"m1/th/pretest/img/s2.webp": (630, 637, 962, 810), "m1/th/lesson/img/con2.webp": (638, 682, 969, 831)}
for p, box in PANELS.items():
    im = Image.open(io.BytesIO(subprocess.run(["git", "show", f"294de35:{p}"], cwd=ROOT, capture_output=True, check=True).stdout)).convert("RGB")
    col = tuple(int(sum(v) / len(v)) for v in zip(*[im.getpixel((box[0] + 4, y)) for y in range(box[1] + 4, box[3] - 4, 6)]))   # panel colour at its left margin
    ImageDraw.Draw(im).rectangle(box, fill=col)
    im.save(ROOT / p, quality=88)
    print("unbaked", p, col)
