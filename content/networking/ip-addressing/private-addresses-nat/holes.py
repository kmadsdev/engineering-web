# A NAT that picks a new port for each partner: 256 open ports on its side, random guesses from the other.
# Run: python3 holes.py
import random

ALL, OPEN = 64512, 256                                         # ports of a NAT, ports held open


def chance(guesses, ports=ALL, holes=OPEN):
    miss = 1.0
    for i in range(guesses):                                    # no guess is made twice
        miss *= (ports - holes - i) / (ports - i)
    return 1 - miss


if __name__ == "__main__":
    rng = random.Random(4)
    print("guesses   at 100/s   computed   simulated")
    for guesses in 10, 100, 174, 256, 512, 1024, 2048:
        hits = 0
        for _ in range(2000):
            holes = set(rng.sample(range(ALL), OPEN))
            hits += any(g in holes for g in rng.sample(range(ALL), guesses))
        print(f"{guesses:7,} {guesses / 100:8.1f} s {100 * chance(guesses):8.1f} % {hits / 20:9.1f} %")
    half = -(-ALL // 2)                                         # with one open port the chance is guesses / ALL
    assert abs(chance(half, holes=1) - 0.5) < 0.001
    print(f"with one open port half of the searches need {half:,} guesses = {half / 100 / 60:.1f} minutes")
