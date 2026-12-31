"""Step 2: use the clock instead of a counter. Works for every function that takes a list."""
import random, sys, time
from step1 import every_pair

def guests(n):
    return [f"{number:010x}" for number in random.sample(range(16 ** 10), n)]

def seconds(job, make, n, runs=5):
    """Processor time of the fastest of some runs. Disturbances can only make a run slower."""
    best = float("inf")
    for _ in range(runs):
        data = make(n)                     # fresh data, made before the clock starts
        start = time.process_time()
        job(data)
        best = min(best, time.process_time() - start)
    return best

def measure(job, make=guests, n=125, limit=0.2, most=520_000):
    """Doubles n until one run takes longer than the limit, or n is `most`. Returns [(n, seconds), ...]."""
    rows = [(n, seconds(job, make, n))]
    while rows[-1][1] < limit and 2 * n <= most:
        n *= 2
        rows.append((n, seconds(job, make, n)))
    return rows

def show(rows):
    for k, (n, spent) in enumerate(rows):
        print(f"{n:>9,} {spent * 1e3:>9.3f} ms", f"  x {spent / rows[k - 1][1]:.2f}" if k else "")

if __name__ == "__main__":
    print("Python", sys.version.split()[0])
    show(measure(every_pair))

