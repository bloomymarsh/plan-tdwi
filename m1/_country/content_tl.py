"""Timor-Leste · Module 1 country content (stories: stories.py S["tl"]). Existing scenes only; names/places and helpline: country review needed."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Timor-Leste"
HELP = "[a local helpline]"   # no child helpline verified for Timor-Leste; country team to name one
IMG = {"pre": ["m0/la/pretest/img/s1.webp", "m0/mm/pretest/img/s2.webp", "m0/la/pretest/img/s2.webp", "m0/id/pretest/img/s4.webp"],
       "lesson": ["m0/tl/pretest/img/s1.webp", "m0/kh/pretest/img/s3.webp", "m0/vn/pretest/img/s4.webp"],
       "post": ["m0/id/lesson/img/st2.webp", "m0/tl/posttest/img/s2.webp", "m0/tl/posttest/img/s3.webp", "m0/br/posttest/img/s3.webp"]}
ALT = {"pre": ["Story 1/4 – Tilo outside with her phone.", "Story 2/4 – Tilo staring at her phone.", "Story 3/4 – Tilo frowning at her phone.", "Story 4/4 – Tilo in the kitchen with her grandmother."],
       "lesson": ["Tilo at home with her phone.", "Tilo in bed at night with her phone.", "Tilo looking at her phone, annoyed."],
       "post": ["Story 1/4 – Mopi on the porch with the shared phone.", "Story 2/4 – Mopi lying down, watching.", "Story 3/4 – Mopi still watching.", "Story 4/4 – Mopi looking up, worried."]}
OV = {"pre": [slide("📍 Dili, Timor-Leste", [{"icon": "⚽", "msg": "Football skills", **P}]),
              slide(None, [{"icon": "😱", "msg": "Shocking pranks", **RED}]),
              slide(None, [{"icon": "😱", "msg": "More for you", **P}, {"icon": "😱", "msg": "More for you"}]),
              slide(None, [{"icon": "💬", "who": "Tilo", "msg": "Just football", **P}])],
       "lesson": [slide("📍 Baucau, Timor-Leste", [{"icon": "📶", "msg": "Small data bundle", **P}]),
                  slide(None, [{"icon": "▶", "msg": "Up next in 5…", **P}]),
                  slide(None, [{"icon": "📶", "msg": "Data gone", **RED}, {"icon": "📚", "msg": "School materials not downloaded"}])],
       "post": [slide("📍 Ermera, Timor-Leste", [{"icon": "📱", "msg": "Shared with his sister", **P}]),
                slide(None, [{"icon": "🚲", "msg": "Fixing bikes", **P}, {"icon": "▶", "msg": "Up next in 5…"}]),
                slide(None, [{"icon": "⏳", "msg": "Sister waiting", **GREY}, {"icon": "🧹", "msg": "Chores not done"}]),
                slide(None, [{"icon": "💬", "who": "Sister", "msg": "You said one video!", **RED}])]}
FACT = {"q": "What share of Timorese internet users spent more than two hours a day online?", "big": "47%",
        "a": "47%. Only 17% knew how to report abuse on social media.", "src": "Source: The Asia Foundation, 2025"}
LOCAL = {}
