"""Small helpers for overlay data in content_<cc>.py (pins and cards drawn by the engine's IDC)."""
P = {"big": 1, "bg": "#F0E5F4", "fg": "var(--P)"}
RED = {"bg": "#FFEBEE", "fg": "#C62828"}
GREY = {"big": 1, "bg": "#F4F4F4"}


def slide(pin=None, *cards, left=False):
    """pin: text; cards: lists of items. Cards stack top-right (or top-left when left=True), pin top-left."""
    d = {"cards": []}
    if pin: d["pin"] = (330, 120, pin) if not left else (1480, 90, pin)
    for n, items in enumerate(cards):
        x = 80 if left else 1340
        d["cards"].append((x, 80 + n * 0, 520, .3 + .2 * n, items))
    return d
