# Exercise 3: eight walks with random waits on the road. Which one is worth believing?
import random
random.seed(5)
def walk():                                           # milliseconds: the time on the road, and the error of the offset
    up, down = 0.15 + random.expovariate(5), 0.15 + random.expovariate(5)
    return up + down, (up - down) / 2

eight = [walk() for _ in range(8)]
for n, (road, error) in enumerate(eight, 1):
    print(f"walk {n}: on the road {road:.3f} ms, error {error:+.3f} ms" + ("   the quickest" if road == min(eight)[0] else ""))
quick = mean = 0.0
for _ in range(10_000):
    eight = [walk() for _ in range(8)]
    quick += abs(min(eight)[1]) / 10_000
    mean += abs(sum(error for _, error in eight) / 8) / 10_000
print(f"10,000 rounds: the quickest walk is wrong by {quick:.3f} ms on average, the mean of all eight by {mean:.3f} ms")
