"""Singapore · Module 1 country content (stories: stories.py S["sg"]). Two builds: sg/ms and sg/zh. Existing scenes only."""
from ovlib import slide, P, RED, GREY
COUNTRY = "Singapore"
SIBLINGS = {"ms": ("Bahasa Melayu", "../ms/"), "zh": ("中文", "../zh/")}
HELP = "[Tinkle Friend 1800 2744 788]"   # Child Helpline International list (school-aged children); country team to confirm
IMG = {
    "pre": ["m0/ph/pretest/img/s1.webp", "m0/kh/pretest/img/s1.webp", "m0/mm/pretest/img/s2.webp", "m0/my/pretest/img/s4.webp"],
    "lesson": ["m0/la/lesson/img/st2.webp", "m0/ph/pretest/img/s2.webp", "m0/ph/_src/scenes/pre_s3.png"],
    "post": ["m0/br/lesson/img/st5.webp", "m0/la/lesson/img/st1.webp", "m0/br/lesson/img/st3.webp", "m0/ph/posttest/img/s2.webp"],
}
ALT = {
    "pre": ["Story 1/4 – Tilo at her laptop in her room.", "Story 2/4 – Tilo doing homework on a screen at home.", "Story 3/4 – Tilo staring at her phone.",
            "Story 4/4 – Tilo standing with her phone, wondering."],
    "lesson": ["Tilo and Mopi at school.", "Tilo lying on the sofa with her phone at the weekend.", "Tilo in bed at night with her phone."],
    "post": ["Story 1/4 – Mopi at his laptop, revising.", "Story 2/4 – Mopi typing at his laptop.", "Story 3/4 – Mopi at his desk at night, phone and laptop on.",
             "Story 4/4 – Mopi at his desk, frustrated."],
}
OV = {
    "pre": [slide("📍 Singapore", [{"icon": "📱", "msg": "School [iPad] + own phone", **P}]),
            slide(None, [{"icon": "🎒", "msg": "School: phone in bag"}, {"icon": "🏠", "msg": "Home: phone beside her"}]),
            slide(None, [{"icon": "⟳", "msg": "Feed refreshes", **P}, {"icon": "▶", "msg": "Video plays… then another"}]),
            slide(None, [{"icon": "📝", "msg": "Homework app untouched", **RED}])],
    "lesson": [slide(None, [{"icon": "✅", "msg": "School days: rules followed", **P}]),
               slide(None, [{"icon": "🎮", "msg": "Weekend: about 10 hours a day", **GREY}, {"icon": "▶", "msg": "Autoplay"}, {"icon": "🔔", "msg": "Alerts"}]),
               slide(None, [{"icon": "😶", "msg": "Sunday night: flat and restless", **RED}])],
    "post": [slide("📍 Tampines, Singapore", [{"icon": "📘", "msg": "[O-Level] revision", **P}]),
             slide(None, [{"icon": "▶", "msg": "Up next in 5…", **P}, {"icon": "🎮", "msg": "Gaming video"}, {"icon": "😜", "msg": "Prank"}]),
             slide(None, [{"icon": "⏳", "msg": "Plan: 1 hour · Actual: 3 hours", **GREY}, {"icon": "📓", "msg": "Notes stop at topic 1", **RED}]),
             slide(None, [{"icon": "💬", "who": "Sister", "msg": "How much have you covered?", **P}])],
}
FACT = {"q": "From January 2026, when may Singapore secondary students use smartphones in school?", "big": "Not in school hours",
        "a": "Not during school hours, including recess and co-curricular activities.", "src": "Source: Ministry of Education Singapore, 2025"}
LOCAL = {}
