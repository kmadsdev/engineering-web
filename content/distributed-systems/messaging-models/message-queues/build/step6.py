# Step 6: how fast does the line get shorter with more workers?
import time
from multiprocessing import Process
from step1 import new_rack
from step4 import TimedRack

def helper(start, work):
    rack = TimedRack()
    time.sleep(max(0, start - time.time()))
    while slip := rack.take("w"):                     # stop when nothing is left
        time.sleep(work)
        rack.done(slip)

def measure(workers, jobs, work):
    rack = new_rack(TimedRack)
    for number in range(jobs):
        rack.put(str(number))
    start = time.time() + 0.3 + 0.03 * workers
    team = [Process(target=helper, args=(start, work)) for _ in range(workers)]
    [w.start() for w in team], [w.join() for w in team]
    return time.time() - start

if __name__ == "__main__":
    print("workers  work   jobs  seconds  jobs/s  if waiting cost nothing")
    for workers, jobs, work in ((1, 32, 0.05), (2, 32, 0.05), (4, 32, 0.05), (8, 32, 0.05), (1, 1000, 0), (8, 1000, 0)):
        took = measure(workers, jobs, work)
        ideal = f"{workers / work:.0f}" if work else "-"
        print(f"{workers:7} {1000 * work:3.0f} ms {jobs:6} {took:8.2f} {jobs / took:7.0f}  {ideal}")
