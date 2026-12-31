# Exercise 3: Pippa watches who sits where and works out the number from the hat. Run: python3 ex3.py
from guests import GUESTS
from times import table

NUMBERS = [m for m in range(1, 1000) if m % 2 and m % 5]

def watch(secret, show=False):          # how many people she has to watch
    left = NUMBERS
    for count, name in enumerate(GUESTS, 1):
        left = [m for m in left if table(name, times=m) == table(name, times=secret)]
        if show:
            print(f"{name:6} sits at table {table(name, times=secret):2}: {len(left):3} of 400 numbers are still possible")
        if len(left) == 1:
            return count

watch(739, show=True)
counts = [watch(m) for m in NUMBERS]
print("people to watch, for all 400 secrets:", {n: counts.count(n) for n in sorted(set(counts))})
