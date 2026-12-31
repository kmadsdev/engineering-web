# How long do eight threads work until all of them hang? Starts Hang.java. Run: python3 hang.py
import os, statistics, subprocess
from java import find_java

HERE, THREADS, RUNS, SIZES = os.path.dirname(os.path.abspath(__file__)), 8, 20, (1000, 3000, 10000)
java, version = find_java()
text = subprocess.run([java, os.path.join(HERE, "Hang.java"), str(RUNS), str(THREADS), *map(str, SIZES)],
                      stdout=subprocess.PIPE, universal_newlines=True, check=True, timeout=90).stdout
rows = [line.split() for line in text.splitlines()]
print(f"Java {version}, {THREADS} threads, {RUNS} runs for each size, and every run hung")
print("accounts   seconds until then: median (range)   million transfers: mean   formula   time with one lock")
for size in SIZES:
    mine = [r for r in rows if int(r[0]) == size]
    assert len(mine) == RUNS and all(int(r[4]) == THREADS for r in mine)
    seconds, done = sorted(float(r[1]) for r in mine), statistics.mean(float(r[2]) for r in mine)
    share = sum(float(r[5]) * float(r[2]) for r in mine) / sum(float(r[2]) for r in mine)
    formula = size * (size - 1) / (share * (THREADS - 1))      # see odds.py
    print(f"{size:8,}   {statistics.median(seconds):17.3f} ({seconds[0]:.3f} to {seconds[-1]:.3f}) {done / 1e6:21.2f} {formula / 1e6:13.2f} {share:12.0%}")
print(f"exactly two threads in the circle: {sum(int(r[3]) == 2 for r in rows)} of {len(rows)} runs. Standing still: all {THREADS} in each run")
