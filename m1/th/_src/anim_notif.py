"""Animated notification card (img/f_notif_a.webp, img/f_notif_th_a.webp): alerts pile onto the phone screen, then sweep up into the status bar.
  python3 anim_notif.py"""
import pathlib
from PIL import Image, ImageDraw, ImageFont
IMG = pathlib.Path(__file__).resolve().parent.parent / "lesson/img"
FB = "/usr/share/fonts/opentype/tlwg/Loma-Bold.otf"; FR = "/usr/share/fonts/opentype/tlwg/Loma.otf"
S = 2                                   # draw at 2x, then downscale
SHX, SHY = 0.122, 0.045                 # the phone leans: screen edges move 0.122 px right per px down, rows drop 0.045 px per px right
O = (97, 30)                            # screen top-left in the photo
SW, SH = 300, 560                       # upright screen size
APPS = {"game": ((255, 153, 0), "G"), "video": ((229, 57, 53), "▶"), "tiktok": ((20, 20, 20), "♪"), "chat": ((6, 199, 85), "L")}
MSG = {"en": [("game", "Game", "Your energy is full!"), ("video", "Video app", "Your friend posted"), ("tiktok", "TikTok", "3 new videos"),
              ("chat", "LINE", "Tilo: Goal!"), ("game", "Game", "12 new alerts"), ("video", "Video app", "New video for you"),
              ("chat", "LINE", "Mopi sent a sticker"), ("tiktok", "TikTok", "Someone liked your post")],
       "th": [("game", "เกม", "พลังงานเต็มแล้ว!"), ("video", "แอปวิดีโอ", "เพื่อนของคุณโพสต์"), ("tiktok", "TikTok", "วิดีโอใหม่ 3 คลิป"),
              ("chat", "LINE", "ทิโล: โกล!"), ("game", "เกม", "การแจ้งเตือนใหม่ 12 รายการ"), ("video", "แอปวิดีโอ", "วิดีโอใหม่สำหรับคุณ"),
              ("chat", "LINE", "โมปี้ส่งสติกเกอร์"), ("tiktok", "TikTok", "มีคนถูกใจโพสต์ของคุณ")]}
FPS, EVERY, BH, GAP, TOP = 12, 0.42, 66, 8, 34


def banner(app, name, text):
    w, h = (SW - 20) * S, BH * S; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 16 * S, fill=(250, 250, 252, 242), outline=(210, 210, 220, 255), width=S)
    col, g = APPS[app]; d.rounded_rectangle((10 * S, 13 * S, 50 * S, 53 * S), 10 * S, fill=col)
    d.text((30 * S, 33 * S), g, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20 * S), fill="white", anchor="mm")
    d.text((60 * S, 10 * S), name, font=ImageFont.truetype(FR, 15 * S), fill=(110, 110, 120))
    d.text((60 * S, 30 * S), text, font=ImageFont.truetype(FB, 19 * S), fill=(25, 25, 35))
    return im


def frames(lang):
    base = Image.open(IMG / ("f_notif_th.webp" if lang == "th" else "f_notif.webp")).convert("RGBA")
    B = [banner(*m) for m in MSG[lang]]; n = len(B); t_in = 0.6 + n * EVERY; t_hold = t_in + 1.0; t_up = t_hold + 0.6; T = t_up + 1.4
    out = []
    for f in range(int(T * FPS)):
        t = f / FPS; lay = Image.new("RGBA", (SW * S, SH * S)); d = ImageDraw.Draw(lay)
        shown = [i for i in range(n) if t >= 0.6 + i * EVERY]
        up = min(max((t - t_hold) / 0.6, 0), 1); up = up * up
        for rank, i in enumerate(reversed(shown)):          # newest on top
            k = min((t - 0.6 - i * EVERY) / 0.25, 1)          # slide-in
            y = TOP + rank * (BH + GAP) - (1 - k) * (BH + GAP)
            y -= up * (len(shown) * (BH + GAP) + TOP)          # the stack slides up into the status bar
            if y > SH - 30: continue
            k = min(k, (SH - BH - y) / 60 + 1)                # fade out at the bottom edge
            b = B[i]
            if k < 1 or up > 0 or y < 0: b = b.copy(); b.putalpha(b.getchannel("A").point(lambda a: int(a * max(0, min(k, 1 - up, 1 + y / 40)))))
            lay.alpha_composite(b, (10 * S, int(y * S)))
        if t >= t_hold:                                       # badge in the status bar
            r = 13 * S; cx, cy = 40 * S, 16 * S
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(229, 57, 53)); d.text((cx, cy), str(n + 4), font=ImageFont.truetype(FB, 15 * S), fill="white", anchor="mm")
        lay = lay.resize((SW, SH), Image.LANCZOS)
        det = 1 - SHX * SHY; (ox, oy) = O   # map photo pixel back to the upright screen layer
        warp = lay.transform(base.size, Image.AFFINE, (1 / det, -SHX / det, (-ox + SHX * oy) / det, -SHY / det, 1 / det, (SHY * ox - oy) / det), Image.BICUBIC)
        fr = base.copy(); fr.alpha_composite(warp)
        out.append(fr.convert("RGB"))
    return out


if __name__ == "__main__":
    for lang, name in (("en", "f_notif_a.webp"), ("th", "f_notif_th_a.webp")):
        F = frames(lang); F[0].save(IMG / name, save_all=True, append_images=F[1:], duration=int(1000 / FPS), loop=0, quality=70, method=4)
        print(name, len(F), "frames", (IMG / name).stat().st_size // 1024, "KB")
