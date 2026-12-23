# Exercise 2: a smaller pool, first without and then with a second look
import time
from step1 import crowd
from step2 import Database

class Looks(Database):
    """Looks into the cache once more after waiting for a connection."""
    def fetch(self, cache, deadline):
        while not self.pool.acquire(timeout=0.005):
            if "home" in cache: return cache["home"]
            if time.monotonic() > deadline: raise TimeoutError
        self.pool.release()
        return cache["home"] if "home" in cache else self.query(deadline)

for name, again in (("five connections", False), ("five connections and a second look", True)):
    db, cache = Looks(connections=5), {}
    def read():
        deadline = time.monotonic() + 0.5
        if "home" not in cache:
            cache["home"] = db.fetch(cache, deadline) if again else db.query(deadline)
        return cache["home"]
    print(name)
    crowd(read)
    print("  queries:", db.started, "started,", db.finished, "finished")
