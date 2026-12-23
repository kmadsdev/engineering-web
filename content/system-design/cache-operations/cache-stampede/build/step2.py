# Step 2: a database with 2 cores and 20 connections, and readers who leave after 0.5 s
import threading, time
from step1 import crowd

class Database:
    def __init__(self, cores=2, connections=20):
        self.cores, self.running, self.started, self.finished = cores, 0, 0, 0
        self.pool, self.guard = threading.Semaphore(connections), threading.Lock()

    def query(self, deadline):
        if not self.pool.acquire(timeout=max(0, deadline - time.monotonic())):
            raise TimeoutError("no free connection")
        if time.monotonic() > deadline:
            self.pool.release()
            raise TimeoutError("a connection, but too late")
        with self.guard: self.started += 1; self.running += 1
        try:
            for piece in range(10):          # ten pieces of 8 ms, slower when the cores are shared
                time.sleep(0.008 * max(1, self.running / self.cores))
                if time.monotonic() > deadline:
                    raise TimeoutError("the reader has left")
            self.finished += 1
            return "top ten"
        finally:
            with self.guard: self.running -= 1
            self.pool.release()

if __name__ == "__main__":
    db, cache = Database(), {}

    def read():
        if "home" not in cache:
            cache["home"] = db.query(time.monotonic() + 0.5)
        return cache["home"]

    for wave in range(3): crowd(read)
    print("queries:", db.started, "started,", db.finished, "finished")
