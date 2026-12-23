"""Local scene edits for the country demos: studio renders and existing course scenes only (no generated or redrawn characters).
fit(): fill 1440x810 from a studio render; a portrait or square render keeps its full height on the left and the right side is
extended with a blurred, mirrored strip of its own edge (the overlay cards sit there). night(): evening grade."""
import cv2, numpy as np
from PIL import Image, ImageEnhance, ImageChops, ImageDraw, ImageFilter
W, H = 1440, 810
ART = "/home/claude/world/Character Illustrations/"


def load(p, inset=0):
    im = Image.open(p if p.startswith("/") else ART + p).convert("RGB")
    return im.crop((inset, inset, im.width - inset, im.height - inset)) if inset else im


_SES = None


def clean(im):
    """The render without its characters: rembg mask, OpenCV inpaint at low resolution (used only as a blurred backdrop)."""
    global _SES
    from rembg import remove, new_session
    _SES = _SES or new_session("isnet-general-use")
    small = im.resize((im.width // 3, im.height // 3), Image.LANCZOS)
    a = np.asarray(remove(small, session=_SES, only_mask=True))
    m = cv2.dilate((a > 60).astype(np.uint8) * 255, np.ones((25, 25), np.uint8))
    out = cv2.inpaint(np.asarray(small)[:, :, ::-1].copy(), m, 25, cv2.INPAINT_TELEA)[:, :, ::-1]
    return Image.fromarray(out).resize(im.size, Image.LANCZOS)


def fit(im, fy=.5, x=0):
    """Wide image: cover-crop. Narrow image: full height at left offset x, extended to the right."""
    if im.width / im.height >= W / H - .02:
        s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        ox = (im.width - W) // 2; oy = int((im.height - H) * fy); return im.crop((ox, oy, ox + W, oy + H))
    s = H / im.height; sc = np.asarray(im.resize((round(im.width * s), H), Image.LANCZOS))
    c = max(W / im.width, H / im.height); bg = np.asarray(clean(im).resize((round(im.width * c), round(im.height * c)), Image.LANCZOS))
    oy = (bg.shape[0] - H) // 2; bg = bg[oy:oy + H, :W]
    bg = cv2.GaussianBlur(cv2.resize(bg, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 9)
    bg = (cv2.resize(bg, (W, H), interpolation=cv2.INTER_LINEAR) * .92).astype(np.uint8)
    w = sc.shape[1]; m = np.zeros(W, np.float32); m[x:x + w] = 1; f = 110
    m[x + w - f:x + w] = np.linspace(1, 0, f)
    if x: m[x:x + f] = np.linspace(0, 1, f)
    fg = np.zeros_like(bg); fg[:, x:x + w] = sc
    return Image.fromarray((fg * m[None, :, None] + bg * (1 - m[None, :, None])).astype(np.uint8))


def night(img, strength=.55):
    dark = ImageEnhance.Brightness(img.convert("RGB")).enhance(1 - strength)
    dark = ImageChops.multiply(dark, Image.new("RGB", img.size, (170, 180, 255)))
    return Image.blend(dark, Image.new("RGB", img.size, (40, 50, 110)), .15)
