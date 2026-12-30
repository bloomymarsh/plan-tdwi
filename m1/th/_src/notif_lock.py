"""Notification phone (img/f_notif.webp, img/f_notif_th.webp): a lock screen with alert banners, drawn onto the screen of the
original phone photo (_src/anim_src/f_notif_orig.webp, which showed a chat). Also writes the bare lock screen that
anim_notif.py uses as its base (_src/anim_src/f_notif_lock.webp). Run before anim_notif.py.
  python3 notif_lock.py"""
import pathlib
from PIL import Image, ImageDraw, ImageFont
SRC = pathlib.Path(__file__).resolve().parent
IMG = SRC.parent / "lesson/img"
FB = "/usr/share/fonts/opentype/tlwg/Loma-Bold.otf"; FR = "/usr/share/fonts/opentype/tlwg/Loma.otf"
S = 2                                   # draw at 2x, then downscale
QUAD = [(93, 12), (402, 3), (483, 633), (157, 652)]   # screen corners in the photo: TL, TR, BR, BL (measured on a grid)
SW, SH = 312, 640                       # upright screen size
APPS = {"game": ((255, 153, 0), "G"), "video": ((229, 57, 53), "▶"), "tiktok": ((20, 20, 20), "♪"), "chat": ((6, 199, 85), "💬")}
MSG = {"en": [("chat", "Chat", "Tilo: Goal! ⚽"), ("game", "Game", "Your energy is full!"), ("video", "Video app", "Your friend posted"), ("tiktok", "TikTok", "3 new videos")],
       "th": [("chat", "LINE", "ทิโล: โกล!"), ("game", "เกม", "พลังงานเต็มแล้ว!"), ("video", "แอปวิดีโอ", "เพื่อนของคุณโพสต์"), ("tiktok", "TikTok", "วิดีโอใหม่ 3 คลิป")]}
NOW = {"en": "now", "th": "ตอนนี้"}


def font(p, n): return ImageFont.truetype(p, n * S)


def lock(msgs, now):
    w, h = SW * S, SH * S; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):                   # wallpaper: deep blue to purple
        t = y / h; d.line([(0, y), (w, y)], fill=(int(40 + 70 * t), int(46 + 10 * t), int(120 + 40 * t), 255))
    d.rounded_rectangle((SW * S // 2 - 52 * S, 10 * S, SW * S // 2 + 52 * S, 40 * S), 15 * S, fill=(0, 0, 0))   # camera island
    d.text((w // 2, 112 * S), "7:42", font=font(FB, 84), fill="white", anchor="mm")
    y = 190
    for app, name, text in msgs:
        col, g = APPS[app]; x0, x1 = 14 * S, w - 14 * S
        d.rounded_rectangle((x0, y * S, x1, (y + 70) * S), 18 * S, fill=(246, 246, 250, 255))
        d.rounded_rectangle((x0 + 10 * S, (y + 14) * S, x0 + 52 * S, (y + 56) * S), 10 * S, fill=col)
        gf = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20 * S) if g != "💬" else font(FB, 22)
        d.text((x0 + 31 * S, (y + 35) * S), "…" if g == "💬" else g, font=gf, fill="white", anchor="mm")
        d.text((x0 + 62 * S, (y + 11) * S), name, font=font(FR, 15), fill=(110, 110, 120))
        d.text((x1 - 12 * S, (y + 11) * S), now, font=font(FR, 14), fill=(130, 130, 140), anchor="ra")
        d.text((x0 + 62 * S, (y + 33) * S), text.replace(" ⚽", ""), font=font(FB, 19), fill=(25, 25, 35))
        y += 80
    mask = Image.new("L", (w, h)); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 40 * S, fill=255)
    im.putalpha(Image.composite(im.getchannel("A"), mask, mask))
    return im.resize((SW, SH), Image.LANCZOS)


def coeffs(src, dst):
    """Perspective coefficients that map each photo pixel (dst) back to the upright layer (src)."""
    import numpy as np
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; b += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(b, float)).tolist()


def onto(base, lay):
    c = coeffs([(0, 0), (SW, 0), (SW, SH), (0, SH)], QUAD)
    warp = lay.transform(base.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    out = base.copy(); out.alpha_composite(warp); return out


if __name__ == "__main__":
    base = Image.open(SRC / "anim_src/f_notif_orig.webp").convert("RGBA")
    onto(base, lock([], "")).convert("RGB").save(SRC / "anim_src/f_notif_lock.webp", quality=88)
    for lang, name in (("en", "f_notif.webp"), ("th", "f_notif_th.webp")):
        onto(base, lock(MSG[lang], NOW[lang])).convert("RGB").save(IMG / name, quality=86); print(name)
