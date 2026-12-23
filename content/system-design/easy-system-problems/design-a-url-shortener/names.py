# How many names there are, and when two random ones meet. Run: python3 names.py
import math, random, sys

N = 62 ** 7
DAY, YEARS = 10_000_000, 10
LINKS = DAY * 3652.5

def chance(n, names=N):                      # at least one pair among n random names
    return -math.expm1(-n * n / (2 * names))

def first(names=N):                          # mean number of names until the first pair
    return math.sqrt(math.pi * names / 2)

def draw_until_pair(names, rng):
    seen = set()
    while (name := rng.randrange(names)) not in seen:
        seen.add(name)
    return len(seen) + 1

def base62(n):
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    return (base62(n // 62) if n >= 62 else "") + digits[n % 62]

if __name__ == "__main__" and sys.argv[1:] == ["base62"]:
    print("18,260,734,648 is base62", base62(18_260_734_648))
elif __name__ == "__main__":
    print("length           names  used after 10 years  tries per name at the end  first pair after")
    for length in (6, 7, 8):
        names = 62 ** length
        used = LINKS / names
        print(f"{length:6} {names:15,.0f} {used:19.2%} {1 / (1 - used):26.3f} {first(names):11,.0f} names = {first(names) / DAY * 24:5.1f} h")
    pairs = LINKS ** 2 / (2 * N)
    print(f"7 characters, nobody checks for 10 years: about {pairs / 1e6:.0f} M pairs share a name")
    for n in (100_000, 1_000_000, 2_350_000, 5_000_000):
        print(f"chance of a pair among {n:9,} random names of 7: {chance(n):6.2%}")
    rng = random.Random(7)
    small = [draw_until_pair(62 ** 4, rng) for _ in range(1000)]
    print(f"4 characters, 1,000 trials: first pair after {sum(small) / 1000:,.0f} names on average, formula {first(62 ** 4):,.0f}")
    big = [draw_until_pair(N, rng) for _ in range(5)]
    print("7 characters, 5 trials:", ", ".join(f"{b:,}" for b in sorted(big)), f"formula {first():,.0f}")
    assert N == 3_521_614_606_208 and round(chance(1_000_000), 3) == 0.132 and round(LINKS * 500 / 1e12, 2) == 18.26
