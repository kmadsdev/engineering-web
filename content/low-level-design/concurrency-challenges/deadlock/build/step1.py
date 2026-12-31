# Two transfers in opposite directions. Run: python3 step1.py        and then: python3 step1.py one
import sys, threading, time

class Account:
    def __init__(self, number, balance):
        self.number, self.balance = number, balance
        self.lock, self.owner = threading.Lock(), None

waits = {}                                   # name of a thread: the account that it waits for

def take(me, account):
    waits[me] = account
    account.lock.acquire()                   # sleeps here until the lock is free
    del waits[me]
    account.owner = me

def give(account):
    account.owner = None
    account.lock.release()

def move(me, source, target, amount, pause=lambda: None):
    take(me, source)
    pause()                                  # one lock in the hand, one still to come
    take(me, target)
    source.balance -= amount
    target.balance += amount
    give(target)
    give(source)

def run(jobs, limit=2):
    """Starts a thread for each job. Returns the names of those that aren't done after the limit."""
    crew = [threading.Thread(target=job, args=(name,), name=name, daemon=True) for name, job in jobs.items()]
    for thread in crew: thread.start()
    end = time.monotonic() + limit
    for thread in crew: thread.join(max(0, end - time.monotonic()))
    return [thread.name for thread in crew if thread.is_alive()]

if __name__ == "__main__":
    a17, a42 = Account(17, 100), Account(42, 100)
    met = threading.Barrier(2)               # lets nobody through until two are there
    if sys.argv[1:] == ["one"]:              # one after the other: the same code, no overlap
        for name, job in {"Yusra": lambda me: move(me, a17, a42, 30), "Stellan": lambda me: move(me, a42, a17, 50)}.items():
            assert run({name: job}) == []
        print("both done, balances", a17.balance, "and", a42.balance)
    else:
        stuck = run({"Yusra": lambda me: move(me, a17, a42, 30, met.wait),
                     "Stellan": lambda me: move(me, a42, a17, 50, met.wait)})
        print("after 2 s:", len(stuck), "threads aren't done, balances", a17.balance, "and", a42.balance)
        for me in stuck:
            print(f"  {me} waits for account {waits[me].number}, and that's held by {waits[me].owner}")
