"""Myanmar · Module 1 country content (stories: stories.py S["mm"]). Existing scenes only; names/places and helpline: country review needed."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Myanmar"
HELP = "[a local support service]"   # no national child helpline verified (2016 UNICEF review: none); country team to name one
IMG = {"pre": ["m0/la/pretest/img/s1.webp", "m0/kh/pretest/img/s3.webp", "m0/mm/pretest/img/s2.webp", "m0/my/pretest/img/s3.webp"],
       "lesson": ["m0/my/pretest/img/s4.webp", "m0/la/pretest/img/s2.webp", "m0/ph/pretest/img/s2.webp"],
       "post": ["m0/la/lesson/img/st1.webp", "m0/br/lesson/img/st3.webp", "m0/ph/_src/scenes/lesson_st3.png", "m0/kh/posttest/img/s4.webp"]}
ALT = {"pre": ["Story 1/4 – Tilo outside with her phone.", "Story 2/4 – Tilo scrolling in bed at night.", "Story 3/4 – Tilo staring at her phone.", "Story 4/4 – Tilo tired at her learning centre."],
       "lesson": ["Tilo at home with her phone.", "Tilo frowning at her phone.", "Tilo lying on the sofa, scrolling."],
       "post": ["Story 1/4 – Mopi at his desk with his books.", "Story 2/4 – Mopi at his desk at night, phone lit.", "Story 3/4 – Mopi resting his head on his hand at the desk.", "Story 4/4 – Mopi on the sofa with his parents."]}
OV = {"pre": [slide("📍 Myanmar", [{"icon": "📶", "msg": "Internet cut for days", **RED}]),
              slide(None, [{"icon": "📰", "msg": "News", **P}, {"icon": "▶", "msg": "Videos"}]),
              slide(None, [{"icon": "⟳", "msg": "Refresh: there’s more", **P}]),
              slide(None, [{"icon": "😴", "msg": "Too sleepy to focus", **RED}])],
       "lesson": [slide(None, [{"icon": "🏫", "msg": "School closed", **GREY}, {"icon": "🔐", "msg": "Free [VPN]"}]),
                  slide(None, [{"icon": "▶", "msg": "Watch 3 more videos to unlock HD!", **P}, {"icon": "🔔", "msg": "New episode! Don’t miss it!"}]),
                  slide(None, [{"icon": "⏳", "msg": "Afternoons gone", **GREY}])],
       "post": [slide("📍 Myanmar", [{"icon": "📚", "msg": "Evening revision", **P}]),
                slide(None, [{"icon": "▶", "msg": "Trending now!", **P}, {"icon": "💬", "msg": "300-member group"}]),
                slide(None, [{"icon": "📄", "msg": "One page in an hour", **RED}]),
                slide(None, [{"icon": "💬", "who": "Mum", "msg": "How did revision go?", **P}])]}
FACT = {"q": "How many internet blackouts did a monitoring group count in Myanmar in 2024?", "big": "130+",
        "a": "More than 130, in 82 townships.", "src": "Source: Radio Free Asia, 2025"}
LOCAL = {}
