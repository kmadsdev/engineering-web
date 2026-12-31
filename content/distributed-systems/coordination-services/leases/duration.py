# duration.py: what a longer lease saves, and how long a dead holder blocks the next one.
# 10,000 holders renew after 30 % of the length. The holder dies at a random moment.
import random

HOLDERS, R = 10_000, 0.864                        # reads per second of one client, Gray and Cheriton
rng = random.Random(39)
print("lease   questions/s   blocked on average   at most   reads that still ask")
for length in (1, 3, 10, 30, 60):
    every = 0.3 * length
    waits = [length - rng.uniform(0, every) for _ in range(200_000)]
    mean = sum(waits) / len(waits)
    assert abs(mean - 0.85 * length) < 0.01 * length
    print(f"{length:3} s {HOLDERS / every:12,.0f} {0.85 * length:15.2f} s {length:11} s {100 / (1 + R * length):15.1f} %")
