"""Malaysia · Module 1 country content (stories: stories.py S["my"]). Existing scenes only. Names/places: country review needed."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Malaysia"
HELP = "[Talian Kasih 15999]"   # Child Helpline International list; country team to confirm
IMG = {
    "pre": ["m1/th/lesson/img/con1.webp", "m0/mm/pretest/img/s2.webp", "m0/ph/pretest/img/s2.webp", "m0/id/pretest/img/s4.webp"],
    "lesson": ["m0/my/pretest/img/s3.webp", "m0/br/pretest/img/s2.webp", "m0/vn/posttest/img/s4.webp"],
    "post": ["m0/sg/ms/lesson/img/st2.webp", "m0/mm/lesson/img/st2.webp", "m0/sg/ms/lesson/img/st3.webp", "m0/ph/posttest/img/s2.webp"],
}
ALT = {
    "pre": ["Story 1/4 – Tilo at home with her phone.", "Story 2/4 – Tilo watching a video on her phone.", "Story 3/4 – Tilo lying on the sofa, scrolling.",
            "Story 4/4 – Tilo’s mother in the kitchen, puzzled."],
    "lesson": ["Tilo in class, phone hidden under the desk.", "Tilo staring at her phone as the next video plays.", "A teacher with Tilo and a classmate."],
    "post": ["Story 1/4 – Mopi in the kitchen with his phone at breakfast.", "Story 2/4 – Mopi smiling at his phone.", "Story 3/4 – Mopi looking up, late.",
             "Story 4/4 – Mopi at his desk, frustrated."],
}
OV = {
    "pre": [slide("📍 Johor, Malaysia", [{"icon": "🛡", "msg": "Supervised account", **P}, {"icon": "👩", "msg": "Set up by Mum"}]),
            slide(None, [{"icon": "🍳", "msg": "Cooking"}, {"icon": "🐱", "msg": "Cats"}, {"icon": "📚", "msg": "Study tips"}]),
            slide(None, [{"icon": "⏳", "msg": "“Ten minutes” → an hour", **GREY}, {"icon": "📓", "msg": "Homework half done", **RED}]),
            slide(None, [{"icon": "💬", "who": "Mum", "msg": "But everything you watch is safe", **P}])],
    "lesson": [slide(None, [{"icon": "🔔", "msg": "Your friend posted a new video!", **P}]),
               slide(None, [{"icon": "▶", "msg": "Up next in 5…", **P}]),
               slide(None, [{"icon": "💬", "msg": "“Addict”", **RED}])],
    "post": [slide("📍 Penang, Malaysia", [{"icon": "▶", "who": "[YouTube Shorts]", "msg": "Before school", **P}]),
             slide(None, [{"icon": "⏱", "msg": "Under a minute each"}, {"icon": "👆", "msg": "Swipe: next one ready"}]),
             slide(None, [{"icon": "⏰", "msg": "Late for school again", **RED}]),
             slide(None, [{"icon": "📋", "msg": "Marked late", **RED}])],
}
FACT = {"q": "What share of Malaysian 12–17-year-olds shared their smartphone with someone else?", "big": "1 in 4",
        "a": "25%, mostly 12–13-year-olds. 94% of them used the internet.", "src": "Source: ECPAT, INTERPOL & UNICEF, 2022"}
LOCAL = {}
