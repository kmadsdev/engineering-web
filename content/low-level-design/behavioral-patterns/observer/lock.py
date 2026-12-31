# A listener is called while a lock is held, and wants the same lock. Nothing here waits longer than half a second.
# Run: python3 lock.py
import threading

class Gave_up(Exception): pass

class Subject:
    def __init__(self, kind, call_inside):
        self.lock, self.inside, self.news, self.calls = kind(), call_inside, None, []
    def take(self):
        if not self.lock.acquire(timeout=0.5):
            raise Gave_up                    # a real program would wait forever here
    def read(self):
        self.take()
        try: return self.news
        finally: self.lock.release()
    def set(self, news):
        self.take()
        try:
            self.news, calls = news, list(self.calls)
            if self.inside:
                for call in calls: call()
        finally:
            self.lock.release()
        if not self.inside:
            for call in calls: call()

def itself(ice):                             # the listener reads the subject again
    return lambda: ice.read()

def helper(ice):                             # the listener lets another thread read, and waits for it
    def call():
        result = []
        def work():
            try: result.append(ice.read())
            except Gave_up: pass
        t = threading.Thread(target=work); t.start(); t.join()
        if not result: raise Gave_up
    return call

print(f"{'':34}{'reads itself':>16}{'waits for a helper':>20}")
for title, kind, inside in (("Lock, called inside", threading.Lock, True), ("RLock, called inside", threading.RLock, True),
                            ("Lock, copied inside, called after", threading.Lock, False)):
    row = []
    for listener in (itself, helper):
        ice = Subject(kind, inside)
        ice.calls.append(listener(ice))
        try: ice.set("carries"); row.append("fine")
        except Gave_up: row.append("stands still")
    print(f"{title:34}{row[0]:>16}{row[1]:>20}")
