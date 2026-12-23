"""Animated autoplay card (img/f_auto_a.webp): each clip plays 2 s, then a 5-second "up next" countdown, then the next clip
(dog -> kitten -> baby elephant -> dog). The kitten and elephant screens are ElevenLabs image edits of f_auto; each animal moves
from a 4-second ElevenLabs clip (anim_src/<name>.mp4, Seedance 2.5 Flash, start frame anim_src/<name>_up.jpg), played forward then back.
  python3 anim_auto.py"""
import pathlib, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
SRC = pathlib.Path(__file__).resolve().parent; IMG = SRC.parent / "lesson/img"
W, H = 360, 620                                                    # upright video area
DOG_Q = [(198, 250), (550, 246), (638, 852), (268, 884)]           # video area corners in f_auto (TL, TR, BR, BL)
CLIPS = [("dog", IMG / "f_auto.webp", DOG_Q), ("cat", SRC / "anim_src/cat.png", [(415, 117), (725, 104), (800, 622), (478, 650)]),
         ("elephant", SRC / "anim_src/ele.png", [(400, 103), (750, 90), (843, 612), (462, 648)])]
FPS, PLAY, COUNT, SWIPE = 10, 2.0, 5.0, 0.35
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
UP = np.float32([(0, 0), (W, 0), (W, H), (0, H)])


def rectify(path, q):
    im = cv2.cvtColor(np.asarray(Image.open(path).convert("RGB")), cv2.COLOR_RGB2BGR)
    return cv2.warpPerspective(im, cv2.getPerspectiveTransform(np.float32(q), UP), (W, H), flags=cv2.INTER_CUBIC)


def overlay(v, left, nxt):
    """Up-next card: thumbnail of the next clip and a ring counting down `left` seconds."""
    im = Image.fromarray(cv2.cvtColor(v, cv2.COLOR_BGR2RGB)).convert("RGBA"); S = 3
    lay = Image.new("RGBA", (W * S, H * S)); d = ImageDraw.Draw(lay)
    cx, cy, r = W * S // 2, int(H * 0.42) * S, 62 * S
    d.ellipse((cx - r - 8 * S, cy - r - 8 * S, cx + r + 8 * S, cy + r + 8 * S), fill=(0, 0, 0, 150))
    d.arc((cx - r, cy - r, cx + r, cy + r), 0, 360, fill=(255, 255, 255, 70), width=8 * S)
    d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * left / COUNT, fill=(255, 255, 255, 255), width=8 * S)
    d.text((cx, cy), str(max(1, math.ceil(left))), font=ImageFont.truetype(FB, 64 * S), fill="white", anchor="mm")
    th = Image.fromarray(cv2.cvtColor(nxt, cv2.COLOR_BGR2RGB)).resize((90 * S, 155 * S)); tx, ty = cx - 45 * S, cy + r + 30 * S
    m = Image.new("L", th.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, *th.size), 14 * S, fill=255)
    d.rounded_rectangle((tx - 4 * S, ty - 4 * S, tx + 94 * S, ty + 159 * S), 16 * S, fill=(255, 255, 255, 230)); lay.paste(th, (tx, ty), m)
    lay = lay.resize((W, H), Image.LANCZOS); im.alpha_composite(lay)
    return cv2.cvtColor(np.asarray(im.convert("RGB")), cv2.COLOR_RGB2BGR)


def zoom(v, z):   # slow push-in so a still reads as a playing video
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); return cv2.warpAffine(v, M, (W, H), borderMode=cv2.BORDER_REFLECT)


def clip(name):
    """Frames of anim_src/<name>.mp4 sized to the video area, or None when there is no clip."""
    f = SRC / "anim_src" / f"{name}.mp4"
    if not f.exists(): return None
    cap, out = cv2.VideoCapture(str(f)), []
    while True:
        ok, fr = cap.read()
        if not ok: break
        out.append(cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA))
    return out


def at(frames, still, t, z):
    if not frames: return zoom(still, z)
    n = len(frames); i = int(t * 24) % (2 * n - 2)       # ping-pong so the loop has no jump
    return frames[i if i < n else 2 * n - 2 - i]


def main():
    base = cv2.cvtColor(np.asarray(Image.open(IMG / "f_auto.webp").convert("RGB")), cv2.COLOR_RGB2BGR)
    V = [rectify(p, q) for _, p, q in CLIPS]; M = [clip(n) for n, _, _ in CLIPS]
    to = cv2.getPerspectiveTransform(UP, np.float32(DOG_Q))
    mask = np.zeros((H, W), np.uint8); cv2.rectangle(mask, (2, 2), (W - 3, H - 3), 255, -1)
    mask = cv2.warpPerspective(cv2.GaussianBlur(mask, (5, 5), 0), to, base.shape[1::-1]).astype(np.float32)[..., None] / 255
    seg = PLAY + COUNT; out = []
    for c in range(len(V)):
        cur, nxt = V[c], V[(c + 1) % len(V)]; mv, nmv = M[c], M[(c + 1) % len(V)]
        if nmv: nxt = nmv[0]
        for f in range(int(seg * FPS)):
            t = f / FPS; v = at(mv, cur, t, 1 + 0.04 * t / seg)
            if t >= PLAY: v = overlay(v, PLAY + COUNT - t, nxt)
            out.append(v)
        for f in range(int(SWIPE * FPS)):   # next clip slides up, like the feed moving on
            k = (f + 1) / (SWIPE * FPS); k = 1 - (1 - k) ** 2; dy = int(H * k)
            v = np.vstack([at(mv, cur, seg, 1.04), nxt])[dy:dy + H]; out.append(v)
    frames = []
    for v in out:
        w = cv2.warpPerspective(v, to, base.shape[1::-1], flags=cv2.INTER_LINEAR)
        fr = (base * (1 - mask) + w * mask).astype(np.uint8)
        frames.append(Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((610, 686), Image.LANCZOS))
    frames[0].save(IMG / "f_auto_a.webp", save_all=True, append_images=frames[1:], duration=int(1000 / FPS), loop=0, quality=72, method=4)
    print("f_auto_a.webp", len(frames), "frames", (IMG / "f_auto_a.webp").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
