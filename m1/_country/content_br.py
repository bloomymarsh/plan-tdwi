"""Brunei · Module 1 country content (stories: stories.py S["br"]). Pictures are existing M0/M1 scenes only (no new renders).
Local words are [bracketed] in the source table only. Names and places are fictional or ID choices: country review needed."""
COUNTRY = "Brunei"
HELP = "[Talian ANAK 121]"   # Child Helpline International member list (Jabatan Pembangunan Masyarakat); country team to confirm

IMG = {
    "pre": ["m0/kh/pretest/img/s1.webp",        # Tilo at her laptop in her room (revision search)
            "m0/mm/pretest/img/s2.webp",        # Tilo staring at her phone (clip starts by itself)
            "m0/br/pretest/img/s1.webp"],       # Tilo on her bed, still watching
    "lesson": ["m0/br/pretest/img/s3.webp",     # Tilo in bed, lights out
               "m0/kh/pretest/img/s3.webp",     # Tilo in bed at night with the phone lit
               "m0/id/pretest/img/s4.webp"],    # Tilo in the kitchen in the morning, phone in hand
    "post": ["m0/mm/posttest/img/s1.webp",      # Mopi on a football pitch
             "m0/th/posttest/img/s2.webp",      # Mopi on his bed with his phone
             "m0/vn/posttest/img/s3.webp",      # Mopi in the dark, phone lit
             "m0/la/posttest/img/s3.webp"],     # Mopi slumped at a desk
}
ALT = {
    "pre": ["Story 1/3 – Tilo at her laptop in her bedroom.", "Story 2/3 – Tilo staring at her phone as a new clip plays.", "Story 3/3 – Tilo on her bed, still watching."],
    "lesson": ["Tilo asleep in bed, phone charging beside her.", "Tilo in the dark, her phone lighting up with alerts.", "Tilo in the kitchen in the morning, tired."],
    "post": ["Story 1/4 – Mopi on a football pitch with his phone.", "Story 2/4 – Mopi on his bed watching his phone.", "Story 3/4 – Mopi still watching in the dark.",
             "Story 4/4 – Mopi slumped at his desk, sleepy."],
}
P = {"big": 1, "bg": "#F0E5F4", "fg": "var(--P)"}
RED = {"bg": "#FFEBEE", "fg": "#C62828"}
OV = {
    "pre": [
        {"pin": (330, 120, "📍 Tutong, Brunei"), "cards": [(1340, 80, 520, .4, [{"icon": "🔎", "who": "[YouTube]", "msg": "Chemistry revision", **P}])]},
        {"cards": [(60, 60, 560, .3, [{"icon": "▶", "msg": "Up next in 5…", **P}, {"icon": "🍳", "msg": "Funny cooking clip"}])]},
        {"cards": [(80, 80, 560, .3, [{"icon": "⏳", "msg": "Forty minutes later", "big": 1, "bg": "#F4F4F4"}, {"icon": "📓", "msg": "Chemistry notes untouched", **RED}])]},
    ],
    "lesson": [
        {"cards": [(80, 80, 520, .3, [{"icon": "🛏", "msg": "10 pm", "big": 1, "bg": "#F4F4F4"}, {"icon": "🔌", "msg": "Phone charging"}])]},
        {"cards": [(1340, 60, 520, .3, [{"icon": "💬", "who": "Class chat", "msg": "11 pm", **P}, {"icon": "🎮", "msg": "Your daily reward is waiting!"}, {"icon": "▶", "msg": "New for you"}])]},
        {"cards": [(80, 80, 520, .3, [{"icon": "⏳", "msg": "1 am", "big": 1, "bg": "#F4F4F4"}, {"icon": "😴", "msg": "Breakfast, eyes half closed", **RED}])]},
    ],
    "post": [
        {"pin": (1480, 90, "📍 Kuala Belait, Brunei"), "cards": [(1460, 190, 440, .4, [{"icon": "⚽", "msg": "Football on Saturdays", **P}])]},
        {"cards": [(1340, 80, 520, .3, [{"icon": "🏆", "msg": "Match highlights", **P}])]},
        {"cards": [(60, 60, 520, .3, [{"icon": "▶", "msg": "Short videos", "big": 1, "bg": "#F4F4F4"}, {"icon": "🕛", "msg": "Past midnight", **RED}])]},
        {"cards": [(1340, 80, 520, .3, [{"icon": "📐", "msg": "Monday maths", "big": 1, "bg": "#F4F4F4"}, {"icon": "😴", "msg": "Nodding off", **RED}])]},
    ],
}
# Fun Facts card 2: country data from MC 1.2 Brunei, supporting data (Naing et al., 2024)
FACT = {"q": "In a survey of Bruneian public-school teens, how much screen time did they average on a weekday?",
        "big": "~9 hours", "a": "About 9 hours on a weekday and 12 on a weekend day. 52% slept poorly.",
        "src": "Source: Naing et al., 2024"}

LOCAL = {"ms": {}}   # filled by tr_story_ms.py (story, questions, feedback, overlays, alt text, card 2)
