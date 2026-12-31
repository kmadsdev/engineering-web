"""What Python's own condition variable keeps in memory while threads sleep. Run: python3 waiters.py"""
import threading, time

bell = threading.Condition(threading.Lock())
state = {}

def show(moment):
    tags = [f"lock {n}, {'shut' if tag.locked() else 'open'}" for n, tag in enumerate(tags_seen, 1) if tag in bell._waiters]
    opened = [f"lock {n}" for n, tag in enumerate(tags_seen, 1) if tag not in bell._waiters]
    print(f"{moment:34} _waiters = [{'; '.join(tags)}]" + (f"   no longer in it: {', '.join(opened)}" if opened else ""))

def child(name):
    with bell:
        while name not in state:
            bell.wait()

tags_seen = []
show("nobody waits")
threads = []
for name in ("Minh", "Linh"):
    threads.append(threading.Thread(target=child, args=(name,)))
    threads[-1].start()
    while len(bell._waiters) < len(threads):
        time.sleep(0.001)
    tags_seen.append(bell._waiters[-1])
    show(f"{name} waits")
with bell:
    state["Minh"] = True
    bell.notify()
    show("after notify(), still in the with")
threads[0].join()
with bell:
    state["Linh"] = True
    bell.notify()
    bell.notify()                              # nobody is left: this one does nothing and is remembered nowhere
threads[1].join()
show("after two more, both are gone")
print("type of the list:", type(bell._waiters).__name__ + ", type of an entry:", type(tags_seen[0]).__name__)
try:
    bell.notify()
except RuntimeError as error:
    print("notify() without the lock:", error)
