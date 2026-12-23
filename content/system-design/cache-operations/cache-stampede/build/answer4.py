# Exercise 4: merging inside one process, with a future instead of a lock
import time
from concurrent.futures import Future
from threading import Lock
from step1 import crowd
from step2 import Database

db, cache, flying, guard = Database(), {}, {}, Lock()

def read():
    with guard:
        if "home" in cache: return cache["home"]
        first = "home" not in flying
        if first: flying["home"] = Future()
        future = flying["home"]
    if first:
        try:
            cache["home"] = db.query(time.monotonic() + 0.5)
            future.set_result(cache["home"])
        except Exception as problem:
            future.set_exception(problem)                  # the others must hear of it too
        finally:
            with guard: del flying["home"]
    return future.result(timeout=0.5)

crowd(read)
print("queries:", db.started)
