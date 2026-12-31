# Reads what stands behind the name of a program, and refuses everything else. Used by the steps 2 to 4.
import re
import sys
from step1 import TOTAL


def numbers(words):
    """'40' or '40-49' becomes a set of packet numbers."""
    lost = set()
    for word in words:
        m = re.fullmatch(r"([0-9]{1,3})(?:-([0-9]{1,3}))?", word)     # one to three digits, and perhaps "-" and the same again
        a, b = (int(m[1]), int(m[2] or m[1])) if m else (0, 0)
        if not 1 <= a <= b <= TOTAL:
            sys.exit(f"{word!r} is not a packet from 1 to {TOTAL}, and not a range such as 40-49")
        lost.update(range(a, b + 1))
    return lost


def percent(words):
    try:
        value = float(words[0]) if words else 0.1
        assert 0.001 <= value <= 10
        return value
    except (ValueError, AssertionError):
        sys.exit("a loss rate from 0.001 to 10 percent, please")
