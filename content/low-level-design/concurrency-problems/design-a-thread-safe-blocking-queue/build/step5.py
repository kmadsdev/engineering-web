# Step 5: count everything. Four cooks, four guests, three places, and a queue that this test doesn't trust.
import threading
from collections import Counter
from step4 import BlockingQueue, Closed

def count(queue, cooks=4, guests=4, each=5_000, patience=20):
    accepted, taken = [0] * cooks, [[] for _ in range(guests)]    # every thread writes only its own entry

    def cook(me):
        for number in range(each): queue.put((me, number)); accepted[me] += 1
    def guest(me):
        try:
            while True: taken[me].append(queue.take())
        except Closed: pass

    at_work = [threading.Thread(target=cook, args=(n,), daemon=True) for n in range(cooks)]
    at_table = [threading.Thread(target=guest, args=(n,), daemon=True) for n in range(guests)]
    for thread in at_work + at_table: thread.start()
    for thread in at_work: thread.join(patience); assert not thread.is_alive(), "a cook sleeps for ever"
    queue.close()                                                 # after the last cook, never before
    for thread in at_table: thread.join(patience); assert not thread.is_alive(), "a guest sleeps for ever"

    assert sum(accepted) == cooks * each
    everything = Counter(plate for plates in taken for plate in plates)
    assert everything == Counter((c, n) for c in range(cooks) for n in range(each)), "lost, doubled or invented"
    for plates in taken:
        for c in range(cooks):
            numbers = [n for who, n in plates if who == c]
            assert numbers == sorted(numbers), "one cook's plates in the wrong order"
    return sum(everything.values())

if __name__ == "__main__":
    for places in (1, 3, 16):
        print(f"{places:2} places: {count(BlockingQueue(places)):,} plates, each came out once, each cook's in order")
