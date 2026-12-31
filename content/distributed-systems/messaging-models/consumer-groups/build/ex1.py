# Exercise 1: how often should a child report? Lorcan falls silent at a random moment, 10,000 times.
import random
random.seed(8)
RATE = 3 * 10                                                 # houses a second in his three streets
for every in (0.1, 1.5, 5, 60):
    lost = [int(random.uniform(0, every) * RATE) for _ in range(10_000)]
    print(f"a note every {every:>4} s: {sum(lost) / len(lost):6.1f} houses twice on average, {max(lost):5} at worst, "
          f"{int(86_400 / every):>7,} rounds of notes a day")
