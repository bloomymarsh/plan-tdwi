"""English changes from the Thailand build to every other country (same words on screen, in the voice-over and in the dictionaries).
Thailand-only references (its stories, [LINE], [Mae]/[Pa], the Thai survey card, "no Thai data") become neutral or country lines.
Applied to the page source in order; longer strings first. Country values ({HELP}, card 2) come from content_<cc>.py."""

SUBS = [
    # lesson: references to the Thailand stories
    (" It can also help: Tilo found her drawing tutorials this way.", " It can also help you find videos you really want."),
    (", like Tilo’s glow-up videos, prank clips or upsetting news.", ", like prank clips or upsetting news."),
    (", like Mopi’s game alerts. Keep [LINE] on for the messages you need.", ". Keep your family chat on for the messages you need."),
    ("[YouTube] and [LINE] groups.", "[YouTube] and group chats."),
    ("one [LINE] message from [Mae] gets pushed down", "one message from Mum gets pushed down"),
    ("the For You feed scrolls and lands on a glow-up video.", "the For You feed scrolls and lands on a video you didn’t ask for."),
    # phone mock-ups: Thai messaging app and family names
    ("💬 [LINE] · [Mae]: voice message", "💬 Chat · Mum: voice message"),
    ("💬 [LINE] · [Mae]", "💬 Chat · Mum"),
    ('"[Mae], [Pa]"', '"Mum, Dad"'),
    ('{"t": "[LINE]", "tog"', '{"t": "Chat", "tog"'),
    # sources: no "no Thai data" outside Thailand
    (" (US data; no Thai data)", " (US data)"),
    (" (OECD average; no Thai data)", " (OECD average)"),
    (" (no Thai data)", ""),
    # report tutorial: helpline per country
    ("[localise: helpline]", "{HELP}"),
]


def apply(s, help_line):
    for a, b in SUBS:
        s = s.replace(a, b.replace("{HELP}", help_line))
    return s
