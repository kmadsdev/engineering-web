"""One take that wakes one put, with a clock on every step. A ring of 16 places is full, cook 3 sleeps, guest 1 takes slot 5.
Run: python3 timeline.py          600 rounds, the middle value of each step, and the range of the middle 80 %"""
import pathlib, statistics, sys, threading, time
sys.path.insert(0, str(pathlib.Path(__file__).with_name("build")))
from step4 import BlockingQueue
from step1 import Ring

STEPS = ["guest 1 has the lock", "guest 1 has emptied slot 5: head 6, count 15", "guest 1 has rung the bell for free places", "guest 1 has given the lock back",
         "cook 3 is awake and has the lock", "cook 3 has looked: 15 of 16", "cook 3 has filled slot 5: count 16", "cook 3 has rung for plates and given the lock back"]

def one_round():
    queue, clock, at = BlockingQueue(16), time.perf_counter_ns, [0] * 8
    for item in range(21):                                  # items 0 to 20 went in, 0 to 4 came out
        if item >= 16: queue.take()
        queue.put(item)
    assert (queue.head, queue.count, queue.slots[5]) == (5, 16, 5)

    def cook():                                             # the lines of put(), with a clock between them
        with queue.lock:
            while queue.count == 16: queue.place.wait(); at[4] = clock()
            at[5] = clock()
            Ring.put(queue, 21); at[6] = clock()
            queue.plate.notify()
        at[7] = clock()
    sleeper = threading.Thread(target=cook); sleeper.start()
    while True:                                             # wait for the state, not for a time
        with queue.lock:
            if queue.place._waiters: break
        time.sleep(0.0001)
    time.sleep(0.001)                                       # it hangs on the list a moment before it really sleeps
    begin = clock()                                         # the lines of take()
    with queue.lock:
        at[0] = clock()
        item = Ring.take(queue); at[1] = clock()
        queue.place.notify(); at[2] = clock()
    at[3] = clock()
    sleeper.join()
    assert item == 5 and queue.slots[5] == 21 and queue.head == 6 and queue.count == 16
    return [t - begin for t in at]

rounds = [one_round() for _ in range(600)]
print("   after      middle 80 %")
for words, times in zip(STEPS, zip(*rounds)):
    tenths = statistics.quantiles(times, n=10)
    print(f"{statistics.median(times) / 1000:6.1f} us   {tenths[0] / 1000:5.1f} to {tenths[-1] / 1000:5.1f}   {words}")
