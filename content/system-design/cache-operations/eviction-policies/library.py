# Python has an LRU cache in its standard library. Run: python3 library.py
from functools import lru_cache

@lru_cache(maxsize=4)                       # four places, as in the slow motion of Level 3
def price(sku):
    print("ask the database for", sku)      # only a miss gets here
    return 59

for sku in "C D A A B B x1 x2 x3 A B".split():
    price(sku)
print(price.cache_info())
