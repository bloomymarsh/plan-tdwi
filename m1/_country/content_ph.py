"""Philippines · Module 1 country content (stories: stories.py S["ph"]). Existing scenes only; names/places and helpline: country review needed."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Philippines"
HELP = "[Bantay Bata 163]"
IMG = {"pre": ["m0/ph/pretest/img/s1.webp", "m0/vn/pretest/img/s1.webp", "m0/ph/pretest/img/s2.webp", "m0/vn/posttest/img/s4.webp"],
       "lesson": ["m0/br/pretest/img/s4.webp", "m0/kh/pretest/img/s3.webp", "m0/my/pretest/img/s3.webp"],
       "post": ["m0/br/lesson/img/st2.webp", "m0/vn/posttest/img/s3.webp", "m0/br/posttest/img/s4.webp", "m0/kh/posttest/img/s4.webp"]}
ALT = {"pre": ["Story 1/4 – Tilo at her laptop at home.", "Story 2/4 – Tilo and Mopi at school at break.", "Story 3/4 – Tilo on the sofa with her buzzing phone.", "Story 4/4 – A teacher with Tilo and Mopi."],
       "lesson": ["Tilo in bed, thinking of her mother.", "Tilo in bed at night with her phone.", "Tilo tired at school."],
       "post": ["Story 1/4 – Mopi on a video call with his father.", "Story 2/4 – Mopi in bed at night, phone lit.", "Story 3/4 – Mopi awake in the dark with his phone.", "Story 4/4 – Mopi at home with his family."]}
OV = {"pre": [slide("📍 Quezon City, Philippines", [{"icon": "💬", "msg": "About 30 group chats", **P}]),
              slide(None, [{"icon": "🔔", "msg": "Alerts piled up", **RED}]),
              slide(None, [{"icon": "🔔", "msg": "Buzz", **GREY}, {"icon": "🔔", "msg": "Buzz"}, {"icon": "🔔", "msg": "Buzz"}]),
              slide(None, [{"icon": "📅", "msg": "Deadline posted last night", **RED}])],
       "lesson": [slide("📍 Batangas, Philippines", [{"icon": "✈", "msg": "Mum works in [Hong Kong]", **P}]),
                  slide(None, [{"icon": "📞", "msg": "Phone on, in case [Nanay] calls", **P}, {"icon": "🔔", "msg": "Feeds and alerts"}]),
                  slide(None, [{"icon": "🕑", "msg": "2 am · still awake", **RED}])],
       "post": [slide("📍 Cebu, Philippines", [{"icon": "🚢", "msg": "Papa works on a ship", **P}]),
                slide(None, [{"icon": "🎮", "msg": "Game alerts"}, {"icon": "❤", "msg": "Likes"}, {"icon": "🔔", "msg": "You have new posts"}]),
                slide(None, [{"icon": "⏰", "msg": "Overslept · missed the first bell", **RED}]),
                slide(None, [{"icon": "💬", "who": "[Lola]", "msg": "Why are you always tired?", **P}])]}
FACT = {"q": "Which country had the highest share of students who were heavy device users both in and out of school?", "big": "Philippines",
        "a": "The Philippines (71%), then Thailand (68%).", "src": "Source: OECD, 2025"}
LOCAL = {}
