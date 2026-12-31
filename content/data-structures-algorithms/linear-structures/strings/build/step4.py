# A secret found letter by letter, because the comparison stops early. Run: python3 step4.py
DIGITS = "0123456789abcdef"


def stops_early(a, b):
    """Returns (same, letters looked at). The second one stands for the time that it took."""
    if len(a) != len(b):
        return False, 0
    for i in range(len(a)):
        if a[i] != b[i]:
            return False, i + 1
    return True, len(a)


def looks_at_all(a, b):
    if len(a) != len(b):
        return False, 0
    difference = 0
    for x, y in zip(a.encode(), b.encode()):
        difference |= x ^ y                      # stays 0 only if every pair is equal
    return difference == 0, len(a)


def attack(compare, secret):
    """Knows only yes or no, and how long the answer took."""
    known, tries = "", 0
    while len(known) < len(secret):
        times = {}
        for d in DIGITS:
            guess = (known + d).ljust(len(secret), "?")
            same, times[d] = compare(guess, secret)
            tries += 1
            if same:
                return guess, tries
        slowest = max(DIGITS, key=times.get)
        if list(times.values()).count(times[slowest]) > 1:
            return None, tries                   # all took the same time: nothing learned
        known += slowest
    return None, tries


if __name__ == "__main__":
    secret = "7f3a91c4"
    for compare in (stops_early, looks_at_all):
        found, tries = attack(compare, secret)
        print("%-13s found %-9s after %3d tries" % (compare.__name__, found, tries))
    print("blind guessing: up to %s tries" % format(16 ** len(secret), ","))
    assert attack(stops_early, secret)[0] == secret and attack(looks_at_all, secret)[0] is None
    assert looks_at_all("7f3a91c4", "7f3a91c4")[0] and not looks_at_all("7f3a", "7f3a91c4")[0]
