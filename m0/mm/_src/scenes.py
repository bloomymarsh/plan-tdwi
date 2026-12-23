"""Myanmar scenes (m0/mm): local edits of studio renders (fit to 16:9, night grade, crop). Other scenes reuse existing course images."""
import sys, glob; sys.path.insert(0, "/home/claude/PLAN-TDWI/m0/_country")
from scenes_kit import load, fit, night
from PIL import Image
A = lambda n: glob.glob("/home/claude/world/Character Illustrations/**/" + n, recursive=True)[0]
fit(load(A("Tilo Reading.png"), 24), x=200).save("scenes/pre_s1.png")
fit(load(A("Tilo Stressed.png"), 24), x=250).save("scenes/pre_s2.png")
fit(load(A("Mopi Hopescrolling.png"), 24), x=250).save("scenes/lesson_st2.png")
night(fit(load(A("Mopi Questioning.png"), 24), x=150), .5).save("scenes/lesson_st3.png")
fit(load(A("Mopi Thinking.png"), 24), x=250).save("scenes/lesson_st4.png")
fit(load(A("Football pitch.png"), 30)).save("scenes/post_s1.png")

