# Three things that a notebook in Python forgets. python3 keys.py
from functools import lru_cache

@lru_cache(maxsize=None)
def label(amount, what):
    return f"{amount} {what}"
print("1. equal is not the same: ", label(1, "kg"), "|", label(1.0, "kg"), "|", label(True, "kg"))

coins = [1, 4]
@lru_cache(maxsize=None)
def fewest(amount):
    return 0 if amount == 0 else 1 + min(fewest(amount - c) for c in coins if c <= amount)
before = fewest(6)
coins.append(6)                             # a new coin is minted, and the notebook doesn't know
print("2. a value from outside:  ", before, "|", fewest(6), "|", end=" ")
fewest.cache_clear()
print(fewest(6))

@lru_cache(maxsize=None)
def shares(amount):
    return [amount // 2, amount - amount // 2]
shares(8).append(99)                        # the caller writes into the notebook
print("3. a list that is shared: ", shares(8))
