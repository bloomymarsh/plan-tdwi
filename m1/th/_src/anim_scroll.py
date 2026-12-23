"""Animated infinite-scroll card (img/f_scroll_a.webp): a finger swipes up and the feed moves to the next short video, again and again
(skateboarder -> noodles -> parrot -> skateboarder). Screens are ElevenLabs image edits of f_scroll (anim_src/).
  python3 anim_scroll.py"""
import numpy as np, cv2
from PIL import Image, ImageDraw
from anim_auto import SRC, IMG, W, H, UP, rectify, zoom
Q = [(198, 258), (550, 247), (638, 852), (268, 885)]               # video area in f_scroll (TL, TR, BR, BL)
REELS = [("skate.png", [(412, 113), (733, 100), (815, 635), (478, 662)]), ("noodle.png", [(428, 112), (745, 100), (826, 622), (492, 657)]),
         ("parrot.png", [(432, 105), (750, 98), (828, 630), (497, 660)])]
FPS, STAY, SWIPE = 10, 1.6, 0.6


def main():
    base = cv2.cvtColor(np.asarray(Image.open(IMG / "f_scroll.webp").convert("RGB")), cv2.COLOR_RGB2BGR)
    V = [rectify(SRC / "anim_src" / f, q) for f, q in REELS]
    to = cv2.getPerspectiveTransform(UP, np.float32(Q))
    mask = np.zeros((H, W), np.uint8); cv2.rectangle(mask, (2, 2), (W - 3, H - 3), 255, -1)
    mask = cv2.warpPerspective(cv2.GaussianBlur(mask, (5, 5), 0), to, base.shape[1::-1]).astype(np.float32)[..., None] / 255
    seq = []   # (video frame, thumb (u, v) in upright screen units or None, thumb alpha)
    for c in range(len(V)):
        cur, nxt = V[c], V[(c + 1) % len(V)]
        for f in range(int(STAY * FPS)):
            t = f / FPS; k = max(0, (t - STAY + 0.4) / 0.4)          # thumb lands on the screen just before the swipe
            seq.append((zoom(cur, 1 + 0.03 * t / STAY), (250, 520) if k > 0 else None, k))
        for f in range(int(SWIPE * FPS)):
            k = (f + 1) / (SWIPE * FPS); e = 1 - (1 - k) ** 3; dy = int(H * e)
            seq.append((np.vstack([zoom(cur, 1.03), nxt])[dy:dy + H], (250, 520 - 380 * e), 1 - max(0, k - 0.6) / 0.4))
    frames = []
    for v, tp, a in seq:
        w = cv2.warpPerspective(v, to, base.shape[1::-1], flags=cv2.INTER_LINEAR)
        fr = Image.fromarray(cv2.cvtColor((base * (1 - mask) + w * mask).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")
        if tp is not None and a > 0:   # touch point and its trail, the usual way screen recordings show a swipe
            d = ImageDraw.Draw(lay := Image.new("RGBA", fr.size)); u, v0 = tp
            for j in range(8):
                vv = v0 + j * 18
                if vv > 520: break
                x, y = cv2.perspectiveTransform(np.float32([[(u, vv)]]), to)[0, 0]; r = 40 - j * 4
                d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int((150 if j == 0 else 70 - j * 8) * a)))
            x, y = cv2.perspectiveTransform(np.float32([[tp]]), to)[0, 0]
            d.ellipse((x - 47, y - 47, x + 47, y + 47), outline=(60, 0, 90, int(120 * a)), width=3); d.ellipse((x - 44, y - 44, x + 44, y + 44), outline=(255, 255, 255, int(240 * a)), width=6)
            fr.alpha_composite(lay)
        frames.append(fr.convert("RGB").resize((610, 686), Image.LANCZOS))
    frames[0].save(IMG / "f_scroll_a.webp", save_all=True, append_images=frames[1:], duration=int(1000 / FPS), loop=0, quality=72, method=4)
    print("f_scroll_a.webp", len(frames), "frames", (IMG / "f_scroll_a.webp").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
