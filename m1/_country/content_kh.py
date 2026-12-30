"""Cambodia · Module 1 country content (stories: stories.py S["kh"]). Existing scenes only; names/places and helpline: country review needed."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Cambodia"
HELP = "[Child Helpline Cambodia 1280]"
IMG = {"pre": ["m0/kh/pretest/img/s1.webp", "m0/kh/pretest/img/s3.webp", "m0/mm/pretest/img/s1.webp", "m0/id/pretest/img/s4.webp"],
       "lesson": ["m1/th/pretest/img/s2.webp", "m0/mm/pretest/img/s2.webp", "m1/th/pretest/img/s4.webp"],
       "post": ["m0/id/lesson/img/st2.webp", "m0/id/lesson/img/st5.webp", "m0/br/posttest/img/s1.webp", "m0/la/posttest/img/s3.webp"]}
ALT = {"pre": ["Story 1/4 – Tilo at her laptop at home.", "Story 2/4 – Tilo scrolling in bed at night.", "Story 3/4 – Tilo looking at a marked test.", "Story 4/4 – Tilo and her mother in the kitchen."],
       "lesson": ["A phone showing a dance video.", "Tilo staring at her phone.", "Tilo lying in bed, scrolling."],
       "post": ["Story 1/4 – Mopi on the porch of a village house.", "Story 2/4 – Mopi with Grandma’s phone.", "Story 3/4 – Mopi playing a game on the phone.", "Story 4/4 – Mopi slumped at his desk."]}
OV = {"pre": [slide("📍 Takeo, Cambodia", [{"icon": "⚙", "msg": "Sets up everyone’s phones", **P}]),
              slide(None, [{"icon": "♪", "msg": "Short videos", **GREY}, {"icon": "🌙", "msg": "Nobody notices how late"}]),
              slide(None, [{"icon": "📉", "msg": "Marks dropped again", **RED}]),
              slide(None, [{"icon": "💬", "who": "Mum", "msg": "That phone is the problem", **P}])],
       "lesson": [slide(None, [{"icon": "💃", "msg": "Classmate’s dance video", **P}, {"icon": "💬", "msg": "Comment 1 if you agree!"}]),
                  slide(None, [{"icon": "💬", "msg": "Thousands of comments", **GREY}, {"icon": "1️⃣", "who": "Tilo", "msg": "“1”"}]),
                  slide(None, [{"icon": "💃", "msg": "Dance videos", **P}, {"icon": "💬", "msg": "“Comment 1” posts"}, {"icon": "💃", "msg": "Dance videos"}])],
       "post": [slide("📍 Prey Veng, Cambodia", [{"icon": "👵", "msg": "Lives with Grandma", **P}]),
                slide(None, [{"icon": "▶", "who": "[YouTube]", "msg": "Maths lesson", **P}]),
                slide(None, [{"icon": "🎮", "msg": "Ad: new game · Free try", **RED}]),
                slide(None, [{"icon": "⏳", "msg": "Homework takes twice as long", **GREY}])]}
FACT = {"q": "How many Cambodian caregivers of internet-using teens knew how to change privacy settings?", "big": "20%",
        "a": "Only 20%. Just 34% knew how to report harmful content.", "src": "Source: UNICEF Innocenti & ECPAT, 2023"}
LOCAL = {}
