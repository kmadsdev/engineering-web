# Exercise 3: three workers, three long jobs of 1 s in front of six short ones of 50 ms. One rack, then two.
import time
from multiprocessing import Process
from step1 import new_rack
from step4 import TimedRack

class LongRack(TimedRack):
    DEADLINE = 5.0

def helper(file, start):
    rack = LongRack(file)
    time.sleep(max(0, start - time.time()))
    while slip := rack.take("w"):
        time.sleep(1 if slip[1] == "long" else 0.05)
        rack.done(slip)
        if slip[1] == "short":
            with open("finished.txt", "a") as f:
                f.write(f"{time.time() - start}\n")

def last_short(plan):                                 # plan: file -> (jobs, number of workers)
    open("finished.txt", "w").close()
    for file, (jobs, _) in plan.items():
        rack = new_rack(LongRack, file)
        [rack.put(job) for job in jobs]
    start = time.time() + 0.5
    team = [Process(target=helper, args=(file, start)) for file, (_, n) in plan.items() for _ in range(n)]
    [w.start() for w in team], [w.join() for w in team]
    return max(float(line) for line in open("finished.txt"))

if __name__ == "__main__":
    long, short = ["long"] * 3, ["short"] * 6
    print(f"one rack, 3 workers     : last short job done after {last_short({'rack.db': (long + short, 3)}):.1f} s")
    print(f"two racks, 2 + 1 workers: last short job done after {last_short({'rack.db': (long, 2), 'quick.db': (short, 1)}):.1f} s")
