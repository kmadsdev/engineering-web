# Exercise 1: a seventh question. Run: python3 ex1.py
from step1 import KEYS, QUESTIONS, SHARDS, total

rate, known = 3000, {"buyer_id", "shop_id"}
for key in KEYS:
    more = rate * (1 if key in known else SHARDS)
    print(f"{key:11}{total(key):8,} + {more:6,} = {total(key) + more:8,}")
