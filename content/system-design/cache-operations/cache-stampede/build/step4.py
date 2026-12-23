# Step 4: everybody gets the old value while one renews it
import threading, time, uuid
from step1 import crowd
from step2 import Database
from step3 import Cache, read as read_with_lock

FRESH, KEPT = 0.6, 5.0                                     # seconds

def renew(db, cache, me):
    try:
        cache.set("home", db.query(time.monotonic() + 0.5), KEPT)
        cache.set("home:fresh", "yes", FRESH)
    except TimeoutError:
        pass                                               # the old value stays, the next reader tries
    finally:
        cache.delete_if("lock:home", me)

def read(db, cache):
    value = cache.get("home")
    if value is None: return read_with_lock(db, cache)     # nothing old there: wait as in step 3
    if cache.get("home:fresh") is None:
        me = uuid.uuid4().hex
        if cache.set_if_absent("lock:home", me, 0.3):
            threading.Thread(target=renew, args=(db, cache, me)).start()
    return value                                           # fresh or old, but at once

if __name__ == "__main__":
    db, cache = Database(), Cache()
    cache.set("home", "yesterday's top ten", KEPT)         # old already
    crowd(lambda: read(db, cache))
    time.sleep(0.2)
    print("queries:", db.started, "| now in the cache:", cache.get("home"))
