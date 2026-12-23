"""Singapore scenes (m0/sg): local edits of studio renders. Everything else reuses existing course scenes (see content_sg.py)."""
import sys; sys.path.insert(0, "/home/claude/PLAN-TDWI/m0/_country")
from scenes_kit import load, fit
fit(load("Module3/Full Length Characters & Scenarios/Mopi Kitchen.png", 24), x=0).save("scenes/lesson_st2.png")
fit(load("Module2/Medium shots & scenarios/Mopi Video call.png", 24)).save("scenes/post_s1.png")
fit(load("Module2/Medium shots & scenarios/Mopi Thinking.png", 24)).save("scenes/post_s3.png")
fit(load("Foundation Module /Full Shots_Scenes/Mopi On Phone.png", 30), fy=.6).save("scenes/post_s4.png")
