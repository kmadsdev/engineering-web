# Exercise 2: two movers for one slot. Run: python3 ex2.py
from step4 import TooOld, World, mover

def order(w):                                           # "move slot 563 to database 19", wherever it is now
    return {"number": 1, "slot": 563, "from": w.store.shard_of[563], "to": 19, "next": 0, "place": 0}

w = World(); mover(w)                                   # the first order is done, 563 lives on shard 19
w.notebook = order(w)                                   # the second one was still in the queue
try: mover(w); print("done")
except ValueError as e: print("a second order, begun after the first:", e)

w = World(); second = order(w); mover(w)                # the second one read "from 3", then slept
w.notebook = second
try: mover(w); print("done")
except ValueError as e: print("a second order, read before the first ended:", e)

def falls_asleep(check):
    """Mover 1 has read the rows of shard 3 and falls asleep. Mover 2 takes over and finishes. Then mover 1 writes."""
    w = World(check)
    def nap(): w.notebook = dict(w.notebook, number=2); mover(w)
    try: mover(w, nap=nap); end = "its old rows are written"
    except TooOld as e: end = f"refused, {e}"
    return end, w.ana, w.shards[19].slots[563]["account:7"]

for check in (False, True):
    end, right, there = falls_asleep(check)
    print(f"mover 1 wakes up, numbers {'checked' if check else 'ignored'}: {end}. Ana should have {right / 100:.2f}, has {there / 100:.2f}")
    assert (right == there) == check
