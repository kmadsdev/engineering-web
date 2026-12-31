# Exercise 2: cut at a byte limit without breaking what a reader sees as one character. Run: python3 ex2.py
import unicodedata
from cut import cut

JOINER = "\u200d"


def border(text, i):
    """May the text be cut before text[i]? Knows accents and joiners, not all rules of Unicode."""
    if i <= 0 or i >= len(text):
        return True
    return not (unicodedata.combining(text[i]) or text[i] == JOINER or text[i - 1] == JOINER)


def cut_seen(text, limit):
    part = cut(text.encode(), limit).decode()
    i = len(part)
    while not border(text, i):
        i -= 1
    return text[:i]


family = "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466"
for name, text, limit in (("two-piece name", "Zoe\u0308 & Finn", 4), ("family", "Zo\u00eb " + family, 20), ("plain", "Mia & Tom", 5)):
    simple = cut(text.encode(), limit).decode()
    seen = cut_seen(text, limit)
    print("%-15s limit %2d: cut() keeps %2d code points, cut_seen() %d" % (name, limit, len(simple), len(seen)))
    assert text.startswith(seen) and len(seen.encode()) <= limit
assert cut_seen("Zoe\u0308", 5) == "Zoe\u0308" and cut_seen(family, 24) == "" and cut_seen("", 3) == ""
