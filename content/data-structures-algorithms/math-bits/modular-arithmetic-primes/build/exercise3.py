"""Typing errors in 026204630X and 9780262046305: how many does each check digit find?"""
from step5 import iban, isbn10, isbn13

def errors(text, alphabet="0123456789"):
    """Every wrong digit, and every swap of two neighbors that changes something."""
    s = text.replace(" ", "")
    wrong = [s[:i] + d + s[i + 1:] for i, c in enumerate(s) if c.isascii() and c.isdigit() for d in alphabet if d != c]
    swaps = [s[:i] + s[i + 1] + s[i] + s[i + 2:] for i in range(len(s) - 1) if s[i] != s[i + 1]]
    return wrong, swaps

for check, text in ((isbn10, "026204630X"), (isbn13, "9780262046305"), (iban, "DE89370400440532013000")):
    wrong, swaps = errors(text)
    missed = [t for t in wrong + swaps if check(t)]
    print(f"{check.__name__}: {len(wrong)} wrong digits, {len(swaps)} swaps, missed {missed or 'nothing'}")
pairs = [(a, b) for a in range(10) for b in range(10) if a != b]
print("ISBN-13 misses", sum((a + 3 * b - b - 3 * a) % 10 == 0 for a, b in pairs), "of", len(pairs), "swaps of two different digits")
