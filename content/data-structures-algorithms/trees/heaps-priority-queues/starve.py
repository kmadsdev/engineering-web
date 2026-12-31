# One worker, urgent and normal jobs. Run: python3 starve.py
import random, sys
sys.path.insert(0, "build")
from step1 import push, pop

def run(urgent_rate, normal_rate, handicap, seconds=600, seed=22):
    """The worker needs 10 ms per job. handicap None: urgent always first. Else: a normal job counts as if it came `handicap` s later."""
    rng, jobs = random.Random(seed), []
    for kind, rate in ((0, urgent_rate), (1, normal_rate)):
        t = 0.0
        while rate and (t := t + rng.expovariate(rate)) < seconds:
            jobs.append((t, kind))
    jobs.sort()
    heap, waits, clock, i = [], ([], []), 0.0, 0
    while i < len(jobs) or heap:
        if not heap and jobs[i][0] > clock:
            clock = jobs[i][0]
        while i < len(jobs) and jobs[i][0] <= clock:
            t, kind = jobs[i]
            push(heap, ((kind, t) if handicap is None else (t + handicap * kind, kind)) + (t, kind))
            i += 1
        if clock >= seconds:
            break
        *_, t, kind = pop(heap)
        waits[kind].append(clock - t)
        clock += 0.010
    came = [sum(k == kind for _, k in jobs) for kind in (0, 1)]
    done = [len(w) for w in waits]
    for *_, t, kind in heap:                               # those that still wait at the end count too
        waits[kind].append(seconds - t)
    return [(max(w, default=0), d, n) for w, d, n in zip(waits, done, came)]

if __name__ == "__main__":
    print("one worker, 100 jobs per second, 10 minutes")
    print("urgent + normal per s   order                     longest wait: urgent   normal    normal jobs done")
    for load in ((95, 4), (99, 10)):
        for name, handicap in (("urgent always first", None), ("normal counts as 2 s later", 2.0), ("order of arrival", 0.0)):
            (u, _, _), (n, done, came) = run(*load, handicap)
            print(f"{load[0]:6} + {load[1]:<13} {name:27} {u:18.1f} s {n:7.1f} s   {done:6,} of {came:,}")
