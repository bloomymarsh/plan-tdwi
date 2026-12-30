"""Viet Nam · Module 1 country content (stories: stories.py S["vn"]). Existing scenes only; names/places and helpline: country review needed."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Viet Nam"
HELP = "[111]"
IMG = {"pre": ["m0/vn/pretest/img/s4.webp", "m0/mm/pretest/img/s2.webp", "m1/th/pretest/img/s4.webp", "m0/ph/pretest/img/s2.webp"],
       "lesson": ["m0/kh/pretest/img/s3.webp", "m0/br/pretest/img/s2.webp", "m0/br/pretest/img/s3.webp"],
       "post": ["m0/la/lesson/img/st1.webp", "m0/sg/ms/posttest/img/s4.webp", "m0/vn/posttest/img/s3.webp", "m0/kh/posttest/img/s4.webp"]}
ALT = {"pre": ["Story 1/4 – Tilo with her phone, a game limit on screen.", "Story 2/4 – Tilo staring at her phone.", "Story 3/4 – Tilo lying down, scrolling.", "Story 4/4 – Tilo on the sofa, still scrolling."],
       "lesson": ["Tilo in bed at night with her phone.", "Tilo staring at her phone.", "Tilo asleep in bed in the morning."],
       "post": ["Story 1/4 – Mopi at his desk with his laptop.", "Story 2/4 – Mopi on the sofa with his phone.", "Story 3/4 – Mopi in the dark, phone lit.", "Story 4/4 – Mopi at home with his parents."]}
OV = {"pre": [slide("📍 Hà Nội, Viet Nam", [{"icon": "🎮", "msg": "Daily limit reached", **P}, {"icon": "⚠", "msg": "Playing too long can harm your health"}]),
              slide(None, [{"icon": "♪", "msg": "[TikTok]", **P}]),
              slide(None, [{"icon": "⏳", "msg": "Two more hours", **GREY}, {"icon": "🚫", "msg": "No limit · no warning", **RED}]),
              slide(None, [{"icon": "💭", "who": "Tilo", "msg": "Why does the game stop me?", **P}])],
       "lesson": [slide(None, [{"icon": "🕚", "msg": "11 pm · one video", **GREY}]),
                  slide(None, [{"icon": "♪", "msg": "Next video ready", **P}, {"icon": "🔔", "msg": "Your friend just posted!"}]),
                  slide(None, [{"icon": "🕒", "msg": "Asleep at 3 am", **GREY}, {"icon": "🏫", "msg": "Missed morning class", **RED}])],
       "post": [slide("📍 Đà Nẵng, Viet Nam", [{"icon": "📝", "msg": "Exam month", **P}]),
                slide(None, [{"icon": "♪", "msg": "Short break", **P}, {"icon": "✨", "msg": "Videos he’ll like"}]),
                slide(None, [{"icon": "📓", "msg": "Exam notes unopened", **RED}]),
                slide(None, [{"icon": "💬", "who": "Mum", "msg": "Ready for tomorrow’s test?", **P}])]}
FACT = {"q": "What limits does Viet Nam’s Decree 147/2024 set on under-18s’ gaming?", "big": "60 min",
        "a": "60 minutes per game and 180 minutes a day per publisher, with a health warning every 30 minutes.", "src": "Source: VietNamNet, 2024"}
LOCAL = {}
