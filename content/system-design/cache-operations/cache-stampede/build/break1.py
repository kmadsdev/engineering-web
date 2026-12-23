# Break it: the reader who holds the lock is killed
from step1 import crowd
from step2 import Database
from step3 import Cache, read

for life in (0.3, 1.0):
    db, cache = Database(), Cache()
    print(f"lock with a life of {life} s:")
    crowd(lambda: read(db, cache, lock_life=life, dies=True))
