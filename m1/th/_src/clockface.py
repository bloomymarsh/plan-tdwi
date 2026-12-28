"""3D clock face without hands (m0/br/_src/scenes/clock3d.webp, read only): the page draws the hands at the story's time.
Run from the repo root:  python3 m1/th/_src/clockface.py  -> m1/th/_src/clockface.webp"""
import pathlib, cv2, numpy as np
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[3]
a = np.array(Image.open(ROOT / "m0/br/_src/scenes/clock3d.webp").convert("RGBA"))
bgr = cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR); cx, cy = 220, 218
m = np.zeros(bgr.shape[:2], np.uint8)
cv2.rectangle(m, (106, cy - 15), (cx + 30, cy + 28), 255, -1)    # hour hand (to 9) and its shadow
cv2.rectangle(m, (cx - 12, 112), (cx + 22, cy + 30), 255, -1)    # minute hand (to 12) and its shadow
cv2.rectangle(m, (cx - 6, 42), (cx + 8, 112), 255, -1)           # minute-hand tip between the digits
out = cv2.cvtColor(cv2.inpaint(bgr, m, 9, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB)
Image.fromarray(np.dstack([out, a[:, :, 3]])).save(ROOT / "m1/th/_src/clockface.webp", quality=90)
print("clock face written")
