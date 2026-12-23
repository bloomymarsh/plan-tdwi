"""Lao PDR scenes (m0/la): studio cut-outs placed on existing course scenes (their own characters removed), fits and night grades."""
import sys, glob; sys.path.insert(0, "/home/claude/PLAN-TDWI/m0/_country")
from scenes_kit import load, fit, night, clean, W, H
from PIL import Image, ImageFilter, ImageDraw
from rembg import remove, new_session
A = lambda n: glob.glob("/home/claude/world/Character Illustrations/**/" + n, recursive=True)[0]
R = "/home/claude/PLAN-TDWI/m0/"
SES = new_session("isnet-general-use")


def cutout(path, inset=24):
    im = Image.open(path).convert("RGB"); im = im.crop((inset, inset, im.width - inset, im.height - inset))
    c = remove(im, session=SES); return c.crop(c.getbbox())


def place(bg, cut, cx, bottom, h):
    s = h / cut.height; c = cut.resize((round(cut.width * s), round(h)), Image.LANCZOS)
    sh = Image.new("L", bg.size, 0); ImageDraw.Draw(sh).ellipse((cx - c.width * .4, bottom - 18, cx + c.width * .4, bottom + 18), fill=110)
    bg.paste(Image.new("RGB", bg.size, (30, 30, 50)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    bg.paste(c, (int(cx - c.width / 2), int(bottom - c.height)), c); return bg


# pre s1: Tilo (studio "Tilo Texting" cut-out) on the village porch scene (its character-free right side, enlarged)
bg = Image.open(R + "id/lesson/img/st5.webp").convert("RGB").resize((W, H)).crop((680, 300, 1440, 727)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))   # right side only: no character to remove
place(bg, cutout(A("Tilo Texting.png")), 490, 805, 800).save("scenes/pre_s1.png")
fit(load(A("Tilo Not Happy.png"), 24), x=250).save("scenes/pre_s2.png")
night(fit(load(A("Tilo Pondering.png"), 24), x=200), .5).save("scenes/pre_s3.png")
fit(load(A("Mopi Typing.png"), 24), x=200).save("scenes/lesson_st1.png")
# lesson st2: ICT class, Mopi speaking (studio cut-out) in the school library scene, its own characters removed
bg = clean(Image.open(R + "id/pretest/img/s3.webp").convert("RGB")).resize((W, H)).filter(ImageFilter.GaussianBlur(4))
mo = Image.open(A("Mopi Excited Discourse.png")).convert("RGBA"); mo = mo.crop(mo.getbbox())
place(bg, mo, 470, 790, 640).save("scenes/lesson_st2.png")
night(Image.open(R + "th/lesson/img/st3.webp").convert("RGB"), .45).save("scenes/lesson_st3.png")
night(fit(load(A("Mopi Scrolling.png"), 24), x=200), .5).save("scenes/post_s2.png")
