"""Exercise 1: two sums. Run: python3 exercise1.py"""
def sentences(players): return sum(range(1, players + 1))          # the first round has all of them, the last one has one
assert sentences(8) == 36 and sentences(20) == 20 * 21 // 2
print(f"20 players: at most {sentences(20)} sentences, {sentences(20) - 20} of them for nothing. With pads: 20 strokes, 20 numbers to add")
PACE = 4_500_000                                                   # writes a second, one word, 8 threads
print(f"a version of 16 bits is back after {2**16 / PACE * 1000:.1f} ms, one of 32 bits after {2**32 / PACE / 60:.1f} minutes,")
print(f"one of 64 bits after {2**64 / PACE / 3600 / 24 / 365.25:,.0f} years")
