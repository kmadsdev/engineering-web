# Step 3: a lock with an owner and an end
import threading, time, uuid
from step1 import crowd
from step2 import Database

class Cache:
    """Values with an end. The four commands are GET, SET, SET ... NX PX and DELEX ... IFEQ of Redis."""
    def __init__(self): self.data, self.guard = {}, threading.Lock()
    def get(self, key):
        value, end = self.data.get(key, (None, 0))
        return value if time.monotonic() < end else None
    def set(self, key, value, life): self.data[key] = (value, time.monotonic() + life)
    def set_if_absent(self, key, value, life):
        with self.guard:
            if self.get(key) is not None: return False
            self.set(key, value, life)
            return True
    def delete_if(self, key, value):
        with self.guard:
            if self.get(key) == value: del self.data[key]

def read(db, cache, lock_life=0.3, dies=False):
    deadline = time.monotonic() + 0.5
    while time.monotonic() < deadline:
        value = cache.get("home")
        if value is not None: return value
        me = uuid.uuid4().hex                              # my name on the note
        if cache.set_if_absent("lock:home", me, lock_life):
            if dies and db.started == 0:
                db.started += 1
                raise TimeoutError("killed, and the note stays")
            try:
                value = cache.get("home")                  # look again: somebody may have just finished
                if value is None:
                    value = db.query(deadline)
                    cache.set("home", value, 5)
                return value
            finally:
                cache.delete_if("lock:home", me)           # only my own note
        time.sleep(0.010)                                  # wait, then look again
    raise TimeoutError

if __name__ == "__main__":
    db, cache = Database(), Cache()
    crowd(lambda: read(db, cache))
    print("queries:", db.started)
