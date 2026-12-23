# Exercise 2: where should the line for walls lie? Count the work of a day. Run: python3 answer2.py
import random
r = random.Random(3)
sizes = [min(200_000, int(40 / r.random() ** 0.9)) for _ in range(100_000)]      # followers of each author, very uneven
OPENS = 10                                           # each author posts once a day, each follower opens 10 times

def work(line, read):                                # read: what one look at a wall costs, a note costs 1
    return sum(s for s in sizes if s <= line) + sum(s for s in sizes if s > line) * OPENS * read

print("     line    walls   far walls    near walls")
for line in (100, 1_000, 10_000, 100_000, 200_000):
    print(f"{line:9,} {sum(s > line for s in sizes):8,} {work(line, 1):11,.0f} {work(line, 0.01):13,.0f}")
