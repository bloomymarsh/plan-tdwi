"""Thai versions of the pictures that have English baked in (shown in Thai mode only, class th-only). Native review needed."""
from PIL import Image, ImageDraw, ImageFont
import pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent
FB = "/usr/share/fonts/opentype/tlwg/Loma-Bold.otf"
# (image, [(cx, cy, w, h, angle, bg, text, size)])
SPEC = {
    "lesson/img/f_bait.webp": [(272, 104, 345, 120, 6, (250, 250, 250), "🚨 ข่าวด่วน:\nผู้เชี่ยวชาญเตือนภัย\nไวรัสชนิดใหม่", 32)],
    "lesson/img/f_recs.webp": [(510, 624, 430, 54, 3, (250, 250, 250), "วันนี้ไปเล่นคอนเสิร์ตเซอร์ไพรส์มา!", 30)],
    "lesson/img/f_notif.webp": [(208, 398, 180, 50, 3, (250, 250, 250), "ทิโล: โกล!", 36), (197, 464, 100, 50, 3, (250, 250, 250), "โมปี้:", 36),
                                (198, 532, 86, 50, 3, (250, 250, 250), "ทิโล:", 36), (211, 600, 100, 50, 3, (250, 250, 250), "โมปี้:", 36)],
}


def draw(spec):
    for f, items in spec.items():
        im = Image.open(HERE / f).convert("RGB")
        for cx, cy, w, h, ang, bg, text, size in items:
            layer = Image.new("RGBA", (w, h), bg + (255,)); d = ImageDraw.Draw(layer)
            font = ImageFont.truetype(FB, size); lines = text.split("\n"); lh = size + 4
            for i, l in enumerate(lines): d.text((6, (h - lh * len(lines)) / 2 + i * lh), l.replace("🚨 ", ""), font=font, fill=(28, 28, 28))
            r = layer.rotate(ang, expand=True, resample=Image.BICUBIC)
            im.paste(r, (int(cx - r.width / 2), int(cy - r.height / 2)), r)
        out = HERE / f.replace(".webp", "_th.webp"); im.save(out, "WEBP", quality=82); print(out)


draw(SPEC)
