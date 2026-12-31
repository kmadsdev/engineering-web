"""What random % n does to the odds, counted for every possible value. Run: python3 bias.py"""
import json
import sys
from collections import Counter

def shares(values, n):
    """How often each result of value % n comes up, if every value below `values` is equally likely."""
    more, often = values % n, values // n
    return more, often

counted = Counter(byte % 100 for byte in range(256))
assert [counted[r] for r in (0, 55, 56, 99)] == [3, 3, 2, 2]
if sys.argv[1:] == ["json"]:
    print(json.dumps([counted[r] for r in range(100)]))
else:
    print("random values   % n            the first results come up   the others      odds")
    for values, n in ((256, 100), (256, 62), (32768, 52), (2 ** 32, 52), (2 ** 32, 3_000_000_000)):
        more, often = shares(values, n)
        assert more * (often + 1) + (n - more) * often == values
        print(f"{values:<13,}   {n:<13,}  0 to {more - 1:<13,} {often + 1:>7,}x   {often:>9,}x   {(often + 1) / often if often else 0:.7f}")
    print("a byte below 100: throw away 200 to 255, keep", f"{200 / 256:.1%}", "of the bytes, 1.28 bytes per result")
    x, low, top = 1, [], []
    for _ in range(16):                                         # x -> 5x + 3 on 16 places
        x = (5 * x + 3) % 16
        low.append(x % 2)
        top.append(x)
    assert sorted(top) == list(range(16))
    print("x -> (5x + 3) % 16:", *top)
    print("their last bits:   ", *(f"{b:>{len(str(t))}}" for b, t in zip(low, top)))
