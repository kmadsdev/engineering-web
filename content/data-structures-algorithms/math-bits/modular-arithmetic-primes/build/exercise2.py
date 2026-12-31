"""A bucket from 0 to n - 1 in a language whose % keeps the sign."""

def c_remainder(x, n):
    """What C, Java, Go and JavaScript do."""
    r = abs(x) % abs(n)
    return -r if x < 0 else r

def bucket(h, n):
    r = c_remainder(h, n)
    return r + n if r < 0 else r

lowest = -2 ** 31
print("h        C, Java    bucket    Python")
for h in (-7, -6, 7, 0, lowest):
    print(f"{h:<12} {c_remainder(h, 10):3} {bucket(h, 10):9} {h % 10:9}")
assert all(bucket(h, n) == h % n for n in range(1, 50) for h in [*range(-200, 200), lowest, 2 ** 31 - 1])
