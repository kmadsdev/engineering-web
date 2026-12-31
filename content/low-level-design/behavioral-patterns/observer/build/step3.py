# Step 3: one round at a time. A listener may change the subject, and nobody ends up with old news.
# Run: python3 step3.py     or: python3 step3.py forever
import sys
from collections import deque
from step1 import Ice, People
from step2 import SafeIce

class OneRound(SafeIce):
    """latest=True is for a state: only the newest news counts. latest=False is for events: each one is told, in order."""
    def __init__(self, latest=True, limit=100, report=None):
        super().__init__(report)
        self.latest, self.limit, self.waiting, self.busy = latest, limit, deque(), False
        self.whole = True                   # False: a round was broken off by an error

    def set(self, news):
        if self.latest and news == self.news and (self.whole or self.busy):
            return                          # no change, no round
        self.news = news
        self.waiting.append(news)
        if self.busy:
            return                          # a round is running: whoever runs it will see the news
        self.busy, self.whole, rounds = True, False, 0
        try:
            while self.waiting:
                rounds += 1
                if rounds > self.limit:
                    raise RuntimeError(f"{self.limit} rounds and no end: two listeners answer each other")
                news = self.waiting.popleft()
                if self.latest and self.waiting:
                    continue                # already old before anybody heard it
                self.round(news, stop=lambda: self.latest and bool(self.waiting))
            self.whole = True
        finally:
            self.busy = False
            self.waiting.clear()

def van(ice, comes_back=False):
    """Imre hears "carries" and drives onto the ice, which cracks. He leaves it at "closed"."""
    p = People(ice)
    def drive(news):
        if news == "carries":
            ice.set("closed")
        elif comes_back:
            ice.set("carries")              # the van is gone, the ice looks good again
    ice.subscribe(p.person("Carlotta", 1))
    ice.subscribe(p.person("Imre", 1, drive))
    ice.subscribe(p.person("Tordis", 1))
    return p

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["forever"]):
        sys.exit("Run: python3 step3.py     or: python3 step3.py forever")
    subjects = {"round within a round": Ice(), "each news, in order": OneRound(latest=False), "only the newest": OneRound()}
    if not sys.argv[1:]:
        for name, ice in subjects.items():
            people = van(ice)
            ice.set("carries")
            print(name)
            people.table()
            print("  Tordis's last news:", [news for _, who, news in people.heard if who == "Tordis"][-1])
    else:
        for name, ice in subjects.items():
            people = van(ice, comes_back=True)
            try:
                ice.set("carries")
            except RuntimeError as error:   # RecursionError is one of them
                end = "RecursionError" if isinstance(error, RecursionError) else f"RuntimeError: {error}"
            calls = sum(who == "Imre" for _, who, _ in people.heard)
            print(f"{name}\n  Imre was called {'more than 100' if calls > 100 else calls} times, then {end}")
