"""Exercise 3: the cupboard gets 16 drawers. Does the lost card come back?"""
from step1 import Endpoint

for remembers in (False, True):
    key = Endpoint("db1", 5432)
    note = hash(key)                       # what some maps write next to each card
    key.port = 5433
    used = note if remembers else hash(key)
    placed, looked = used % 16, hash(Endpoint("db1", 5433)) % 16
    print(f"{'moves by the note  ' if remembers else 'asks the card again'}  placed in {placed:2}, "
          f"looked for in {looked:2}: {'found' if placed == looked else 'still lost'}")

pools = {Endpoint("db1", 5432): "first pool"}
key = next(iter(pools))
key.port = 5433
print("Python's dict:      ", pools.get(Endpoint("db1", 5433)))
print("dict(pools):        ", dict(pools).get(Endpoint("db1", 5433)))
print("dict(pools.items()):", dict(pools.items()).get(Endpoint("db1", 5433)))
