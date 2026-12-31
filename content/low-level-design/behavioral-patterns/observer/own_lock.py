# Each entry has a lock of its own, held during its call. Leaving takes the same lock.
# Run: python3 own_lock.py
import threading, time

class StandsStill(Exception): pass

class Subject:
    def __init__(self):
        self.lock, self.sheet = threading.Lock(), []
    def subscribe(self, call):
        entry = {"call": call, "left": False, "lock": threading.RLock()}   # RLock: its own thread may enter again
        with self.lock: self.sheet.append(entry)
        def leave():
            if not entry["lock"].acquire(timeout=1.5): raise StandsStill   # a real program would wait forever here
            entry["left"] = True
            entry["lock"].release()
            with self.lock:
                if entry in self.sheet: self.sheet.remove(entry)
        return leave
    def set(self, news):
        with self.lock: entries = list(self.sheet)
        for entry in entries:
            with entry["lock"]:
                if not entry["left"]: entry["call"](news)

def leaves_during_the_call(inside):
    """Somebody leaves while the call is running: the listener itself, or another thread."""
    ice, seen, others = Subject(), [], []
    def get_off():
        leave(); seen.append("leaving returns")
    def listener(news):
        seen.append("call begins")
        if inside: get_off()
        else:
            others.append(threading.Thread(target=get_off)); others[0].start()
            time.sleep(0.1)                  # time enough to leave, if the lock let it
        seen.append("call ends")
    leave = ice.subscribe(listener)
    ice.set("carries")
    for t in others: t.join()
    ice.set("closed")                        # nobody may be called any more
    assert seen.count("call begins") == 1
    return ", ".join(seen)

def each_other():
    """Two subjects, two threads. The listener of each one throws out the listener of the other."""
    both, result, leave = threading.Barrier(2), [], {}
    def throws_out(other):
        def call(news):
            both.wait(5)                     # now both are inside their calls
            try: leave[other]()
            except StandsStill: result.append("stands still")
        return call
    a, b = Subject(), Subject()
    leave["a"], leave["b"] = a.subscribe(throws_out("b")), b.subscribe(throws_out("a"))
    threads = [threading.Thread(target=s.set, args=("carries",)) for s in (a, b)]
    for t in threads: t.start()
    for t in threads: t.join()
    return result[0] if result else "fine"

if __name__ == "__main__":
    print("another thread leaves:   ", leaves_during_the_call(inside=False))
    print("the listener leaves:     ", leaves_during_the_call(inside=True))
    print("two throw out each other:", each_other())
