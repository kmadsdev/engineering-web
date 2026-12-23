# Exercise 5: 1,000 values with one life, and with a life that differs by 10 %
import random
random.seed(1)
for name, life in (("same life", lambda: 60), ("60 s +/- 10 %", lambda: random.uniform(54, 66))):
    ends = [life() for _ in range(1000)]
    busiest = max(sum(s <= e < s + 1 for e in ends) for s in range(50, 70))
    print(f"{name:14} {busiest:5} values end in the busiest second")
