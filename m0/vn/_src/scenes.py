"""Viet Nam scenes (m0/vn): local edits of studio renders and existing scenes. Characters are studio cut-outs only."""
import sys, glob; sys.path.insert(0, "/home/claude/PLAN-TDWI/m0/_country")
from scenes_kit import load, fit, night, clean, W, H
from PIL import Image, ImageFilter
A = lambda n: glob.glob("/home/claude/world/Character Illustrations/**/" + n, recursive=True)[0]
# pre s1: Mopi and Tilo scrolling side by side (studio cut-out) in the school library scene, its own characters removed and softened
bg = clean(Image.open("/home/claude/PLAN-TDWI/m0/id/pretest/img/s3.webp").convert("RGB")).resize((W, H)).filter(ImageFilter.GaussianBlur(5))
cut = Image.open(A("Mopi & Tilo Scrolling.png")).convert("RGBA"); s = 700 / cut.height; cut = cut.resize((round(cut.width * s), 700), Image.LANCZOS)
bg.paste(cut, (300, H - 700 + 20), cut); bg.save("scenes/pre_s1.png")
fit(load("Module2/Medium shots & scenarios/Tilo Thinking.png", 24), x=300).save("scenes/pre_s4.png")
fit(load("Module3/Medium shots & scenarios/Mopi Focused Gaming.png", 24), x=300).save("scenes/lesson_st1.png")
fit(load(A("Mopi Texting.png"), 24), x=250).save("scenes/post_s1.png")
fit(load(A("Mopi Scrolling.png"), 24)).save("scenes/post_s2.png")
night(Image.open("/home/claude/PLAN-TDWI/m0/th/posttest/img/s2.webp").convert("RGB"), .45).save("scenes/post_s3.png")
fit(load(A("Mopi & Tilo Consult A Trusted Adult.png") if glob.glob("/home/claude/world/Character Illustrations/**/Mopi & Tilo Consult A Trusted Adult.png", recursive=True) else load(glob.glob("/home/claude/world/Character Illustrations/**/*Consult*", recursive=True)[0]), 20)).save("scenes/post_s4.png")
