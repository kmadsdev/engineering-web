"""One Python's answers. Started by zero.py"""
from decimal import Decimal

nan, other = float("nan"), float("nan")
yes = {True: "yes", False: "no"}
for name, a, b in [("0.0 and -0.0", 0.0, -0.0), ("NaN and itself", nan, nan), ("two NaN", nan, other),
                   ("1 and 1.0", 1, 1.0), ("1 and true", 1, True), ("2.0 and 2.00", Decimal("2.0"), Decimal("2.00"))]:
    print(f"{name}|{yes[a == b]}, {len({a: 'x', b: 'y'})}")
print(f"hash of NaN is 0|{yes[hash(nan) == 0 and hash(other) == 0]}")
