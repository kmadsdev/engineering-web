# Exercise 4: how long does the catching up take, and when does it never end? Run: python3 ex4.py
def rounds(copy_seconds, writes, apply):
    """Each round carries what came during the one before. Returns the rounds and their seconds."""
    left, n, seconds = copy_seconds * writes, 0, 0.0
    while left >= 1 and n < 1000:
        t = left / apply; seconds += t; left = t * writes; n += 1
    return n, seconds

for writes in (5, 800, 1500, 1900, 2000):
    n, seconds = rounds(39.0625, writes, 2000)
    print(f"{writes:5} writes a second: " + (f"{n:3} rounds, {seconds:6.1f} s" if n < 1000 else "no end"))
assert abs(rounds(39.0625, 800, 2000)[1] - 39.0625 * 800 / (2000 - 800)) < 0.01
