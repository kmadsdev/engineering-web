# Exercise 4: member 2 gets order 7001 while member 1 is still at work on it. Nobody is killed.
import threading
from break1 import *

def both(service):
    with tempfile.TemporaryDirectory() as folder:
        member1, others = service(folder, "member 1"), []
        def here(order, moment):                     # member 1 is in the middle: now member 2 begins
            if moment == "inside" and not others:
                others.append(threading.Thread(target=lambda: service(folder, "member 2").work(900, order)))
                others[0].start()
                others[0].join(1)                    # it either finishes, or it has to wait for member 1
        member1.here, error = here, "no error"
        try:
            member1.work(900, 7001)
        except sqlite3.IntegrityError as e:
            error = f"member 1 stops: {e}"
        others[0].join()
        return member1.stock(), error

if __name__ == "__main__":
    for service in (FlagBefore, FlagAfter, Flagged):
        print(f"{service.__name__:11} one order, 41 is right: {both(service)}")
