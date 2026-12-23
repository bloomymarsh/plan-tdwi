"""Philippines scenes (m0/ph): local edits of studio renders (fit to 16:9, night grade, mirror). Other scenes reuse existing course images."""
import sys; sys.path.insert(0, "/home/claude/PLAN-TDWI/m0/_country")
from scenes_kit import load, fit, night
from PIL import ImageOps
fit(load("Module2/Medium shots & scenarios/Tilo Video Call.png", 24)).save("scenes/pre_s1.png")
fit(load(__import__("glob").glob("/home/claude/world/Character Illustrations/**/Tilo scrolling.png", recursive=True)[0], 24)).save("scenes/pre_s2.png")
night(fit(load("Foundation Module /Full Shots_Scenes/Scenario_1_2.png", 30) if __import__("os").path.exists("/home/claude/world/Character Illustrations/Foundation Module /Full Shots_Scenes/Scenario_1_2.png") else load(__import__("glob").glob("/home/claude/world/Character Illustrations/**/Scenario_1_2.png", recursive=True)[0], 30))).save("scenes/pre_s3.png")
fit(ImageOps.mirror(load("Module2/Medium shots & scenarios/Tilo Video Call.png", 24))).save("scenes/pre_s4.png")
fit(load(__import__("glob").glob("/home/claude/world/Character Illustrations/**/Football pitch.png", recursive=True)[0], 30)).save("scenes/lesson_st1.png")
fit(load("Module2/Medium shots & scenarios/Mopi Stuck.png", 24)).save("scenes/lesson_st3.png")
fit(load("Module3/Full Length Characters & Scenarios/Mopi Video Games.png", 24), x=330).save("scenes/post_s4.png")
