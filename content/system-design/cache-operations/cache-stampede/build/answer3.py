# Exercise 3: a lock that ends before the query does
from step1 import crowd
from step2 import Database
from step3 import Cache, read

for life in (0.02, 0.3):
    db, cache = Database(), Cache()
    crowd(lambda: read(db, cache, lock_life=life))
    print(f"  lock of {life} s: {db.started} queries")
