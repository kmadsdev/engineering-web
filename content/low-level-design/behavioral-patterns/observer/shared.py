# Two threads change the ice at the same time. Who hears what last?
# Run: python3 shared.py
import threading
from collections import deque

class CopyThenCall:
    """The list is copied under the lock, and the calls happen after it."""
    def __init__(self):
        self.lock, self.news, self.sheet = threading.Lock(), None, []
        self.pause = lambda news: None       # the test uses it to stop a thread at the worst place
    def set(self, news):
        with self.lock:
            self.news, calls = news, list(self.sheet)
        self.pause(news)
        for call in calls: call(news)

class OneCaller(CopyThenCall):
    """News goes into a waiting line under the lock. Only one thread at a time makes the rounds."""
    def __init__(self):
        super().__init__()
        self.waiting, self.busy = deque(), False
    def set(self, news):
        with self.lock:
            self.news = news
            self.waiting.append(news)
            if self.busy: return             # another thread is on its round and will take this along
            self.busy = True
        try:
            while True:
                with self.lock:              # "nothing left" and "not busy" are decided in one go
                    if not self.waiting:
                        self.busy = False
                        return
                    news, calls = self.waiting.popleft(), list(self.sheet)
                self.pause(news)             # only for the test
                for call in calls:
                    try: call(news)
                    except Exception as error: print("a listener failed:", error)
        except BaseException:                # Ctrl-C: without this, "busy" would stay forever
            with self.lock: self.busy = False
            raise

def worst_order(ice):
    """Thread 1 sets "carries" and is stopped before its calls. Then thread 2 sets "closed"."""
    heard, stopped, go = [], threading.Event(), threading.Event()
    ice.sheet.append(heard.append)
    def pause(news):
        if news == "carries": stopped.set(); go.wait(5)
    ice.pause = pause
    one = threading.Thread(target=ice.set, args=("carries",)); one.start(); stopped.wait(5)
    two = threading.Thread(target=ice.set, args=("closed",)); two.start(); two.join(5)
    go.set(); one.join(5)
    return heard

def crowd(threads=8, each=500):
    """Many threads at once: nothing lost, nothing twice, never two calls at a time, and the last news is the subject's."""
    ice, heard, inside, overlaps = OneCaller(), [], threading.Lock(), []
    def listener(news):
        if not inside.acquire(blocking=False): overlaps.append(news); return
        heard.append(news); inside.release()
    ice.sheet.append(listener)
    all_of_them = [threading.Thread(target=lambda t=t: [ice.set((t, k)) for k in range(each)]) for t in range(threads)]
    for t in all_of_them: t.start()
    for t in all_of_them: t.join()
    assert len(heard) == len(set(heard)) == threads * each and not overlaps and heard[-1] == ice.news
    return len(heard)

def ctrl_c():
    """A listener is broken off by Ctrl-C. The next news still has to arrive."""
    ice, heard = OneCaller(), []
    def listener(news):
        if news == "carries": raise KeyboardInterrupt
        heard.append(news)
    ice.sheet.append(listener)
    try: ice.set("carries")
    except KeyboardInterrupt: pass
    ice.set("closed")
    assert heard == ["closed"]

def ctrl_c_in_a_crowd():
    """News that another thread left before the Ctrl-C waits for the next set, and is told first."""
    ice, heard = OneCaller(), []
    def listener(news):
        if news == "carries":
            other = threading.Thread(target=ice.set, args=("closed",)); other.start(); other.join(5)
            raise KeyboardInterrupt
        heard.append(news)
    ice.sheet.append(listener)
    try: ice.set("carries")
    except KeyboardInterrupt: pass
    assert heard == []
    ice.set("carries again")
    assert heard == ["closed", "carries again"]

def answers_back():
    """Imre changes the ice inside his call. Tordis, below him, still hears both in the right order."""
    ice, tordis = OneCaller(), []
    ice.sheet += [lambda news: ice.set("closed") if news == "carries" else None, tordis.append]
    ice.set("carries")
    assert tordis == ["carries", "closed"]

ctrl_c(); ctrl_c_in_a_crowd(); answers_back()
for name, ice in (("copy, then call", CopyThenCall()), ("one caller at a time", OneCaller())):
    heard = worst_order(ice)
    print(f"{name:22} the ice is {ice.news}, Tordis heard: {', then '.join(heard)}")
print(f"{crowd():,} changes from 8 threads: each one heard once, and the last one last")
