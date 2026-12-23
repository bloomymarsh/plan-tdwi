"""Timor-Leste scenes (m0/tl): local edits of studio renders (fit to 16:9). Other scenes reuse existing course images."""
import sys, glob; sys.path.insert(0, "/home/claude/PLAN-TDWI/m0/_country")
from scenes_kit import load, fit
A = lambda n: glob.glob("/home/claude/world/Character Illustrations/**/" + n, recursive=True)[0]
fit(load(A("Tilo Kitchen.png"), 24), x=250).save("scenes/pre_s1.png")
fit(load(A("Football pitch.png"), 30)).save("scenes/lesson_st2.png")
fit(load(A("Mopi With Parents And Phone.png"), 30), fy=.4).save("scenes/lesson_st4.png")
fit(load(A("Mopi Scrolling.png"), 24), x=250).save("scenes/post_s2.png")
fit(load(A("Mopi Skeptical.png"), 24), x=250).save("scenes/post_s3.png")
