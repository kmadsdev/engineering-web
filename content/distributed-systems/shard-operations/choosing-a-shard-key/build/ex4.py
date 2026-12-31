# Exercise 4: the number in the link comes from a stranger. Run: python3 ex4.py
import re
from step5 import make_id, shard_of_id


def read_number(text):
    """The shard for a number from outside, or None. Only plain digits, and no more than 64 bits with a sign hold."""
    if not isinstance(text, str) or not re.fullmatch(r"[1-9][0-9]{0,18}", text) or int(text) >= 2 ** 63:
        return None
    return shard_of_id(int(text))


for text in (str(make_id(1, 5000)), "0", "-5", "5120572\n", "\u00b2", "5120572 OR 1=1", "", "9" * 19, "9" * 5000, None, "5120573"):
    shown = repr(text) if text is None or len(text) < 25 else f"{len(text)} digits"
    print(f"{shown:24}{read_number(text)}")
