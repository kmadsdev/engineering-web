import collections, threading, time
import step2

class Service(step2.Service):
    KEEP = 3.0                                                  # longer than two bursts take
    def __init__(self, limit):
        super().__init__()
        self.limit, self.busy, self.gate = limit, 0, threading.Lock()
    def call(self, event):
        with self.gate:
            if self.busy >= self.limit:
                return {"how": "429"}                           # every taxi is on the road
            self.busy += 1
        try:
            return super().call(event)
        finally:
            with self.gate:
                self.busy -= 1

def burst(service, n, ms=1000):                                 # n callers in the same moment, long rides
    answers = []
    def one(order):
        answers.append(service.call({"order": order, "ms": ms}))
    threads = [threading.Thread(target=one, args=(7731 + i,)) for i in range(n)]
    for t in threads: t.start()
    for t in threads: t.join()
    count = collections.Counter(a["how"] for a in answers)
    return f"cold {count['cold']:2}  warm {count['warm']:2}  refused {count['429']:2}  sandboxes {len(service.all)}"

if __name__ == "__main__":
    service = Service(limit=20)
    print("one call      ", burst(service, 1))
    print("burst of 50   ", burst(service, 50))
    print("50 once more  ", burst(service, 50))
    print("10 only       ", burst(service, 10))
    service.stop()
