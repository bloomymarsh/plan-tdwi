"""Lao PDR · Module 1 country content (stories: stories.py S["la"]). Existing scenes only; names/places and helpline: country review needed."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Lao PDR"
HELP = "[192]"   # child protection hotline (UNODC); country team to confirm
IMG = {"pre": ["m0/la/pretest/img/s1.webp", "m0/la/pretest/img/s2.webp", "m0/mm/pretest/img/s2.webp", "m0/la/lesson/img/st2.webp"],
       "lesson": ["m0/mm/pretest/img/s1.webp", "m0/br/pretest/img/s2.webp", "m0/kh/pretest/img/s3.webp"],
       "post": ["m0/id/lesson/img/st5.webp", "m0/id/lesson/img/st2.webp", "m0/mm/lesson/img/st2.webp", "m0/br/posttest/img/s3.webp"]}
ALT = {"pre": ["Story 1/4 – Tilo outside her house with her phone.", "Story 2/4 – Tilo frowning at her phone.", "Story 3/4 – Tilo staring at her phone.", "Story 4/4 – Tilo and Mopi at school."],
       "lesson": ["Tilo at her desk with homework.", "Tilo staring at her phone.", "Tilo in bed at night with her phone."],
       "post": ["Story 1/4 – Mopi outside with the family phone.", "Story 2/4 – Mopi on the porch with the phone.", "Story 3/4 – Mopi smiling at the phone.", "Story 4/4 – Mopi looking up, worried."]}
OV = {"pre": [slide("📍 Vientiane Province, Lao PDR", [{"icon": "🚫", "msg": "No phones at school", **P}]),
              slide(None, [{"icon": "▶", "msg": "Part 2 →", **P}]),
              slide(None, [{"icon": "💬", "msg": "Follow for the ending!", **RED}]),
              slide(None, [{"icon": "🕛", "msg": "Past midnight · no ending yet", **GREY}])],
       "lesson": [slide(None, [{"icon": "📓", "msg": "Homework", **P}, {"icon": "📱", "msg": "Phone next to her book"}]),
                  slide(None, [{"icon": "🔔", "msg": "Friend sent a funny video", **P}, {"icon": "▶", "msg": "Suggested next"}]),
                  slide(None, [{"icon": "🕛", "msg": "Midnight", **GREY}, {"icon": "📓", "msg": "Homework unfinished", **RED}])],
       "post": [slide("📍 Lao PDR", [{"icon": "📱", "msg": "One phone for the family", **P}]),
                slide(None, [{"icon": "▶", "who": "[YouTube]", "msg": "Science lesson · signed out", **P}]),
                slide(None, [{"icon": "▶", "msg": "Up next in 5…", **P}, {"icon": "⏳", "msg": "Forty minutes later"}]),
                slide(None, [{"icon": "💬", "who": "Brother", "msg": "You said ten minutes!", **RED}])]}
FACT = {"q": "Students in Vientiane Capital: how long did they use their phones after school each day?", "big": "~120 min",
        "a": "About 120 minutes, plus 20–30 minutes during class. 99.3% owned a smartphone.", "src": "Source: Oxfam in Laos, 2023"}
LOCAL = {}
