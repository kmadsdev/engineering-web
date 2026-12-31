# Break it: find 1,000 names for one table, then try two ways to stop that. Run: python3 pippa.py
from itertools import islice, product
from statistics import median
from seats import fill
from times import number, table

tries = 0
def twins(target=240):                  # five-letter names that all end on the same three digits
    global tries
    for letters in product("ABCDEFGHIJKLMNOPQRSTUVWXYZ", repeat=5):
        tries += 1
        if number("".join(letters)) == target:
            yield "".join(letters)

gang = list(islice(twins(), 1000))
print(f"{len(gang):,} names after {tries:,} tries: {gang[0]}, {gang[1]}, {gang[2]} ... {gang[-1]}")
print("the rule on the door    fullest table", max(fill(table, gang)))

fullest = [max(fill(lambda n: table(n, start=s), gang)) for s in range(1000)]
print(f"secret start            fullest table {min(fullest)} to {max(fullest)}, for all 1,000 secrets")

secrets = [m for m in range(1, 1000) if m % 2 and m % 5]       # numbers that end in 1, 3, 7 or 9
fullest = [max(fill(lambda n: table(n, times=m), gang)) for m in secrets]
print(f"secret in every step    fullest table {median(fullest):.0f} in the middle case of {len(secrets)} secrets,",
      f"above 100 for {sum(f > 100 for f in fullest)}")
