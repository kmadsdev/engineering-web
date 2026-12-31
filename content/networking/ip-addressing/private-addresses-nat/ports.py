# How Linux 6.18 looks for a free port, after nf_nat_l4proto_unique_tuple: 128 neighbors from a random place,
# then 64, 32, 16 and 8. Run: python3 ports.py
import random

LOW, SIZE = 1024, 64512


def search(taken, rng):
    window, tries = 128, 0
    while True:
        at = rng.randrange(65536)
        for i in range(window):
            tries += 1
            if (at + i) % SIZE not in taken:
                return tries, True
        if window < 16:
            return tries, False
        window //= 2


rng = random.Random(11)
print("taken   free ports   tries on average   gives up: simulated   formula")
for percent in 50, 90, 95, 98, 99, 99.5, 99.9:
    count = round(SIZE * percent / 100)
    taken = set(rng.sample(range(SIZE), count))
    runs = [search(taken, rng) for _ in range(20000)]
    lost = sum(not ok for _, ok in runs) / len(runs)
    mean = sum(t for t, _ in runs) / len(runs)
    print(f"{percent:5} % {SIZE - count:9,} {mean:15.1f} {100 * lost:20.1f} % {100 * (count / SIZE) ** 248:10.1f} %")
assert 128 + 64 + 32 + 16 + 8 == 248
