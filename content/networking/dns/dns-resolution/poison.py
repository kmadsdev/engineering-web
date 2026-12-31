# How long a joker has to guess. Run: python3 poison.py
import math, random

RATE, WINDOW = 50_000, 0.2                       # forged answers a second, seconds until the true answer comes
NUMBERS, PORTS = 65_536, 64_512                  # 16 bits, and the ports 1024 to 65535
SIZE = 52 + 8 + 20 + 14 + 4 + 8 + 12             # an answer with everything around it on the cable
shots = RATE * WINDOW                            # forged answers per race

def half(p, per_second):
    """Seconds until his chance is 50 %."""
    return math.log(0.5) / math.log(1 - p) / per_second

def races(p, seed=1, games=20_000):
    dice, total = random.Random(seed), 0
    for _ in range(games):
        total += 1
        while dice.random() >= p:
            total += 1
    return total / games

if __name__ == "__main__":
    a, b = shots / NUMBERS, shots / (NUMBERS * PORTS)
    print(f"{RATE:,} answers/s of {SIZE} bytes = {RATE * SIZE * 8 / 1e6:.0f} Mbit/s, {shots:,.0f} per race")
    print(f"number only:       {a:.1%} per race, {races(a):.1f} races on average (counted), {1 / a:.1f} (formula)")
    print(f"  one race per 300 s:   50 % after {half(a, 1 / 300) / 60:.0f} minutes")
    print(f"  a new name each time: 50 % after {half(a, 5):.1f} s")
    print(f"number and port:   1 in {1 / b:,.0f} per race")
    print(f"  one race per 300 s:   50 % after {half(b, 1 / 300) / 86400 / 365:.1f} years")
    print(f"  a new name each time: 50 % after {half(b, 5) / 3600:.0f} hours, {half(b, 5) * RATE * SIZE / 1e9:.0f} GB sent")
    assert round(1 / b) == 422_786
