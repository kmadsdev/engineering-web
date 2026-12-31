# Exercise 2: the board falls off the wall and forgets its counter. Where may it go on?
from step1 import Locks
from step3 import CheckingStore

FILE = "file-42"


def night(title, restart_at):
    """A writes with 33. B gets 34 and falls asleep before the store has seen it. Then the board restarts."""
    store, board = CheckingStore(), Locks()
    store.write(FILE, "A's version", board.acquire(FILE, "A"))
    board.release(FILE, 33)
    late = board.acquire(FILE, "B")
    board = Locks(last=restart_at(store.highest[FILE]))
    number = board.acquire(FILE, "C")
    print(f"{title}: C gets {number}: {store.write(FILE, 'version of C', number)}")
    print(f"   B wakes up with {late}: {store.write(FILE, 'version of B', late)}. In the file: {store.read(FILE)}")
    return store.read(FILE)


night("begin at 1 again", lambda highest: 0)
assert night("one above the store's highest", lambda highest: highest) == "version of B"        # the accident
assert night("far above it", lambda highest: highest + 1_000_000) == "version of C"
