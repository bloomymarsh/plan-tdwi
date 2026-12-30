"""Indonesia · Module 1 country content (stories: stories.py S["id"]). Existing scenes only; names/places and helpline: country review needed."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Indonesia"
HELP = "[TePSA 1500771]"
IMG = {"pre": ["m1/th/pretest/img/s2.webp", "m1/th/pretest/img/s4.webp", "m1/th/pretest/img/s3.webp", "m0/vn/pretest/img/s1.webp"],
       "lesson": ["m0/my/pretest/img/s4.webp", "m0/la/pretest/img/s2.webp", "m0/ph/pretest/img/s2.webp"],
       "post": ["m0/br/lesson/img/st1.webp", "m0/mm/posttest/img/s1.webp", "m0/mm/lesson/img/st2.webp", "m0/br/posttest/img/s3.webp"]}
ALT = {"pre": ["Story 1/4 – A phone showing a “get ready with me” style video.", "Story 2/4 – Tilo scrolling in bed.", "Story 3/4 – Tilo looking at her reflection, unhappy.", "Story 4/4 – Tilo talking with a friend at school."],
       "lesson": ["Tilo at home with the family phone.", "Tilo frowning at the phone.", "Tilo lying on the sofa, scrolling."],
       "post": ["Story 1/4 – Mopi playing football.", "Story 2/4 – Mopi on the pitch with his phone.", "Story 3/4 – Mopi smiling at his phone.", "Story 4/4 – Mopi looking up, worried."]}
OV = {"pre": [slide("📍 Makassar, Indonesia", [{"icon": "▶", "msg": "Day in my life", **P}, {"icon": "✨", "msg": "Get ready with me"}]),
              slide(None, [{"icon": "✨", "msg": "More for you", **P}, {"icon": "✨", "msg": "More for you"}]),
              slide(None, [{"icon": "😞", "msg": "Heavy and worthless", **RED}]),
              slide(None, [{"icon": "💬", "who": "Friend", "msg": "Talk to the school counsellor?", **P}])],
       "lesson": [slide(None, [{"icon": "📱", "msg": "Older brother’s account", **P}]),
                  slide(None, [{"icon": "😬", "msg": "Adult jokes"}, {"icon": "🛒", "msg": "Gaming-shop ads"}]),
                  slide(None, [{"icon": "⚠", "msg": "No teen settings", **RED}])],
       "post": [slide("📍 Jakarta, Indonesia", [{"icon": "⚽", "msg": "Football trial in two weeks", **P}]),
                slide(None, [{"icon": "🪑", "msg": "Early, on the bench", **GREY}, {"icon": "♪", "msg": "[TikTok]"}]),
                slide(None, [{"icon": "♪", "msg": "One video leads to the next", **P}]),
                slide(None, [{"icon": "📣", "who": "Coach", "msg": "Mopi! Are you joining us?", **RED}])]}
FACT = {"q": "In 2025, what share of Indonesia’s Gen Alpha (born 2013 or later) used the internet?", "big": "79.73%",
        "a": "About 8 in 10 of them were online.", "src": "Source: Bloomberg Technoz, 2025"}
LOCAL = {}
